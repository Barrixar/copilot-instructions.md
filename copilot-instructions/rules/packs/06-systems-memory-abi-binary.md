# Pack 06 - Systems, Memory, ABI and Binary (T3)

Purpose: memory safety, ABI/platform width, build/binary constants, raw-memory/foreign scans, native boundaries. Trigger on untrusted metadata, ABI calls, generated artifacts, binary patching, cross-toolchain layout, native lifecycle.

### Rule 26 / R-26 [P0] - Tampered-metadata fault isolation

**TRIGGER:** Untrusted metadata (counts/offsets/sizes/lengths/indices/derived addresses); indexed reads `base + index*stride` over validated-base region.
**MUST:**
1. Bounds-check every derived access vs live region limits (not hardcoded/assumed); cap hostile counts pre-use.
2. Fault-isolate (SEH/equiv) -> controlled failure, never unhandled; OOB read never feeds downstream.
3. Validate every index position pre-read, not only table base.
4. R-77 membership (live base/extent, wrap-safe arithmetic, revalidate after relocation/resize); 2A.3 fixed bounds.
**EVIDENCE:** Per-access/index bounds+isolation, live limits, count cap.
**RED FLAG:** Out-of-region count/offset; unhandled fault; OOB feed; positions unvalidated.
**REFS:** R-77; R-27; R-71

### Rule 27 / R-27 [P0] - Platform-width and definedness

**TRIGGER:** Width/alignment/ABI-dependent correctness; width-sensitive ops (shifts >= operand width, truncation, sign-dependent).
**MUST:**
1. Explicit width/alignment/ABI dependency; compile-time size/width check.
2. Width-sensitive warnings are errors; definedness warning = defect not style.
3. R-2 pre-write toolchain check (EH/inlining/calling-convention conflicts).
**EVIDENCE:** Width check, warning-as-error, corrected op.
**RED FLAG:** Ignored warning; wrong only on another platform.
**REFS:** A-055; R-53; R-2

### Rule 41 / R-41 [P0] - Build-value fixpoint and consumer verification

**TRIGGER:** Build bakes derived values (size/offset/hash/address/id/derived), confirmed from build config/generators; task touches build-consumed code/data/config, builds outputs, or cites checker. Else none.
**MUST:**
1. Fixpoint: after nominal order rebuild each cycle side again (or regenerate vs outputs; rebuild changed-embedded sides) until no pass changes an embedded value; self-derived = one-side cycle.
2. Compare rebuilt embedded values pass-to-pass; zero exits != evidence; wrong-side stop ships earlier producer state.
3. Consumer-layer verify (values compiled into shipped output): name every consumer site; checker expected source = bytes consumer compiled; intermediate check certifies generator only.
4. No consumer-layer checker: compare shipped outputs (embedded value vs other output final bytes; self-derived excludes value-storing field, R-17 addendum).
5. Report build order, output/generated-artifact mtimes, proof baked values match producer final state; older output = finding.
6. Cited checker: exact runtime-consumed value; same artifact runtime reads; broken-state construction (producer after consumer, changed baked value) confirmed reported; passing broken pair = false oracle, uncitable, pair unverified.
**EVIDENCE:** Pass-to-pass values, consumer-layer compare, broken-state failure, order/mtimes.
**RED FLAG:** Built once; last-built side describes earlier producer; intermediate-only checker; older output.
**REFS:** A-096; A-087; R-17; R-32

### Rule 49 / R-49 [P0] - Fail-closed pre-submission resource tracking

**TRIGGER:** Handing raw pointers/descriptors/native handles to external subsystems, async contexts, or worker queues.
**MUST:**
1. Register owning wrapper/tracking record in persistent structures *before* dispatch/submission.
2. Shared registration thread-safe vs async completion callbacks.
3. Submission failure after successful registration -> immediate deterministic rollback (release/unregister/remove) on fail-closed path.
4. Throwing/failing allocation or insertion before handle submission in fail-closed non-throwing handlers; failure never leaves pointer in external driver while host object destroyed.
5. Never submit raw pointer/descriptor intending to track ownership afterward.
**EVIDENCE:** Registration-before-submission, thread-safe, failure rollback, allocation pre-handoff.
**RED FLAG:** Pointer handed to async OS API then tracked; insertion fails, object destroyed, buffer freed while OS accesses (CWE-416).
**REFS:** A-043; R-48; R-60

