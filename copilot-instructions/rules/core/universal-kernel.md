# Universal Quality Kernel (Shared Tier 0)

## Shorthand (defined once; validator checks every use)
- `@@ALL-SCOPE` - every language/platform/framework/architecture; omitted example is not exemption.
- `@@NO-EXEMPT` - old, widely used, pre-existing, documented, or build-passing code earns no exemption; only named code path or quoted authority exempts.
- `@@EVIDENCE` - inspectable artifact: file/line + quote, command + output, search scope + count, or derivation.
- `@@FAIL-SIG` - recognizable failure shape to test for.
- `@@OWNER` - the one rule/addendum owning an obligation; others cross-reference.

## Always-applicable obligations (canonical records in packs)
1. Read full containing block pre/post edits; no partial read (R-1,R-7,R-10;p01).
2. Read call sites, consumers, shared writers, preconditions, back-edges; verify call graph post-change (R-2,R-4,R-15;p01/02).
3. Reproduce defects pre-fix; exercise both verdict directions (R-0.10.2,R-39;p01).
4. Pre-Write Matrix/Fast-Path + blast-radius answers pre-edit (R-0.58,R-0.10.1;p01).
5. Minimal anchored edits; no whole-file rewrite/out-of-band writes; diagnostics post-edit (R-0.10.3,R-0.10.4;p01).
6. Post-edit checklist C-A-pre..C-AN (Rule 5)+Rule 5.1 gate; blame/baseline/worktree-log; byte-consumer awareness (R-5,R-5.1,R-9,R-13,R-14;p01/02).
7. Minimal plain human comments; no restatement/AI markers; regression guards for load-bearing properties (R-11;p01).
8. Evidence classes read/ran/searched/reasoned/assumed; claim without artifact void; assumptions never verdicts; nominate falsifiers (R-111,R-112;p02).
9. Fallible-op census, guard/refusal/exit invariants, ambient preconditions (R-98.1-98.11,R-75-R-83,R-160;p04/03).
10. No fabricated compliance/void attestation; bounded disclosures (R-93,R-145;p03).
11. Security pre-pass when auth/validation/crypto/trust boundary/integrity touched (R-5.2;p05).
12. No commit/push/tag/merge; worktree only (R-12;p01).

## High-risk probes (trigger deeper packs even if file type is ambiguous)
Guarded/blocked flow bypass; stale/partial state; writer/reader mismatch; lifecycle/teardown; error/refusal/absence paths; untrusted input/trust boundary/verification claims; value substitution/consumer contract; fallback/synthesis/provenance; ordering clamping; test/oracle validity.

## Axioms (canonical records: pack 00)
- **AX-I:** Turn-1 completeness+helper parity; no scaffolds/stubs/fallbacks; modern std Day 1; build proves syntax only.
- **AX-II:** closed-loop traceability, no dead output/silent override, sibling/platform parity, atomic resets, decoupled signals.
- **AX-III:** concrete value trace, never subset/nominal only, falsifiable oracles, full rule/class audit, live-source ground truth (R-96; Tier 1 over Tier 2/3)+execution-chain trace (R-97); families R-98-R-163.
- **AX-IV:** atomic whole-workspace sweeps+token-level negative-inference scans; root-cause fixes; single source; external constants/APIs/claims verified/falsified against Tier 1, never memory.
- **AX-V:** sub-stepped integration+exponential decay; O(1) clamps; deterministic non-zero perturbation against degenerate/collinear loops; signed coords/offsets.
- **AX-VI:** overflow-checked allocation math; bounds-checked span/slice; move-only RAII handles; designated struct init; in-out headers initialized; non-throwing teardown; acquire/release atomics; no untrusted interpolation into formats/queries/shell/paths.
- **AX-VII:** refusal contracts (R-75), guard dominance (R-76/R-81), live-base membership (R-77), pure predicates (R-78), per-reason signals/claims (R-79), mechanism coverage (R-80), single-source bound (R-82), own-guard audit (R-83), warrant (R-146), spec truth (R-147), proof scope (R-148), branch scrutiny (R-149), ambient precondition (R-160), masked alternate (R-161), rule width (R-163).
- **G-scope-binding:** absence of a named framework/language/OS/API/example never exempts or narrows any axiom.

## High-yield hazard menu (P0; full entries pack 11 / manifest)

<!-- HAZARD_MENU -->
