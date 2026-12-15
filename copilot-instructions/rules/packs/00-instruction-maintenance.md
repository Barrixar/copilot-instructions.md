# Pack 00 - Instruction Maintenance and Core Protocol Records (T3)

Purpose: canonical records for the shared core protocol, axioms, enforcement, and closing gate, plus tasks that create, explain, debug, or modify agent customization files and the rule corpus itself. The always-loaded core carries their compact summaries; this pack is the canonical detailed owner. Load for `copilot-instructions.md`, `GEMINI.md`, `AGENTS.md`, `*.instructions.md`, `*.prompt.md`, `*.agent.md`, `SKILL.md`, anything under `copilot-instructions/rules/`, or when a protocol detail/axiom needs expansion.

### Rule 0.6 / R-0.6 [P1] - Customization file tasks

**TRIGGER:** the task creates, explains, debugs, or modifies an agent customization file or the rule corpus.
**MUST:**
1. After the mandatory VCS diff and core read, make the first subsequent file read the target customization file in full, untruncated.
2. Do not pivot into unrelated product code before the customization-file task is complete; if the user restricts scope to that file, returning to product code is a protocol violation.
3. Any other file read must be directly necessary to understand the customization system, its references, or the user's explicit ask.
4. Follow `copilot-instructions/rules/README.md` for ownership, schema, severity, no-renumbering, merge-equivalence, manifest/INDEX update, cap enforcement, validation commands, and archive preservation.
**EVIDENCE:** full target read, scope statement, validation commands run, updated manifest/INDEX/README figures/legacy map as applicable.
**RED FLAG:** editing a customization file from a partial read; renumbering existing rules; shipping a rule change without manifest/INDEX updates or validator run.
**REFS:** R-7; R-10; R-11; R-114; R-163; copilot-instructions/rules/README.md

## Core protocol, axioms, and completion gates (canonical records)

### Critical Task-Start Order / R-start [P0] - Ordered startup gate
**TRIGGER:** every new user message is a fresh task.
**MUST:** complete platform read-proof + heartbeat/envelope; no carryover (R-0.25); ground VCS/inventory baseline (+ build mtimes when R-41 applies); classify task type, mode, cluster, triggers; declare the artefact set; resolve and read selected packs; render the Pre-Write Requirement Matrix or a valid Fast-Path (R-0.58); reproduce defects before fixes (R-0.10.2); record blast-radius answers (R-0.10.1); make anchored edits; run the diagnostics gate (R-0.10.4) before the regression gate.
**EVIDENCE:** heartbeat, baseline, classification, PackReads/PackTriggers, artefact set, matrix, diagnostics.
**RED FLAG:** skipping core/baseline/pack reads because the task seems small or continues prior work.
**REFS:** R-0.25; R-0.58; R-0.10.1; R-0.10.2; R-0.10.4; R-5.1

### Context continuity and run baselines / R-context [P0] - Embedded Agent Context Guard

