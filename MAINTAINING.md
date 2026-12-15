# Maintaining the Instruction System

This is the repository-level maintenance guide for changing the instruction corpus,
rules, platform adapters, validation tools, and documentation. It is for maintainers of
this repository; see [`DEPLOYMENT.md`](./DEPLOYMENT.md) for installing the package into
another repository and [`rules/README.md`](./copilot-instructions/rules/README.md) for
record schema and pack ownership.

## What the last 65 days of history show

The 45 commits from 2026-10-30 through 2026-12-14 are the empirical basis for this
workflow: substantive rule changes came from observed failures, gaps found while
hardening an earlier fix, platform/context problems, or threshold/compaction needs-never
speculative rule padding; documentation and housekeeping commits kept the repository record
and platform copies aligned.

| Pattern | Representative commits | Lesson for maintenance |
|---|---|---|
| New failure classes and rules | `9b4d4df`/`f38bc46`, `c5929ff`/`ebe38a6`, `4c65721`/`f9bdcda`, `ad4c661`/`a067c34`, `07654ba`, `588625e`/`543554b`, `78d56e4`/`8fad542`, `1b7145e`/`81d3a9d`, `8bb9ec5`/`ab3e131`, `62e222b`/`bd2ca2a` | Start from a real observed failure with an inspectable reproduction; add the obligation where it belongs. |
| Verification and epistemic hardening | `2ba0a35`/`fc0b208`, `4197174`/`1c31f69` | Make evidence, source truth, falsifiers, and verdict semantics explicit; do not rely on model recall. |
| Follow-up repair of an earlier hardening commit | `d2a8690`, `7ccb3b8`, `38a747a`, `c0c839b`, `14bb9b9`, `26d9016`, `e4e958f`, `78d56e4`/`8fad542` | The first edit is not the end. Always perform a missed-item and hardening follow-up pass. |
| Agent overriding user directives and adherence failures | `60ec061`/`1324565`, `818073b`, `19331ea` | Harden the rule, the declared procedure/artefact protocol, and the chain that forces the agent to obey them; then re-read the added text for contradictions. |
| Platform/context behavior | `96e2c9b`, `f782e8e`, `b3e0c38` | Platform differences belong in the adapters (`platform-vscode.md`, `platform-antigravity.md`); shared obligations belong in shared core/packs so both targets inherit them. |
| Cross-edition drift and parity repair | `351ea70`, `d2a8690`/`160a3b8` | The old dual-file model repeatedly produced missed content, identity mix-ups, and catch-up fixes. Never maintain Copilot and Gemini copies by hand; edit the single source and regenerate. |
| Documentation and housekeeping | `dc1078a`, `53a7b42`, `31c97de`, `da620b5`, `2349bda`, `789b0fe` | Update the repository docs and metadata alongside the rule change; stale prose is a maintenance defect. |
| Size/context threshold and compaction | `62e222b`/`bd2ca2a` | Watch the core/pack budgets and tier profiles; when a threshold approaches, compact or split deliberately before the corpus becomes unusable in context. |

The recurring shape is: **observe a concrete failure -> add/adjust the rule -> follow up
for missed items and adversarial edges -> test the failing shape and the unaffected
control -> synchronize all derived artifacts and documentation**. The restructured
tiered corpus removes the old paired-file drift, but it does not remove the need for
the follow-up hardening pass.

## Sources of truth and generated files

Edit only the canonical sources; generated files are built from them.

