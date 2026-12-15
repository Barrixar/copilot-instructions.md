# Failure Signatures Reference (Rule 29)

Full original catalogue text for recognition and ambiguity resolution. Never auto-loaded; read on demand.

## F-001 / Rule 29 Item 1

Stale baseline by construction: a record computed over a region that a later sanctioned write legitimately modifies; the two sides can never match. (Rule 17)

## F-002 / Rule 29 Item 2

Incomplete symmetric exclusion: only part of the divergent bytes are excluded on both sides; the exclusion lists drift. (Rule 17 addendum)

## F-003 / Rule 29 Item 3

Self-invalidating record: a record covers bytes its own publication writes. (Rule 17 addendum)

## F-004 / Rule 29 Item 4

Legitimate-state violation: a check rejects a state the system's own operations legitimately produce. (Rule 18)

## F-005 / Rule 29 Item 5

Fail-open gate or silent skip: a check's availability is decided by the state it protects, by a flag legitimate failures can clear, or by an absent prerequisite; a gate value stored inside the region the check protects. (Rule 19, including its second addendum)

## F-006 / Rule 29 Item 6

Claimed-but-unenforced contract: a documented fail-closed or build-failing property that the code does not enforce. (Rule 19 addendum)

## F-007 / Rule 29 Item 7

Cross-artifact drift: counts, lengths, and constants duplicated across artifacts diverge; a warning-only check does not enforce. (Rule 21)

## F-008 / Rule 29 Item 8

Cross-boundary asymmetry: paired implementations of the same operation diverge in comparison form or failure semantics; fail-open on one side and fail-closed on the other. (Rule 21 addendum)

## F-009 / Rule 29 Item 9

Comparison-convention regression: a new comparison normalizes or is stricter than the established form for the same value class. (Rule 3 second addendum)

## F-010 / Rule 29 Item 10

Symbol collision and duplication: a new symbol nearly-collides with or duplicates an existing one of the same purpose. (Rule 22)

## F-011 / Rule 29 Item 11

Sibling-path omission: new state not cleared on rollback; new checks not added to coverage or observation accounting; plan items silently omitted or left unverified at completion. (Rules 3, 23, 24, including the Rule 24 addendum)

## F-012 / Rule 29 Item 12

Observable-contract regression: replaced code changes an externally observable output without migration; distinct conditions map to the same observable. (Rule 20)

## F-013 / Rule 29 Item 13

Fault-isolation gap: metadata-driven walks trust counts and offsets unboundedly, read without fault isolation, or validate only table bases while indexed positions remain unchecked. (Rule 26, including its addendum)

## F-014 / Rule 29 Item 14

Concurrency and exclusion gap: new code reads shared mutable state outside the writer's exclusion or opens a torn-read window. (Rules 2, 17)

## F-015 / Rule 29 Item 15

Platform-width and definedness: an operation's result depends on platform width or is undefined at that width, and the compiler warning is ignored. (Rule 27)

## F-016 / Rule 29 Item 16

Nominal-only verification: a change verified only at its nominal state; degraded and attacker-controlled states never exercised. (Rule 8 addendum, Rule 25)

## F-017 / Rule 29 Item 17

Constant verdict: a check whose outcome does not vary with the data it verifies; an expected value read but never compared, or a fail path with no condition. (Rule 30)

## F-018 / Rule 29 Item 18

Unverified or unfalsified external claim/value: a constant, mask, selector, version, benchmark, specification, or directional/comparative claim (user-embedded or agent-candidate) recalled from memory, asserted without adversarial falsification against Tier 1 primary evidence, or sourced from Tier 2/3 prose or secondary search summaries over Tier 1 authority. (Rule 31, Rule 96 addendum)

## F-019 / Rule 29 Item 19

False self-test oracle: a probe that asserts only success and size, exercises a different path than production, or cannot fail on the broken state it exists to detect. (Rule 32)

## F-020 / Rule 29 Item 20

Fail-open default: the zero or partial-failure state of a control decodes to a valid unintended action or a silent no-op. (Rule 33)

## F-021 / Rule 29 Item 21

Unenforced behavioral claim: a documented property that the code does not provide. (Rule 34)

## F-022 / Rule 29 Item 22

Availability coupling: a reserve-only sub-mechanism's failure disables the mechanism that consumes the rest. (Rule 35)

## F-023 / Rule 29 Item 23

Abort reachable by legitimate state: a termination path reached by version skew, transient, or configuration variation, or an abort with no tamper-only trigger. (Rule 36)

## F-024 / Rule 29 Item 24

Re-entrant fault handling: a handler's cleanup calls back into the faulted mechanism. (Rule 37)

## F-025 / Rule 29 Item 25

Throw in a fault-tolerant path: a throwing operation in a no-throw or structured-exception context terminates the process. (Rule 38)

## F-026 / Rule 29 Item 26

Runtime-unexercised mechanism: no passing verdict or no failing verdict ever executed at runtime; build-only verification. (Rule 39)

## F-027 / Rule 29 Item 27

Codebase divergence: new code diverges from the codebase's own implementation in a meaningful value, or applies a low-stakes convention in a security-critical use. (Rule 40)

## F-028 / Rule 29 Item 28

