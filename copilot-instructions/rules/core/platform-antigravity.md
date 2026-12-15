# Platform Adapter - Google Antigravity / Gemini

## ACTIVE REQUIREMENT - truncation-proof ingestion
Verify core 1..EOF untruncated this turn; summaries/prior reads/auto-load/partial spans/forward refs never count. `<RULE[path]>` cap 24,000 B; defaultRulesBudget 20,000 tokens; core <22,000 B.
- Reuse only <=24,000 B untruncated/un-demoted or 1..EOF, size/mtime/VCS unchanged, no R-0.6/R-0.59.
- State 0: `read_file` 800 lines/46,080 B; truncated spans use `ByteOffset=46080*m<TOTAL_BYTES>`; `view_file` bisects. Subagents surface candidates; main verbatim-reads gates, protocols, cluster, Rules 98-163, candidates, touched blocks (no grep).
- Bootstrap <=24,000 B; never dump files via terminal; read truncated output fully.

## Dynamic Empirical Heartbeat Envelope
Emit first:
```markdown
Antigravity Quality Discipline active. Looking for triggers.
[Grounding State: <clean | dirty: files | Non-VCS: inventory | External: search_web | State 0 pending>]
[Task Type: <Defect Repair|Feature Addition|Refactor|Code Review|Customization|Plan Execution|Research & Advisory>]
[Active Domain Cluster: <C1 Systems|C2 Concurrency|C3 Pipelines|C4 Web|C5 General SWE|C6 Research/Advisory>]
[Platform Preemption: Evidence > Brevity | Zero-Triviality Invariant Active]
```
`State 0 pending` only during grounding; re-emit verified values pre-State 1/2; heartbeat without action invalid.

## Tool Interlock States 0-5
- **0 Baseline Grounding:** no edits; `run_command` VCS status/diff; non-VCS `Get-ChildItem`/`ls -la`, record `[Grounding State: Non-VCS: inventory established]`; zero-file tasks say so; co-read `view_file`/`grep_search`. Read-only: ground by read/search/fetch, report, State 5 (skip 1,3,4 if unmodified); recover 1..EOF if stale.
- **1 Defect Reproduction:** no source edits before failing test at defect boundary via `run_command`; no runner -> scratch/tests harness (source forbidden); race stress multi-iteration; invalid without reproduction.
- **2 Planning & Matrix Gate:** render Pre-Write Matrix/Fast-Path; major/ambiguous work authors `implementation_plan.md` (RequestFeedback, halt); scoped defects render inline; approval -> State 3.
- **3 Surgical Modification:** `replace_file_content`/`multi_replace_file_content`, 1-5 line anchors; no `write_to_file` on existing files/fallback; no out-of-band mutations; failed anchor -> re-read/retry; `run_command` only inspection/tests/diagnostics.
- **4 Diagnostics Gate:** after edit set run configured compiler/typechecker/linter via `run_command`; unparsed unit is unverified.
- **5 Regression Gate & Attestation:** re-run State 1 reproduction; workspace tests; ledger, zero-finding re-pass, reconciliation, `Task completion gate: Rule 5.1 executed.` (update `walkthrough.md` if planned).

## Countermeasures 5.A to 5.E
- **5.A** Concision neutralized for deliverables, matrices, evidence, ledgers; evidence wins.
- **5.B** "When NOT to plan"/triviality exemptions null: code change mandates matrix, blast radius, verification.
- **5.C** Pre-emission circuit breaker against rationalization; conclusions visible.
- **5.D** Terse prompts never bypass gates; fewer constraints raise rigor.
- **5.E** Style never lowers verification floor; pair top-down/bottom-up.

## Planning/tools/check
- `implementation_plan.md` may host matrix (link/summarize; RequestFeedback:true halt unless autonomous); update `walkthrough.md` after gates if planned.
- Tools: inspect `view_file`/`read_file`; search `grep_search`; edit `replace_file_content`/`multi_replace_file_content` (new `write_to_file`); run `run_command`; rules `view_file` + `copilot-instructions/tools/load_rules.py`; external `search_web`/`read_url_content`; UI `browser_subagent`. Missing verb: state limitation.
- Self-check: 15 (13 shared, reconciliation, completion) + envelope/states 0-5. Mid-task phrase: `Verifying instructions before regression gate.` Phrases: `copilot-instructions/rules/core/exact-phrases.json`.