**TRIGGER:** every mutating task in a workspace, any context boundary (compaction, summarization, truncation, session resume, drift), or first use where `.agent-state.md` is missing or still placeholder.
**MUST:**
1. **Provision:** if `.agent-state.md` is missing or contains template placeholders (`[Insert ...]`) and this is not explicit maintenance of the Agent Context Guard kit itself, atomically specialize it before the first project edit: workspace identity, session origin anchor/objective, environmental parameters/toolchains, concrete operational rules derived from the repository, atomic milestone tracker (`[x]`/`[~]`/`[ ]`), active Run ID/objective/tracking anchor/context-boundary status, §4 notes, §5 registrations, and §6 self-diff review; preserve headings, tags/brackets, and state values, replacing only placeholders. Copy and specialize the slim template at `copilot-instructions/rules/templates/agent-state.md` as workspace `.agent-state.md` when present; otherwise create the six sections.
2. **Orient:** read `.agent-state.md` §1-§6 at task start, after any context boundary, and before any mutation; re-derive versions, counts, paths and completion claims from live disk; inherited ledger/chat claims are hypotheses. Read-only work needs no ledger write.
3. **Register and baseline:** before modifying, creating or deleting a project file, or running a destructive terminal command, assign a unique Run ID per task/run (keep it fixed across turns of one run), mark the matching §2 milestone `[~]`; for project files register every target in §5 with intended state and `PENDING_VERIFICATION` and copy every existing target's pre-edit bytes to `.agent-backup/<run-id>/<relative path>` before its first edit (new targets `[NEW_FILE_CREATION]`; planned deletions snapshot the existing file first); for destructive commands record intent in §4 before execution; never overwrite a run baseline; keep `.agent-backup/` untracked; mutate only registered project files. Guard bookkeeping (`.agent-state.md`, `.agent-backup/**`) is exempt from registration and baselining unless explicitly a project deliverable.
4. **Record and verify:** append compact §4 notes after decisions, mutations, failures, verification, and before ending a turn (what/why/evidence/next; never full files, diffs or logs); run the diagnostics and regression gates; mark targets `VERIFIED_INTEGRAL` and milestones `[x]` only when verified.
5. **Self-diff and handoff:** before completion or handoff compare every existing registered target against its immutable run baseline (including uncommitted changes), review every new target in full, and confirm deletion intent; use `git diff --no-index -- .agent-backup/<run-id>/<path> <path>`, another diff tool, optional helper, or side-by-side inspection; review for scope creep, secrets, debug leftovers, generated artifacts and formatting; update §6 with files changed, diff summary, verification results, uncommitted state, risks/follow-ups and next authorized action.
6. **Recovery and non-abdication:** on a context boundary, drift, or explicit `RECOVER`, `SYNC`, `STATUS`, `EMERGENCY` or `EXECUTE EMERGENCY PROTOCOL`, halt project mutations, re-orient from the ledger, audit registered targets against baselines, restore existing targets from the run baseline first (remove partial new targets and empty directories created solely for them; Git only when safe and it will not discard pre-existing uncommitted work), record the recovery in §3/§4, and resume. Missing ledger, baseline, milestone or registration is a self-serviceable procedure to clear, never a blocking condition or reason to stop; a telemetry block or progress report is a synchronization checkpoint, never a deliverable or turn ending.
**EVIDENCE:** specialized `.agent-state.md`, unique `.agent-backup/<run-id>/` baselines and registration rows, §4 notes, §6 self-diff review with verification results.
**RED FLAG:** editing before provisioning/registration/baseline, unregistered edits, overwritten baselines, ledger updated only after the fact, or citing missing ledger/backup as a blocker.
**REFS:** R-1; R-5.1; R-9; R-12; R-13; R-41; R-91; R-111; R-145

### Rule 0.10 / R-0.10 [P0] - Quality multipliers
**TRIGGER:** every task.
**MUST:** apply R-0.10.1 through R-0.10.6; platform adapters add countermeasures without weakening them.
**EVIDENCE:** matrix/blast-radius answers, reproduction observation, diagnostics, router classification.
**RED FLAG:** treating a multiplier as optional ceremony.
**REFS:** R-0.10.1; R-0.10.2; R-0.10.3; R-0.10.4; R-0.10.5; R-0.10.6

### Rule 0.10.1 / R-0.10.1 [P0] - Pre-act blast-radius thinking
**TRIGGER:** before any file-modifying call.
**MUST:** answer downstream fragility; preservation invariant; minimal diff; control-plane immutability (no mutable decision state on integrity/security paths). Capture the four answers in the visible matrix; a Fast-Path states explicit zero blast radius.
**EVIDENCE:** four answers or Fast-Path sentence.
**RED FLAG:** edit without statement; mutable cached decision state.
**REFS:** R-0.58; A-092; R-117

