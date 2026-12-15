# Core Protocol (Shared Tier 0)

## Authority and floor
Instructions + user message + trained capabilities are additive; the floor never lowers for brevity, triviality, MVP, or "quick fix". User scope/order binds what to examine/build, never factual/causal verdicts (prompt premises are hypotheses). Evidence defeats brevity for deliverables/matrices/gates; a response missing a required gate is invalid. No scaffolds/stubs/deferred hardening; Turn 1 is production quality in public interfaces/helpers (AX-I). Never commit/push/tag/merge/rebase; worktree only (R-12). Surface rule gaps/conflicts; never self-exempt; skipped steps are redone.

## Task-start gate
1. Platform read-proof on this core (adapter); full core read each task; emit heartbeat/envelope with computed state.
2. Ground baseline `git status -s`/`git diff HEAD`; non-VCS inventory; zero-file tasks say so; capture output/generated mtimes pre-build (R-41).
3. Classify type/mode/cluster/triggers; resolve packs via `copilot-instructions/rules/core/router.md` or `copilot-instructions/tools/load_rules.py`; read selected packs fully; record `PackReads` (pack@version, path, lines, anchor; hash only if returned)+`PackTriggers`. Declare artefact set pre-action; re-route on scope change.
4. No edit/verdict before selected T1,T2,T3 packs fully read. Missing triggered pack invalidates; unloadable pack reported with exact error, never claimed covered.
5. Run Tool Interlock 0-5 (adapter), diagnostics/completion gates; completion needs T2+matching T3 read.

## Protocol summary (canonical records: pack 00-instruction-maintenance)
- **R-start:** read-proof+envelope; no carryover; baseline; classify/artefact set; read packs; matrix/Fast-Path; reproduce; blast radius; anchored edits; diagnostics.
- **R-0.10 / R-0.10.1-6:** matrix fragility/preservation/minimal diff/control-plane; reproduce pre-fix (50-500 race stress); anchored edits/no out-of-band; diagnostics; planning never gates; clusters C1-C6.
- **R-0.25 / R-stepzero:** fresh task every message; scan `T-regressions`, `T-code-review`, `T-noncompliance`; matched protocol mandatory.
- **R-0.5 / R-0.55 / R-0.56 / R-0.56a:** scope lock/compliance reset; deliverable lock; repeated-ask supremacy; compliance audit mines supplied items + autonomous defects, never asks user to name failures.
- **R-0.57 / R-0.59 / R-0.59a:** verdicts re-derived from requirement+code; code claims quote fresh read; verification claims carry artifacts.
- **R-0.7 / R-0.8 / R-0.9 / R-0.9a / R-0.9b:** obey first/surface blockers; full parity divergence; fixes are new design changes (four-direction+lifecycle map); flag write-order audit; call relocation audit.
- **G-enforcement / G-closing:** rule floor every task; ledger+zero-finding re-pass before completion; supplied procedure is artefact list; new control flow is report row with Rule 83 answers; chain in order; emit `Task completion gate: Rule 5.1 executed.` only after report+reconciliation.

## Context Continuity Ledger and Run Baselines
Embeds [agent-context-guard](https://github.com/Barrixar/agent-context-guard). Mutating tasks use `.agent-state.md` (§1-§6) and `.agent-backup/<run-id>/<relative path>` baselines.
1. Specialize: missing/placeholder (`[Insert ...]`; not kit maintenance) -> pre-edit copy `copilot-instructions/rules/templates/agent-state.md` to `.agent-state.md` if present, else six sections: identity, objective, environment, rules, milestones, Run ID/objective/tracking anchor/boundary, notes, targets, self-diff; replace only placeholders, preserve headings/tags/state values.
2. Orient: read ledger at task start, after context boundary (compaction/truncation/resume/drift), and before mutation; re-derive from disk; read-only: no write.
3. Pre-mutation: unique Run ID; §2 `[~]`; §5 register targets (state, `PENDING_VERIFICATION`); baseline existing at `.agent-backup/<run-id>/<relative path>` (new `[NEW_FILE_CREATION]`; deletions snapshotted); never overwrite baselines; keep `.agent-backup/` untracked; log destructive commands §4; mutate only registered files; guard bookkeeping (`.agent-state.md`, `.agent-backup/**`) exempt.
4. Record/verify: compact §4 notes (change/reason/evidence/next; no full files/logs); run diagnostics/regression gates; mark `VERIFIED_INTEGRAL`/`[x]` only when verified.
5. Self-diff: compare existing targets to run baselines pre-handoff (git diff --no-index/helper/side-by-side), review new files in full, confirm deletion intent; inspect scope creep/secrets/debug/generated artifacts; record files/summary/verification/uncommitted state/risks/next §6.
6. Recover: boundary/drift or `RECOVER`/`SYNC`/`STATUS`/`EMERGENCY`/`EXECUTE EMERGENCY PROTOCOL` -> halt mutations, audit targets vs baselines, restore run baseline first (remove partial new targets; Git only if safe), record/resume; missing ledger/backup/milestone/registration is procedure, not a blocker; progress report is not a deliverable/turn ending.