### Rule 53 / R-53 [P0] - Cross-compilation and cross-runtime layout ABI invariance

**TRIGGER:** Boundaries between independent compilers/runtimes/microservices/accelerators/FFI.
**MUST:**
1. Identical field names/types/sizes/alignments never imply layout equivalence: matrix majorness/packing/padding/bitfield/vector strides can invert/scramble data.
2. Qualify passed structures both ends: compiler packing directives/flags + source-level layout annotations on receiving runtime; default layout across disparate toolchains = protocol violation.
3. Prove layouts at binary byte-offset level.
4. Zero warnings both sides never proof; @@NO-EXEMPT / @@ALL-SCOPE; no implied packing/transposition.
**EVIDENCE:** Both-end layout qualification; byte-offset proof.
**RED FLAG:** Transposed values from foreign default packing/majorness; zero warnings both sides.
**REFS:** R-27; A-055; A-062

### Rule 54 / R-54 [P1] - Platform atypical post-processing and handle release

**TRIGGER:** OS API boundaries/event sinks/native drivers/message loops consuming OS handles/descriptors/event tokens.
**MUST:**
1. Generic conventions (return 0; ack handled) never presumed to satisfy framework lifecycle for all event types.
2. Trace whether platform API mandates downstream fallback call (e.g., default system procedure) releasing kernel-allocated tracking structures; perform it.
3. @@NO-EXEMPT: blind "handled" on atypical events needing finalization -> silent kernel leaks/subsystem starvation.
**EVIDENCE:** Event-sink trace of fallback call per event type; reclamation.
**RED FLAG:** Return zero without default procedure; OS fails reclaim; queue exhausts.
**REFS:** A-038; R-48; A-037

### Rule 0.58 Addendum 37 / A-037 [P1] - Resource context state restoration

**TRIGGER:** Selecting/modifying/binding external handles/graphics objects/render targets/device contexts into external or persistent context.
**MUST:**
1. Capture original platform-returned handle/baseline on selecting custom object/buffer/state config; restore before releasing/deleting context container.
2. Stateful-context containers restore original state objects in destructors before releasing memory/deleting context handles.
3. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Capture/restore paths; destructor ordering per state.
**RED FLAG:** Custom surface in persistent context; deleted without restoring stock object; handles leak, paint fails.
**REFS:** R-54; A-060

### Rule 0.58 Addendum 38 / A-038 [P1] - Platform baseline structure population

**TRIGGER:** Handling platform/windowing event messages with mutable system config structures, or native APIs/resource loaders.
**MUST:**
1. Invoke default platform message processor first to establish baseline OS metrics/frame boundaries before overriding custom fields.
2. Conform to authoritative docs for namespaces/instance handles/nullability; app instance handle to system-global loader mandating null namespace = defect.
3. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Default-processor-before-overrides ordering; calls vs documented contract.
**RED FLAG:** Min/max overridden without default procedure; uninitialized frame calculation, wrong position.
**REFS:** R-54; A-062; R-31

### Rule 0.58 Addendum 42 / A-042 [P1] - Raw memory copying vs typed spans

**TRIGGER:** Binary serialization, payload packaging, buffer viewing/parsing, synthesis, streaming, payload generation where standard provides spans/views.
**MUST:**
1. Strongly-typed bounds-checked spans + standard range copy algorithms for memory viewing/parsing/header packaging/binary serialization.
2. Type-safe byte views with compile-time literal sizing; no raw unmanaged pointer casts/manual size arithmetic.
3. Wrap raw memory in typed spans on acquisition in synthesis/streaming/payload generators; bounds-check later ops.
4. @@NO-EXEMPT / @@ALL-SCOPE; no legacy unmanaged copy/raw `void*` arithmetic/unchecked byte buffers.
**EVIDENCE:** Span-wrapped buffers; compile-time-sized projections; range copy calls.
**RED FLAG:** Sequential raw byte copies/manual pointer offsets; memory-safety hazards; views bypassed.
**REFS:** R-26; A-010; A-015

### Rule 0.58 Addendum 43 / A-043 [P0] - Async boundary memory ownership and move elimination

