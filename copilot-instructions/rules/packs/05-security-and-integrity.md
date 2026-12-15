# Pack 05 - Security and Integrity (T3)

Trigger: security tasks, integrity/verification checks, skip paths, abort paths, conditional activation, shared artifacts. Also loads before substantive action whenever an integrity/verification path is touched. Tokens: @@ALL-SCOPE, @@NO-EXEMPT, @@EVIDENCE, @@FAIL-SIG, @@OWNER (`copilot-instructions/rules/README.md`).

### Rule 5.2 / R-5.2 [P0] - Security scrutiny gate

**TRIGGER:** task creates/modifies/directly affects a security mechanism (authn, authz, access control, input validation, output encoding, crypto, trust-boundary enforcement, rate limiting, session mgmt, secret handling, attack mitigation) or indirectly (routing, permission-widening config, cross-trust-boundary refactor, dependency change). Decided by code examination, not description; security-relevant refactor/cleanup counts; doubt activates. Completion report carries a written activation assessment naming examined code elements; absent = incomplete. Order: Rule 5 -> 5.2 pre-pass -> 5.1. Fix-requiring finding: new Rule 5 pass, then full 5.2 pre-pass before 5.1; iteration resolves finding without equal/greater severity, else escalate both findings and wait. Pre-pass completes **before** 5.1; 5.1 mandatory.

**MUST:**
1. **Bypass analysis** on every change creating/modifying/affecting a security mechanism or property (including adjacent routing, config, permissions, data flow, trust boundaries): deliberately seek circumvention, not confirmation. Per mechanism answer in the report with code refs ("no" valid only naming what was checked):
   - crafted inputs (encoding, case, length, null bytes, Unicode normalization, type confusion) making the check accept what it should reject?
   - path skipping prerequisite validation or establishing assumed-but-unverified state?
   - timing, operation order, concurrent requests, or shared mutable state defeating it?
   - check on already-transformed/trusted data instead of original input (relay problem)?
   - non-check change (routing, config, permissions, data exposure) widening access, exposing data, relaxing a constraint, or removing a limitation? Intentional and compensated by a new/existing control? Cited control named, implementation read, confirmed covering that exposure; naming without verifying is unverified.
   - fix any bypass vector found before proceeding; reporting without fixing is noncompliance.
   - proof-building structures, integrity snapshots, provenance/tamper-evident records: a field re-read from writable shared memory (vs direct computing output) is a bypass vector; state each field, source, direct-output vs re-read.
2. **Inherent weakness audit** each security approach created/modified: approach itself, not just implementation (weak approach stays weak). Stronger codebase/platform mechanism with fewer assumptions? Relies on client-side enforcement, obscurity, predictable tokens, single-factor validation, allowlist gaps, or attacker-violable assumption? Harden/replace solvable weakness before proceeding; state evaluation + why strongest; uncompared assertion unverified.
3. **False positive/negative analysis** every security mechanism - validations, filters, access control, crypto, session mgmt, secret handling, rate limiting, any accept/reject, grant/deny, pass/fail (token collision = false negative; premature session invalidation = false positive): no legitimate input/operation rejected, no malicious accepted. Construct and write in the report >=1 legitimate input structurally similar to malicious, >=1 malicious structurally similar to legitimate; trace logic against both in writing with explicit results. Untested "precise" unverified; constructed-unwritten example untested.
4. **Attack surface delta:** before/after; name new entry points, exposed data, accepted formats, widened permissions, newly reachable paths. Surface-reduction intent -> confirm no side-effect widening. Security-adjacent but not focused -> confirm no security property weakened. "Unchanged" without named checks void.
5. **Trust boundary re-verification** each check modified/added: correct trust boundary - not internal relay, not after normalization stripping attack payloads, not only already-trusted callers. Non-check changes must not shift the boundary from existing checks (exposed internal endpoint leaves check in now-public path or outside it). Required even if Rule 2 security section met pre-change. Re-read chain external entry -> check; cite entry point, intermediates, final location; uncited unverified.
6. **Control-plane immutability audit** each decision/validation/integrity check: outcome depends on mutable memory (static/global, unpinned heap fields, non-const cache pointers, slice indices, running accumulators)? Zero mutable control-plane state forcing early success, skipping passes, or freezing cadence; baselines, keys, descriptors immutably anchored or mathematically fail-closed on corruption.
7. **Partitioned slicing:** audit across cycles/windows - intermediate slices never emit unqualified `PASS`/`VALID`; progress indices unpinnable/unsuppressible; anomaly or incomplete cycle -> immediate unconditional synchronous fail-closed full evaluation.
8. **Decoy routing/cache-steering:** inspecting target modules, libraries, address spaces, dispatch tables, runtime structures - descriptors/base addresses not cached in mutable storage; targets not steerable to pristine decoys while altered code runs at authentic location.
9. **Cadence throttle steering defense:** check throttled/sampled by in-memory counter/flag - adversary cannot freeze/reset to silence verification permanently; throttling enforces fail-safe max latency bounds via unforgeable monotonic hardware timers or fail-closed sequential chaining.