### Rule 0.10.2 / R-0.10.2 [P0] - Pre-edit reproduction test
**TRIGGER:** bug, defect, regression, or unexpected behavior.
**MUST:** before edits run an automated test/reproduction failing at the exact semantic defect boundary (not syntax/setup/tautology); concurrency/timing defects use a 50-500 iteration stress harness failing before and passing 100% after; no runner -> standalone harness under tests/ or scratch, never production source; after the fix re-run the exact reproduction and regression isolation; preserve it as a permanent regression test when a suite exists.
**EVIDENCE:** failing and passing logs, stress results, test path.
**RED FLAG:** editing from theoretical deduction; harness failing for unrelated setup.
**REFS:** R-39; R-5.1

### Rule 0.10.3 / R-0.10.3 [P1] - Strict diff minimality and edit-path integrity
**TRIGGER:** any source/config edit.
**MUST:** minimal anchored block; no collateral reformat/import/comment churn (in-unit behavioural coverage of the defect class is in scope, R-98.6); never whole-file overwrite an existing file; repair failed anchors by re-reading, never widening; no out-of-band source mutation via shell/scripts/sed/patch/git apply (terminal only for inspection/tests/diagnostics); re-read the containing block before/after (R-1) and touched files in full before completion (R-10).
**EVIDENCE:** minimal diff, anchor evidence, clean tree.
**RED FLAG:** collateral churn; whole-file rewrite; out-of-band write.
**REFS:** R-1; R-5; R-10; R-98.6; R-134

### Rule 0.10.4 / R-0.10.4 [P0] - Compulsory diagnostics gate
**TRIGGER:** immediately after the edit set of a transaction.
**MUST:** run configured compiler/typechecker/linter (or language diagnostics + configured oracle); discover config, or state "No workspace compiler/linter configured."; target the modified package/unit; run before completion text/ledger; zero errors/warnings in modified units and direct consumers, fix and re-run; baseline-verify pre-existing errors (R-13); a tool that did not parse the unit is not verification.
**EVIDENCE:** command, output/exit status, parse coverage.
**RED FLAG:** completion before diagnostics; citing a run that never loaded the unit.
**REFS:** R-5; R-5.1; R-39

### Rule 0.10.5 / R-0.10.5 [P2] - Planning and progress artefacts
**TRIGGER:** planning mode, multi-step work, or `implementation_plan.md`/`walkthrough.md`.
**MUST:** planning artifacts may host the matrix (link and summarize decisions/preservation boundaries in chat; user-facing metadata; halt for approval on major architectural work unless autonomous execution was ordered; scoped defects render matrix in chat); update walkthrough after gates when planning mode ran; a todo ledger never substitutes for the matrix or a gate.
**EVIDENCE:** artifact links/metadata, matrix placement, walkthrough update.
**RED FLAG:** todo list used as the gate.
**REFS:** R-0.58; R-5.1

### Rule 0.10.6 / R-0.10.6 [P1] - Active domain invariant router
**TRIGGER:** task classification.
**MUST:** bind cluster(s): C1 Systems/ABI, C2 Concurrency/async, C3 Pipelines/state/numerics, C4 Web/UI, C5 General SWE, C6 Research/Advisory (co-bound additively on external claims); activate rules/addenda via `copilot-instructions/rules/core/router.md` and the manifest; a cluster never narrows a triggered rule.
**EVIDENCE:** cluster recorded; matching packs read.
**RED FLAG:** copied prior cluster; omitted matching cluster.
**REFS:** core/router.md; R-163

### Rule 0.25 / R-0.25 [P0] - No carryover execution
**TRIGGER:** every new user message, including short approvals/continuations.
**MUST:** discard implied next steps from momentum, prior plan, editor state, summary, or handoff; re-run task-start before reusing prior context.
**EVIDENCE:** fresh read-proof and grounding.
**RED FLAG:** executing the prior queued action without re-entering the protocol.
**REFS:** R-start; R-0.57

### Step zero - trigger scan / R-stepzero [P1]
**TRIGGER:** start of every task.
**MUST:** emit heartbeat/envelope before analysis; scan triggers: "Look for regressions" (T-regressions), code-review/code question (T-code-review), reported noncompliance/drift (T-noncompliance, R-0.5). A matched protocol is mandatory; a response not beginning with the platform heartbeat restarts.
**EVIDENCE:** visible heartbeat, trigger classification.
**RED FLAG:** matched trigger ignored.
**REFS:** T-regressions; T-code-review; T-noncompliance; R-0.5

