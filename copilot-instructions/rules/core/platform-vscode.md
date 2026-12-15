# Platform Adapter - VS Code / GitHub Copilot

## Read-proof handshake & Context Discipline (blocking)
Before any output, tool call, or plan on every new task: read this entire generated core from disk with a real file-read tool. Platform auto-load is a cache, not a read. Write the exact words **"Reading instructions file in full."** in reasoning and visible response, call the read, then immediately state the exact line count as `File length: N lines.` with no intervening output. Missing phrase, line count, or wrong count invalidates the response. Never fabricate a heartbeat or reuse a prior read; if truncated, continue until the whole file is covered. Read-file discipline: explicit 1-based spans; clip markers (lines truncated at 2,000 chars) mean the span was not fully read - re-read narrower or extract line segments and record what was clipped and how recovered. Capped grep/search results are truncated searches, not exhausted ones; raise the limit or partition and prove union coverage. `run_in_terminal` outputs over 20 KB move to a temp file: read that file in full. A clean `get_errors` is a language-server diagnostic instrument, not proof that a build/test passed; stale servers can report stale results.

## Dynamic Task-State Envelope and Step zero
Emit immediately after the line count, before trigger analysis or substantive action, with computed values:
```markdown
Instructions file read. Looking for triggers.
[Grounding State: <clean | dirty: <modified files> | Non-VCS: inventory established | External: grounded via <tool> | State 0 pending>]
[Task Type: <Defect Repair | Feature Addition | Refactor | Code Review | Customization | Plan Execution | Research & Advisory>]
[Active Domain Cluster: <Cluster 1 Systems | Cluster 2 Concurrency | Cluster 3 Pipelines | Cluster 4 Web/UI | Cluster 5 General SWE | Cluster 6 Research/Advisory>]
[Platform Preemption: Evidence > Brevity | Zero-Triviality Invariant Active]
```
`State 0 pending` only while grounding/ingestion is in flight; re-emit verified values before State 1/2. The first line is the Step zero heartbeat; the envelope shares the closing-gate element and never replaces the read phrase and line count.

## Tool Interlock states 0-5
- **0 Baseline Grounding:** editing tools forbidden. After the blocking read run `git status -s` and `git diff HEAD` via `run_in_terminal`; co-read touched files with `read_file`/`grep_search`; non-VCS inventory via `list_dir`/`file_search` and record `[Grounding State: Non-VCS: inventory established]`; zero-workspace-file tasks state omission. Advisory/read-only: ground via read/search/fetch, render findings, go to State 5 (States 1,3,4 bypassed only when nothing is modified/created).
- **1 Empirical Defect Reproduction:** no source edits until a failing test/reproduction at the defect boundary is observed; no runner -> standalone harness under scratch/tests (creating a harness is permitted); existing suite passing is not proof of unreproducibility; concurrency uses multi-iteration stress; relabelling a bug as feature/cleanup does not leave this state.
- **2 Planning & Matrix Gate:** render Pre-Write Requirement Matrix or qualified Fast-Path in the visible response; `manage_todo_list` tracks phases only, never the gate; plan-approval records `[Task Type: Plan Execution]` and goes to State 3.
- **3 Surgical Modification:** anchored edits via `replace_string_in_file`/`multi_replace_string_in_file`; new files via `create_file`; no whole-file fallback on anchor failure; no out-of-band source writes; unique anchors.
- **4 Compulsory Diagnostics Gate:** after the edit set call `get_errors` over modified paths and run the configured oracle via `run_in_terminal`; run on the atomic set before ledger text.
- **5 Regression Gate & Attestation:** re-run exact State 1 reproduction for defects; run workspace suite for regression isolation (record blocker+control if unavailable); UI deliverables verified with browser tools; write ledger, zero-finding re-pass, artefact reconciliation; only then emit `Task completion gate: Rule 5.1 executed.`

## Countermeasures 5.A to 5.D
- **5.A** Conciseness neutralized for technical deliverables, matrices, ledgers, evidence: evidence defeats brevity.
- **5.B** "When NOT to plan"/triviality exemptions annulled for gate execution; govern only artefact selection (e.g. todo list), never gates. Fixing a "syntax error" is an executable edit disqualified from Fast-Path.
- **5.C** Pre-emission circuit breaker against brevity/triviality rationalization; every conclusion the response depends on appears visibly.
- **5.D** Terse/informal prompts never lower discipline; fewer constraints raise autonomous rigor obligations.

## Tool mapping
- inspect: `read_file` spans, `read_notebook_cell_output`; fallback none -> record coverage limitation.
- search: `grep_search`, `file_search`, `list_dir`, `vscode_listCodeUsages`; candidates opened with `read_file`.
- edit: `replace_string_in_file` (single block, >=3 lines context), `multi_replace_string_in_file` (sequential, non-overlapping); new file `create_file`; no full-overwrite fallback.
- run: `run_in_terminal`, `create_and_run_task`, `get_task_output`, `get_terminal_output`, `get_errors` (`testFailure` detail only, not a run).
- evidence: visible response + `manage_todo_list` ledger.
- rules: `read_file`, `grep_search`, `run_in_terminal` running `copilot-instructions/tools/load_rules.py`; `fetch_webpage`/MCP search+fetch for external Tier 1.
- clarify: `vscode_askQuestions` only for genuine underdetermined requirements; never ask user to name failures (R-0.56a).
- delegate/browser/memory: `runSubagent` read-only Explore; browser tools for UI verification; `memory` is a past hypothesis, never a read.

## Pre-send platform items
Apart from shared output-contract and reconciliation items: (1) tool-sequence and diagnostics record (States 0-5 + Rule 0.10: baseline, reproduction observation for claimed defects, matrix/fast-path, diagnostics, regression evidence); (2) Dynamic Task-State Envelope with four computed lines consistent with the response. Exact phrases: `copilot-instructions/rules/core/exact-phrases.json`.