**Rule 5.1 expansions (additive):**
- Step 1: explicitly search security failures - injection (SQL, command, path traversal, XSS, template injection), attacker-exploitable races, integer overflow/truncation in security-critical calculations, untrusted-data deserialization, attacker-controlled input reaching a sensitive operation unvalidated; name each examined category in the report.
- Step 2: "most secure way" references relevant known attack classes; name classes + why the approach defends each.
- Step 3: for security-relevant lines, were removed/modified lines part of a prior security fix/hardening? Backward regression reintroducing a fixed vulnerability = highest-severity finding; fix before completion, no exception/deferral.
- Step 4: verify security conventions - authn/authz error handling, secret handling/rotation, logging without sensitive leakage, other established conventions; name each checked + cite establishing locations; unnamed check unverified; violation = functional security bug severity.
- Step 5: enumerate security-rationale comments in changed blocks, quoting text before evaluating whether the constraint is honored; removed/modified rationale still honored; removed rationale whose constraint no longer enforced = comment + potential security regression.
10. Report every check with named evidence or explicit "nothing found" (unreported = skipped). Resolve findings before Rule 5.1. Complete only after full pre-pass executed and reported, then full Rule 5.1; omitting the pre-pass is a protocol violation.

**EVIDENCE:** activation assessment naming elements; answered bypass questions w/ code refs + field-source table; weakness comparison; example pair + trace; surface-delta items; entry/intermediates/check location; control-plane/slicing/decoy/cadence findings; Step expansions; per-check evidence or "nothing found".
**RED FLAG:** mechanism correct in isolation yet bypassed in practice - verified coded behavior, not sufficiency against an attacker controlling inputs, timing, call path.
**REFS:** R-5; R-5.1; R-2; R-8; R-34; A-092; A-093; A-094; A-095.

### Rule 17 / R-17 [P0] - Integrity records over mutable regions

**TRIGGER:** check recomputing a value (digest, hash, fingerprint, chain value, checksum, equivalent) over a shared writable region against a stored baseline; record covering a region written later or by its own publication.

**MUST:**
1. First enumerate every writer, post-snapshot write, exact byte set each side covers - read every writer; never infer from name/intended state.
2. Legitimate post-snapshot write makes sides hash different bytes every run (never passes): snapshot after true freeze, re-sync after every later write, or exclude divergent bytes identically both sides.
3. Excluding the whole region both sides voids comparison (silently disables check) -> fail-open under Rule 19.
4. Concurrent write during read = torn read: same exclusion as writers, or guaranteed stability for full read; hold exclusive writer lock.
5. **Addendum - complete divergence set:** enumerate every differing byte between computation points by reading every intervening writer; one shared exclusion helper both sides (never parallel drifting lists); post-write read both sides, exclusion sets identical; one-sided exclusion = defect.
6. **Addendum - self-invalidating records:** never cover a region the record's own publication writes (outputs, markers, counters, flags). Outputs inside covered region: compute after writes, exclude via shared helper, or store outside.

**EVIDENCE:** writer/ordering list; byte coverage both sides; shared-helper + exclusion diff; output-field placement; lock evidence.
**RED FLAG:** post-snapshot sanctioned write (stale by construction), drifting exclusion lists, or record covering own output fields - locally correct sides, wrong combination.
**REFS:** R-19; R-13; R-41.

### Rule 19 / R-19 [P0] - Check-availability audit: every skip path is a decision

**TRIGGER:** any security/integrity check; any skip path; documented fail-closed/build-failing claim; gate value inside protected region.