### Rule 0.5 / R-0.5 [P0] - Scope lock and compliance reset
**TRIGGER:** user removes scope/order discretion ("only", "do X now", "do not justify", "do not argue") or calls out drift/noncompliance.
**MUST:** scope lock - restate scope in one sentence; limit reads/edits/analysis; no adjacent files/tasks/cleanups; no debate, narrowing, reordering, substitution. Noncompliance - stop branch; restart task-start with VCS diff and triggers; re-read controlling file/block in full; redo checks from the suspected violation; no extended justification before resuming.
**EVIDENCE:** scope sentence; restart evidence; locked-scope work.
**RED FLAG:** acknowledging drift then continuing it; scope expansion.
**REFS:** R-0.56; R-0.7; T-noncompliance

### Rule 0.55 / R-0.55 [P1] - Deliverable lock and task-type reset
**TRIGGER:** user changes requested deliverable type.
**MUST:** identify/restate exact deliverable in one sentence using user's nouns; invalidate prior workflow unless it directly produces it; no adjacent substitute; verify response shape before sending.
**EVIDENCE:** deliverable statement; matching response shape.
**RED FLAG:** old workflow finished after task type changed.
**REFS:** R-0.5; R-0.56

### Rule 0.56 / R-0.56 [P0] - Repeated ask supremacy
**TRIGGER:** user says agent did not listen, repeats/quotes an ask, or says "I repeat".
**MUST:** repeated/quoted ask is controlling text; never blend with mistaken direction; answer the repeated ask; stay on meta requests about session/agent/instructions until fulfilled.
**EVIDENCE:** quoted ask mapped to output.
**RED FLAG:** acknowledging correction then continuing the mistake.
**REFS:** R-0.56a; R-0.5; R-0.57

### Rule 0.56 Addendum / R-0.56a [P1] - Compliance audit enrichment
**TRIGGER:** user states work is non-compliant, incomplete, or "did not listen".
**MUST:** never ask user to name failures; mine every supplied item, audit each against code with evidence (report satisfied items with evidence); autonomously hunt genuine correctness defects (bugs, crashes, security, stability/reliability, constraint violations) and fix them; map each requirement sentence to code element and evidence; report style findings without unrequested churn.
**EVIDENCE:** per-item verdict table with evidence, findings, fixes or blocker+control.
**RED FLAG:** "what did I miss?", invented defects, cosmetic churn.
**REFS:** R-56; R-5.1; R-15

### Rule 0.57 / R-0.57 [P1] - Prior verdicts locked until re-derived
**TRIGGER:** later pass would reverse/modify/extend a recorded verdict.
**MUST:** restate prior verdict, quote requirement, quote current code, state delta; then replace. Re-derive both directions once doubt arises. Every audited region records a verdict or explicit "nothing found".
**EVIDENCE:** quoted requirement/code and delta.
**RED FLAG:** flip-flop from invented doubt; upholding a wrong verdict unread.
**REFS:** R-0.59; R-96

### Rule 0.59 / R-0.59 [P0] - Code-state claims require a fresh read
**TRIGGER:** any assertion about current code state.
**MUST:** read from disk in the current task and quote actual lines; re-read after every edit; mark memory-based claims unverified pending read.
**EVIDENCE:** fresh quoted lines with file/line.
**RED FLAG:** quote from nothing; post-edit claim from pre-edit read.
**REFS:** R-0.59a; R-7; R-10

### Rule 0.59 Addendum / R-0.59a [P1] - Verification claims require concrete artifacts
**TRIGGER:** verification/compliance claim in a report.
**MUST:** write the concrete artifact - enumeration members, substituted values and trace results, what "nothing found" examined, rule output on artifact. A sentence identical whether or not the check ran is a summary: replace with evidence or mark unverified. Format completion is not performing checks.
**EVIDENCE:** artifact per claim or explicit unverified status.
**RED FLAG:** headers/verdict words without members, values, or traces.
**REFS:** R-111; R-139