**TRIGGER:** Host containers whose buffers async-referenced by platform APIs, OS routines, background threads, or hardware channels.
**MUST:**
1. Async API/kernel/worker borrowing host pointers without isolated heap clone: container explicitly non-movable/non-copyable; move during async access invalidates pointers -> UAF (CWE-416).
2. Buffer addresses pinned/stable: no capacity change/reallocation/pointer mutation while async op in flight.
3. Destructors/reset/clear routines synchronously cancel/drain/flush in-flight async ops before releasing/resetting/reallocating buffers.
4. State resets/suspension/channel silencing/mode shifts cancel/stop active async ops before modifying dependent state.
5. @@NO-EXEMPT / @@ALL-SCOPE; defaulted move on borrowed-memory container = critical defect.
**EVIDENCE:** Deleted move/copy; pinned-buffer proof; sync cancel/drain before release/reset/realloc.
**RED FLAG:** Movable/copyable container; moved/destroyed while background thread reads; intermittent corruption/crashes.
**REFS:** R-49; R-48; A-031; R-60

### Rule 0.58 Addendum 55 / A-055 [P0] - Architecture-width rigor and pointer-width-safe APIs

**TRIGGER:** Platform interface/call/handle/attribute/callback/offset touching addresses/pointer-sized/architecture-dependent types.
**MUST:**
1. Pointer-width-safe architecture-neutral APIs/scalar traits/handle abstractions; eliminate legacy truncated scalar variants regardless of warnings; never accept truncation because attribute fits narrower bits.
2. Address-bearing generic payloads/message params/untyped callbacks: architecture-neutral pointer-sized integer types + safe conversion traits; no narrowing casts/unchecked truncations/raw integer arithmetic on address payloads.
3. Token-level negative-inference audit of every statement for legacy/modern architecture-safe pairs in platform calls/handle accessors/data offsets; modern variant at all call sites.
4. Clean build/zero warnings/execution success = baseline, never proof of width conformance.
5. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Token audit of legacy/modern pairs + modern call sites; pointer-sized address payloads.
**RED FLAG:** Clean strict build but legacy truncated variant where pointer-width-safe API mandated.
**REFS:** R-27; A-042; R-31

### Rule 0.58 Addendum 56 / A-056 [P1] - Interface declaration isolation and type-safe query

**TRIGGER:** Defining interface/contract/public headers; querying/activating/enumerating/instantiating interface pointers/handles/instances across platform/runtime boundaries.
**MUST:**
1. Public headers carry only minimal declarative deps for contract types/signatures; SDK/driver/wrapper headers and implementation deps stay in implementation units/private modules; opaque forward declarations/minimal vocabulary.
2. Explicit declaration-file dependency audit: zero unnecessary external/implementation headers regardless of consumer count.
3. Native compile-time type-safe query macros/template overloads/explicit address accessors; no identifier+untyped pointer pairing, side-effectful implicit operators (implicit release/ambiguous address), or unsafe casts where type-deducing abstractions exist; smart/managed handles use explicit lifetime/address accessors.
4. Legacy docs/tutorials never justify bypassing modern type-safe facilities.
5. Clean build/zero warnings/execution success = baseline, never proof of isolation/type-safe-query conformance.
6. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Declaration-dependency audit; call sites using native type-safe queries/accessors.
**RED FLAG:** Interface header carries SDK headers; or identifier constant + raw pointer instead of type-safe query.
**REFS:** A-055; A-053; R-2

### Rule 0.58 Addendum 58 / A-058 [P1] - Signed coordinate integrity and extended topology ingestion

**TRIGGER:** Spatial positions/offsets/vectors, event coordinates, layout boundaries, event payload unpacking, boundary deserialization.
**MUST:**
1. Preserve signedness in spatial ingestion/topology mapping/coordinate decoding/event unpacking; accommodate negative coordinates below origin.
2. Signed traits/arithmetic or extraction sign-extending packed integer coordinates in event unpacking/serialization parsing/raw extraction; no unsigned bitmasking/shifting.
3. Pipelines/normalization/spatial mappers/event dispatchers support full signed host range without wrap/overflow/truncating negatives to zero/large positives.
4. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Signed extraction/sign-extension; full-range decode/transform.
**RED FLAG:** Packed coordinates unsigned; negatives become large positives; corrupt/jump.
**REFS:** R-27; A-102; A-106

