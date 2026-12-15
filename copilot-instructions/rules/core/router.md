# Router and Progressive Loading (Shared Tier 0)

## Tiers
- **T0 core:** generated file (always loaded): `copilot-instructions/rules/core/{protocol,universal-kernel,router,output-contract,platform-*}.md`, `exact-phrases.json`.
- **T1 edit kernel:** `01-edit-and-verification`, `04-guards-refusals-exits`, `11-failure-catalogue`, `12-addenda-universal`, plus matching T3 domain packs (`06`-`10`); pre-action for any code/config/data/instruction edit.
- **T2 deep verification:** `02-evidence-and-epistemics`, `03-change-set-audit`; upfront for review/bug hunt/audit/complex work; always before completion/regression gate.
- **T3 specialist/domain:** `00-instruction-maintenance` (canonical core protocol/axiom records), `05-security-and-integrity`, `06-systems-memory-abi-binary`, `07-concurrency-async-lifecycle`, `08-pipelines-state-numerics`, `09-web-ui-client`, `10-general-swe-modernization`.
Tier membership in `copilot-instructions/rules/manifest.json`; if ANY row matches, reading that pack is mandatory. Routing many-to-many; ownership one-to-one.

## Routing table (all matching rows apply)
<!-- PACK_TRIGGER_INDEX -->

## Loading protocol
1. Classify type/mode/cluster/signals (file type, API/symbol, construct, user phrase); record them.
2. Resolve via this table or `python copilot-instructions/tools/load_rules.py --task "<text>" --tags <tags>`; follow manifest `requires`/`see_also`.
3. Read selected packs fully; record `PackReads` as `pack-id@ruleset-version (path=..., lines=..., anchor="<heading>")` (hash only if returned)+`PackTriggers`. Reuse a full read only while path/line count/fingerprint shown.
4. Re-route on domain crossings; load the new pack before acting on it.
5. Ambiguous scope: T1+`10-general-swe-modernization`, inspect touched artifacts, then matching domain packs. Full audit: T1+all applicable packs explicitly, never default. Exhaustive enumeration: query `copilot-instructions/rules/INDEX.md`/`copilot-instructions/rules/manifest.json`.
6. Completion check: compare manifest vs PackTriggers; missing triggered pack invalidates; unloadable pack reported with exact error, never claimed covered.
7. Core pointers never substitute for reading the pack.

## Clusters (R-0.10.6)
C1 Systems/ABI -> 06; C2 Concurrency/Async -> 07; C3 State/Pipelines/Numerics -> 08; C4 Web/UI/Client -> 09; C5 General SWE/Defects -> 01/04/10; C6 Research/Advisory -> 02/04 (co-bound on external claims). Clusters direct attention; never narrow a triggered rule.