**MUST:**
1. Enumerate every skip path: state-flag gates, early returns, zero-/marker-value skips, missing prerequisites/stubs, degraded config, warning-only backstops, generator/tooling defaults deactivating the check.
2. Classify each fail-closed, explicit-signal, or justified-with-compensating-control. Gated on state untrusted party can write, or flag legitimate failures can clear = fail-open. Availability never decided by the state the check protects.
3. Documented fail-closed/"fails the build" contract not enforced by code = claimed property, not property. Compensating-control justification requires control named + implementation read; naming without verifying does not justify. Apply 2A.9 (silent-failure sibling audit).
4. **Addendum - documented contract claims:** docs (docstring, comment, spec line) claiming fail-closed/build-failing behavior ("fails the build", "aborts", "is fatal", "cannot be silently skipped"): test against enforcing code; name claim, enforcing code, verdict. Unenforced claim surfaced + enforced or removed (false contract). Removing the claim does not fix the mechanism: failure path still needs skip-path classification. Per Rule 79 item 3 enforcing path covers the claim's domain, not merely exists. Never delete the claim to escape audit.
5. **Second addendum - same-region gate:** availability gated on value inside same region/structure/store the check protects (check verifies bytes including gate value) = same-state gate; identify by where value lives, not name. Skip path must not be the only defense: record activation outside protected region + treat later zero read as corruption, or compensating check not disableable by same write primitive. Same-state gate skip path never fail-closed on its own; classify accordingly.

**EVIDENCE:** skip-path list with class + justification per path; named controls with implementation read; claim-vs-enforcing-code verdict table; same-region gate + compensating defense.
**RED FLAG:** closure silently stops on legitimate environmental condition, writable value, or warning-only backstop, silence indistinguishable from pass; docs claim fail-closed while code degrades fail-open.
**REFS:** R-34; R-79; R-30; R-2A.9; A-084.

### Rule 36 / R-36 [P0] - Abort paths reachable only by tamper, and by a demonstrated input

**TRIGGER:** any abort, terminate, or reject path before considered complete.

**MUST:**
1. **Reachable only by tamper:** enumerate legitimate conditions reaching the path (per 2A.8) - version skew between coupled components, platform/architecture differences, transient resource conditions, config/deployment variants, timing races. A legitimate condition reaching it = misclassified: degrade with explicit signal instead of terminating. Abort firing on a deployment problem = false positive eroding the mechanism.
2. **Reachable by a demonstrated input:** construct a concrete input/state reaching the path; confirm only an untrusted party can produce it. No constructible trigger = dead (constant pass, Rule 30) or misclassified.
3. Abort classification (reason code, telemetry label) distinguishes tamper from build/config drift; deployment problem not reported as corruption.

**EVIDENCE:** legitimate-condition enumeration with per-condition verdict; constructed trigger + untrusted-only proof; tamper-vs-drift distinction.
**RED FLAG:** termination wired for attacker failure yet fires on a legitimate user environment, or never reachable so its check is dead.
**REFS:** R-2A.8; R-30; A-084.

### Rule 0.58 Addendum 84 / A-084 [P0] - Conditional activation must signal its non-activation

**TRIGGER:** any conditional activation - pattern-gated install, capability probe, version check, config toggle, enable, degradation gate. Both outcomes are behavior; activated may be silent, non-activated must be observable.

**MUST:**
1. **Signal every no-match branch:** explicit, bounded, observable signal (one-shot diagnostic record, logged event, telemetry marker) unless silence justified in writing. No signal on skip path = silent skip = defect.
2. **Signal distinguishable** from healthy no-op at every downstream consumer; missing signal identical to success prohibited; name observing consumer.
3. **Bound signal:** rate-limited or one-shot so persistent non-activation cannot flood.
4. **Classify non-activation:** transient, environmental, or signature/version drift + meaning for user. Silence-by-design names compensating control + noticing consumer; unnamed observer = fail-open. Write silence justification before reporting complete; post-hoc justification is none.
5. **No "best-effort" shield:** labeling never makes skip path silent; obligations apply regardless of description.
6. @@ALL-SCOPE. @@NO-EXEMPT.

**EVIDENCE:** per activation - no-match signal, boundedness, observing consumer, skip classification, written justification + named control.
**RED FLAG:** entry-bytes check fails (changed target, conflicting modification, wrong constant), install skips silently while code reads active.
**REFS:** A-091; R-19; R-36; R-5.

### Rule 0.58 Addendum 88 / A-088 [P0] - Shared-artifact producer-set exhaustion & evidenced attribution