Non-convergent derivation cycle: outputs that embed values derived from each other or from their own build were not built to a fixpoint; the last-built side describes an earlier state of the other. (Rule 41)

## F-029 / Rule 29 Item 29

Intermediate-layer verification: a consistency checker read regenerated intermediates or a different artifact than the runtime consumer, certifying a broken pair. (Rule 41 addendum)

## F-030 / Rule 29 Item 30

Blind cross-boundary state pair: two independent copies of one logical state with no channel between them; observers never learn the state was set, so suppression and re-entry prevention fail across the boundary. (Rule 64)

## F-031 / Rule 29 Item 31

Self-defeating re-entrancy guard: the guard's destructive branch fires on a repeat of the original fault before the first signal is consumed. (Rule 65)

## F-032 / Rule 29 Item 32

Ambient-condition sibling exposure: a transient hazardous condition whose entry points were enumerated from the touched code instead of from the condition; ungated siblings let the hazard through. (Rule 66)

## F-033 / Rule 29 Item 33

Unguarded invocation path: a guarded failing operation remains reachable through command, configuration, or background paths that were never enumerated. (Rule 67)

## F-034 / Rule 29 Item 34

Asymmetric keying: a value stored or transmitted under a transformation that lookups do not apply, or a range-gated initialization that silently skips forms outside the gate. (Rule 68)

## F-035 / Rule 29 Item 35

Quirk-verdict without consumer enumeration: a construct labeled intended or load-bearing without naming the consumers that depend on it and what removing it changes. (Rule 68)

## F-036 / Rule 29 Item 36

Symptom-guarded systemic defect: a guard placed over a null or missing state that the system's own machinery produces, masking the producer defect as a silent no-op. (Rule 69)

## F-037 / Rule 29 Item 37

Synthetic fallback payload: a fallback fabricates a plausible value that collides with a valid domain value or clobbers consumer state; presence signaling was not used. (Rule 70)

## F-038 / Rule 29 Item 38

Unchecked decode result: a fallible parse or read success signal ignored, or an uninitialized local used after a failed decode. (Rule 71)

## F-039 / Rule 29 Item 39

Payload-identity keying: side effects keyed on a self-describing payload field when the envelope provides authoritative identity and the payload is optional. (Rule 72)

## F-040 / Rule 29 Item 40

Partial-audit blindness: a failure class fixed at one site while other derefs of the same fallible accessor or sibling functions of the same boundary pattern remain unexamined; an exemplar citation treated as an audit. (Rule 73)

## F-041 / Rule 29 Item 41

Positional-ordinal drift: two endpoints of a boundary assume different orderings of the same enumerated or positional sequence. (Rule 74)

## F-042 / Rule 29 Item 42

Destroy-during-dispatch: an object freed synchronously inside a dispatch chain whose dispatcher still holds references to it; per-object subscribers or registrations left bound to freed memory; identity lookups not cleared so recycled addresses resolve to the wrong target. (Rule 0.58 sixty-eighth addendum)

## F-043 / Rule 29 Item 43

Late-dispatch owner invocation: a retained copy of an owner-bound handler invoked after the owner's destruction; owner members read after a handler call that can destroy the owner; handler configuration read from the freed owner instead of the revalidated entity. (Rule 0.58 sixty-ninth addendum)

## F-044 / Rule 29 Item 44

Construction-dependent guard: a guard or predicate reads a member the type does not initialize by construction and relies on an unverified setup order. (Rule 0.58 seventieth addendum)

## F-045 / Rule 29 Item 45

Incomplete teardown: owned resources not released across all slots and nested holders; consumers destroyed after the resources they reference; parent destroyed before detached children; non-idempotent teardown risking double release. (Rule 0.58 seventy-first addendum)

## F-046 / Rule 29 Item 46

