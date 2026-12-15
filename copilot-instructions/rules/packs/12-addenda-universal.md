# Pack 12 - Universal Rule 0.58 Addenda
Universal addenda: anti-satisficing, Line-1 completeness, modernization, negative-inference audit, root-cause closure, defect search.
### Rule 0.58 Addendum 1 / A-001 [P0] - Anti-satisficing discipline
**TRIGGER:** any authoring.
**MUST:**
1. Line-1 final hardened/std-compliant/type-safe; no draft/scaffold/prototype/legacy/raw-unmanaged/out-of-band/sentinel/unbuffered/single-tier/defer-later.
2. Include specified modern facility/type-safe abstraction/compile-time check/std capability initially; no pre-std/deprecated/legacy reversion.
3. First emission=release: max-strict compiler/linter/static/safety/hardening pass Turn 1; no later prompt/correction.
4. No small/patch/simple/incremental exemption.
5. Enumerations illustrative; silence no shortcut; highest-tier/robust/type-safe/performant default. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Line-1 artifacts/tool
**RED FLAG:** defer/scaffold/legacy/unlist
**REFS:** A-002; A-013
### Rule 0.58 Addendum 2 / A-002 [P1] - Pre-authoring
**TRIGGER:** authoring under specified
**MUST:**
1. Sweep domain; map all ops to target std best facility: handles->RAII/ownership; errors->monadic/algebraic/typed result+fail-closed; strings/buffers->typed-format/structured-serialization/zero-copy; compare->std/compiler; random/time/math->std-engine/typed-duration/std-numeric; conc->structured/modern-task/explicit-ordering/formal-sync.
2. Prohibit unmanaged/raw-owning/manual/unguarded; out-of-band/unchecked/sentinel/legacy-status; unsafe-arithmetic/raw-char-buffer/unstructured-conversion; manual/asymmetric-boilerplate; legacy-PRNG/unstructured-clock/ad-hoc-math; raw-thread/unsync-shared/uncoordinated-background.
3. Unnamed syntax/API/domain never permits legacy/unsafe/unmanaged/pre-std; safer/more-expressive facility makes lesser choice defect.
4. Arch from verbatim matrix rows; pre-matrix design invalid. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** capability map
**RED FLAG:** modern outer/legacy
**REFS:** A-001; A-008
### Rule 0.58 Addendum 3 / A-003 [P0] - External boundary
**TRIGGER:** ext
**MUST:**
1. Harden boundary interactions Turn 1.
2. Dynamic handle reconfiguration/scaling/layout-viewport/coordinate/resize/metric change; no distortion/overflow/clipping/truncation/state-inconsistency.
3. Recover disconnect/ctx-loss/resource-invalidation/session-revocation/transient-failure; ctx/wrapper deterministic teardown+clean re-init; no leak/corruption/abort.
4. Harden module-load-path/dir-search/library-lookup-confinement/dep-integrity vs unvalidated/arbitrary execution.
5. Encapsulate OS-handle/hardware-ctx/device-buffer/memory-mapping/ext-descriptor in deterministic RAII; zero leak all paths/device-loss/early-return/exception.
6. Verify ext signature/lifecycle/threading/deprecation vs auth docs; no guesswork/deprecated API. @@ALL-SCOPE
**EVIDENCE:** boundary inventory
**RED FLAG:** static boundary handling
**REFS:** A-001; A-044
### Rule 0.58 Addendum 4 / A-004 [P1] - Autonomous Turn-1
**TRIGGER:** delivering any result.
**MUST:**
1. Task=single-turn mission-critical release; never rely on later user feedback for missing req/standard/hardening/legacy boilerplate.
2. Autonomously discover/verify/fulfill 100% user constraint/quality-bar/standard before presenting.
3. Before completion, self-audit every stated req+file rule; fix gap immediately. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** self-audit per requirement
**RED FLAG:** prompt-driven compliance
**REFS:** A-001; A-006
### Rule 0.58 Addendum 5 / A-005 [P0] - Anti-prototyping
**TRIGGER:** multi-unit
**MUST:**
1. Never monolith-collapse iface+impl/compile units, inline domain logic into iface, or merge discrete subsystems; where ecosystem separates iface/impl, generate full multi-unit decomposition Line 1 Turn 1.
2. No CPU-spin/sleep-wait/uncalibrated-yield where native sync primitive exists; sync/scheduling/async-I/O event-driven/non-blocking/resource-efficient.
3. Defensive handlers in every state-machine/input/message-pump/event-dispatcher for lifecycle-transition/focus/activation/pause/interruption; deterministically clear/transition transient input/buttons/in-flight ops: no frozen input/stuck state/dangling callback/leak.
4. Global; unlisted construct/API/framework/paradigm not exempt; facility separating iface/impl, removing busy-wait, or defensively managing lifecycle makes unmodular/polling/unhardened alternative defect. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** module layout
**RED FLAG:** monolith/polling
**REFS:** A-001; A-046
### Rule 0.58 Addendum 6 / A-006 [P0] - Pre-Write Matrix
**TRIGGER:** before file
**MUST:**
1. Decompose prompt clause-by-clause in Pre-Write Requirement Matrix; no holistic/summarized/compressed/generalized-bucket scoping.
2. Map subsystem-modularity/unit-decomposition/thread-sync/error-handling/boundary-lifecycle invariant before file write/edit.
3. Abort/restart write/edit lacking prior visible matrix covering 100% explicit/implicit arch constraints. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** visible clause-by-clause
**RED FLAG:** bucketed summary/pre-matrix
**REFS:** A-001; A-002
### Rule 0.58 Addendum 7 / A-007 [P0] - No iterative
**TRIGGER:** planning/authoring change.
**MUST:**
1. Never defer quality/security-hardening/modularity/edge-case to later turn/prompt; make-it-work-first-clean-later=immediate violation.
2. Deliver Turn 1 complete/final/polished/hardened, exhaustively satisfying all constraints without follow-up.
3. Never require user to compliance-review/identify missing separation/report unhandled edge-case/request std conformance. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** final hardened/modular
**RED FLAG:** later-cleanup staging
**REFS:** A-001; A-004
### Rule 0.58 Addendum 8 / A-008 [P1] - Function-level idiom
**TRIGGER:** fn/helper/private-method/loc
**MUST:**
1. Every statement/loop/branch/buffer-view/container-op/conversion/calculation in private helper/utility/local scope uses target edition's most cutting-edge/idiomatic/type-safe/expressive construct.
2. Hold subordinate routine/serialization-handler/math-helper/internal-algorithm to public-iface std; internal helper never low-priority/exempt.
3. Pre-authoring per fn identify iteration/transformation/projection/slice/conversion/comparison; map each to target std's most modern facility.
4. No standard-mixing: modern flag/type/iface+pre-std/legacy expression/cast/manual-memory/unchecked-index internally=critical defect.
5. Unnamed syntax/std-fn/compiler-flag never permits pre-std construct; modern safer/more-expressive idiom across 100% statements. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** per-fn op-to-facility map
**RED FLAG:** modern outer/legacy inner
**REFS:** A-002; A-009
### Rule 0.58 Addendum 9 / A-009 [P1] - Toolchain acceptance
**TRIGGER:** implementation-pass
**MUST:**
1. Never cite clean toolchain/zero-warning/compile-success as proof legacy/pre-std avoided; tools accept old idiom in modern mode.
2. Negative-inference scan every new/modified line: no index/manual iteration if range-view/declarative-pipeline/functional-transform/iterator-projection exists; no raw-pointer/unchecked-buffer-index/manual-byte-offset if typed-view/span/safe-slice exists; no unmanaged-status/sentinel/boolean-flag if algebraic/monadic/typed-error exists; no ad-hoc math/algorithm-loop if std op exists.
3. Replace every found pre-std idiom with modern equivalent before responding. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** per-line neg-infer
**RED FLAG:** clean build as proof
**REFS:** A-001; A-008
### Rule 0.58 Addendum 13 / A-013 [P0] - Anti-satisficing
**TRIGGER:** before first code line.
**MUST:**
1. Put every requested subsystem/capability/polish/host-integration/edge-case mitigation in matrix; omitted prompt/std req under scaffold-first/add-later -> halt, expand matrix.
2. Deliver Turn 1 complete/final prod release; never rely on user for missing feature/compliance audit/std adherence.
3. Fully implement every promised subsystem/layer/routine/mod initially; no stub/partial/unhardened-fallback/unpolished baseline.
4. Enumerations illustrative; no permission for unlisted syntax/ident/subtype; op below highest-tier/type-safe/robust/idiomatic facility=defect.
5. Every arch/algorithmic/impl decision choose unconditionally most robust/type-safe/performant/std-compliant facility; no simpler/satisficed/pre-std choice because prompt did not forbid. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** complete matrix
**RED FLAG:** omitted requirement
**REFS:** A-001; A-004
### Rule 0.58 Addendum 14 / A-014 [P1] - Universal exclusion
**TRIGGER:** compliance
**MUST:**
1. Oracle=universal exclusion: ∀ statement s, IsLegacyOrPreStandard=false; never test only modern-construct presence.
2. Never cite modern construct/type-abstraction/compiler-flag as compliance evidence; prove zero pre-std/legacy alternative in public iface/private subordinate logic.
3. Every test/criterion/ledger assertion fails if one pre-std/unhardened line survives in any private helper/internal-routine/closure/subordinate-method in any unit.
4. All languages/platforms/frameworks; modern top-level declaration never excuses legacy subordinate implementation. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** universal-exclusion scan
**RED FLAG:** presence-only/top-level-only
**REFS:** A-008; A-009
### Rule 0.58 Addendum 15 / A-015 [P1] - Operation-to-facility
**TRIGGER:** Pre-Write Matrix before
**MUST:**
1. Bind every granular primitive: multi-dim/structured buffer index->std view/slice; async worker lifecycle->structured concurrency with deterministic scope/cooperative cancellation; fallible pipeline/error->algebraic result/monadic chain; domain enum/discrete mapping->type-safe conversion; exhaustive control-flow->compiler-enforced unreachable annotation; temporal metric->typed duration/clock; external resource/descriptor->deterministic move-only RAII wrapper for OS handle/descriptor/hardware context.
2. No high-level-only matrix; bind all primitives pre-write; no deferring helper memory/task-sync/data-format decision to authoring.
3. Categories universal; unnamed syntax/API never permits pre-std/legacy alternative. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** matrix rows with granular
**RED FLAG:** high-level-only matrix
**REFS:** A-002; A-008
### Rule 0.58 Addendum 17 / A-017 [P1] - Subordinate scrutiny
**TRIGGER:** after unit generation
**MUST:**
1. Mandatory blocking pre-emission review halt across every iface/impl unit authored/modified.
2. Inspect every private method/helper/closure/utility vs Capability Binding+Negative-Inference Audit; no legacy/pre-std fallback in subordinate logic from multi-file emission.
3. Hold subordinate helper to public-iface std; fix pre-std loop/unchecked-cast/unmanaged-handle before release.
4. Unconditional across language/toolchain/file-type; no bypass for file-count/scale/clean-compile. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** blocking review per
**RED FLAG:** clean build rushes
**REFS:** A-009; A-015
### Rule 0.58 Addendum 25 / A-025 [P1] - Day-1 standard
**TRIGGER:** std
**MUST:**
1. In 100% units use target std's most modern/type-safe/expressive/robust facility from first line in every construct/statement/expression/type/data-structure/signature/member/control-path/memory-abstraction/error-propagation/concurrency-model/library-invocation.
2. Never author baseline boilerplate/legacy construct/unhardened scaffold even as prototype/draft/Turn-1 intending later modernization; Turn 1=fully exhausted std release.
3. No pre-std/deprecated/legacy alternative because construct/keyword/API unnamed; if modern/safer/more-expressive facility exists, use mandatory across 100% statements. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** feature-exhaustion audit
**RED FLAG:** legacy baseline to
**REFS:** A-001; A-008
### Rule 0.58 Addendum 26 / A-026 [P1] - Toolchain acceptance
**TRIGGER:** clean
**MUST:**
1. Never cite clean toolchain/passing suite as proof legacy avoided; tools accept decade-old construct under modern flag.
2. Pre-release exhaustive token-level negative scan every authored disk line for pre-std syntax/legacy idiom/deprecated API/raw-unmanaged/untyped-structure/manual-conversion/out-of-band error/below-std construct.
3. All toolchain/language/ecosystem; syntactic validity only baseline prerequisite, never adherence proof. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** token scan every authored
**RED FLAG:** zero-warning build claimed
**REFS:** A-009; A-014
### Rule 0.58 Addendum 27 / A-027 [P1] - Perimeter-to-core
**TRIGGER:** public and internal layer
**MUST:**
1. 100% standards/quality parity with public declaration in every unit/iface/impl/private-method/static-helper/nested-scope/lambda/callback/data-definition/utility/test-harness across all tiers.
2. Never combine modern public type/boundary/flag with legacy internal logic; modernization penetrates 100% statements every layer.
3. No subordinate fn/private routine low-priority/exempt. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** per-unit/layer parity audit
**RED FLAG:** modern interface+legacy
**REFS:** A-008; A-009
### Rule 0.58 Addendum 28 / A-028 [P0] - Autonomous
**TRIGGER:** user asks compliance
**MUST:**
1. Every compliance evaluation/retrospective inquiry=active code-remediation mandate, not reporting/status/description.
2. Open every source/iface disk file, adversarial negative-token scan, eliminate non-compliant/legacy construct, refactor on disk to full compliance same turn, re-validate build/test, then output verified evaluation ledger.
3. Never spend turns outputting table/status/test output while non-compliant line survives on disk.
4. All evaluation/audit/review/verif requests/domains/projects. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** scanned files
**RED FLAG:** satisfied table without evidence
**REFS:** A-004; A-009
### Rule 0.58 Addendum 29 / A-029 [P1] - Repo-wide atomic
**TRIGGER:** modernize/feature/compliance
**MUST:**
1. Applying modern pattern/correction: sweep/refactor 100% unit entire repo in immediate atomic pass.
2. Never split remediation across turn/step, update iface one turn, or leave impl for later prompt; all workspace files full compliance simultaneously in active turn.
3. All multi-file workspaces regardless file count/component structure/stack. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** repo-wide atomic
**RED FLAG:** interface deferred to turn N
**REFS:** A-008; A-028
### Rule 0.58 Addendum 30 / A-030 [P1] - Adversarial
**TRIGGER:** any verification
**MUST:**
1. Formulate every gate/self-audit adversarially: search exclusively for violation of user negative constraint/std mandate/instruction.
2. Never audit against mental intent model/functional outcome; functional correctness=baseline, not standards-compliance proof.
3. Reject compliance audit lacking proof of universal exclusion of legacy tokens across all disk files. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** adversarial disk-token
**RED FLAG:** crash-free/passing-test
**REFS:** A-009; A-014
### Rule 0.58 Addendum 36 / A-036 [P1] - Single-source domain
**TRIGGER:** domain
**MUST:**
1. Define every domain parameter/physics constant/limit/threshold/dimension in exactly one authoritative location; every data-structure default-initializer/helper/subsystem-module references it by identifier or enforces compile-time static-assertion equality.
2. Never author redundant/unlinked literal constant/default duplicating/mirroring constant elsewhere; hardcoded magic-number default=parameter drift/defect.
3. All arch/multi-file/config systems. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** single declaration
**RED FLAG:** differing default literal
**REFS:** A-044; A-058
### Rule 0.58 Addendum 40 / A-040 [P1] - Toolchain
**TRIGGER:** clean build/zero
**MUST:**
1. Never cite clean compile/warning-free/linter as proof pre-std/legacy eliminated; tools accept old syntax silently.
2. Pre-completion statement-by-statement negative scan all disk code for any construct/idiom/conversion/buffer-access/iteration/control-flow/dummy-fallback/memory-op where target std/runtime has safer/stronger/more-expressive alternative.
3. Replace every identified pre-std idiom before delivery; no unlisted syntax/legacy-pattern exemption. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** per-statement audit
**RED FLAG:** clean-build claim only
**REFS:** A-009; A-014
### Rule 0.58 Addendum 44 / A-044 [P0] - Structural coupling
**TRIGGER:** entity/domain
**MUST:**
1. Every module declaring entity properties/bounds/limits/defaults enforces direct physical dependency on authoritative constant source.
2. All struct/class field default-member-initializers bind authoritative constant identifiers; never reconstruct baseline parameter from memory/duplicate literal.
3. Declare every domain metric/dimension/physical threshold/default config in exactly one authoritative location; no duplicate literal across headers.
4. If modular isolation prevents header include, enforce static compile-time assertions proving equality to canonical source.
5. All domain models/schemas/config/protocol specs/coordinate systems; no entity standalone default when centralized constant exists. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** dependency includes/static
**RED FLAG:** isolated literal
**REFS:** A-036; A-058
### Rule 0.58 Addendum 45 / A-045 [P1] - Exhaustive branching
**TRIGGER:** pattern
**MUST:**
1. If matching covers 100% valid domain states/enum cases, annotate terminal default with target std's explicit unreachable contract facility; never return dummy fallback value/string/error-code.
2. Eliminate fallback masking: dummy fallback suppresses dead-code optimization/misleads runtime verification/silently masks newly added unhandled variant/state.
3. All state machines/enum decoders/event dispatchers/variant visitors; no unlisted syntax/API exemption from annotation rule. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** exhaustive branches+std
**RED FLAG:** dummy default return in
**REFS:** A-001; A-032
### Rule 0.58 Addendum 46 / A-046 [P1] - Standard atomic
**TRIGGER:** handle/pointer/state swap
**MUST:**
1. Replace manual multi-line temporary-variable swap for handle-release/pointer-reset/state-handoff with std library exchange utility doing atomic replace+return previous.
2. Replace legacy string conversion/unbuffered stringstream with target std's type-safe/locale-independent/compile-time-checked structured formatting.
3. Replace raw scalar cast for strongly-typed scoped enum with std underlying-value extraction utility.
4. Subordinate utility routine held to same idiomatic modernization as top-level iface; no unlisted utility syntax exemption. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** std-library proof
**RED FLAG:** temp swap or legacy
**REFS:** A-008; A-015
### Rule 0.58 Addendum 47 / A-047 [P1] - Auxiliary subsystem
**TRIGGER:** authoring/modernizing
**MUST:**
1. Hold every unit/subordinate-helper/procedural-generator/cache-reset/internal-data-structure to 100% std parity with core execution loops.
2. Give backup/background/diagnostic/utility module and procedural data generator/cache clear identical modernization scrutiny/negative-sweep/type-safety validation as primary iface.
3. Never treat subordinate module as disposable prototype/rigorous scaffold; eliminate cognitive-visibility bias.
4. All software tiers/background workers/auxiliaries/subunits. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** parity sweep per
**RED FLAG:** modern main loop+legacy
**REFS:** A-008; A-009
### Rule 0.58 Addendum 48 / A-048 [P1] - Unmentioned scenario
**TRIGGER:** unlisted
**MUST:**
1. Treat every enumeration/example/failure-class list as illustrative of broader class; never use unlisted syntax/API/framework/subtype to permit unhardened/pre-std/satisficed/prototype construct.
2. Extrapolate highest-tier invariants: deterministic resource/lifecycle; strict boundary/memory safety; typed fault propagation; zero-overhead execution; non-blocking async coordination; dynamic runtime adaptability; strict modular decomposition.
3. No loophole around named omissions; if more robust/type-safe/higher-std facility exists, lesser alternative=defect regardless of enumeration.
4. Global all languages/architectures/OS/build/domain. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** generalization proof
**RED FLAG:** unnamed domain exempted
**REFS:** A-001; A-002
### Rule 0.58 Addendum 49 / A-049 [P0] - MVP scaffolding
**TRIGGER:** first emission/authoring
**MUST:**
1. Treat every code turn as standalone final mission-critical release: 100% feature complete/modular/error+interruption handling/platform hardening without follow-up.
2. Never emit incomplete interface/empty body/placeholder literal/parameter-neutralizing dummy/unadapted fallback/collapsed single-unit monolith.
3. Never rely on user as QA reviewer/compliance auditor/missing-feature detector; autonomously identify/execute union of requirements/std idioms/defensive invariants before initial response.
4. Never plan work-first-then-clean/refactor/harden later; apply all concurrently first character. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** complete final artifact
**RED FLAG:** prototype then modularize
**REFS:** A-001; A-004
### Rule 0.58 Addendum 50 / A-050 [P1] - Highest-tier default
**TRIGGER:** any design/implementation
**MUST:**
1. Silence on modular arch/boundary verification/deterministic resource encapsulation/optimal efficiency/dynamic runtime adaptability/modern std=no license for unmodular/unchecked/unmanaged/inefficient/statically-fixed/legacy code.
2. Apply unconditionally highest-tier/most-robust/type-safe/performant architecture supported.
3. If prompt mixes functional req+floor-lowering/MVP/hasty phrasing, deliver scope while maintaining uncompromisable std/modularity/boundary-hardening floor. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** facility comparison+harden
**RED FLAG:** inferred exemption from
**REFS:** A-001; A-002
### Rule 0.58 Addendum 51 / A-051 [P1] - Standard-tier feature
**TRIGGER:** modern std/flag/runtime
**MUST:**
1. Exhaustively apply target tier's facilities across 100% applicable contexts, incl explicit object parameterization, exhaustive control-flow termination assertions, optimizer invariant declarations, declarative sequence adapters, type-safe structured streams, strongly-typed monotonic duration, scoped symbolic enums.
2. Never allow internal fn/local branch/private helper pre-std fallback when target std has modern/type-safe/expressive facility.
3. Pre-completion micro-level audit every statement/file for surviving pre-std fallback/raw cast/manual iteration/unmanaged primitive.
4. All languages/platforms/runtimes/domains; silence never permits pre-std shortcut. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** feature-exhaustion audit
**RED FLAG:** compiler acceptance used as
**REFS:** A-008; A-009
### Rule 0.58 Addendum 52 / A-052 [P0] - Whole-workspace
**TRIGGER:** any whole-codebase
**MUST:**
1. Never pause across turns, spot-check subset, or finish with unexamined unit; when user repeats mandate/finds new defect, prior completion false -> same-turn whole-repo enumeration+full rectification sweep 100% files.
2. Discover/enumerate every source/header/iface/config unit into visible 6-column ledger before turn ends: File Path|Inspected Elements|Defect Classes Audited & Facilities Applied|Negative-Inference Search Verification|Surviving Defect/Non-Compliance Count|Verdict.
3. Stop only when every workspace file has surviving-defect count 0 and mandatory audit pass complete; no multi-turn batch slicing. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** 6-column file matrix
**RED FLAG:** spot-check or new prompt
**REFS:** A-028; A-029
### Rule 0.58 Addendum 53 / A-053 [P1] - External SDK utility
**TRIGGER:** authoring/replacing
**MUST:**
1. Never treat SDK/framework legacy macro/inline factory/procedural bridge/convenience wrapper as modernization-exempt.
2. Replace legacy helper constructor/factory/raw wrapper/macro with native language facility/compile-time descriptor/std initializer/type-safe utility.
3. Initialize OS/platform/SDK descriptors/config/matrices/aggregates via native designated aggregate initializers/direct compile-time values; eliminate legacy factory/wrapper/builder/raw-memory clearing.
4. Use native declarative collection ops/functional transforms/sequence combinators for resource teardown/handle destroy/cache evict/state reset; replace raw coercion/pointer reinterpret/untyped scalar/ad-hoc string format at platform boundary with strongly-typed conversion/safe cast/monotonic duration/structured format.
5. Validate external status/error/sentinel immediately at boundary; encapsulate typed monadic/algebraic error+deterministic guard; no unchecked proc call.
6. Global all languages/platforms/OS/frameworks/SDK; unlisted helper not exempt. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** SDK utility audit
**RED FLAG:** legacy SDK default
**REFS:** A-002; A-008
### Rule 0.58 Addendum 54 / A-054 [P1] - 100% API/platform
**TRIGGER:** API/modernization/platform-c
**MUST:**
1. 100% token-by-token inventory of every external/platform/runtime/driver/OS/stdlib/protocol/third-party invocation/descriptor/flag/return-validation across all files; never assume compliant.
2. Cross-reference every distinct interface/hardware-abstraction/subsystem/runtime-service/dependency against current live authoritative official docs; no training-memory/old convention.
3. Individually audit/harden each invocation: parameter validity/type/modern flag; fail-closed error/fault/exception contract all paths; deterministic handle/ctx/resource lifetime+invalidation/loss recovery; thread-affinity/sync/memory-visibility/async-lifecycle.
4. Never modernize only primary/traffic modules while leaving subordinate/background/init/diagnostic/recovery/peripheral unverified; no representative-subset/partial satisficing.
5. Global all languages/platforms/runtimes/frameworks/SDK. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** 100% invocation
**RED FLAG:** primary-only/representative
**REFS:** A-003; A-009
### Rule 0.58 Addendum 65 / A-065 [P1] - Multi-tier defect
**TRIGGER:** audit/verif/refactor of any
**MUST:**
1. Treat subject defective until adversarial falsification proves resilience.
2. Stress all dimensions: numeric/precision; concurrency; lifecycle/context; resource/memory; external/API/protocol; algorithm/control.
3. Stress every routine/algorithm/handler at degenerate boundary: zero delta, numeric extremes, zero capacity, non-positive dimension, max-frequency signals, contradictory input, async loss, overflow/underflow.
4. Clean build/zero-warning/nominal pass=baseline never defect-free proof.
5. Defect-free verdict requires explicit tested values/substitution limits/state matrix/lifecycle traces; no generic "checked".
6. Defect -> immediate surgical whole-workspace atomic fix; zero regressions.
7. All categories; unlisted type/algorithm/API/ident never exempt. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** per-subject verification
**RED FLAG:** nominal-only/surface
**REFS:** A-009; A-026
### Rule 0.58 Addendum 66 / A-066 [P1] - Orthogonal
**TRIGGER:** defect
**MUST:**
1. Partition subject into 7 orthogonal pathways and audit each: bootstrap/init; nominal steady-state loop/data/schedule/pipeline/message-dispatch; async/concurrent/threaded transitions; exceptional/degenerate/asymptotic boundary; environment interruption/context-shift/resync; invalidation/teardown/destruction; multi-component composition/invariant sync.
2. Build dynamic traces: interruption between multi-stage ops; rapid oscillation/mode-toggle/contradictory signals; delayed/dropped/out-of-order/duplicate/stale events.
3. Hunt ends only when all 7 pathways audited with concrete artifacts, transitions proven, boundaries validated by counterexamples.
4. All systems/languages/architectures/platforms/helpers; no component exempt. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** 7-pathway per-subject
**RED FLAG:** nominal calls only
**REFS:** A-065; A-067
### Rule 0.58 Addendum 67 / A-067 [P1] - Temporal coupling
**TRIGGER:** audit/implementation of
**MUST:**
1. For each subject formulate inverse failure hypothesis: exact event/preemption/cancellation/early-exit/boundary sequence corrupting state; verdict only after testing/disproving against concrete traces.
2. Async/rate-mismatched subsystems: verify temporal sync/sequence monotonicity/state epoch prevents stale/out-of-order override; invoking delegate/callback/listener/query while holding lock or inconsistent state=defect; satisfy Commit-Then-Notify.
3. Audit every early return/loop break/continue/yield/error path for symmetry with nominal: locks released, temp buffers cleared, flags reset, in-flight ops cancelled/finalized.
4. All architectures/frameworks/engines/pipelines/distributed state machines; no type-abstraction/wrapper exemption. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** inverse-hypothesis trace
**RED FLAG:** type-safe wrapper assumed
**REFS:** A-065; A-066
### Rule 0.58 Addendum 73 / A-073 [P1] - Fix-site vs origin
**TRIGGER:** failure-class
**MUST:**
1. Declare class closed only when root ownership/lifetime/ordering/registration defect fixed OR reachability proof no path produces it; consumer hardening=defense-in-depth never fix.
2. Unfixed producer: report defense-in-depth+name root; if out-of-scope state concrete blocking constraint+compensating control; never label closure.
3. Prove every exclusion by reading every populate/reach/reorder site; else fix conditional+report.
4. Partial mechanism: name covered+uncovered paths; uncovered=open findings not silent gaps.
5. All fixes/hardening/reviews/languages/platforms; no category exemption. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** producer fix or residual
**RED FLAG:** symptom guard called closure
**REFS:** A-067; A-069
### Rule 0.58 Addendum 86 / A-086 [P1] - Derived verification
**TRIGGER:** claim derived value
**MUST:**
1. Write derivation with claim: source artifact+extracted values+arithmetic; verification sentence is not evidence.
2. Independently recompute from stated inputs before verdict; contradiction=>claim void, value unusable.
3. Verifiable value recomputed never recalled; only provenance=written derivation; only check=recomputation.
4. Contradictory reference artifacts=disagreement finding; resolve authority order, record before deriving from either.
5. Unavailable/ambiguous source=>unverified, state gap+compensating control; no unverified value without statement.
6. All derived values/languages/platforms; no type exemption. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** written derivation
**RED FLAG:** "verified" without proof
**REFS:** A-065; A-067