**TRIGGER:** artifact more than one code path can produce - status field, reported offset, log line, derived value, persisted record - when fixing producer defect, attributing wrong value, or claiming producer set complete. Defect class lives in writer set, not first writer that exhibited it.

**MUST:**
1. **Enumerate producer set before modifying any producer:** search + read every write - direct assignments, derived/relayed writes, copy/mirror paths, init defaults, reconstruction after reset, linked/generated/foreign code writes reaching it. Single-producer determination part of enumeration by search, not assumed; set claimed complete without search = unverified.
2. **Fix defect class in every producer or record exemption:** audit each producer for same class; fix or exempt with code-argued reason. Per-producer verdicts in completion report; silent exemption = open finding; unenumerated set = open finding.
3. **Attribute wrong outputs by evidence, not familiarity:** enumerate all producers and rule others out with evidence (values, timing, reachability read from code) before naming culprit; attribution without enumeration = assumption.
4. **Sharing a pattern is not sharing an output:** producers sharing no code pattern still share the artifact; sweep by artifact, not idiom.
5. @@ALL-SCOPE. @@NO-EXEMPT.

**EVIDENCE:** producer-set enumeration from search/read; per-producer verdict (fixed or code-argued exemption); evidence ruling out others; sweep scope.
**RED FLAG:** one producer rewritten, class declared closed, second still emits wrong value; invisible from either alone.
**REFS:** R-4; R-64; R-73; A-077; R-69.

### Rule 0.58 Addendum 90 / A-090 [P0] - Verification-claim property exactness