### Rule 0.58 Addendum 59 / A-059 [P1] - Contextual and nearest-topology query resolution

**TRIGGER:** Querying spatial topologies/hardware configs/boundary geometries/target contexts/runtime environments across multi-display/distributed/device-cluster/virtualized layouts.
**MUST:**
1. Resolve queries dynamically against execution unit's/container's/surface's/host node's nearest local context/boundary geometry; no static global/primary/origin-default ids.
2. Preserve placement on occupied local context/device node across state transitions/mode toggles/target updates/topology migrations without crossing topological boundaries.
3. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Query resolves nearest local context; transition/migration preserves local placement.
**RED FLAG:** Primary-target fallback; secondary-context entities relocate to primary on transition.
**REFS:** A-058; A-108; A-106

### Rule 0.58 Addendum 60 / A-060 [P0] - Smart handle out-parameter lifecycle safety

**TRIGGER:** Passing address of encapsulated smart pointer/managed handle/reference-counted wrapper to external out-parameter init/factory/query API.
**MUST:**
1. External API populating managed handle/ref-counted pointer via out-pointer: explicit release-and-acquire accessors decrementing refcount/closing preexisting instance before returning storage address for assignment.
2. Never bypass accessors with raw internal storage addresses on smart handles possibly holding initialized resources (overwrite leak).
3. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Call sites use release-and-acquire accessors before out-pointer acquisition.
**RED FLAG:** Raw internal address to factory query without releasing held instance; pointer overwritten, resource leaked.
**REFS:** A-037; R-49; A-058

### Rule 0.58 Addendum 61 / A-061 [P1] - Canonical platform descriptor evaluation

**TRIGGER:** State transitions/mode toggles/condition evaluations depending on host/OS/device attributes where canonical descriptor/style bitmask/hardware query exists.
**MUST:**
1. Evaluate active state directly from authoritative descriptor/style bitmask/hardware query; no duplicate/auxiliary/shadow mutable state that can drift.
2. External events/OS managers/shell interactions/hardware changes/async callbacks modifying attributes independently of internal toggles -> shadow state desynchronizes = defect.
3. Modification: atomically inspect canonical state at transformation point, apply delta to descriptor, verify result without cached assumptions.
4. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Descriptor-derived evaluation; atomic read-apply-verify.
**RED FLAG:** Auxiliary boolean desynchronizes when external events/signals alter attributes; later ops misjudge state.
**REFS:** R-64; A-059; R-101

### Rule 0.58 Addendum 62 / A-062 [P1] - Designated aggregate member initialization

**TRIGGER:** Initializing external C ABI structures/platform descriptors/OS structs/parameter blocks/aggregate types/config records.
**MUST:**
1. Explicit designated member initializers naming fields for size/length headers/type tags/config values; no positional init or unstructured aggregate zeroing.
2. Positional init relying on external header field order fails on header updates/version changes/padding shifts; designated init guarantees field-level correctness.
3. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Designated-initializer binding for every external boundary structure.
**RED FLAG:** Positional braces misalign fields or fail header size params on SDK layout change.
**REFS:** A-038; A-063; R-53

### Rule 0.58 Addendum 63 / A-063 [P1] - In-out parameter initial-state determinism

**TRIGGER:** Passing arguments by address to platform APIs/external functions/drivers where parameters may have dual input/output semantics.
**MUST:**
1. Audit every argument to external/OS/library interface vs authoritative docs: input-only/output-only/dual input-output.
2. In-out parameter (any type/category): explicitly initialize variable to valid initial baseline before passing address across boundary.
3. Never pass uninitialized stack variables/indeterminate memory/unverified initial states.
4. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Directionality classification per argument; pre-init of each in-out variable.
**RED FLAG:** Pointer to uninitialized stack scalar to in-out parameter; garbage read as task/session id; fails/misbehaves.
**REFS:** A-062; R-71; R-31

### Rule 0.58 Addendum 64 / A-064 [P1] - Heterogeneous status contract and return semantics

