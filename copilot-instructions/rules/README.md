# Rule Corpus Authoring and Maintenance Guide

This directory is the canonical source for the tiered rule system. Generated workspace-root entry points (`.github/copilot-instructions.md`, `GEMINI.md`), the package-local `copilot-instructions/copilot-instructions.md` and `copilot-instructions/GEMINI.md` mirrors, `rules/INDEX.md`, `dist/*.full.md`, and the manifest content hashes are produced by `tools/build_instruction_bundles.py` and `tools/sync_rules_meta.py`; never hand-edit generated targets.

## Ownership and tiers

- One record has one owner: a pack in `packs/` (core files carry T0 summaries; platform adapters own platform-only protocol text).
- Packs: `01-edit-and-verification`, `04-guards-refusals-exits`, `11-failure-catalogue`, `12-addenda-universal` are T1; `02-evidence-and-epistemics`, `03-change-set-audit` are T2; `00-instruction-maintenance`, `05-security-and-integrity`, `06-systems-memory-abi-binary`, `07-concurrency-async-lifecycle`, `08-pipelines-state-numerics`, `09-web-ui-client`, `10-general-swe-modernization` are T3.
- Domain-specific Rule 0.58 addenda live in the matching domain pack (`05`-`10`); only `12-addenda-universal` is a standalone addenda pack.
- `rules/manifest.json` is the machine-readable crosswalk, precedence map, hazard list, exact-phrase registry reference, and alias map. `rules/INDEX.md` is generated from it.

## Record schema

Every normative record in a pack or core file uses this compact form (catalogue items use a one-line variant):

```markdown
### Rule <legacy> / <ID> [P0|P1|P2] - <short title>

**TRIGGER:** when this rule applies, stated as observable conditions or signals.
**MUST:**
1. Imperative action, preserving every condition, threshold, ordering constraint, exception, and "must not" clause.
2. ...
**EVIDENCE:** the concrete artifact a reviewer can inspect.
**RED FLAG:** the recognizable failure shape (one line).
**REFS:** R-75; A-068; F-096.
```

- Legacy ID (`Rule 98.11`, `Rule 0.58 Addendum 68`, `Rule 29 Item 96`) stays visible in the heading. Machine IDs: `R-<legacy>` for rules/subrules, `A-NNN` for addenda, `F-NNN` for catalogue items, `C-<letter>` for Rule 5 checklist entries, `T-<slug>` for triggers, `AX-<roman>` for axioms.
- Severity: `P0` safety/correctness/data-loss/security-integrity; `P1` contract/integration/boundary; `P2` quality/convention/documentation. Severity never makes a triggered rule optional; it controls load priority, hazard-menu membership and report ordering.
- Compression may replace repeated universal boilerplate with the defined shorthand tokens (`@@ALL-SCOPE`, `@@NO-EXEMPT`, `@@EVIDENCE`, `@@FAIL-SIG`, `@@OWNER`), but may not drop a mandatory action, condition, threshold, ordering constraint, exception, evidence requirement, or trigger keyword. Long rationale and stories move to `reference/` with a legacy-map row; recognition cues stay in the record.
- Pack byte hard cap is 32 KB (target 10-24 KB). Core caps: Copilot 30 KB hard/18-26 KB target; Gemini 22,000 B hard/14-20 KB target. If a pack exceeds its cap, move examples to `reference/` or split under the documented process; never drop entries.

## Merge and change policy

- Never renumber existing rules or legacy IDs. New rules append new numbers, add a manifest record, and carry trigger/action/evidence/failure-signature/precedence. Post-baseline records with no legacy paragraph source are listed with owner and sign-off in the `## Post-baseline records` table of `reference/legacy-map.md`.
- Merging a rule into another owner requires a completed merge-equivalence record in `rules/reference/merge-equivalence.md` and a precedence row in the manifest; otherwise keep both records and record precedence instead.
- Every change updates `manifest.json`, generated `INDEX.md`, affected packs, root `README.md` figures/ranges/anchors, and `legacy-map.md` when a source mapping changes, then runs `python copilot-instructions/tools/validate_rules.py`, `python copilot-instructions/tools/test_validator.py`, `python copilot-instructions/tools/measure_context.py`, `python copilot-instructions/tools/load_rules.py --check`, `python copilot-instructions/tools/sync_readme_figures.py --check`, and (when rules change) the regression corpus checks in `validation/`.
- Archive: `archive/legacy-instructions/` holds the frozen pre-compaction baseline and checksums; it is never routed or auto-loaded.
- End-to-end maintenance workflow: see `MAINTAINING.md` at the source repository root (not copied into deployment packages).
