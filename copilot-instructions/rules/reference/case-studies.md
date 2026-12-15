# Case Studies (Reference)

Extracted from README.md for on-demand reading. Never auto-loaded.

## 3. Clean-Room Case Studies: How Procedural Generators Catch Bugs That Defeat Frontier Instincts

The following real-world case studies illustrate the exact failure modes that motivated specific rule families in this repository-and why pre-trained frontier models fail without them.

---

### Case Study 1: The Multi-Edit Storage Compaction Visibility-Filter Bug (`CompactionCoordinator.cpp:412`, `Rules 118-125`)
*Hardening Commits: [`ad4c661c0c497a9bbfd7bfa3868621757a471307`](https://github.com/Barrixar/copilot-instructions.md/commit/ad4c661c0c497a9bbfd7bfa3868621757a471307) (`copilot-instructions.md`) & [`a067c3436557e52ceb8957ec703a04573394cf1e`](https://github.com/Barrixar/copilot-instructions.md/commit/a067c3436557e52ceb8957ec703a04573394cf1e) (`GEMINI.md`)*

#### 1. The Clean-Room Scenario: A Bug Created-and Then Missed-by Both Frontier Models (`CompactionCoordinator.cpp:402-416`)
In a C++ LSM-tree storage and write-ahead journal engine (`src/storage/CompactionCoordinator.cpp`), both **DeepSeek V4.1 Flash** and **Gemini 4 Argon** were given the **exact same clean-room refactoring/simplification task** with the **exact same session context build-up**, while already operating under the pre-`ad4c661`/`a067c34` edition of this instructions file (`Rules 1-117`).

In this engine's commit cycle (`StorageEngine::executeCommitCycle()`), two separate subsystems run back-to-back against a shared `SegmentWriter`:
1. `compaction_coordinator_.mergeStagingRuns()` (in `CompactionCoordinator.cpp`), which merges intermediate staging runs and writes the compacted base checkpoint (`writeMergedCheckpoint`).
2. `journal_replayer_.applyInFlightMutations()` (in a separate translation unit, `JournalReplayer.cpp`), which replays concurrent write-ahead journal mutations, range tombstones, and TTL expirations on top of that compacted base checkpoint.

While simplifying `CompactionCoordinator::mergeStagingRuns()`, **both frontier models independently produced (authored) the exact same bug**: seeing that the intermediate `segment_writer_.attachTarget(...)` calls inside the staging-run loop passed `nullptr` for the visibility filter (because staging runs only merge pre-screened blocks), and seeing that the final call at **line 412** was immediately followed by `writeMergedCheckpoint()` (which *also* writes pre-merged blocks without per-record filtering), **both models replaced `active_tx.snapshot_filter()` with `nullptr` at line 412 as well**-unaware that line 412 was the **re-establishing write (`Rule 120.3`)** that restored the transaction's visibility filter on `segment_writer_` after the intermediate staging runs had cleared it, and before `mergeStagingRuns()` returned control to the engine cycle for `JournalReplayer::applyInFlightMutations()`!

Here is the exact fix at `CompactionCoordinator.cpp:402-416` (along with the inline `Rule 11` regression-guard comment documenting the cross-stage handoff invariant) that was required to repair the bug both models had created:

```cpp
    // Finalize the merged base table before control returns to executeCommitCycle() for
    // JournalReplayer::applyInFlightMutations(). Unlike the attachTarget() calls inside the
    // staging-run loop (which clear visibility_filter_ to nullptr), this final attachment
    // MUST restore active_tx.snapshot_filter(): applyInFlightMutations() re-enables
    // visibility enforcement without calling attachTarget() itself (because attachTarget()
    // resets the segment write head and would wipe out the merged checkpoint written below),
    // so leaving nullptr attached here causes journal replay to run against a null filter and
    // append uncommitted, rolled-back, and TTL-expired mutations in arrival order.
    segment_writer_.attachTarget(
        active_manifest_.currentOutputSlot(),
-       /*visibility_filter=*/nullptr );
+       active_tx.snapshot_filter() );
    segment_writer_.writeMergedCheckpoint( merged_index_ );
```

#### 2. Why Both Frontier Models Created the Bug-and Failed to Catch It Across Post-Delivery Review & Bug-Hunting Passes
Not only did **DeepSeek V4.1 Flash** and **Gemini 4 Argon** both introduce the `nullptr` bug at `CompactionCoordinator.cpp:412` during their authoring turns, but when prompted immediately after delivery to run dedicated **code-review, regression, and bug-hunting passes** on the change set they had just delivered, **both models failed to find their own bug on Pass 1, and even survived a second audit pass that certified the change at line 412 as "inert."**

Why did two top-tier frontier models-even with `Rules 1-117` in context-both **create** this defect at `CompactionCoordinator.cpp:412` and then stare directly at it during post-delivery bug-hunting and declare a severe data-integrity regression "inert"? Because the scenario exploited **six compounding pre-trained cognitive traps** that lived specifically in the *cross-stage handoff between multiple edits in a change set*:

1. **Salience vs. Semantic Leverage Inversion in a Simplification Diff (`Rule 118`):**
   In a multi-hunk simplification diff dominated by deletions and cleanup (`Rule 118.2`), pre-trained attention focuses on large structural hunks and under-reads a surviving line where a single argument changed (`active_tx.snapshot_filter()` -> `nullptr`)-even though a **value substitution** sits at **Rank 2 of 5** on the semantic leverage hierarchy (`Rule 118.1`) because it crosses a state-handoff boundary on 100% of compaction cycles.
2. **Producer-Side Plausibility, Immediate-Consumer Camouflage & Out-of-Band State (`Rule 119`):**
   Both when authoring line 412 and when auditing it afterwards, the models checked only the **immediate consumer** inside `CompactionCoordinator.cpp`: `segment_writer_.writeMergedCheckpoint(merged_index_)` on the very next statement (`CompactionCoordinator.cpp:415`), after which `mergeStagingRuns()` returns. Because `writeMergedCheckpoint()` serializes pre-merged index blocks with per-record visibility checking disabled (`visibility_enforcement_ == false`), its output is identical whether the attached filter pointer is `active_tx.snapshot_filter()` or `nullptr`. Evaluating equivalence at the producer call site + immediate consumer fooled both models into concluding `active_tx.snapshot_filter() == nullptr`, overlooking two critical facts:
   - Passing `nullptr` is not "the absence of an argument"; to `attachTarget()`, it is an **active instruction to detach/clear `segment_writer_.visibility_filter_`** (`Rule 119.2`).
   - That detached pointer is **out-of-band state left behind by the call** (`Rule 119.3`) that persists after `mergeStagingRuns()` returns and is read by a later stage (`JournalReplayer::applyInFlightMutations()` in `JournalReplayer.cpp`) that **never appears in `mergeStagingRuns()`'s call graph or file**!
3. **Unexamined Interior Writes Across Spans & Eliminating the Re-Establishing Write (`Rule 120` & `Rule 125`):**
   Across the execution span from pre-compaction setup (where `active_tx.snapshot_filter()` was initially bound) to `JournalReplayer::applyInFlightMutations()`, the intermediate `attachTarget(..., nullptr)` calls inside the staging-run loop (`edits 1..N-1`) overwrote `segment_writer_.visibility_filter_` with `nullptr`. In `HEAD`, line 412 (`edit N`) was the **re-establishing write (`Rule 120.3-120.4`)** at the end of `mergeStagingRuns()` that restored `active_tx.snapshot_filter()` after those intermediate runs! Both during authoring and during review, the models treated all `N` edits as "one logical change" (`Rule 125.6`) and failed to analyze the **pairwise interaction (`Rule 125.2`)** between `edits 1..N-1` (which cleared the filter) and `edit N` at line 412 (which failed to re-establish it before the interior span entered `applyInFlightMutations()`).
4. **Cooperative Priors: Trusting the Change's Own Chain-Level Rationale (`Rule 121`):**
   The refactoring rationale (*"staging merges and checkpoint writes operate on pre-screened blocks and don't consult the visibility filter"*) was locally true for `writeMergedCheckpoint()` (`Rule 121.3`). Cooperative priors caused both models to adopt that locally true rationale as a global truth about the entire chain (`Rule 121.4`) instead of constructing a falsifier for it (`Rule 121.2`).
5. **File-Scoped "Inertness" Verdicts & Assumed Downstream Self-Setup (`Rule 122`):**
   Because `CompactionCoordinator.cpp` never mentions `JournalReplayer`, a file-by-file and call-tree audit of `CompactionCoordinator.cpp` saw every changed line as internally consistent and declared the change **"inert"** (`Rule 122.4`). And to the extent either model considered downstream phases in `executeCommitCycle()`, pre-trained intuition assumed `JournalReplayer::applyInFlightMutations()` would call `attachTarget()` at entry to bind its own filter.
   **Why that assumption was false-and why the engine was architected that way:** In `SegmentWriter`, `attachTarget()` **unconditionally resets the segment write head and truncates the bound output slot**. If `applyInFlightMutations()` called `attachTarget()` to re-attach `active_tx.snapshot_filter()`, it would wipe out the entire merged base checkpoint that `writeMergedCheckpoint()` had just produced! Therefore, `applyInFlightMutations()` intentionally omitted `attachTarget()`, re-enabled visibility checking (`setVisibilityEnforcement(true)`), and relied on the `SnapshotFilter*` left attached to `segment_writer_` by `mergeStagingRuns()` at line 412.
6. **Unclassified Symptoms & Oracle-Free Silent Corruption (`Rules 123-124`):**
   Inside `SegmentWriter`, executing journal-replay appends with `visibility_enforcement_ == true` while `visibility_filter_ == nullptr` produces zero compiler warnings, zero crashes, and zero exceptions: the filter check falls through as an unguarded pass-all predicate, silently admitting uncommitted writes, rolled-back transactions, and TTL-expired records in arrival order straight into the published segment. Relying on a clean build (`Rule 124.4`) or intuitive symptom guessing (`Rule 123`) completely misses the defect.

#### 3. How `Rules 118-125` Mechanically Force Turn-1 Discovery During Post-Delivery Audit
Once commits [`ad4c661`](https://github.com/Barrixar/copilot-instructions.md/commit/ad4c661c0c497a9bbfd7bfa3868621757a471307) and [`a067c34`](https://github.com/Barrixar/copilot-instructions.md/commit/a067c3436557e52ceb8957ec703a04573394cf1e) added **`Rules 118-125` (The Change-Set Audit Family)** to [`copilot-instructions.md`](../../copilot-instructions.md) and [`GEMINI.md`](../../GEMINI.md), they created an inescapable deterministic pipeline for auditing the change set:

```text
[Rule 118: Semantic Leverage Ranking & Surviving-Line Enumeration]
  └─ Isolates the surviving `attachTarget(...)` call at line 412 where `active_tx.snapshot_filter()`
     became `nullptr` and ranks it at Rank 2 (Value-Substitution crossing a state boundary).
       │
       ▼
[Rule 125: Per-Edit Consequence & Pairwise Interaction Table (No "One Logical Change")]
  └─ Forbids lumping the N `attachTarget(..., nullptr)` edits together (`Rule 125.6`); mandates a
     separate row for `CompactionCoordinator.cpp:412` and checks its interaction with `edits 1..N-1`.
       │
       ▼
[Rule 120: Ordered Interior Writes Across Spans (w1, w2) & Re-Establishing Write Check]
  └─ Enumerates every write to `segment_writer_.visibility_filter_` by storage across the commit cycle:
     - `edits 1..N-1` (inside staging loop): write `nullptr` (overwritten by next run -> SAFE).
     - `edit N` (line 412): was the sole re-establishing write (`Rule 120.3`) restoring
       `active_tx.snapshot_filter()` after the staging loop before `mergeStagingRuns()` returns!
       │
       ▼
[Rule 119.3: Out-of-Band State Readers] + [Rule 122: Entry-Point Stage-Sequence Model (S_1 -> S_2)]
  └─ Models the runtime stage sequence from `StorageEngine::executeCommitCycle()` (across files):
     - Stage S_1 (`CompactionCoordinator::mergeStagingRuns` -> `writeMergedCheckpoint`):
       `visibility_enforcement_ == false` -> `nullptr` and `snapshot_filter()` locally equivalent.
     - Handoff (`mergeStagingRuns()` returns; `segment_writer_.visibility_filter_` remains `nullptr`).
     - Stage S_2 (`JournalReplayer::applyInFlightMutations` in `JournalReplayer.cpp`):
       `visibility_enforcement_ == true`, and zero step in `[S_1, S_2]` calls `attachTarget()`
       (doing so would reset the segment write head and destroy `Stage S_1`'s checkpoint)!
       │
       ▼
[Rule 121: Rationale Falsification] + [Rule 123: Symptom Abduction] + [Rule 124: Behavioral Falsifier]
  └─ Falsifies "this attachment only affects `writeMergedCheckpoint`" (`Rule 121.3`), links the
     null filter state to unfiltered journal replay (`Rule 123`), and proves the behavioral defect (`Rule 124`).
```

> **Empirical Verification Result:** When another agent later asked:
> *"Did both DeepSeek V4.1 Flash and Gemini 4 Argon pinpoint the final target attachment (`line 412`) on the very first turn once `Rules 118-125` were added, or did one of the specific rules (like `Rule 119`'s substitution table or `Rule 122`'s stage-sequence model) do the heavy lifting in their reasoning output?"*
>
> The answer was **Yes** to both: **both DeepSeek V4.1 Flash and Gemini 4 Argon pinpointed the exact line on the very first turn**, and the interlocking combination of `Rule 118` (ranking the surviving-line value substitution), `Rule 125` (the per-edit consequence and pairwise interaction table), `Rule 120` (identifying line 412 as the re-establishing write after the staging-run loop), `Rule 119` (the consuming-side substitution and out-of-band state table), and `Rule 122` (the cross-file stage-sequence trace through `JournalReplayer::applyInFlightMutations()`) directly drove their `<thought>` output to the defect.

#### 4. Why `Rules 1-117` Weren't Enough at Authoring Time-And How Commits `ad4c661` / `a067c34` Also Prevent Designing the Bug in the First Place
A crucial lesson of this clean-room case is that **both models already had `Rules 1-117` loaded when they authored the bug**. Why didn't `Rule 115` (the 8-row entity-relationship record), `Rule 99` (relationship closure), or `Rule 4` (shared-state consumer verification) stop them from writing `nullptr` at line 412 in the first place?

As commit `ad4c661` explicitly documents in **`Rule 115.6`** and the **`Numbering note`**:
- **`Rule 115` is *per-entity*, whereas this defect lived *per-edit* across a multi-edit change set:** `Rule 115` asks what each entity (`CompactionCoordinator`, `SegmentWriter`) owes to its peers in general. It does **not** generate a separate verification row for each of `N` similar-looking call-site edits within the same workflow. When authoring the refactor under `Rules 1-117`, both models satisfied the entity-level checks while mentally grouping all `N` `attachTarget(..., nullptr)` edits under a single chain-level rationale (*"staging and checkpoint writes don't use visibility filtering"*).

To prevent an agent from **designing or delivering this class of bug during initial authoring**, commits [`ad4c661`](https://github.com/Barrixar/copilot-instructions.md/commit/ad4c661c0c497a9bbfd7bfa3868621757a471307) and [`a067c34`](https://github.com/Barrixar/copilot-instructions.md/commit/a067c3436557e52ceb8957ec703a04573394cf1e) wired **`Rules 118-125` directly into the mandatory pre-delivery completion gate (`Rule 5.1` Step 1, `Axiom III`, and the `Closing gate` generator list)** that every authored change set must pass *before* the turn can finish:
1. **Chain-Level Rationale Falsification During Design (`Rule 121.3-121.4`):** When the authoring agent forms the design hypothesis *"none of the `attachTarget()` calls in the compaction workflow need `active_tx.snapshot_filter()`,"* `Rule 121.4` mandates interrogating every *"the whole chain already does X"* claim by enumerating each stage in the chain and attempting to falsify the claim (`Rule 121.2`)-separating local truth (true for `writeMergedCheckpoint()`) from global workflow truth (`Rule 121.3`).
2. **Mandatory Per-Edit Consequence Table Before Delivery (`Rule 125.1` & `Rule 125.6`):** `Rule 125.6` explicitly strips the *"one logical change"* exemption. Before the agent can complete its authoring turn under `Rule 5.1`, it must build a `Rule 125` consequence table with a distinct row for **every single `attachTarget()` edit** (`edits 1..N-1` inside `CompactionCoordinator::mergeStagingRuns()` and `edit N` at line 412) plus an interaction column (`Rule 125.2`).
3. **Out-of-Band State & Interior Span Read per Edit (`Rule 119.2-119.3` & `Rule 120.2-120.4`):** Filling row `N` (line 412) of the `Rule 125` table requires treating `nullptr` as an active instruction that clears `segment_writer_`'s attached filter pointer (`Rule 119.2`), enumerating that out-of-band state product (`Rule 119.3`), and reading every intervening stage in the interior span `(w1, w2)` before the next write to that storage location (`Rule 120.2`). That trace immediately exposes that while `edits 1..N-1` are overwritten before any filtered phase runs, `edit N` at line 412 was the re-establishing write (`Rule 120.3-120.4`) whose interior span crosses into `JournalReplayer::applyInFlightMutations()`-which requires the attached `snapshot_filter()` and cannot call `attachTarget()` itself without resetting the segment write head.
4. **Pre-Delivery Self-Correction & `Rule 11` Invariant Guarding:** Because `Rule 125.3` bars ending the pre-delivery gate while any row of the consequence table reveals an unhandled consumer divergence, the agent is forced to **abort the `nullptr` substitution at line 412 before delivering its code**, restrict the `nullptr` change to `edits 1..N-1`, and write the `Rule 11` inline regression-guard comment (`CompactionCoordinator.cpp:402-410`) explaining why line 412 must preserve `active_tx.snapshot_filter()`.

---

### Case Study 2: The "Free-Rejection / Uncharged-Bypass" Rate-Limiter Vulnerability (`Rule 97`)
*Hardening Commits: [`bdae04ce43189ac564fc6c8b828f7a892f02e549`](https://github.com/Barrixar/copilot-instructions.md/commit/bdae04ce43189ac564fc6c8b828f7a892f02e549) (`copilot-instructions.md`) & [`8598e14727074ac361c55bf39a1419c164bc3e3c`](https://github.com/Barrixar/copilot-instructions.md/commit/8598e14727074ac361c55bf39a1419c164bc3e3c) (`GEMINI.md`)*

- **The Scenario:** During a security and abuse-resistance audit, an agent inspects an ingress rate limiter configured as `RateLimiter(burst_limit = 4, window_ms = 30000, cooldown_ms = 30000)` and certifies that abusive clients are blocked after 4 rapid attempts.
- **Why Pre-Trained Instincts Miss It:** Pre-trained code review habits inspect the `RateLimiter` class and its immediate call site, see correct token-bucket or sliding-window math, and check the box. However, in the enclosing ingress dispatcher, **an upstream duplicate-session check or payload-validation guard sits earlier in the function and returns an error response before `RateLimiter.RecordAttempt()` is ever invoked**.
- **The Consequence:** Because early rejections never reach `RecordAttempt()`, an attacker submitting duplicate-session or malformed requests is rejected millions of times per second **for free**-never debiting their rate-limit quota and never triggering the 30-second cooldown block. Furthermore, if the early rejection performs database lookups, allocations, or logging before returning, the attacker achieves an unthrottled resource-exhaustion DoS.
- **How `Rule 97` Catches It Mechanically:** `Rule 97` (*End-to-End Call-Chain & Control-Flow Tracing Before Claiming Behavioural Properties*) strictly forbids certifying any guard, rate limiter, permission gate, or state transition from an isolated snippet. It mandates tracing the **complete root-to-exit call chain**, enumerating:
  1. **Prior Early-Return / Bypass Audit:** Every `if (...) return` or exception path upstream of the mechanism-explicitly testing whether upstream rejections constitute a **free-rejection / uncharged-bypass vulnerability**.
  2. **Rejection Cost & Side-Effect Asymmetry:** Every CPU, memory, I/O, lock, or logging side effect executed before the rejection point.
  3. **Downstream Callee & Helper Audit:** Whether `RecordAttempt()` only increments a counter while a separate method (`IsBlocked()`) is never consulted on sibling routes.
  4. **Sibling Route / Multi-Entry-Point Audit:** Whether alternative endpoints, WebSocket frames, or batch APIs reach the same protected state without passing through the limiter.

---

### Case Study 3: Guard-Induced Early Exits Exposing Unchosen Member State (`Rules 98.9-98.11` & `Rule 29` Item `96`)
*Hardening Commits: [`7ccb3b8eb27bde2ca5f26c366dd560e1b7e56624`](https://github.com/Barrixar/copilot-instructions.md/commit/7ccb3b8eb27bde2ca5f26c366dd560e1b7e56624), [`c0c839bba116ba22d2d1556519cfdb885e8a6849`](https://github.com/Barrixar/copilot-instructions.md/commit/c0c839bba116ba22d2d1556519cfdb885e8a6849), [`14bb9b90551a9b9fc8daa50a9436d5e597114139`](https://github.com/Barrixar/copilot-instructions.md/commit/14bb9b90551a9b9fc8daa50a9436d5e597114139)*

- **The Scenario:** An agent adds a defensive guard (`if (!validateHeader(hdr)) return false;`) halfway through a multi-stage object initialization or resource-setup function.
- **Why Pre-Trained Instincts Miss It:** The guard predicate on `hdr` is 100% sound, it dominates the first use of `hdr` (`Rule 76`), and any handle acquired *above* the guard is properly cleaned up (`Rule 83`). Standard static analysis and pre-trained review pass the edit without hesitation.
- **The Hidden Defect (`Rule 29` Item `96`):** The statements *below* the new early return were the only place in the function that assigned a valid value to a *different* member field of `this` (e.g., `staging_buffer_` or `connection_state_`), whose class declaration had no default member initializer (or held a stale value from a prior cycle). When the new guard returns early, the caller invokes the object's destructor, `shutdown()`, or retry method-which reads `staging_buffer_` and dereferences uninitialized garbage!
- **Why Previous Rules Didn't Catch It-And How `Rules 98.9-98.11` Close the Gap:**
  Earlier guard rules (`Rules 75-83`) audited the **guarded variable** and **already-acquired resources**. They did not audit **unreached writes to sibling member variables**. `Rules 98.9-98.11` reformulate every new or widened early exit as a **state mutation on the skipped suffix**:
  - **`Rule 98.9` (Exit-Set State Invariant):** For every post-exit consumer (destructor, cleanup, retry, caller error handler), intersect the set of member fields read by that consumer with the fields whose writes are bypassed by the new early exit.
  - **`Rule 98.10` (Declaration-Anchored Member Audit):** Requires reading the exact struct/class declaration line of every such member (`[read]`) to verify its pre-routine default initializer-forbidding assumptions that a member is zero-initialized.
  - **`Rule 98.11` (Same-Destination Exit Equivalence):** Requires checking whether existing early returns jumping to the same cleanup label occurred *before* or *after* key state transitions.

---

### Case Study 4: Source-Code Ground Truth vs. Documentation Overclaims (`Rule 96` & Tier 1-3 Epistemic Hierarchy)
*Hardening Commits: [`bdae04ce43189ac564fc6c8b828f7a892f02e549`](https://github.com/Barrixar/copilot-instructions.md/commit/bdae04ce43189ac564fc6c8b828f7a892f02e549), [`2ba0a350dcc1bf672a8c1070e380c2c93629c968`](https://github.com/Barrixar/copilot-instructions.md/commit/2ba0a350dcc1bf672a8c1070e380c2c93629c968), [`fc0b20864c8718a067b06c7c4efc5ea990e76294`](https://github.com/Barrixar/copilot-instructions.md/commit/fc0b20864c8718a067b06c7c4efc5ea990e76294)*

- **The Scenario:** A repository's architecture documentation or protocol specification states that a packet opcode `PACKET_SYNC_STATE` has wire ID `0x35` (`53`), or claims that a high-priority handler automatically cleans up orphaned sessions and writes an audit record.
- **Why Pre-Trained Instincts Miss It:** Models trained on helpful document Q&A treat repository markdown docs, comments, and user prompts as authoritative ground truth. In the actual C++/C# header, however, `PACKET_SYNC_STATE` is declared without an explicit initializer immediately after `PACKET_ACK = 0x2E`-meaning the compiler assigns it `0x2E + 1 = 0x2F` (`47`), not `0x35`! And in the handler `.cpp` file, the "automatic cleanup" is a stub comment with zero implementation.
- **How `Rule 96` & the `Rule 96 Addendum` Solve It:**
  - **Executable Source Defeats Prose (`Rule 96`):** Whenever executable source code (`.c`, `.cpp`, `.h`, `.rs`, `.ts`, `.py`, SQL/IDL schemas, build scripts) contradicts documentation, comments, commit messages, or user prompts, **executable source code is the sole ground truth** for what the software actually does.
  - **Enum & Constant Sequential Derivation:** Forbids taking documented enum values or struct offsets at face value; requires locating the enum definition and computing sequential auto-increment values (`prev + 1`) from the preceding explicit assignment.
  - **The 3-Tier External Epistemic Hierarchy (`Rule 96 Addendum`):** Extends the same rigor to external research and advisory tasks (`Cluster 6`):
    - **Tier 1 (Executable & Primary Ground Truth):** Official language/hardware specifications, RFCs, primary upstream source code, kernel/compiler trees, and raw benchmark artifacts.
    - **Tier 2 (Maintainer & Engineering Documentation):** Official vendor docs, release notes, and architecture guides (must be cross-checked if challenged by Tier 1).
    - **Tier 3 (Secondary Prose, Aggregators & Community Folklore):** Blog posts, StackOverflow answers, forum threads, and LLM summaries (never sufficient to establish a technical claim without Tier 1/2 corroboration).

---

### Case Study 5: Partial-Update Remainder Staleness, Paired-Signal Balance & Pre-Judgment Entity Reconstruction (`Rules 99-109` & `115-117`)
*Hardening Commits: [`c5929ff7a4ac2dbf12bd95c1976b3f0a2d396cc7`](https://github.com/Barrixar/copilot-instructions.md/commit/c5929ff7a4ac2dbf12bd95c1976b3f0a2d396cc7), [`ebe38a6a90dc5d4357a281cc6a618495bd532f49`](https://github.com/Barrixar/copilot-instructions.md/commit/ebe38a6a90dc5d4357a281cc6a618495bd532f49), [`4c657217dccb9b2620dddd612efcb410664e6570`](https://github.com/Barrixar/copilot-instructions.md/commit/4c657217dccb9b2620dddd612efcb410664e6570), [`f9bdcda318c6b3c169b63d1e4f8c2348fe5b009b`](https://github.com/Barrixar/copilot-instructions.md/commit/f9bdcda318c6b3c169b63d1e4f8c2348fe5b009b)*

- **Partial-Update Remainder Staleness (`Rule 101.2`):** When a buffer, table, or array is partially updated (`k` of `N` slots written, or a variable-length payload shorter than the previous packet's payload is copied into a fixed array), pre-trained models verify that the `k` written elements are valid and stop. `Rule 101.2` forces an explicit audit of the **unwritten remainder (`N - k` slots)**: does it retain stale entries from the prior cycle that a downstream loop iterates over?
- **Paired-Signal Suppression Across Modal Gates (`Rule 103`):** When a system pairs an entry signal with an exit signal (`AcquireLease`/`ReleaseLease`, `BeginTransaction`/`EndTransaction`, `PinBuffer`/`UnpinBuffer`, `Lock`/`Unlock`), adding a modal gate (e.g., *"pause dispatch while reconfiguration is active"*) that suppresses the exit signal while an entry signal is already in flight wedges the state machine permanently. `Rule 103` mandates auditing the transition boundary when the modal gate opens or closes while a paired state is active.
- **8-Row Pre-Judgment Entity-Relationship Reconstruction (`Rule 115`):** Before judging whether a complex subsystem change is sound, `Rule 115` requires the agent to reconstruct an explicit 8-row model of the domain (Entities, State per Entity, Lifecycle Transitions, Cross-Entity Couplings, Authority/Source of Truth, Conservation/Balance Laws, Failure/Degradation Modes, and Boundary Contracts)-preventing "local tunnel vision" before a single hunk is evaluated.

---