### Rule 0.7 / R-0.7 [P0] - Obey first, object second
**TRIGGER:** user directive.
**MUST:** execute as stated; no alternative approach, narrower scope, or recommendation; for genuine data loss, security vulnerability, broken build, or rule violation state the concern in one sentence and wait ("suboptimal" is preference, not blocker); no debate phrases; overridden suggestion is dead.
**EVIDENCE:** delivered work matches instruction.
**RED FLAG:** "porting the spirit"; resurrecting rejected suggestion.
**REFS:** R-0.5; R-0.8

### Rule 0.8 / R-0.8 [P1] - Porting and parity tasks
**TRIGGER:** parity with a reference (branch/file/version/spec).
**MUST:** read current and reference in full; enumerate every divergence; port all (state and wait before skipping any); complete parity before beyond-reference additions; re-check additions for reintroduced divergence.
**EVIDENCE:** divergence list with status, parity re-check.
**RED FLAG:** silently calling divergence harmless.
**REFS:** R-0.9; R-13

### Rule 0.9 / R-0.9 [P1] - Findings-driven fixes are new design changes
**TRIGGER:** fix for a finding from review, testing, runtime logs, or user feedback.
**MUST:** restate finding and changed elements; analyze four directions (original failure removed; no coverage loss/fail-open/swallowed signal; no new false positive/DoS/overcorrection; no new ownership/lifetime/concurrency hazard); for changed shared state/validation/security control name creator, consumers, retirement, reclamation point, old-generation reach; classify changed failure path (explicit signal, verified compensating control, or user-approved gap); re-review touched region through full gate.
**EVIDENCE:** four-direction analysis, lifecycle map, failure-path classification, post-fix review.
**RED FLAG:** narrow patch creating opposite failure or lifecycle bug.
**REFS:** R-0.9a; R-0.9b; R-2A; R-15

### Rule 0.9 Addendum / R-0.9a [P1] - Write-order dependency audit for flag/value pairs
**TRIGGER:** change alters write order of a state flag/readiness signal relative to computations.
**MUST:** identify every flag-dependent computation including callees several frames down (read bodies); state required order and confirm code matches; check every concurrent observer of the window and prove safety.
**EVIDENCE:** reader traces, required-vs-actual order, observer analysis.
**RED FLAG:** flag set before dependent values; distant callee branches on it.
**REFS:** R-0.9; R-2A.2; R-160

### Rule 0.9 Second Addendum / R-0.9b [P1] - Call relocation and removal side-effect audit
**TRIGGER:** call moved within/between functions, added, or removed.
**MUST:** list non-return side-effect writes; enumerate readers transitively to leaves per affected function; move-later - no reader between old/new position; move-earlier - no input initialized in new range; removal - every reader has another writer or safe default on all paths; check conditional branches/early returns; cross-function moves audit source orphans and destination pre-call ordering; confirm frequency changes safe.
**EVIDENCE:** side-effect list, transitive readers with positions/verdicts, path analysis.
**RED FLAG:** stale read before moved write; cross-function move assumed safe from grep.
**REFS:** R-2; R-4; R-17

### Axioms / G-axioms [P0] - Universal anti-satisficing meta-axioms
**TRIGGER:** every task.
**MUST:** apply AX-I through AX-VII and G-scope-binding below in full.
**EVIDENCE:** per-axiom evidence in the task report.
**RED FLAG:** treating an axiom as optional background prose.
**REFS:** AX-I; AX-II; AX-III; AX-IV; AX-V; AX-VI; AX-VII; G-scope-binding

### Axiom I / AX-I [P0] - Turn-1 production completeness and subordinate-logic parity
**TRIGGER:** every task producing code/config/data.
**MUST:** no drafts, scaffolds, prototypes, placeholder sentinels, dummy parameter fallbacks, or TODO deferral; Turn 1 is 100% production-ready, modular, fully typed, boundary-hardened; subordinate helpers/closures/handlers hold the same floor as public interfaces; modern standard facilities are Day-1 primitives; clean toolchain diagnostics prove parseability only.
**EVIDENCE:** final-quality first emission; no stubs/TODOs; public/private quality parity.
**RED FLAG:** "wire it up now, harden later"; helper code with legacy shortcuts.
**REFS:** A-001; A-005; A-049; A-025