| Layer | Canonical files | Regenerated outputs |
|---|---|---|
| T0 shared core | `copilot-instructions/rules/core/{protocol,universal-kernel,router,output-contract}.md` | Root entry points and package mirrors |
| Platform adapters | `copilot-instructions/rules/core/platform-vscode.md`, `platform-antigravity.md` | Platform-specific portions of generated cores |
| Rule packs | `copilot-instructions/rules/packs/00-instruction-maintenance.md` through `12-addenda-universal.md` | Manifest records, index rows, bundle content |
| Exact phrases | `copilot-instructions/rules/core/exact-phrases.json` | Validated against both generated cores and bundles |
| Long references / templates | `copilot-instructions/rules/reference/*.md`, `rules/templates/*.md` | Read on demand; not embedded in generated cores or bundles |
| Embedded Agent Context Guard | `copilot-instructions/rules/core/protocol.md`, `rules/packs/00-instruction-maintenance.md` (`R-context`), `rules/templates/agent-state.md` | Slim section in both generated entry cores; workspace runtime `.agent-state.md` / `.agent-backup/` are not package assets |
| Routing metadata | `copilot-instructions/tools/rules_common.py` (`PACK_META`, `PROFILES`, `CAPS`) | `rules/manifest.json`, router checks, budget checks |
| Metadata generation | `copilot-instructions/tools/sync_rules_meta.py` (`PRECEDENCE`, `HAZARDS`) | `rules/manifest.json`, `rules/INDEX.md` |
| Self-check reconciliation | `copilot-instructions/rules/core/self-check-reconciliation.md` | Appended to `dist/*.full.md` bundles; validated by `validate_rules.py` |
| Generated entry points | Built by `build_instruction_bundles.py` | `.github/copilot-instructions.md`, `GEMINI.md`, package mirrors `copilot-instructions/copilot-instructions.md` and `copilot-instructions/GEMINI.md` |
| Distribution bundles | Built by `build_instruction_bundles.py` | `copilot-instructions/dist/copilot-instructions.full.md`, `dist/GEMINI.full.md`, `dist/SHA256SUMS` |
| Archive baseline | `copilot-instructions/archive/legacy-instructions/legacy-editions.tar.gz`, `SHA256SUMS` | Frozen pre-compaction editions; checksummed and validated by `validate_rules.py` |
| Validation corpus | `copilot-instructions/validation/corpus/run_corpus.py` (embedded fixture and category definitions) | `validation/corpus/fixtures.json`, `validation/corpus/catalogue-coverage.json`, `validation/results/*` |
| Project docs | Root `README.md`, `MAINTAINING.md`, `DEPLOYMENT.md`, `MIGRATION.md`, `CHANGELOG.md`, `LICENSE` | Not copied into deployed workspaces |

Never hand-edit generated entry points, package mirrors, bundles, `manifest.json`,
`INDEX.md`, `dist/SHA256SUMS`, or generated corpus JSON/results; change the source and
regenerate. The root project documentation and this guide stay at the repository root and
are intentionally not part of the deployment package.

## When to update the corpus

Update the corpus when any of these is observed:

- A frontier agent misses, misclassifies, suppresses, or rationally explains away a class
  of defect that the corpus should catch.
- An agent violates an existing rule or overrides a user directive, or a rule's wording
  admits a loophole.
- A clean-room reproduction or a task transcript shows an adherence failure, partial
  reading, stale verdict, over-broad claim, or skipped gate.
- A new failure-class item, checklist obligation, trigger/routing case, or platform
  behavior needs to be represented.
- A platform adapter or context/truncation rule causes one IDE to behave differently from
  the other, or a model refresh changes a platform-specific constraint.
- A validator, negative fixture, corpus case, or documentation invariant is missing for
  an obligation already present in the corpus.
- A size/context threshold is approached and compaction/splitting is required.

Do not add theoretical filler. If an existing record owns the obligation, harden that
record and add a regression case rather than creating a duplicate record.

## End-to-end maintenance procedure

### 1. Ground the failure before editing

1. Capture the failure: the task/transcript or clean-room reproduction, model and
   platform, observed output/defect, and what should have happened.
2. Identify the smallest defect boundary: missing rule, ambiguous wording, missing
   consequence/trigger, stale cross-reference, adapter-only gap, or validator gap.
3. Check whether an existing record already owns the obligation (`rules/INDEX.md`,
   `rules/manifest.json`, `rules/packs/`, `rules/core/`). If so, amend that owner; do not
   create a second owner.
4. State the new/changed rule as an observable trigger, mandatory action, evidence,
   red flag, and dependency references.

### 2. Classify the change and choose the owner

