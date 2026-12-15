# Merge-Equivalence Record

During the December 2026 compaction, no legacy rule, addendum, catalogue item, checklist entry, trigger, axiom, or gate was merged into another record or dropped. Every baseline ID has exactly one canonical owner in `rules/manifest.json` (510 baseline records: 201 `R-*`, 143 `F-*`, 110 `A-*`, 42 `C-*`, 3 `T-*`, 7 `AX-*`, and 4 `G-*`; the post-baseline `R-context` record brings the manifest total to 511). Both archived baseline editions are mapped in `rules/reference/legacy-map.md`; the post-baseline `R-context` record is recorded in that file's post-baseline table.

- **One-to-one ownership:** no many-to-one merge aliases were required. Record aliases are descriptive legacy labels stored on the same record, never owners in another pack.
- **Compression:** within each record, repetition was removed (verbose rationale, repeated universal scope/no-exemption prose, examples); long failure narratives moved verbatim to `rules/reference/failure-signatures.md`, and long background prose to `rules/reference/rationale.md` and `rules/reference/case-studies.md`.
- **Structural mapping review:** the paragraph-level disposition of both archived baseline editions is recorded with sign-off in `rules/reference/legacy-map.md`; every non-empty baseline line maps to a destination pack/core/archive or a stated relocation/container/platform-delta disposition. This mapping is structural evidence, not a substitute for a separate per-rule semantic-equivalence review.
- **No renumbering:** legacy rule numbers, addendum numbers, catalogue item numbers, and checklist letters remain the canonical public citations.

If a future revision merges records, it must add the merge alias to both the surviving record's `aliases` and `rules/INDEX.md`, prove equivalence against the archived baseline, and rerun `tools/validate_rules.py`, `tools/test_validator.py`, and the corpus.