**TRIGGER:** Calling/evaluating any platform/library/system invocation with return/status convention (boolean success, error code, structured bitmask, sentinel descriptor).
**MUST:**
1. Verify exact return contract against authoritative docs: truthy-success boolean; zero-success/non-zero-failure error code; structured bitmask with specific mask predicate; sentinel descriptor constants.
2. Validate with idiomatic macros/strongly-typed predicates/exact symbolic constants matching contract; no generic truthiness or naive zero/non-zero checks.
3. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Per-call status contract source; idiomatic predicate/macro/symbol.
**RED FLAG:** Error-code API checked as naive boolean (non-zero = success); structured status integer-compared instead of platform predicate, inverting errors.
**REFS:** R-31; R-33; R-79

### Rule 0.58 Addendum 78 / A-078 [P0] - Binary position constants and continuation boundaries

**TRIGGER:** Writing a constant selecting a machine-code/binary position whose bytes writing source does not determine (redirect, continuation, offset, length), even from project source.
**MUST:**
1. Derive from actual bytes: authoritative byte listing, exact bytes at/around position; summary/remembered listing/other target-version-architecture not derivation.
2. Continuation = `base + re-executed count`, never replaced-byte count; redirect replaces N and re-executes possibly different count; conflating lands mid-instruction.
3. Decode every instruction length from target position; continuation = first boundary at/after re-executed bytes end; assumed boundary unverified.
4. State exact bytes, decoded lengths, replaced/re-executed counts, boundary; unwritten = unverified despite clean build (A-082 pre-write gate); no bytes -> no memory write, state gap, obtain first.
5. Move/re-encode/rebuild reopens derivation; re-extract bytes/boundaries.
6. @@NO-EXEMPT / @@ALL-SCOPE regardless of builder/source ownership/language.
**EVIDENCE:** Exact bytes, instruction lengths, counts, boundary, confirmation.
**RED FLAG:** Summary constant; replaced count instead of re-executed; continuation inside instruction; clean build, runtime corruption.
**REFS:** A-082; A-087; A-086; R-31

### Rule 0.58 Addendum 79 / A-079 [P0] - Raw-memory scan candidate property validation

**TRIGGER:** Raw-memory scans (stack/heap/dump/profiler) selecting a value as evidence of a semantic property (code frame/return address/live ref/valid pointer).
**MUST:**
1. Predicate must test exact claimed property: module/region membership != code identity; readable != valid; non-zero != live.
2. Strongest available query (code frame: platform executability evidence for page; object ref: lifetime/type evidence); if none, state inference and name weaker predicate.
3. Outcomes: strong candidate / only weaker candidates / nothing found; weaker fallback reported as fallback, distinguishable from strong claim at every consumer, never presented as strong claim.
4. Record selected candidate and predicate.
5. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Predicate-to-claim mapping; strongest query/named inference; per-outcome behavior; recorded predicate.
**RED FLAG:** First module/region match reported as code frame while it is a saved register/data pointer; wrong-property predicate; surfaces when evidence used.
**REFS:** R-26; R-77; R-70; A-090

### Rule 0.58 Addendum 80 / A-080 [P1] - Event-store freshness and full identity

**TRIGGER:** Shared/global/thread-local store recording last transient event (exception/request/signal/message) read later by consumers.
**MUST:**
1. Consumer using any record field: before first field confirm record matches current event on all distinguishing identity fields (event code/target-address-id/generation-epoch), never one weak key (subset = stale channel). Shared weak keys require generation/epoch/monotonic sequence per capture; else freshness impossible and schema = defect.
2. One shared freshness predicate at all consumers; no per-consumer checks; update once with schema identity-field change.
3. Pipeline change: enumerate consumers by search not recall; missing freshness check gives stale data.
4. Default/zero records from generic capture helpers fail freshness vs every real event; zero identity never matches current event.
5. Consumer distinguishes matching/non-matching/no record, fallback per state.
6. @@NO-EXEMPT / @@ALL-SCOPE; no partial-key/unchecked consumption.
**EVIDENCE:** Shared predicate; full identity match per field; enumerated consumers; zero-record non-match; three states.
**RED FLAG:** One weak key/no check; second same-type event reuses first payload; wrong identity stamped on output.
**REFS:** R-64; R-4; R-132

### Rule 0.58 Addendum 81 / A-081 [P0] - Effect-class channel exhaustion in linked foreign binaries