**TRIGGER:** any verification/analytical claim; evidence testing weaker/adjacent property than asserted (identity≠location, readability≠validity, one field's freshness≠record freshness, presence≠correctness).

**MUST:**
1. **Name asserted property** in one sentence per verification claim in reports/completion records.
2. **Name evidence and the property it actually tests** per claim.
3. **Confirm both properties same.** Else obtain evidence for asserted property or narrow claim to what was evidenced. Record narrowing; narrowed claim must not support original assertion elsewhere in same report. Evidence + assertion never naming same property = void.
4. **Never present proxy-evidenced claims as verified:** state unverified + missing property named.
5. **Micro-to-macro bridging:** isolated/component/idealized sub-mechanism activity = proxy for system outcomes; bridging requires written quantitative verification (A-086) that unmasked effective operating-point magnitudes (after attenuation, losses, saturation, contention, overhead) reach activation threshold and govern non-trivial end-to-end bottleneck share. Orders of magnitude below threshold refutes macro claim (not narrows); unquantified = unverified.
6. **Comparator/baseline/variant/tier disambiguation:** relative delta vs penalty-inducing/unoptimized/degraded comparator = proxy for absolute improvement; name exact comparator; never present avoidance of comparator-induced penalty as net gain over neutral/null baseline. Never attribute class/family-wide delta to variant-specific sub-mechanism, or transfer outcome proven at one parameter/capacity tier to lower/different tier, without direct head-to-head or tier-specific Tier 1 evidence.
7. @@ALL-SCOPE. @@NO-EXEMPT.

**EVIDENCE:** per claim - asserted property, evidence, tested property, same/different verdict, narrowing record, status; operating-point arithmetic; named comparator/baseline + variant/tier evidence.
**RED FLAG:** bytes at computed address match intended function and "address verified" reported - identity passed, location never checked against location-bearing artifact.
**REFS:** A-079; A-086; R-31; R-5.

### Rule 0.58 Addendum 91 / A-091 [P0] - Gated-activation runtime verdict recording

**TRIGGER:** mechanism activated conditionally on runtime state - byte-pattern match, capability probe, version/config check. Completion claims never assume outcome; clean build says nothing about whether gate matched.

**MUST:**
1. **Record gate's runtime verdict before completion with observation evidence:** outcome occurred - matched, failed with signal observed, or not exercised - and how observed (runtime log line, probe output, debugger read). Claimed verdict without observation evidence = reported not exercised; completion omitting verdict treats gate as matched by silence.
2. **Report "not exercised" as unverified:** mechanism built and unverified, untested runtime condition named, compensating control stated.
3. **No usable-term framing without matched verdict:** unknown gate verdict not presented as working, active, or complete.
4. **Re-record on every later change:** change touching gate, inputs, or checked region invalidates previous verdict; matched verdict does not carry forward.
5. @@ALL-SCOPE. @@NO-EXEMPT.

**EVIDENCE:** recorded verdict (matched / failed with observed signal / not exercised), observation evidence, untested condition + compensating control.
**RED FLAG:** install gated on wrong byte-match constant never activates; clean build, no gate observation, report describes protection active.
**REFS:** A-084; R-39.

### Rule 0.58 Addendum 92 / A-092 [P0] - Control-plane immutability & trust-root integrity

**TRIGGER:** any decision, validation, integrity verification, authorization, or policy path whose outcome could depend on mutable memory state.

**MUST:**
1. **Enforce immutability on decision paths:** reference baselines, keys, crypto roots, structural bounds, dispatch tables governing accept/reject, pass/fail, grant/deny reside in platform-enforced read-only memory, sealed containers, or derived fresh per invocation from unforgeable root of trust. Never store gating state, skip flags, verification verdicts, inspection indices in mutable static/global storage.
2. **Synchronization/lexical scoping do not confer tamper-resistance:** atomics/mutexes/locks give thread serialization only; `static`/`private`/unexported symbols give compile-time scoping only; neither protects against runtime process-address-space modification. Mutable control variable remains violation regardless of atomicity, locking, lexical hiding.
3. **Caching verdict is control-plane decision:** "optimization cache"/"performance flag"/"diagnostic counter" labels do not exempt. If mutation alters flow, skips passes, or preserves positive verdict across invocations, it is authoritative decision variable - immutably anchor or re-derive.
4. **Mathematically fail-closed on corruption:** corruption, zeroing, saturation, out-of-range control-plane value evaluates unconditionally to failure/reject; never defaults to pass/open/skip on unexpected modification.
5. @@ALL-SCOPE. @@NO-EXEMPT.

**EVIDENCE:** mutable state consumed per decision path; residence of baselines/keys/bounds (read-only, sealed, re-derived root); fail-closed evaluation under zeroed/out-of-range values.
**RED FLAG:** static variable caches verdict or stage counter; memory overwrite makes later calls return success without scanning.
**REFS:** R-33; R-30; R-5.2.

### Rule 0.58 Addendum 93 / A-093 [P0] - Partitioned verification slicing invariants

**TRIGGER:** verification/scanning/integrity/audit routine partitioned across execution cycles, slices, or time-sliced windows; incremental, windowed, chunked, time-sliced verification.

**MUST:**
1. **Intermediate slices never emit unqualified success:** incomplete cycle returns distinct intermediate status (`PENDING`/`IN_PROGRESS`), never unqualified `PASS`/`AUTHORIZED`/`VALID`. Eliminate boolean equivocation: `true` never means both verified and pending. Incomplete states return tri-state status or explicit token/sequence validation.
2. **Independently verifiable or monotonically chained partitions:** each slice verifies sub-region against immutable per-partition baseline, or forms unbroken monotonic cryptographic chain validating cumulative authenticity of preceding stages; state substitution mathematically infeasible.
3. **Prevent index pinning/cycle suppression:** progress counters/indices unsteerable; non-monotonic advance, unexpected wrap, timing anomaly -> immediate fail-closed abort.
4. **Accumulator preservation + synchronous fallback:** never clear/reset/wrap partial-digest accumulator without evaluating cumulative result. Interruption, mismatch, or anomaly -> immediate abort of windowed slicing, fail-closed, synchronous full evaluation. Consumer needing definitive integrity before high-consequence action never relies on in-flight partial slicing.
5. @@ALL-SCOPE. @@NO-EXEMPT. Latency/performance never excuses false passing verdicts; slicing preserves 100% verification semantics.

**EVIDENCE:** intermediate status definition; slice baseline/chain construction; anomaly detection + fail-closed action; accumulator evaluation points; definitive-integrity consumers.
**RED FLAG:** 8-slice checksum returns `true` for 0-6, compares only slice 7; index pinned at 0 so slice 7 never runs.
**REFS:** R-30; R-33; A-084.

### Rule 0.58 Addendum 94 / A-094 [P0] - Target descriptor & indirection memoization anchoring

**TRIGGER:** inspection/audit/validation routine targeting component, module, library, file, memory range, dispatch table, or runtime structure; any cached/memoized target descriptor (base address, file path, handle, boundary limit, jump target).

**MUST:**
1. **Derive target identity from authoritative live roots across all targets:** locations, handles, base addresses, memory bounds for all inspection subjects (system libraries, core runtime modules, third-party libraries, dynamic plugins, internal dispatch tables, execution buffers) derive from trusted loader/OS metadata every invocation or anchored in platform-enforced read-only memory.
2. **Startup init and target write-protection do not protect cached pointers:** startup-derived descriptor or read-only code target gives zero protection if pointer holding address is in writable data, BSS, or heap. Cached descriptors stored in platform-sealed memory, protected by cryptographic integrity tags, or re-verified against live roots each pass.
3. **Continuous identity verification on memoized descriptors:** if performance mandates memoization, cache entry includes immutable identity sentinels (cryptographic digests, immutable headers, unforgeable hardware tokens) continuously verified against live target every use; drift triggers immediate cache flush + fail-closed security event.
4. **No unverified pointer chasing across untrusted boundaries:** never traverse pointer chains in memory modifiable by inspected entity; pointers read from mutable targets are untrusted candidates, not authoritative inspection guides.
5. @@ALL-SCOPE. @@NO-EXEMPT.

**EVIDENCE:** per target - live-root derivation or sealed storage; descriptor location class; sentinel/drift-check evidence; traversed pointer chains + mutability.
**RED FLAG:** scanner caches module base in static pointer; overwritten with identical-header dummy buffer while real module runs tampered code undetected.
**REFS:** R-31; R-77; A-092.

### Rule 0.58 Addendum 95 / A-095 [P0] - Cadence throttle & rate-limiting tamper-resistance

**TRIGGER:** any security/integrity check throttled, sampled, periodically executed, or rate-limited for CPU overhead.

**MUST:**
1. **Steering-resistant cadence sources:** drive cadence/sampling from tamper-evident, unsteerable sources - monotonic hardware clocks, hardware performance counters, cryptographically seeded pseudorandom intervals. Layout obscurity is not tamper-resistance.
2. **Fail-closed on counter anomalies:** in-memory counter for frequency division detects non-monotonic steps, unexpected clamping, out-of-range resets; any anomaly immediately triggers out-of-cadence fail-closed full verification sweep.
3. **Enforce fail-safe maximum latency bounds:** sampled/throttled check enforces fail-safe maximum elapsed interval via unforgeable monotonic hardware timer; elapsed exceeding threshold - regardless of counter state - executes verification immediately.
4. **No deterministic, easily suppressible skip conditions:** never gate security checks on caller-inducible states (e.g. repeatedly generating cheap error conditions short-circuiting before throttle counter advances).
5. @@ALL-SCOPE. @@NO-EXEMPT. Sampling optimization never creates indefinite silence loophole.

**EVIDENCE:** cadence source per throttled check; counter-anomaly detection + fail-closed action; maximum-interval timer threshold/enforcement; caller-inducible skip-path analysis.
**RED FLAG:** audit runs only when static counter reaches 1000; adversary writes 1 each tick, deactivating audit without touching audit code.
**REFS:** R-35; A-084; A-092.

### Rule 0.58 Addendum 97 / A-097 [P1] - Threat-model grounded documentation & clean production code

**TRIGGER:** any security comment, docstring, architectural documentation, commit message, or completion report; any production source file containing audit or collaboration markers.

**MUST:**
1. **Calibrate claims to verified threat model:** every security comment, docstring, report states exact threat boundary + operational limitations. Never claim absolute protection ("unforgeable", "guaranteed prevention", "tamper-proof") against adversary with equal/greater execution privileges than defending code. Never document heuristic defense, tamper-resistance, or defense-in-depth as formal cryptographic isolation. Audit + downgrade overclaiming surrounding comments.
2. **Zero ephemeral audit/collaborative marker pollution:** production source never contains transient review markers, peer-review IDs (e.g. `(O1)`-`(O9)`, finding numbers, ticket references), chat session artifacts, or temporary author tags. Structural invariants belong in code comments (Rule 11); audit progression/review tracking belong exclusively in task delivery reports, implementation plans, commit logs.
3. @@ALL-SCOPE (all documentation, inline comments, commit messages). @@NO-EXEMPT - brevity/informal collaboration never excuses uncalibrated claims or transient markers.

**EVIDENCE:** per security claim - stated threat boundary/limitations + any downgrade; search showing zero transient markers/peer-review IDs/ticket references in shipped source.
**RED FLAG:** unprivileged routine commented "guarantees immunity against memory modification" so upstream consumers drop boundary validation, while source carries `// FIX(Reviewer-A): addressed finding #4`.
**REFS:** R-11; R-34; R-93; A-090.
