# Agent State Ledger
<!-- Copy this template to the workspace root as .agent-state.md and specialize it before the first project edit. Keep it compact; preserve section headings and tags. -->

## 1. Immutable Context Fences
[CONTEXT_FENCE_START]
*   **Workspace Identifier:** [Insert project identity]
*   **Session Origin Anchor:** [Insert high-level objective and constraints]
*   **Environmental Parameters:** [Insert runtimes, toolchains, versions]
*   **Strict Operational Rules:**
    1.  [Insert concrete operational rule derived from this repository]
*   **Boundary Assets:**
    *   Primary Target: [Insert primary entry or orchestration file]
    *   Configuration Target: [Insert primary configuration or schema file]
[CONTEXT_FENCE_END]

## 2. Atomic Transaction Tracker
[TRANSACTION_TRACKER_START]
<!-- Valid states: [x] committed | [~] active | [ ] unstarted -->
*   [x] State 1: [Insert completed baseline milestone]
*   [~] State 2: CURRENT TRANSACTION - [Insert active atomic change]
*   [ ] State 3: [Insert next transaction]
[TRANSACTION_TRACKER_END]

## 3. Active Run, Continuity and Rescue Cache
[RESCUE_BLOCK_START]
*   **Run ID:** [Insert unique run id, e.g. 20261215-184500]
*   **Run Objective:** [Insert one-line outcome for this task]
*   **Tracking Anchor:** [Insert branch, commit, working-tree note; baselines are live disk copies]
*   **Context Boundary Status:** [Insert NONE | DETECTED | RECOVERED timestamp]
[RESCUE_BLOCK_END]

## 4. Run Notes and Checkpoint Log
[RUN_NOTES_START]
- [Insert YYYY-MM-DDTHH:MM observation] -> [Insert decision] -> [Insert verification] -> [Insert next action]
[RUN_NOTES_END]

## 5. Registered Targets and Run Baselines
[WORKSPACE_DIFF_START]
<!-- Register every target before its first mutation; baseline existing files at `.agent-backup/<run-id>/<relative path>` and use `[NEW_FILE_CREATION]` for new targets; valid states: PENDING_VERIFICATION | VERIFIED_INTEGRAL | ROLLED_BACK_SAFE | MUTATION_INTERRUPTED -->
*   `[Insert relative/path]`
    *   **Intended Target State:** [Insert created | modified | deleted - expected post-mutation state]
    *   **Physical Verification State:** PENDING_VERIFICATION
    *   **Run Baseline:** [Insert baseline path or NEW_FILE_CREATION]
[WORKSPACE_DIFF_END]

## 6. Self-Diff Review and Handoff
[DIFF_REVIEW_START]
*   **Files Changed This Run:** None
*   **Diff Review Summary:** [Insert review of the actual diff against run baselines or full new files]
*   **Verification Performed:** [Insert commands and pass/fail results]
*   **Uncommitted State:** [Insert summary and baseline location]
*   **Known Risks / Follow-ups:** None
*   **Next Authorized Action:** [Insert next mutation or handoff complete]
[DIFF_REVIEW_END]