### Axiom II / AX-II [P0] - Closed-loop traceability, state completeness, sibling parity
**TRIGGER:** every implementation.
**MUST:** every computed state/metric/ingested parameter binds to an observable downstream consumer (no dead output); conditional assignments never silently overridden by later unconditional assignments; sibling branches/platform variants/dynamic entities supported with equal fidelity; restart/reset atomic and comprehensive (clear queues, flush buffers, reset caches, restore baseline); two-tier decoupled signal ingestion (raw channels separate from intent evaluation; releasing one alternate never cancels intent while another active channel asserts it).
**EVIDENCE:** producer-to-consumer trace; branch/entity coverage; reset completeness.
**RED FLAG:** dead computed output; override clobbering; phantom in-flight events after reset.
**REFS:** R-44; R-50; R-52; A-018

### Axiom III / AX-III [P0] - Empirical verification, value simulation, audit exhaustion
**TRIGGER:** every verification/completion pass.
**MUST:** trace at least one complete operational cycle with concrete representative and edge-case values through every formula, branch, and transformation; never verify a single entity/nominal case/subset and assume workspace-wide correctness; oracles/assertions must be able to fail; audit exhaustion means every applicable rule/failure class applied to every touched artifact; live source is ground truth over docs (R-96) with Tier 1 primary evidence over Tier 2/3 prose (R-96 addendum); trace full end-to-end execution paths including early returns/error branches/sibling routes (R-97); apply the change-set, epistemic, settling-statement, obligation-reach, served-population, warrant/specification-proof, and authored-output families (R-98-R-163).
**EVIDENCE:** concrete value trace; per-branch coverage; falsifiable oracles; zero-finding re-pass.
**RED FLAG:** "looks right"; format-only audit; clean build cited as behavior proof.
**REFS:** R-96; R-97; R-39; R-112; R-5.1

### Axiom IV / AX-IV [P0] - Atomic whole-workspace sweeps and single source of truth
**TRIGGER:** modernization, refactoring, defect fixes, shared constants/claims.
**MUST:** execute correction across 100% of affected workspace files in one pass with token-level negative-inference scans; fix root cause, never only the reported line while identical mechanisms remain adjacent; every domain constant/metric/threshold has one authoritative source; external constants/bitmasks/layouts/APIs/empirical claims verified and falsified against Tier 1 sources, never memory.
**EVIDENCE:** workspace-wide sweep results; single-source declarations; Tier 1 citations.
**RED FLAG:** partial batch fix; surface patch; duplicated constants; recalled external values.
**REFS:** R-31; R-80; R-127; A-029

### Axiom V / AX-V [P1] - Dynamical control, numerical stability, topology invariance
**TRIGGER:** continuous state evolution, damping, geometry, simulation, coordinates.
**MUST:** sub-stepped numerical integration and exponential decay instead of linear delta subtractions (delta-time independent); enforce absolute O(1) clamps against tunneling/overflow; deterministic non-zero perturbations where transformations/feedback/reflections could produce zero-variance or collinear deadlocks/limit cycles; all spatial/buffer-offset/coordinate/cursor/viewport/geometric metrics use signed integer types.
**EVIDENCE:** integration math, clamps, perturbation rules, signed type choices.
**RED FLAG:** linear decay; unbounded reflection loops; unsigned coordinate truncation.
**REFS:** R-51; R-61; R-63; A-032; A-101