| Change | Edit here |
|---|---|
| Shared protocol, task-start/end gates, axioms, routing, output contract | `copilot-instructions/rules/core/` |
| Platform-only instructions, tool mapping, context/truncation rules | `platform-vscode.md` or `platform-antigravity.md` |
| A rule or subrule obligation | Matching control pack; preserve legacy heading and schema (`TRIGGER`, `MUST`, `EVIDENCE`, `RED FLAG`, `REFS`) |
| Rule 0.58 addendum | Matching pack in `05`-`10` or `12-addenda-universal.md` |
| Failure catalogue item or narrative | `11-failure-catalogue.md` and, when needed, `rules/reference/failure-signatures.md` |
| Long rationale / case study / reference table | `rules/reference/` with a pointer from the owning record |
| Exact heartbeat/read-proof/envelope/completion phrase | `rules/core/exact-phrases.json` and the matching adaptation logic |
| Routing/tier/profile/budget metadata | `rules_common.py` and `sync_rules_meta.py` as applicable |
| Tests, corpus, validator invariant | `validation/corpus/run_corpus.py`, `tools/test_validator.py` |
| Repository docs | Root docs, including this guide and `DEPLOYMENT.md` when layout changes |

For a new rule or failure item:

- Append a new ID; never renumber or reuse an existing legacy ID.
- Preserve all conditions, thresholds, ordering constraints, exceptions, and
  "must not" clauses; use shorthand tokens only as defined in `universal-kernel.md`.
- Add concrete `EVIDENCE`, `RED FLAG`, and `REFS` values; no placeholders.
- If obligations overlap, add/update the precedence row in `sync_rules_meta.py` and, for
  a merge, the equivalence record in `rules/reference/merge-equivalence.md`.
- If a new high-yield hazard should appear in the generated hazard menu, update the
  corresponding entry in `sync_rules_meta.py`.
- `rules/reference/legacy-map.md` is the baseline paragraph map: every manifest record
  is currently required to be mapped there. Do not weaken baseline fingerprint/sign-off
  checks. If adding a post-baseline record, explicitly account for its mapping in the
  same change (or extend the mapping policy and validator together) and rerun the
  validator.
- Keep the pack within its hard cap (32 KB) and target (10-24 KB); move narratives to
  `rules/reference/` or split deliberately rather than dropping obligations.

### 3. Add validation before declaring the fix complete

- Add one or more focused cases to `validation/corpus/run_corpus.py`:
  - trigger/route expectations in `expect_packs` and `forbid_packs`;
  - required IDs that must load;
  - `ablate`/`detect_id` where removing the owner pack should remove detection;
  - a negative/control case showing unrelated tasks do not trigger the new rule.
- If the change adds or repairs a validator rule, add a known-bad fixture in
  `tools/test_validator.py` that proves the check can still fail for the intended shape.
- If the change touches an exact phrase, verify it in both the platform source and
  generated core through `exact-phrases.json`.
- Reproduce the failure before the fix and confirm the new rule/case catches it afterward.

### 4. Regenerate derived artifacts

From the repository root:

```powershell
python copilot-instructions/tools/sync_rules_meta.py
python copilot-instructions/tools/build_instruction_bundles.py
python copilot-instructions/tools/sync_readme_figures.py
```

`sync_readme_figures.py` updates the root `README.md` generated statistics block; it
never edits a project README inside a deployed workspace. If a README prose range, rule
count, checklist letter, or architecture table changed, update that prose manually as
well and run `--check`. Running the regression corpus in step 5 also regenerates
`validation/corpus/fixtures.json`, `validation/corpus/catalogue-coverage.json`, and
`validation/results/*` from the embedded definitions.

### 5. Run the complete validation gate

```powershell
python copilot-instructions/tools/validate_rules.py
python copilot-instructions/tools/test_validator.py
python copilot-instructions/tools/measure_context.py
python copilot-instructions/tools/load_rules.py --check
python copilot-instructions/tools/sync_readme_figures.py --check
python copilot-instructions/validation/corpus/run_corpus.py
python -m compileall -q copilot-instructions
git diff --check
```

Interpret the results precisely:

- A hard-cap failure, validator failure, failed fixture, failed corpus case, or stale
  generated output is blocking. Fix it before delivery.
- `WARN-target` notices in `measure_context.py` are warnings, not passes for target
  compliance; record them honestly and reduce or explicitly accept them.
- `validate_rules.py` covers schema/ID/legacy/reference/phrase/link/archive/legacy-map/
  bundle/context checks; it does not replace the corpus or known-bad fixtures.
- `compileall` proves syntax only; it does not replace behavioral test execution.

The source-checkout CI workflow (`.github/workflows/validate.yml`) runs the regeneration
drift check, context budgets, router self-test, validator, fixtures, corpus, and README
check; keep its steps aligned when adding a new gate.

### 6. Perform the mandatory hardening follow-up pass