**TRIGGER:** Defect class (crash/corruption/hang) inside code project does not control (runtime/OS/prebuilt), or fault outside project compiled units.
**MUST:**
1. Enumerate foreign channels from authoritative byte/symbol listing: every call site of offending operation family/wrapper/relay (foreign binary, not project source).
2. Read producer path per channel in listing; confirm byte-level blocking/handling before failing op; closure needs byte-level guard evidence; "probably checks" = open.
3. Report every channel with evidence and verdict; one channel or count without list != closure.
4. No/unavailable/incomplete listing: state gap + compensating control (e.g., shared choke-point boundary guard) read/verified.
5. Foreign-code change (version/patch/rebuild) reopens enumeration; re-verify vs new bytes.
6. @@NO-EXEMPT / @@ALL-SCOPE; one hardened channel never closes class.
**EVIDENCE:** Foreign channel list with byte-level guard evidence/verdicts, or stated gap + verified control.
**RED FLAG:** One project call site guarded, class declared closed; another foreign channel reachable with no enumerated guard.
**REFS:** R-67; A-077; R-127

### Rule 0.58 Addendum 82 / A-082 [P0] - Pre-write byte derivation for binary constants

**TRIGGER:** Before authoring a constant selecting a machine-code/binary position (redirect, continuation, offset, length).
**MUST:**
1. Read authoritative byte listing/binary; decode instruction lengths before any constant; summary/remembered listing/other target-version-architecture not derivation; conflicting listings resolved by A-086 order, recorded first.
2. Continuation = `start + summed re-executed instruction lengths`, never replaced-byte count; substitution prohibited.
3. Confirm computed position = first instruction boundary at/after re-executed bytes end; context-assumed boundary unverified.
4. State exact bytes, decoded lengths, replaced/re-executed counts, boundary; unwritten = unverified despite clean build; no bytes -> no memory write, state gap, obtain first.
5. Move/re-encode/rebuild/retarget reopens derivation; re-extract bytes/boundaries.
6. @@NO-EXEMPT / @@ALL-SCOPE regardless of builder/source ownership; pre-derivation write violates gate; A-078 post-write, A-087 base address (covers offsets/lengths).
**EVIDENCE:** Pre-write bytes, lengths, counts, boundary, conflict resolution.
**RED FLAG:** Summary/memory constant; replaced count as continuation -> inside instruction; clean build, runtime corruption.
**REFS:** A-078; A-087; A-086; R-31

### Rule 0.58 Addendum 83 / A-083 [P0] - Guard-pattern completeness

**TRIGGER:** Any byte-pattern/signature/entry check gating code install/modification that re-executes, resumes into, or depends on the byte region.
**MUST:**
1. Dependent extent from decoded listing not recollection: bytes replaced, bytes re-executed, first instruction at continuation boundary; non-resuming mechanism -> continuation empty, extent = replaced bytes alone.
2. Pattern includes every byte in list; replaced-prefix-only while continuation depends on later instruction = partial guard.
3. Every region-computed position/length constant (resume points/offsets/lengths) computable from guarded pattern itself; outside-byte dependency requires widening or reworking derivation.
4. Guard pattern and continuation arithmetic from one decoded listing; hand-written copies drift; mixing artifacts = defect even if each correct.
5. No-match branch never silently skips; carries A-084.
6. @@NO-EXEMPT / @@ALL-SCOPE.
**EVIDENCE:** Extent list from decoded listing; pattern covers full extent; constants computable from pattern; single source.
**RED FLAG:** Replaced-prefix-only guard while continuation resumes outside; resume constant from unchecked bytes; visible only vs same listing.
**REFS:** A-082; A-078; A-072; A-084

### Rule 0.58 Addendum 87 / A-087 [P0] - Position-constant coordinate transforms

**TRIGGER:** Position-constant authoring/verification (redirect/layout offset/loader pointer) whose address comes via a transform chain from authoritative listing.
**MUST:**
1. Full chain pre-authoring, terms named/valued: listing coordinate (file/section offset), section/segment offset, section/segment virtual base, image/load base, runtime load delta; unwritten = unverified.
2. Quote each term from authoritative source, artifact named; no recall; unlocatable = unverified and stated.
3. Reconcile in writing vs each independent artifact carrying position; state value + transform; unwritten agreement void; none = absent/unverified; disagreement resolved pre-shipment; artifact-wrong claim needs evidence; evidence-free dismissal prohibited.
4. Location and identity evidence both required; pattern match proves identity, not intended address.
5. Rebuild/retarget/version/load-layout change reopens derivation; re-extract and re-verify vs new artifacts.
6. @@NO-EXEMPT / @@ALL-SCOPE; never omit target-layout term; extends A-082/A-078 to base; A-086 governs recomputation.
**EVIDENCE:** Chain, quoted terms/sources, per-artifact reconciliation, location+identity.
**RED FLAG:** Wrong base term; pattern matches wrong code; crash module+offset unconsulted; clean record despite wrong-location check.
**REFS:** A-082; A-078; A-086; R-31