Partial guard coverage: a fallible accessor guarded at its second use while its first access or paired sibling handlers remain unguarded. (Rule 0.58 seventy-second addendum; item 40 covers the audit that stopped early, this item covers the guard's placement)

## F-047 / Rule 29 Item 47

Symptom-site closure claim: a failure class reported closed on a dispatch-site defense while the producer-side root cause remains, or an exclusion accepted without reading every site that could disprove it. (Rule 0.58 seventy-third addendum)

## F-048 / Rule 29 Item 48

False guard over an unpaired subject: a guard reads a location the hazard-producing path never writes or clears; same-named accessors on different objects are conflated; the guard is verified only on nominal traces, never by tracing the hazard value through it. (Rule 0.58 seventy-fourth addendum)

## F-049 / Rule 29 Item 49

One-hop guard over a dispatch continuation: a consumer-side guard accepted as closure without enumerating the dispatcher's post-guard continuation; parts of the dispatch that fire after the guard still reference the freed subject. (Rule 0.58 seventy-fifth addendum)

## F-050 / Rule 29 Item 50

Derived-representation drift: a change alters a property of a quantity on one representation only, while a model, cache, quantized copy, or shadow state that validators compare against keeps the old property; legitimate values are rejected or invalid values accepted at the comparison, and the end-to-end claim was made from a trace that never crossed the comparison. (Rule 0.58 seventy-sixth addendum)

## F-051 / Rule 29 Item 51

Effect-class channel gap with wrong-boundary citation: entry points enumerated by API name instead of by effect, missing composition, creation, and data-driven mechanisms that produce the same effect; or a bound cited from one boundary (serialization, transport) as covering a gap at another (API acceptance, derived quantity) without verifying that the hazard path crosses it. (Rule 0.58 seventy-seventh addendum)

## F-052 / Rule 29 Item 52

Mid-instruction resume: a redirection resumes at a position that is not an instruction boundary, or at a position computed from the replaced-byte count instead of the re-executed-byte count; position constants written from a summary of the target's bytes instead of derived from those bytes. (Rule 0.58 seventy-eighth addendum; the arithmetic counterpart of catalogue item 18)

## F-053 / Rule 29 Item 53

Weak scan-candidate predicate: a raw-memory scan selects a value as evidence of a semantic property using a weaker predicate than the claim (region or module membership for a code frame, readability for validity, non-zero for liveness); fallback candidates presented as the strong claim. (Rule 0.58 seventy-ninth addendum; the semantic-predicate counterpart of catalogue item 13, which governs walk bounds)

## F-054 / Rule 29 Item 54

Stale last-event record: a global or ambient last-event store consumed under a partial-key freshness check or no check, so a previous event's payload is stamped on the current event's artifacts. (Rule 0.58 eightieth addendum)

## F-055 / Rule 29 Item 55

Foreign-binary channel gap: a defect class occurring in linked code the project does not control is guarded at one project call site while other channels in the foreign binary remain unenumerated or unverified; closure claimed without per-channel byte evidence. (Rule 0.58 eighty-first addendum; the foreign-binary extension of catalogue item 51)

## F-056 / Rule 29 Item 56

Unwritten-derivation position constant: a constant that selects a position inside machine code or a binary layout and was authored before any byte derivation existed, so no decoded instruction lengths ever fed its computation; the derivation arithmetic absent from the report. (Rule 0.58 eighty-second addendum; the pre-write counterpart of catalogue item 52)

## F-057 / Rule 29 Item 57

Partial guard pattern: a byte-pattern guard covering only the replaced prefix while the continuation executes or depends on bytes outside the pattern, including the first instruction at the continuation boundary; derived position or length constants computed from bytes the guard does not cover. (Rule 0.58 eighty-third addendum; the byte-extent counterpart of catalogue item 46)

## F-058 / Rule 29 Item 58

Silent conditional non-activation: a conditional install or activation whose no-match branch produces no observable signal, leaving consumers unable to distinguish non-activation from success; silence justified without a named observer or compensating control. (Rule 0.58 eighty-fourth addendum; the observability counterpart of catalogue item 5)

## F-059 / Rule 29 Item 59

Optional-dependency abort: an optional, auxiliary, or fallback component whose failure aborts, skips, or empties the primary function, converting the optional component into a mandatory gate; crash and reporting paths left empty by an enrichment failure. (Rule 0.58 eighty-fifth addendum; the optional-component counterpart of catalogue item 22)

## F-060 / Rule 29 Item 60

Unreproducible derived verification: a claim that a derived value was verified against authoritative material without the written derivation; a claimed verification contradicted by recomputation; constants derived from a reference artifact whose conflict with another artifact was never resolved. (Rule 0.58 eighty-sixth addendum; the derived-value counterpart of catalogue item 18)

## F-061 / Rule 29 Item 61

Representation-hop position constant: a position constant composed through a coordinate transform with a wrong or missing term (section or segment virtual base, image or load base, load delta); the transform chain unwritten; bytes verified at a location while the location itself was never verified. (Rule 0.58 eighty-seventh addendum; the base-address counterpart of catalogue item 52)

## F-062 / Rule 29 Item 62

Single-producer fix or attribution: a shared artifact's defect fixed in one producer while sibling producers of the same artifact keep the defect class; or a wrong value attributed to one producer without enumerating all writers of the artifact. (Rule 0.58 eighty-eighth addendum; the writer-side counterpart of catalogue item 40)

## F-063 / Rule 29 Item 63

Unwind through an inter-convention bridge: a throwing or allocating call crossing a hand-written assembly frame, handler or service context, no-unwind region, or foreign-runtime callback; each side individually well-formed, the bridge containing the only hazard. (Rule 0.58 eighty-ninth addendum; the boundary-context counterpart of catalogue item 25)

## F-064 / Rule 29 Item 64

Property-proxy verification claim: evidence that tests a weaker or adjacent property than the claim (identity evidence for location, field freshness for record freshness, isolated or sub-threshold sub-mechanism activity for macro-system outcome, degraded-comparator delta for neutral-baseline gain, or class-wide/cross-tier outcome transferred to an unverified variant or parameter tier); the claim presented as verified while the asserted property was never tested. (Rule 0.58 ninetieth addendum; the claim-side counterpart of catalogue item 53)

## F-065 / Rule 29 Item 65

Assumed gate match: a conditionally activated mechanism reported complete on a clean build with no recorded runtime verdict of its gate; the report fills the unmeasured state with success. (Rule 0.58 ninety-first addendum; the completion-side counterpart of catalogue item 58)

## F-066 / Rule 29 Item 66

Refusal without a fallback: an operation is refused or skipped on a path where the consuming side uses an artifact unconditionally, leaving that artifact unchanged, indeterminate, or partially formed; the refusal reads as safe because it was reasoned about from inside the refusing function. (Rule 75)

## F-067 / Rule 29 Item 67

Non-dominant guard: a guard's failure branch still reads the validated value, or the guard sits after the first read, including reads performed inside a constructor, factory, or wrapper built from that value. (Rule 76; item 48 governs the location a guard reads, this item governs its placement relative to the reads of that value)

## F-068 / Rule 29 Item 68

Absence-only validity test: an address-, index-, handle-, or identifier-shaped value is validated against one disallowed value while every other invalid value passes; or the containment arithmetic can wrap, the extent is stale after a relocation or resize, or an externally supplied value is read before its membership is established. (Rule 77; item 13 governs the walk's own bounds and fault isolation, this item governs the validity predicate, its arithmetic, and the revalidation after relocation)

## F-069 / Rule 29 Item 69

Acting predicate: a predicate, guard, or precondition on a live path changes state, acquires or releases a resource, performs I/O, submits work, allocates observably, or re-enters the subsystem it inspects; the effect runs at the predicate's frequency in a context whose lifecycle was never designed for it. (Rule 78)

## F-070 / Rule 29 Item 70

Partial signal or unfounded claim: a check with several failure reasons reports only some of them, so the silent reason is taken for health; or a behavioural claim names an enforcing path whose domain does not cover what the claim asserts. (Rule 79; item 21 covers a claim with no enforcing path at all, this item adds the per-reason signal obligation and the domain-coverage requirement of the enforcing path)

## F-071 / Rule 29 Item 71

Wrapper-only sweep: a defect class is enumerated by the function, helper, or idiom through which it was first observed, leaving the same operation performed inline, in a sibling implementation of the same contract, behind generated or external code, or by a caller that assembles the operands itself. (Rule 80; item 40 covers the module-scope accessor and sibling-pattern sweep, this item covers the primitive-operation sweep across expression variants, generated and external paths, and callers that assemble the operands)

## F-072 / Rule 29 Item 72

Post-hoc validation of an internal access: a callee performs a computed access internally and the caller validates only the result afterwards; a wrapper's absence check or default return is accepted as the precondition the callee's access actually required. (Rule 81; item 68 governs the validity predicate and its arithmetic, this item governs validation that arrives after the access it was meant to protect)

## F-073 / Rule 29 Item 73

Shared-bound drift: a shared bound is named after a term two domains share, is written in a form unusable in some contexts that must reference it so sites fall back to literals, or is duplicated as a literal because the constant was not available where it was needed. (Rule 82; item 7 governs duplicated constants that must agree across artifacts and item 10 the near-colliding name, this item governs the bound's name, its usable form, and the literals that replace it where it cannot be referenced)

## F-074 / Rule 29 Item 74

Unaudited own guard: the change adds guards, refusals, predicates, bounds tests, or fallbacks and never audits them as the subject of the change; the verification pass treats their presence as protection, so the classes of Rules 75-82 survive inside the code added to be safe. (Rule 83)

## F-075 / Rule 29 Item 75

Mutable decision-state injection: a verification, integrity, or security gate whose outcome depends on mutable memory variables (static counters, running state, heap caches, or unsealed indices); an adversary or concurrent caller with write access mutates the control-plane state to force a pass or bypass execution. (Rule 0.58 ninety-second addendum; the mutable-state counterpart of catalogue item 58)

## F-076 / Rule 29 Item 76

Partitioned accumulator bypass: a multi-cycle or windowed verification loop whose intermediate stages return unqualified success without proof, or whose cycle index can be pinned to suppress comprehensive evaluation; an adversary freezes progress or seeds partial state to bypass verification. (Rule 0.58 ninety-third addendum; the progressive-slicing counterpart of catalogue item 30)

## F-077 / Rule 29 Item 77

Decoy routing via memoized descriptors: an inspection routine that caches target memory addresses, module bases, or descriptor pointers in mutable memory; an adversary steers the cached pointer to pristine decoy buffers while running compromised code at the true location. (Rule 0.58 ninety-fourth addendum; the indirection counterpart of catalogue item 61)

## F-078 / Rule 29 Item 78

Writable cadence and throttle steering: a security or verification check throttled by a mutable in-memory counter or cadence flag; an adversary pins or resets the counter to freeze verification indefinitely. (Rule 0.58 ninety-fifth addendum; the cadence counterpart of catalogue item 58)

## F-079 / Rule 29 Item 79

Build-order inversion and stale derived artifacts: an asynchronous or multi-target build pipeline linking consumer targets before producer targets finish generating interface layouts or baked offsets; the consumer compiles against stale headers, silently baking invalid layouts or offsets into binary outputs. (Rule 0.58 ninety-sixth addendum; the build-ordering counterpart of catalogue item 18 and Rule 41)

## F-080 / Rule 29 Item 80

Threat-model overclaim and audit marker pollution: comments, reports, or documentation asserting guarantees beyond the verified architectural threat-model tier (e.g. claiming unforgeable detection across a boundary where evidence is spoofable), or leaving ephemeral audit/peer-review markers, finding IDs, or internal tags in production source code. (Rule 0.58 ninety-seventh addendum; the threat-model counterpart of catalogue item 64 and Rule 11)

## F-081 / Rule 29 Item 81

Leaf component scope misappropriation and ghost aggregation: passing, binding, serializing, or mutating an aggregate container or composite collection where a constituent leaf component was required; unsegmented sibling elements participate in specialized or offset mutations while simultaneously processing in baseline passes, creating ghost side effects, duplicate records, or parallel state corruption. (Rule 0.58 ninety-eighth addendum; the component-scope counterpart of catalogue item 60)

## F-082 / Rule 29 Item 82

Subtype-flattening lifecycle drift: generic re-initialization, reset, compaction, or recovery routines invoking a hardcoded concrete subtype's configuration for all polymorphic instances, tagged unions, or specialized schemas, clobbering variant-specific constraints, buffer allocations, or operational bounds across heterogeneous entities. (Rule 0.58 ninety-ninth addendum; the polymorphic counterpart of catalogue item 18)

## F-083 / Rule 29 Item 83

Dual-channel parity sign inversion: applying uniform adjustments, rate factors, or directional offsets across paired subsystems positioned on opposite sides of a symmetry axis, partition boundary, or complementary data path without deriving response signs relative to each channel's local coordinate basis or operational role, causing inverse or destructive responses. (Rule 0.58 one hundredth addendum; the symmetry counterpart of catalogue item 51)

## F-084 / Rule 29 Item 84

Compounding multidimensional overdamping: applying multiple concurrent attenuation or decay mechanisms within continuous integration or smoothing loops (e.g. combined linear subtractive limits and exponential multiplicative decays), suppressing dynamic responsiveness and freezing state evolution. (Rule 0.58 one hundred and first addendum; the attenuation counterpart of catalogue item 56)

## F-085 / Rule 29 Item 85

Orthogonal subspace truncation: evaluating multi-attribute search queries, containment predicates, or qualification filters across an incomplete subset of orthogonal dimensions (e.g. validating tenant and user while omitting domain or environment boundary), turning bounded hyperspaces into unbounded infinite projections that capture out-of-bounds entities. (Rule 0.58 one hundred and second addendum; the dimensionality counterpart of catalogue item 63)

## F-086 / Rule 29 Item 86

Context-blind state exit routing: transitioning out of a shared multi-workflow state using a single hardcoded exit branch suited only to one extreme ingress path (e.g. disaster recovery panic exit for routine background throttling), causing severe context erasure and behavioral corruption. (Rule 0.58 one hundred and third addendum; the transition provenance counterpart of catalogue item 47)

## F-087 / Rule 29 Item 87

Topological mutation order inversion: performing discontinuous domain transformations, modular wrapping, or index roll-overs after boundary clamping or containment tests in a processing pass, allowing unconstrained post-transformation state to leak to downstream consumers for the remainder of the cycle. (Rule 0.58 one hundred and fourth addendum; the topological ordering counterpart of catalogue item 61)

## F-088 / Rule 29 Item 88

Multi-stage derivative re-accumulation and unmasked channel allocation: folding an intermediate correctional adjustment into an upstream primary state accumulator while simultaneously re-applying it in a downstream pipeline stage, causing compounding double-accounting; or distributing resource quotas unconditionally across non-participating channels or dividing quotas across total collection capacity rather than active channel count. (Rule 0.58 one hundred and fifth addendum; the accumulator conservation counterpart of catalogue item 76)

## F-089 / Rule 29 Item 89

Positional index role assumption and un-gated actuation: hardcoding semantic meanings or routing reactions to raw positional array indices (assuming index 0/1 are specific roles) rather than computing dynamic metric moment arms or coordinates relative to the system centroid; or applying specialized constraints uniformly across heterogeneous collection members without functional role gating. (Rule 0.58 one hundred and sixth addendum; the metric-role counterpart of catalogue item 41)

## F-090 / Rule 29 Item 90

Globalized fault abstraction and severed upstream flow feedback: abstracting local leaf component degradation into a coarse global system flag, or failing to feed back localized resistive drag or backpressure into the parent container's primary governing rate equations, leaving the container acting unimpaired while internal components fail. (Rule 0.58 one hundred and seventh addendum; the localized-fault counterpart of catalogue item 81)

## F-091 / Rule 29 Item 91

Incomplete transform hierarchy in boundary query accessors: query accessors or telemetry probes reporting contact or interaction coordinates using only a partial transform stack (omitting dynamic relative articulation, deflection, or boundary projection), returning floating or nominal rest points in unbound space that corrupt downstream collision tests, proximity sensors, or spatial queries. (Rule 0.58 one hundred and eighth addendum; the boundary-query counterpart of catalogue item 61)

## F-092 / Rule 29 Item 92

Partition seam dropout and unmasked secondary signal bleed: terminal boundary fade-outs or eviction culling functions designed for the global outer horizon leaking into internal partition interfaces, causing signal dropouts or seams between adjacent tiers; or secondary ambient/specular/projection contributions bypassing the primary occlusion/validity mask, bleeding through fully occluded regions. (Rule 0.58 one hundred and ninth addendum; the partition-invariance counterpart of catalogue item 85)

## F-093 / Rule 29 Item 93

Homogeneous symmetry fallacy and protocol orientation inversion: naively dividing baseline loads equally across asymmetric physical or computational layouts instead of deriving static lever equilibrium about the actual center of mass or capacity centroid; applying paired balancing mechanisms to unpaired topologies; or inverting primitive winding, endianness, or byte order relative to host runtime standards. (Rule 0.58 one hundred and tenth addendum; the static-equilibrium counterpart of catalogue item 83)

## F-094 / Rule 29 Item 94

Post-exit consumer state gap: a change adds, moves, or widens an early exit, or removes, reorders, or makes conditional a write a consumer depends on, and a consumer that runs after that point - cleanup or teardown routine, destructor or equivalent finaliser, retry path, or caller - then reads state that a later stage of the routine would have written. The exit leaks nothing and releases nothing, so every resource-oriented audit passes while the consumer reads unassigned state. (Rule 98.9; the state-guarantee counterpart of Rule 75 and of the 0.58 sixty-seventh addendum item 3)

## F-095 / Rule 29 Item 95

Misdirected verification claim: the evidence offered for a change tests a property the change was never in a position to violate - that a check runs before every read of a value when the change added an exit, non-nullness when the change added a later read, a clean build when the change added a state transition - so a genuine defect survives a verification record that reads as complete and sincere. (Rule 98.10; the aim-side counterpart of catalogue item 64 and Rule 0.58 ninetieth addendum)

## F-096 / Rule 29 Item 96

Unchosen member value on an exit path: a routine gains a new way out before it has given a member a defined value, neither the declaration nor the type's own construction supplies one, and a consumer that runs after that exit reads whatever the language put there - indeterminate storage in one language, a deterministic zero or empty default in another, and in both cases a value nobody chose for that path that no stage of the routine would ever have written; the exit releases nothing and acquires nothing, so every resource-oriented audit passes while the consumer reads an unchosen value. The guard that drew attention is correct on its own subject, which is why the guard's own audit can report success. (Rule 98.11; the declaration-anchored counterpart of catalogue item 94, which covers state a later stage would have written)

## F-097 / Rule 29 Item 97

Text-local judgment: a change judged against the edited code without its invocation profile - its callers, the conditions they call under, and how many times it executes per unit of work - so a body that is correct when executed once passes inspection while executing continuously. (Rule 115.1 item 1)

## F-098 / Rule 29 Item 98

Opaque peer state: a driven component, service, external system, or dependency treated as stateless across a window in which the caller stops relaying inputs, or across a gate that closed on it, so state the peer accumulated before that point is never discharged and the peer resumes mid-operation. (Rule 115.1 items 3 and 8)

## F-099 / Rule 29 Item 99

Heterogeneous enumeration: a traversal's members assumed to be the kind the consumer requires, with no discrimination step, so a member of another kind is consumed as though it were the expected one. (Rule 115.1 item 4)

## F-100 / Rule 29 Item 100

Single-artifact gating: a construct that owes several independent artifacts gated, skipped, or early-returned on a condition that concerns only one of them, so the others are left unestablished while the condition reads as a harmless empty case. (Rule 115.1 item 2)

## F-101 / Rule 29 Item 101

Position collapse: a transformation that compacts, filters, or reorders a collection while a consumer maps position to a resource, target, identifier, or destination, silently rebinding members to the wrong destination. (Rule 115.1 item 5)

## F-102 / Rule 29 Item 102

Dormant-relationship deletion: a participant removed because current control flow cannot reach it, converting a dormant relationship into a broken one for any flow that restores the reachability, so restoring the flow yields wrong behavior instead of restored behavior. (Rule 115.1 item 7)

## F-103 / Rule 29 Item 103

Proxy-aimed verification: verification effort concentrated on cheaply measurable properties the deliverable's correctness does not depend on, reported in a register a reader takes for assurance about the properties it does. (Rule 116 items 1 and 3)

## F-104 / Rule 29 Item 104

Unfalsified rationale: a statement asserting that a value, extent, ordering, tolerance, or normalization is correct, written without computing the alternative, thereafter read by author and reviewer alike as the verification it replaced. (Rule 117 item 1)

## F-105 / Rule 29 Item 105

Described-but-unenforced hazard: a constraint named in prose while the code remains free to violate it, so the documentation now asserts a property the code does not provide, and the enforcement the language or platform permits was not used. (Rule 117 items 4 and 5)

## F-106 / Rule 29 Item 106

Settling-word inflation: a group of subjects summarised as covered, equivalent, or consistent on a shared surface feature while the underlying checks assert a weaker property than the word implies, so a per-member verdict of one approval word stands in for a property no member was tested for. (Rule 135)

## F-107 / Rule 29 Item 107

Non-governing bound: a bound or limit written against the extent that surrounds the expression rather than the extent the consuming path enforces, green because a looser candidate admits the value, and silent when the governing extent narrows. (Rule 136)

## F-108 / Rule 29 Item 108

Unscoped settling statement: a claim about code the turn does not edit, emitted without its subject population, verified at the one site that prompted it - or a standard the turn writes and applies only where it was written. (Rule 137 items 2, 3, and 5)

## F-109 / Rule 29 Item 109

Unreached obligation: a rule whose trigger was never tested against the turn's own output, so the obligation is discharged by the judgement that the situation did not arise, and the turn's "not applicable" is indistinguishable from a genuine absence. (Rule 138)

## F-110 / Rule 29 Item 110

Approval-word verdict: a per-member verdict that records a visit rather than a check and carries no value that could have differed, so a completed table stands where a performed audit was required and a uniform word conceals a check that never varied with its member. (Rule 139)

## F-111 / Rule 29 Item 111

Inherited artifact role: a baseline, snapshot, saved output, prior-turn file, cached result, or measurement instrument whose scope is assumed from its name or its earlier use rather than tested, so plausible reasoning runs over the wrong evidence and an empty or partial artifact reports as a complete absence. (Rule 140)

## F-112 / Rule 29 Item 112

Purpose-excluding guard: an admission test, precondition, refusal, or degraded path that is internally correct, fails closed, reports itself, and releases everything it acquired, while excluding exactly the population the mechanism was commissioned to serve. (Rule 141)

## F-113 / Rule 29 Item 113

Unstated encoded assumption: a predicate's scope, a default value, a fixed index, an extent, a threshold, or a type width silently asserts a property of every producer of the value it handles, one producer differs, and the expression reads as defensive while behaving as a wrong answer. (Rule 142)

## F-114 / Rule 29 Item 114

Source-inferred derived property: a property whose value is decided by compilation, code generation, layout, linking, loading, expansion, mapping, or dependency initialization is inferred from source text and asserted as fact, and no source reading can expose the mistake because the source is that decision's input rather than its result. (Rule 143)

## F-115 / Rule 29 Item 115

Vacuous verification: a harness or probe whose inputs its own subject would refuse, or whose path is not live in the artifact under test, so its silence or its green result is reported as confirmation of a mechanism it never reached. (Rule 144)

## F-116 / Rule 29 Item 116

Unbounded disclosure and inverted verdict valence: a documented residual, inert marking, unverified status, or open finding applied to the part that mattered, or a diagnostic word such as inert, conservative, defensive, or by design reused as an acceptance argument, so a report reads as rigorous and complete while the deliverable does not perform its stated purpose. (Rule 145)

## F-117 / Rule 29 Item 117

Inapplicable warrant: a refusal, precondition, admission test, or policy whose justification belongs to an operation other than the one the current path performs, so a correct guard prevents work it was never written to govern while the harm it names cannot occur on that path. (Rule 146)

## F-118 / Rule 29 Item 118

Unreopened policy under a new caller: an existing unit's refusals and preconditions re-derived for no one when a change makes it reachable by a caller whose operation differs from the caller set it was written for, with no line of the unit changed and every condition still firing correctly. (Rule 146)

## F-119 / Rule 29 Item 119

Conformance-as-truth: a documented contract accepted because the code implements it, where the contract itself excludes a legitimate caller, input, state, or mode; the finding is the contract, and implementation evidence reads as its rebuttal. (Rule 147)

## F-120 / Rule 29 Item 120

Composed exemption: a finding closed by a justification the reviewer assembled from a paraphrase, a general principle, or an apparent intent, rather than by a named code path or a quoted authoritative clause with its location. (Rule 147)

## F-121 / Rule 29 Item 121

Proof-scope overreach: a result established about one property of a region treated as a clearance for adjacent questions in the same region, none of which was asked or listed, because the proof was difficult and therefore felt like authority. (Rule 148)

## F-122 / Rule 29 Item 122

Use-site classification: a value, flag, status, or mode whose meaning is inferred from the branches that currently consult it, so the obligations its denotation creates are never derived and every later reader inherits the narrower reading. (Rule 148)

## F-123 / Rule 29 Item 123

Live-branch neglect: a branch set whose members are simultaneously unreachable except one, where scrutiny is distributed across the inert siblings and the single executing branch - the whole behaviour of the unit - is examined least. (Rule 149)

## F-124 / Rule 29 Item 124

Purpose-blind falsification: a refutation aimed at a mechanism's reporting, bounds, or diagnostic reachability rather than at the condition under which it performs the purpose it exists for, so a mechanism that never functions passes its own falsification. (Rule 149)

## F-125 / Rule 29 Item 125

Apparatus-as-coverage: a complete, reconciled, gate-satisfying report over a question set the mechanism's own properties never generated, where the report's shape and arithmetic are offered as evidence that the questions were adequate. (Rule 149)

## F-126 / Rule 29 Item 126

Annotation-statement divergence: a constraint, bound, invariant, or guarantee is written into an annotation beside a statement the same change authors, the statement does not satisfy it, and every later reader takes the annotation as a description of the code rather than as a requirement on it. (Rule 150)

## F-127 / Rule 29 Item 127

Unprovided dependency property: the change's own correctness consumes a property of existing code that nothing establishes, and every minimality rule in force argues for leaving the owning line alone. (Rule 151)

## F-128 / Rule 29 Item 128

Silent minimality resolution: two rules point in opposite directions on the same statement and the narrower resolution is taken without the conflict being stated, so the choice is indistinguishable from a rule never applied. (Rule 151)

## F-129 / Rule 29 Item 129

Infallible-by-silence operation: an operation performing fallible work reports nothing, so every caller is reduced to assuming success and the assumption is invisible at every site. (Rule 152)

## F-130 / Rule 29 Item 130

Composite failure collapse: an operation performing several fallible steps reports only that one of them failed, leaving the caller to re-derive the state the operation left behind. (Rule 152)

## F-131 / Rule 29 Item 131

Invented emission: a value is asserted as a literal or a fixed choice where the identical quantity was already computed at the same computation point, and the literal discards the derivation. (Rule 153)

## F-132 / Rule 29 Item 132

Discriminator-omitting key: a value used to identify, select, or match a member of a set omits a field that distinguishes members, so it selects a different member than the one meant and reports success because a member was found. (Rule 153)

## F-133 / Rule 29 Item 133

Inverted candidate precedence: a resolution chain returns from a less authoritative candidate before a more authoritative one has been considered, while every individual branch reads correctly. (Rule 153)

## F-134 / Rule 29 Item 134

Partial-model write-back loss: an artefact carrying content the writer's model does not represent is reconstructed from that model and replaced, discarding the remainder silently, on a path weighted by how often it runs. (Rule 154)

## F-135 / Rule 29 Item 135

Provenance-silent value: a synthesised, substituted, or secondarily sourced value reaches a consumer indistinguishable from an observed one, so a consumer that must treat them differently cannot. (Rule 155)

## F-136 / Rule 29 Item 136

Reachable domain-invalid zero: a resolution chain terminates in the type's default or zeroed state, which is not a valid member of the domain the consumer requires and which the consumer cannot distinguish from a resolved value. (Rule 156)

## F-137 / Rule 29 Item 137

Evidence-in-source inflation: an obligation to record a derivation, verdict, or rejected alternative is discharged inside the source, so each statement arrives wrapped in prose addressed to one change's reviewer and the constraints it carries are hidden among it. (Rule 157)

## F-138 / Rule 29 Item 138

Unreconciled delivery narrative: a report assembled from design intent describes an edit that was never authored or that was authored and reverted, and is indistinguishable from a report assembled from the diff. (Rule 158)

## F-139 / Rule 29 Item 139

Unre-derived question set: a defect survives every pass and is found by the owner, and the audit that missed it is re-run on the next change with the same questions, so the same class escapes again under a different instance. (Rule 159)

## F-140 / Rule 29 Item 140

Ambient-precondition violation: a routine changes the state that binds a resource to its context, and a later operation in the same routine requires exactly that state, while each statement is idiomatic on its own, the failing call's result may even be tested, and the enclosing routine was read in full without being walked as ordered state transitions. (Rule 160)

## F-141 / Rule 29 Item 141

Masked failure by plausible substitute: a failing operation is answered with an alternate behaviour shaped like success, so every later stage proceeds on it, no observer can distinguish it from the primary, and nothing records that the choice was made. (Rule 161)

## F-142 / Rule 29 Item 142

Non-discriminating investigation: rounds of analysis accumulate while no observation can separate two live hypotheses, so the search has no stopping condition other than its cost, and a silence from a path that could have continued without emitting is read as the point of failure. (Rule 162)

## F-143 / Rule 29 Item 143

Category-narrow application: a rule is recorded as inapplicable because the case does not match the rule's named trigger, while the invariant the rule protects is violated by that exact case, and a reach mechanism is mistaken for width because the most exhaustive population production still excludes what a narrow predicate never named. (Rule 163) The catalogue is a minimum, not exhaustive - a mechanism must also be checked against any class its domain implies. A verdict of "not applicable" must be argued from the code, not asserted. This catalogue is additive to the failure-class sweep in Rule 5.1 step 1 and to the code-review trigger's category list; both must be swept. Rules 84-163 (including the Rule 96 addendum, Rules 126-134 on search-surface integrity, class closure, boundary shape, observational totality, suppression justification, flow-claim traceability, verification-input independence, domain-vocabulary ownership, and edit structural fidelity, Rules 135-140 on classification predicate strength, bound provenance, settling-statement scope, obligation reach, verdict substance, and artifact-role verification, Rules 141-145 on served population, encoded assumptions, derived properties, verification admission and reach, and bounded disclosure, Rules 146-149 on the warrant of a condition, the truth of a specification as distinct from its conformance, the scope of a proof and the denotation of a value, and the allocation of scrutiny together with the adequacy of the question set, Rules 150-159 on annotated-statement fidelity, dependency-property reach, failure-channel exposure and composite granularity, emission derivation and key discrimination and candidate precedence, write-back preservation over unmodelled content, provenance visibility, domain-zero reachability, evidence placement, narrative reconciliation against the diff, and post-completion question-set re-derivation, and Rules 160-163 on ambient-precondition provenance through the routine's interior, failures replaced by plausible alternate behaviour, investigative convergence measured by the hypothesis set, and the width of a rule's own predicate) are additive as well and are checked in the same pass. *Failure class: the review sweeps only the failure classes that first come to mind, so the classes that require a baseline - the committed code, the codebase's own model of legitimate behavior, the established comparison form - are missed until a later targeted search finds them one at a time, each turn discovering a single class.* ---