The history shows that the first commit is frequently followed by "Missed item",
"Harden failure class fixes", "improvements over", or "Mistakes from" commits. Treat those
as required stages, not optional cleanup:

1. **Re-read the changed blocks** in source and generated output; check for newly
   introduced contradictions, stale counts, and prose that no longer matches the rule.
2. **Sweep the class, not just the instance.** Search for the changed rule ID, title,
   trigger keyword, phrase, count, or numeric range across core, packs, reference/templates,
   tests, validators, every root doc, and generated outputs; record the searched terms and
   files, and update every affected copy rather than only the file where the defect was
   first found.
3. **Check platform parity.** Shared text belongs in shared files so both generated
   cores receive it. Platform-only differences must be isolated to the matching adapter
   and covered by a platform test. Verify root entries and package mirrors are identical.
4. **Test both verdict directions.** Confirm the failure shape is caught and a control
   shape is not falsely caught; add a fixture/corpus case for either direction if missing.
5. **Exercise edge shapes.** Check missing packs/selected routes, stale or malformed
   workspace docs, single-platform installs, generated drift, and any error path touched
   by the change.
6. **Re-run the full gate after the final edit.** Do not rely on a pre-edit result; your
   own next edit makes earlier measurements stale.

### 7. Verify deployment packaging

When the package layout, entry generation, installer, or docs boundary changes, also run
an installation smoke test in a scratch directory:

```powershell
$scratch = Join-Path $env:TEMP ("copilot-instructions-smoke-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $scratch | Out-Null
foreach ($platform in @("copilot", "gemini", "both")) {
    $target = Join-Path $scratch $platform
    New-Item -ItemType Directory -Path $target | Out-Null
    # Keep the link split; validate_rules scans code fences for literal Markdown links.
    [IO.File]::WriteAllText((Join-Path $target "README.md"), "# User project README`n[broken](" + "./missing.md)`n")
    [IO.File]::WriteAllText((Join-Path $target "MAINTAINING.md"), "# Maintaining the Instruction System`n`nUser maintainer notes.`n")
    [IO.File]::WriteAllText((Join-Path $target "LICENSE"), "This is free and unencumbered software released into the public domain.`n")
    python copilot-instructions/tools/install_rules.py $target --platform $platform
    python "$target/copilot-instructions/tools/validate_rules.py"
    python "$target/copilot-instructions/tools/test_validator.py"
    python "$target/copilot-instructions/tools/sync_readme_figures.py" --check
    python "$target/copilot-instructions/validation/corpus/run_corpus.py"
}
Remove-Item -Recurse -Force $scratch
```

Verify that:

- root `.github/copilot-instructions.md` and `GEMINI.md` match the package mirrors;
- the deployed `copilot-instructions/` folder contains only runtime/deployment assets,
  not repository project docs;
- `--platform copilot`, `--platform gemini`, and `--platform both` all validate;
- installed tooling tolerates the target workspace's own README/LICENSE/docs.

### 8. Update documentation and record the change

- Update root `README.md` narrative ranges, counts, links, and architecture tables when
  rule counts or layout change; `sync_readme_figures.py --check` guards the generated
  statistics block.
- Update `DEPLOYMENT.md` when copy/install behavior or package contents change.
- Update `MIGRATION.md` for structural migrations, and `CHANGELOG.md` for user-visible
  changes.
- Update this `MAINTAINING.md` when the maintenance procedure itself changes.
- Keep root project docs at the repository root; do not add them to the deployment
  package.
- Commit source changes together with regenerated sources and targets so a clean
  checkout validates without requiring an uncommitted rebuild.

## Non-negotiable authoring invariants

- One obligation has one owner; records are not duplicated across packs.
- Existing rule numbers, addendum numbers, catalogue numbers, and legacy IDs are never
  renumbered.
- Preserve every clause that makes a rule testable: trigger, mandatory action, ordering,
  exception, threshold, evidence, red flag, and reference.
- Do not silently shrink rules to fit a budget; compress repetition, move narratives to
  `reference/`, or split via the documented process.
- Do not edit generated targets or package mirrors by hand; edit source and regenerate.
- Do not trust hashes, sizes, or structural checks alone as proof of correct wording;
  reread changed words and verify behavior with the corpus and fixture tests.
- Do not claim completion while a blocking gate is failing or while a target warning is
  being misreported as target compliance.