### Axiom VI / AX-VI [P0] - Memory safety, lifecycles, systems hardening
**TRIGGER:** allocation, external resources, concurrency, platform structures, untrusted input.
**MUST:** overflow-check `count * element_size` and all allocation-size arithmetic before allocation; bounds-checked typed span/slice abstraction; move-only RAII single-ownership wrappers for external resources/handles on Line 1; designated struct member init; platform in-out structures populate size/version headers and zero-init before call; destructors/release routines infallible and non-throwing; concurrency uses atomic acquire/release, not volatile flags; untrusted input never interpolated into format strings/queries/shell/paths - structured parameters, canonical path sandboxing, immutable templates.
**EVIDENCE:** overflow checks, RAII wrappers, designated initializers, atomic ordering, sandboxing.
**RED FLAG:** unchecked allocation multiplication; raw handle; throwing destructor; volatile flag race.
**REFS:** A-042; A-043; A-062; A-063; R-48; R-49

### Axiom VII / AX-VII [P0] - Guard, refusal, and boundary integrity
**TRIGGER:** any guard, refusal, predicate, bounds test, fallback, access, or contract statement.
**MUST:** refusal satisfies consumer contract on that path (R-75); validation dominates every read and precedes first read including constructors/factories/callees (R-76, R-81); region/handle/identifier values tested for required property against live base+extent in wrap-safe arithmetic and revalidated after relocation (R-77); predicates on live paths are side-effect free (R-78); every failure reason signalled per composite check and every behavioral claim names its enforcing path (R-79); sweep by primitive operation not wrapper (R-80); shared bound named for its domain in universally usable form (R-82); audit your own guards in writing (R-83); condition warrant measured against operations the guarded path performs, re-derived for new callers (R-146); specification truth verdict on independent source (R-147); proof scope and value denotation explicit (R-148); reachable branch audited and success condition falsified (R-149); ambient precondition proven in execution order (R-160); masked alternate behaviour observable (R-161); rule width by protected invariant (R-163).
**EVIDENCE:** Rule 83 nine answers, consumer contract read, guard placement trace, region arithmetic, signal list, sweep record.
**RED FLAG:** guard after first read; partial guard; acting predicate; unpaired guard subject.
**REFS:** R-75; R-76; R-77; R-83; R-146; R-160

### Universal scope-binding clause / G-scope-binding [P0]
**TRIGGER:** every task.
**MUST:** the axioms and rules govern the universal algorithmic/structural/systems class they define. Absence of a specific framework, language, OS, hardware device, API name, or code example never permits bypassing, relaxing, or narrowing an axiom; every requirement applies unconditionally to the entire functional and architectural class.
**EVIDENCE:** applicability stated by class, not by named examples.
**RED FLAG:** exemption argued from an unlisted framework/language/API.
**REFS:** AX-I; AX-II; AX-III; AX-IV; AX-V; AX-VI; AX-VII

### Enforcement / G-enforcement [P0] - Enforcement rules
**TRIGGER:** every task.
**MUST:** every rule/protocol/gate applies to every task; finish unfinished steps before sending. Completion requires a written requirement ledger (verbatim requirement, failing test, concrete result, verdict) and written zero-finding re-pass before the completion phrase. The supplied procedure is an artefact list: declare members in order, produce each, refuse self-selected subsets; omissions declared before dependent work. New control flow is a report row with Rule 83 answers. Absence claims name generator and per-candidate verdicts (R-109); judgments follow the relationship record (R-115).
**EVIDENCE:** ledger, zero-finding re-pass, artefact-set reconciliation, completion phrase.
**RED FLAG:** attestation over a void report; missing artefact omitted.
**REFS:** G-closing; R-5.1; R-110; R-111

### Closing gate - heartbeat chain / G-closing [P0]
**TRIGGER:** completion response.
**MUST:** satisfy platform chain in order (read-proof/envelope, declared artefact set, execution states, Antigravity mid-task phrase, Rule 5.2 if applicable, Rule 5.1 report, artefact-set reconciliation); emit `Task completion gate: Rule 5.1 executed.` only after report and reconciliation; heartbeat without action is fabrication; attestation over a void section is invalid.
**EVIDENCE:** chain elements in order; exact phrases.
**RED FLAG:** phrase over empty/format-only sections; missing reconciliation.
**REFS:** exact-phrases.json; R-5.1; G-enforcement
