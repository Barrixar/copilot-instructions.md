# Pre-send Self-Check Reconciliation (Copilot 17 items vs Antigravity 15 items)

Source baseline: archived pre-compaction editions in `copilot-instructions/archive/legacy-instructions/legacy-editions.tar.gz` (17 Copilot items, 15 Gemini items). Shared items live once in `copilot-instructions/rules/core/output-contract.md` and the owner packs; only genuine platform deltas live in the platform adapters.

| # | Copilot item | Gemini item | Classification | Destination |
|---|---|---|---|---|
| 1 | Declared artefact set in procedure order | 1 (same) | shared | core/output-contract.md; core/protocol.md |
| 2 | `### 5.1.0` trained-capabilities-layer analysis | 2 (same) | shared | pack 01 Rule 5.1; templates/rule-5.1-report.md |
| 3 | `### 5.1.1` Rule 98 census + exit invariant + refuting check | 3 (same) | shared | pack 01 Rule 5.1; pack 04 Rule 98 |
| 4 | `### 5.1.2` Cross-file/component reachability | 4 (same) | shared | pack 01 Rule 5.1 |
| 5 | `### 5.1.3` Structural regression | 5 (same) | shared | pack 01 Rule 5.1 |
| 6 | `### 5.1.4` Convention check | 6 (same) | shared | pack 01 Rule 5.1 |
| 7 | `### 5.1.5` Comment audit per Rule 11 | 7 (same) | shared | pack 01 Rule 5.1 |
| 8 | Rules 135-137 record | 8 (same) | shared | pack 03 Rules 135-137 |
| 9 | Rules 138-140 record | 9 (same) | shared | pack 02/03 Rules 138-140 |
| 10 | Rule 5.2 activation assessment | 10 (same) | shared | pack 05 Rule 5.2 |
| 11 | Rules 141-145 record | 11 (same) | shared | pack 03 Rules 141-145 |
| 12 | Rules 146-149 record | 12 (same) | shared | pack 03 Rules 146-149 |
| 13 | Rules 150-163 record | 13 (same) | shared | pack 03 Rules 150-163 |
| 14 | Tool-sequence and diagnostics record (Tool Interlock + Rule 0.10) | (inside Gemini States 0-5 / adapter) | platform-delta | core/platform-vscode.md; core/platform-antigravity.md |
| 15 | Dynamic Task-State Envelope with four computed lines | (Dynamic Empirical Heartbeat Envelope, Gemini adapter) | platform-delta | core/platform-vscode.md; core/platform-antigravity.md |
| 16 | Artefact-set reconciliation | 14 (same) | shared | core/output-contract.md; core/protocol.md |
| 17 | Exact phrase `Task completion gate: Rule 5.1 executed.` | 15 (same) | shared | core/exact-phrases.json |

Preserved stronger items: the Copilot-only tool-sequence/diagnostics record and Dynamic Task-State Envelope are retained in the Copilot adapter (and the Gemini adapter retains its own Dynamic Empirical Heartbeat Envelope and Tool Interlock States 0-5), so no check is dropped from either edition. Shared items appear once in the shared output contract; platform deltas remain in adapters.