### Rule 0.58 Addendum 89 / A-089 [P0] - Inter-convention unwind boundary audit

**TRIGGER:** Any call, either direction, crossing context where unwinding cannot travel (asm frames/handler-interrupt-service/no-unwind/foreign-runtime callbacks).
**MUST:**
1. Identify every bridge in change: each call either direction crossing unwinding-impossible context.
2. Enumerate callee-side throw sources (allocation/conversion/library/indirect call), transitively through callees until every branch accounted.
3. Called side non-throwing with written proof: contain every source (contained catches/non-throwing allocation/no exception-producing ops); name source + containment; unproven claim unverified.
4. Non-throwing impossible: relay via exception-containing context, or do not cross.
5. @@NO-EXEMPT / @@ALL-SCOPE; unknown unwind behavior never permits throwable call; extends R-38, complements R-2.
**EVIDENCE:** Bridge list; transitive throw-source enumeration; containment proof per source; or relay/refusal.
**RED FLAG:** Allocating reporting/logging helper across asm frame; allocation throws under memory pressure, unwinds through frame, corrupts stack while both sides read well-formed.
**REFS:** R-38; R-2; R-37

### Rule 0.58 Addendum 96 / A-096 [P1] - Topological build ordering and sentinels

**TRIGGER:** Multi-target builds producing derived artifacts consumed downstream (generators/packers), including async/parallel/incomplete graphs; tasks modifying code affecting generated/derived artifacts.
**MUST:**
1. Explicit dependency edges artifact-generating targets -> downstream consumers; parallel build never compiles/links consumer before prerequisite generators succeed.
2. Pre-compilation verify intermediate disk artifacts' mtimes strictly newer than modified sources; eliminate reliance on cached headers in VCS/include paths.
3. Derived-layout/cross-module alignment interfaces include compile-time assertions (`static_assert`/schema validation) or runtime handshake sentinels (struct size/member offsets/version fingerprints) failing immediately on mismatch.
4. Verify derived changes: clean generator rebuild -> disk artifact verification -> consumer rebuild.
5. @@NO-EXEMPT / @@ALL-SCOPE; clean-build exit code no proof if topological order violated; generalizes R-41, complements R-21.
**EVIDENCE:** Declared edges; mtime check; layout sentinels; clean-rebuild sequence.
**RED FLAG:** Consumer compiles before generator finishes in parallel build, links old header, binary ABI misalignment reading corrupt data.
**REFS:** R-41; R-21; A-082

### Rule 0.58 Addendum 98 / A-098 [P1] - Composite vs leaf component scope

**TRIGGER:** Referencing/binding/transforming/serializing/mutating/dispatching a constituent of a composite structure/record layout/resource model.
**MUST:**
1. Audit scope pre-use: referenced entity is strictly isolated target leaf, not aggregate container of members; never substitute aggregate/parent proxy.
2. Missing independent descriptor/sub-range view: partition representation, author dedicated leaf descriptor, or explicitly slice buffer; never substitute enclosing composite.
3. Dispatch/evaluation pipeline: specialized sub-pipeline elements never redundantly processed by generic pipeline in same cycle; baseline iterator masks/filters/excludes specialized-child-governed elements.
4. @@NO-EXEMPT / @@ALL-SCOPE across composite structures/resource models; coordinate transforms/multi-element records not exempt.
**EVIDENCE:** Leaf-scope audit; partitioned/sliced/leaf-descriptor handling; masked baseline iterator for specialized elements.
**RED FLAG:** Leaf-node update gets parent subtree container; whole header mutated/dispatched via specialized channel then processed again by parent pipeline; siblings duplicated, parent offsets corrupted (ghost aggregation).
**REFS:** A-005; A-019; A-043
