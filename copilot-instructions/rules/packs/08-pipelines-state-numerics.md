# Pack 08 - Pipelines, State Machines and Numerics (T3)

Purpose: pipeline, state-machine, numeric/geometry, component-flow invariants. Trigger: ingestion->simulation loops, multi-stage transforms, state machines, numerical/spatial code, variant lifecycles, degradation feedback.

### Rule 42 / R-42 [P0] - Ingestion vs temporal evolution
**TRIGGER:** Discrete async ingestion alongside continuous evolution.
**MUST:**
1. Ingestion only parses/validates/buffers intent; no rate/time-integrated evolution with synthetic/dummy/zero delta (dt = 0).
2. Evolution (x_next = x + x_dot * dt) only on authoritative clock/tick with measured dt > 0.
3. Buffered intent persists until released/transitioned/cleared; clock consumes active vector each step.
4. @@NO-EXEMPT: zero/placeholder delta, null duration, synthetic handler calls prohibited @@ALL-SCOPE even if callee clamps.
**EVIDENCE:** Trace: buffer-only ingestion; evolution only dt > 0; intent held to release.
**RED FLAG:** dt = 0.0 handler call -> f(0) == 0 freezes state.
**REFS:** R-44; R-45; A-010

### Rule 44 / R-44 [P0] - Closed-loop pipeline
**TRIGGER:** External stimulus -> buffer/transform engine -> output.
**MUST:**
1. Producer writes external input/intent into identifiable state/buffer.
2. Buffer retains state across async boundaries/ticks until consumed/updated.
3. Engine reads buffer, applies to domain entities on active ticks.
4. Entities flow to presentation/serialization/persistence/dispatch consumer.
5. Producer+consumer without periodic buffer->domain invocation = open-loop defect; prove all 4 stages wired.
6. @@NO-EXEMPT: isolated tests/interfaces never prove pipeline if wire missing.
**EVIDENCE:** 4-stage trace incl. tick-invoked evolution.
**RED FLAG:** Parser buffers, consumer reads entities, loop never evolves them.
**REFS:** R-45; A-101; A-105

### Rule 45 / R-45 [P0] - Symbolic value-flow trace
**TRIGGER:** Proving data-path correctness beyond syntax/typing/branch coverage.
**MUST:**
1. Symbolically propagate concrete values (nominal/non-nominal boundaries, active inputs, positive intervals, extrema) line by line.
2. Compute State_next=f(State_current,Inputs,Δt) per statement; verify State_next≠State_current under stimuli and delta matches spec.
3. State_next≡State_current regardless of stimuli (zero multiplier/dead branch/unassigned var/uncalled mutator) = invariant-identity defect; fix.
4. @@NO-EXEMPT: syntax/typing/branch coverage never substitutes; identity on active path fails.
**EVIDENCE:** Written symbolic trace with concrete values and deltas.
**RED FLAG:** Types/clamps present but identity gives no state change.
**REFS:** R-46; A-012; A-039

### Rule 46 / R-46 [P0] - Liveness ≠ interactive correctness
**TRIGGER:** Reporting interactive/control-system functionality.
**MUST:**
1. Survival/crash-free/polling/throughput never prove functionality; frozen program can show 100% loop stability.
2. Correctness: Stimulus ⇒ ΔState≠0 ⇒ Observable Output Delta.
3. Headless: inject/simulate stimuli (events/update cycles), assert state change over ticks.
4. If impossible: classify "built and liveness-verified only; interactive stimulus-response state transitions unexercised"; name untested paths per Rule 39 + addendum.
5. @@NO-EXEMPT: never call unexercised stimulus-response functional/complete; built+unverified per Rule 39.
**EVIDENCE:** Stimulus-response results or unexercised declaration with paths.
**RED FLAG:** Crash-free loop with no stimulus-driven change.
**REFS:** R-39; R-45; A-012

### Rule 47 / R-47 [P0] - Reset vs active-transition bifurcation
**TRIGGER:** State machine/workflow engine/lifecycle manager.
**MUST:**
1. Bifurcate quiescent re-init (idle/config/pre-execution) from active transition/restart; never bind idle-forcing reset to start/resume dispatch.
2. Start from idle/paused/terminal must yield active progressing phase; never circularly return to pre-start idle.
3. Config/parameter/mode changes are independent mutators never resetting lifecycle.
4. @@NO-EXEMPT: resetting domain variables ≠ lifecycle transition; decouple re-init from target state.
**EVIDENCE:** Trace: start from idle reaches active; reset separate from start.
**RED FLAG:** Start invokes reset -> endless idle loop.
**REFS:** A-021; A-034; A-103

### Rule 51 / R-51 [P1] - Reflection perturbation
**TRIGGER:** Kinematic/optical/trajectory/collision/boundary reflection.
**MUST:**
1. Never yield v_tangential=0 or collinear trajectory (θ_bounce=0.0) eliminating variance.
2. If |θ|<ε, ε>0: deterministic sign-preserving θ=+ε if v_tangential≥0, θ=-ε if v_tangential<0.
3. Repeated reflections between opposing parallel boundaries cannot enter infinite 1-D/dead-center oscillation.
4. @@NO-EXEMPT: exact collinear/dead-center impacts never ignorable; quantized integration hits midpoints.
**EVIDENCE:** Threshold branch with ±ε; parallel-boundary guarantee.
**RED FLAG:** Midpoint impact (offset=0.0) -> infinite single-axis bounce.
**REFS:** R-63; A-032; A-100

### Rule 52 / R-52 [P1] - Multi-entity aggregation
**TRIGGER:** Telemetry/status/metrics/termination over dynamic entities.
**MUST:**
1. Aggregate across all active entities via formal reduction.
2. Never query only index-0 assuming single entity or first = max/latest/authoritative.
3. Spawn/destroy keeps derived metrics synced to living population; empty collections use identity values.
4. @@NO-EXEMPT: multi-entity configs never edge cases; collection-wide by default.
**EVIDENCE:** Full-active-set aggregation; empty-collection identity handling.
**RED FLAG:** Status reads collection[0]; stale/zero when primary dies.
**REFS:** A-105; A-106; A-107

### Rule 56 / R-56 [P1] - Constraint cache invalidation
**TRIGGER:** Iterative constraint solver/collision resolver/packing/graph positioning.
**MUST:**
1. Loops over N>1 constraints/colliders/barriers: never test i+1 against pre-loop cached coordinates/bounds.
2. Immediately update coordinates/bounding topology after each step before next test.
3. @@NO-EXEMPT: single-constraint benchmarks zero evidence for compound sequential invalidation.
**EVIDENCE:** Loop updates coordinates/bounds before each next test.
**RED FLAG:** Constraint 2 uses stale bounds -> pushed into barrier 1; oscillation.
**REFS:** R-45; A-104

### Rule 59 / R-59 [P1] - Single authority for atomic actions
**TRIGGER:** Discrete atomic actions (transactions/commands/emissions/discharges).
**MUST:**
1. Evaluate triggers and dispatch atomic actions in exactly one authoritative domain layer.
2. Subordinate wrappers never duplicate trigger evaluation/side effects; no independent polling of same input.
3. @@NO-EXEMPT: cross-tier distribution guarantees duplicate execution/desynced counters/phantom effects.
**EVIDENCE:** Single trigger/dispatch site; no subordinate polling.
**RED FLAG:** Entity and engine both act on same flag; double decrement.
**REFS:** R-52; A-105

### Rule 61 / R-61 [P1] - Trails bounded by traveled distance
**TRIGGER:** Trail/tail/history geometry projected backward along velocity.
**MUST:**
1. Clamp trail length to min(length, traveledDistance).
2. Never project trails backward through birth/spawn origin in early frames.
3. @@NO-EXEMPT: steady-state formulas (t≫0) invert geometry at birth (t->0).
**EVIDENCE:** Clamp min(length, traveledDistance); frame-1 trace shows no backward projection.
**RED FLAG:** velocity×lifetime on frame 1 projects behind spawn origin.
**REFS:** R-51; A-034

### Rule 63 / R-63 [P1] - Interior-origin ray fallback
**TRIGGER:** Raycast/bounding-volume intersection/convex-hull tests.
**MUST:**
1. Ray inside primitive (t_min<0): well-defined fallback normal (e.g. -ray.direction), never (0,0,0).
2. Normals/reflections stay non-zero and normalized across all origins incl. interior and vertex/edge alignment.
3. @@NO-EXEMPT: assuming exterior origins yields zero normals/crashes on intersect/spawn inside bounds.
**EVIDENCE:** t_min<0 fallback normal; normalization guarantee across configurations.
**RED FLAG:** Interior origin -> zero normal -> divide-by-zero -> NaN.
**REFS:** R-51; A-108

### Rule 0.58 Addendum 10 / A-010 [P1] - Day-1 integration/interruption/buffers
**TRIGGER:** Continuous integration, interactive ingestion/session lifecycle, structured buffers.
**MUST:**
1. No single-step frame-delta integration for high-velocity state; multi-sub-step from line 1 with max sub-step displacement < bounding threshold of transitions/boundaries/interaction zones; no tunneling/breach/missed transition.
2. No unchecked/stateful input polling without active context verification; dispatchers/session loops on context loss/focus shift/activation change/interruption immediately reset/clear transient input queues/active states/in-flight ops.
3. Binary parsing/synthesis/I/O: compile-time structural validation, aligned typed views, bounds-checked sub-views, zero raw unaligned pointer manipulation.
4. @@ALL-SCOPE; @@NO-EXEMPT; mandatory Day-1/Turn-1.
**EVIDENCE:** Sub-step sizing calc; interruption clearing proof; typed bounds-checked views.
**RED FLAG:** Single-step tunneling; focus loss leaves stuck input; unaligned parsing.
**REFS:** R-42; A-024; A-103

### Rule 0.58 Addendum 11 / A-011 [P1] - Units & composite pipelines
**TRIGGER:** Boundary crossing distinct measurement spaces/frames/units; multi-tier transform/serialization pipelines.
**MUST:**
1. Distinct-space/frame boundaries enforce explicit/typed/validated unit conversion; no raw scalar interchange without dimensional validation/unit tagging.
2. Never audit intermediate stage as terminal; trace T_total=T_n∘...∘T_1 incl. downstream transforms/runtime scalings/driver virtualizations/host transforms.
3. Stage output domain matches next consumer input domain.
4. @@NO-EXEMPT: unnamed units/formats never permit unvalidated scalars; differing frames need explicit conversion.
**EVIDENCE:** Per-boundary conversion; composite trace incl. all scalings; matched domains.
**RED FLAG:** Intermediate assumed final; double-scaled/clipped output.
**REFS:** A-012; A-076; A-110

### Rule 0.58 Addendum 12 / A-012 [P1] - No nominal-environment assumptions
**TRIGGER:** Code dependent on host scale/density/geometry metrics.
**MUST:**
1. Never assume unity scale/static density/fixed aspect/default alignment/integer multiplier; host metrics are dynamic runtime variables for geometry/timing/sizing/serialization.
2. Layout/transform pipelines incorporate runtime scaling/density ratios/geometry shifts from line 1; adapt without clipping/truncation/distortion.
3. Verification traces non-nominal/fractional/transformed environment states, not only nominal baselines.
4. @@NO-EXEMPT: nominal-default behavior never proves general correctness.
**EVIDENCE:** Dynamic metric parameterization; non-nominal test traces.
**RED FLAG:** Only 1:1 tested; breaks under fractional scaling.
**REFS:** A-011; R-45; A-110

### Rule 0.58 Addendum 21 / A-021 [P1] - Pacing high-impact transitions
**TRIGGER:** Milestone/phase completion/boundary reset/terminal/stage transitions.
**MUST:**
1. Never transition in 0ms tick without pacing; intermediate transition state with countdown timer/visual-auditory feedback/lifecycle delimiters.
2. Reposition entities/relaunch only after pacing delay completes.
3. @@ALL-SCOPE; @@NO-EXEMPT.
**EVIDENCE:** Transition state with countdown; reset after timer.
**RED FLAG:** 0ms reset without pacing phase.
**REFS:** R-47; A-034

### Rule 0.58 Addendum 24 / A-024 [P1] - Simulation memory & bounded search
**TRIGGER:** Real-time simulation loops; predictive trajectory/reflection/raymarching/root-finding.
**MUST:**
1. Pre-reserve max capacity for dynamic containers (entities/history/pools/trails) at init/reset; no heap allocation in integration cycles.
2. Deterministic iteration bounds + range clamping (O(1)) on predictive trajectories/bounces/raymarching/root-finding; guarantee time limits/stability at all incident conditions.
3. @@ALL-SCOPE; @@NO-EXEMPT.
**EVIDENCE:** Reserves at init/reset; explicit bounds+clamps per loop.
**RED FLAG:** Update-loop reallocation -> latency spikes; unbounded loop.
**REFS:** R-42; A-039; A-101

### Rule 0.58 Addendum 32 / A-032 [P1] - Vector normalization & scalar parity
**TRIGGER:** Mutating/scaling/adding orthogonal vector components.
**MUST:**
1. Impulses/angular deflections/orthogonal transfers: re-normalize resultant vector and clamp to authoritative max scalar magnitude.
2. Vector+scalar tracker models enforce |v⃗|≡v_scalar across 100% of mutation paths; no drift/exceeding limit.
3. @@ALL-SCOPE; @@NO-EXEMPT.
**EVIDENCE:** Per-mutation normalize/clamp; magnitude-parity checks.
**RED FLAG:** One-axis impulse unre-normalized; speed exceeds max, tracker desyncs.
**REFS:** R-51; A-100; A-104

### Rule 0.58 Addendum 34 / A-034 [P1] - Transitional spatial anchoring
**TRIGGER:** Entities in transitional/celebration/milestone/non-active phases.
**MUST:**
1. Immediately anchor transitioning entities to valid topological reference points line 1; never detached/out-of-bounds/unanchored/discontinuous.
2. Timed transitions: anchored entities track moving parent frames continuously real-time; no detachment/snap at phase end.
3. Transitional/pacing states support responsive interaction for immediate advancement without forced delay.
4. Reset while suspended/paused/transitional syncs resumption targets; no stale pre-reset resumption.
5. @@ALL-SCOPE; @@NO-EXEMPT.
**EVIDENCE:** Entry anchoring; per-frame parent tracking; interaction handler; resumption sync.
**RED FLAG:** Entity out-of-bounds during countdown, teleports at start.
**REFS:** R-47; A-021; A-108

### Rule 0.58 Addendum 39 / A-039 [P1] - Monadic pipeline composition
**TRIGGER:** Fallible result abstractions for sequential init/allocation/workflows.
**MUST:**
1. Compose fallible workflows as declarative monadic chains with functional combinators across success/failure; never imperative guard/unwrap ladders.
2. Linear monadic pipelines: intermediate failure short-circuits deterministically; no partial init.
3. Boundary crossings: transform domain errors/map payloads via monadic combinators, not manual unwrap/rewrap.
4. @@NO-EXEMPT: absent named syntax never permits unwrap ladders; mandatory across 100% of fallible sequential workflows.
**EVIDENCE:** Monadic chains/combinators; no unwrap ladder.
**RED FLAG:** Step-by-step guard unwrapping of result.
**REFS:** A-011; A-041; A-024

### Rule 0.58 Addendum 41 / A-041 [P1] - Declarative range views
**TRIGGER:** Iteration/indexing/filtering/transforms where range-view facilities exist.
**MUST:**
1. Lazy range factories for bounded loops/stepping/generators instead of integer counters.
2. Structured-binding view adapters over typed spans (index+element) instead of manual index arithmetic/offset deref.
3. Replace in-loop filter branching with composable filter pipelines.
4. Standard range algorithms for clear/fill/search/transform, not manual loops.
5. Lazy projection views eliminate intermediate allocations.
6. @@ALL-SCOPE; @@NO-EXEMPT: never claim manual loops simpler/performant where zero-overhead ranges exist.
**EVIDENCE:** Views/adapters/algorithms; zero intermediate allocations.
**RED FLAG:** Imperative loop with manual indices and early-exit continues.
**REFS:** A-039; A-012

### Rule 0.58 Addendum 76 / A-076 [P0] - Derived representations & validator closure
**TRIGGER:** Change to quantity's domain/range/precision/format/acceptance window or transport/clamp/quantization/validation bound.
**MUST:**
1. Search codebase for another representation; never rely on recall.
2. Enumerate derived representations by code read (computer, source, transform, reader); search maintained-copy readers.
3. Enumerate validators against them + load-bearing bound; widened input+clamping rejects valid; narrowed+old-range accepts excluded; both defects.
4. Apply change to every representation; complete when all hold it and validator verdicts on representative inputs re-derived by substitution through new code, not assertion.
5. End-to-end claims need validator closure: functional trace crosses every gate producer->terminal consumer incl. derived-representation comparisons; stop at transport = partial; name gates or unverified.
6. @@NO-EXEMPT: resolve ambiguity about second representation by search; @@ALL-SCOPE.
**EVIDENCE:** Representation list, validators+bound, substituted-input verdicts, gates crossed.
**RED FLAG:** Transport widened, model still clamps; middle validator inverts.
**REFS:** R-4; R-21; A-011; A-077

### Rule 0.58 Addendum 77 / A-077 [P0] - Effect-class exhaustion & bound attribution
**TRIGGER:** Guarding an effect or claiming path/channel bounded.
**MUST:**
1. Define guarded effect (any path quantity reaches state); enumerate mechanisms (direct/derived/creation-init/data-driven/config-driven/relay) by mechanism, not first failing API.
2. Propagate bounds through derived quantities: bounding one term doesn't bound result; gap in any term = gap.
3. Attribute cited bound to exact boundary (serialization/transport/API acceptance/state/consumer input); verify hazard crosses it; transmitted bound never constrains API/composed values.
4. Verify compensating control constrains exact quantity reaching hazard (not same-named/related) by reading implementation/tracing exposure.
5. Completion gate: per mechanism bound/gate+verdict; unlisted mechanism = unverified, not exempt.
6. @@NO-EXEMPT: unverified coverage is open channel, not closed; @@ALL-SCOPE.
**EVIDENCE:** Mechanisms+bound/gate+verdict; boundary attribution; control read.
**RED FLAG:** Entry guarded, transport bound cited for unenumerated channels.
**REFS:** R-66; R-67; R-73; A-076

### Rule 0.58 Addendum 99 / A-099 [P1] - Variant lifecycle invariance
**TRIGGER:** Reset/cleanup/re-init/deserialization/recovery/compaction/recycling on polymorphism/specialized schemas.
**MUST:**
1. Query active type discriminant; dispatch each lifecycle op to that variant's config routine.
2. Shared base/fallback never invokes one concrete subtype init universally; defaults set neutral invariants (cleared flags/zeroed rates/init counters) or branch on tag to reload variant parameters (extents/capacities/thresholds/bounds).
3. Assert subtype invariants (counts/capacities/operational bounds/protocol versions) strictly identical before/after.
4. @@ALL-SCOPE (OOP/tagged unions/sum types/enum-discriminated/DOD/ECS); @@NO-EXEMPT.
**EVIDENCE:** Discriminant dispatch per op; before/after invariant assertions.
**RED FLAG:** Reset runs basic init for all, 64MB buffer -> 4KB.
**REFS:** R-47; A-034

### Rule 0.58 Addendum 100 / A-100 [P1] - Dual-channel parity
**TRIGGER:** Adjustments/offsets/feedback across paired/mirrored subsystems across symmetry axis/partition boundary/complementary path (ingress/egress, L/R, primary/secondary, up/down).
**MUST:**
1. Derive response sign from each channel's local frame/basis/directional parity (±1); never one uniform formula.
2. Never share scalar excitation/adjustment across opposing orientation/inverted polarity/complementary roles; compute each branch on its relative basis.
3. Full-scale positive/negative perturbation test on both branches; symmetric/balanced/phase-aligned, not destructive/inverted.
4. @@ALL-SCOPE; @@NO-EXEMPT: structural similarity never excuses identical signed response.
**EVIDENCE:** Per-branch sign derivation; extreme-input results per branch.
**RED FLAG:** Same positive delta to ingress/egress; inverse coefficient starves egress.
**REFS:** A-032; A-034; R-51

### Rule 0.58 Addendum 101 / A-101 [P1] - Single-source attenuation
**TRIGGER:** Convergence loops/rate controllers/smoothing filters/relaxation solvers.
**MUST:**
1. One calibrated attenuation mechanism (linear limiter OR exponential decay); combining both only as proven integrated non-collapsing transfer function.
2. Prohibit secondary "stabilization" multipliers/clamps (val*=factor) atop existing damping under any pretext.
3. Decay dimensionally consistent, calibrated to elapsed dt; no sampling-frequency collapse; tuning params in config not inner-loop magic numbers.
4. @@ALL-SCOPE; @@NO-EXEMPT: extra damping without integration = structural defect.
**EVIDENCE:** Single formula; dt calibration; config params; no compound multiplier.
**RED FLAG:** EMA (rate*0.95)+linear (rate-=100kbps) collapses estimate to zero.
**REFS:** A-024; R-45

### Rule 0.58 Addendum 102 / A-102 [P0] - Orthogonal attribute bounds
**TRIGGER:** Multi-attribute queries/containment/filter keys/multidimensional ranges/authorization predicates.
**MUST:**
1. Gate every orthogonal dimension of bounded volume/interaction zone unless requirement explicitly specifies unbounded columnar projection; omitted axis (elevation/depth/partition level) turns volume/hypersphere into infinite prism.
2. Incorporate all specified finite bounds/params (bounds/min-max/capacity/tenant-scope-tier) into predicate.
3. Multi-factor metric predicates (elapsed time/throughput/error budget/permission tier): gate all relevant dimensions; no partial-metric approval.
4. @@ALL-SCOPE; @@NO-EXEMPT: "usually constant/planar" never excuses omission.
**EVIDENCE:** Predicate gates every dimension/bound.
**RED FLAG:** tenant_id checked, environment omitted; staging mutates production.
**REFS:** A-011; R-63; A-106

### Rule 0.58 Addendum 103 / A-103 [P1] - State exit & ingress provenance
**TRIGGER:** Shared state/mode reachable from workflows with differing intents/severity (maintenance vs emergency failover; caching vs blocking RPC).
**MUST:**
1. Store explicit ingress provenance token/continuation tag whenever shared state is reachable by multiple triggers.
2. Exit evaluates token, routes to context-appropriate state (idle after maintenance; recovery diagnostics after emergency halt); no universal exit.
3. Never justify context-blind exit via "memoryless state machine": bifurcate into context-specific states (State_A/State_B) or record token; one hardcoded exit = catastrophic.
4. @@ALL-SCOPE; @@NO-EXEMPT: reusing state/handler without auditing exit routing is critical defect.
**EVIDENCE:** Token written at entry, evaluated at exit; per-origin routing branches.
**RED FLAG:** Disconnect-suspension state flushes when reused as throttling.
**REFS:** R-47; A-021; A-034

### Rule 0.58 Addendum 104 / A-104 [P0] - Mutation before clamping
**TRIGGER:** Discontinuous transforms (wrap/index roll-over/scale re-base/partition migration) plus boundary enforcement (clamping/assertions/filtering/validation).
**MUST:**
1. Discontinuous transform strictly before range clamping/boundary assertions/containment checks in same cycle.
2. No "converges next cycle": downstream consumers (spatial index/query dispatch/constraint resolution/validation/telemetry/display) run immediately this cycle; all state meets boundary invariants at pass end.
3. Mutations on invariant-manifold/sub-space data touch only unconstrained dimensions.
4. @@ALL-SCOPE; @@NO-EXEMPT: intra-stage sequence is structural invariant.
**EVIDENCE:** Ordering trace (transform before clamp in same cycle); final invariants hold.
**RED FLAG:** Clamp to buffer_size-1 then wrap (offset+len)%buffer_size -> OOB write.
**REFS:** A-032; A-034; A-076

### Rule 0.58 Addendum 105 / A-105 [P0] - Accumulator conservation & allocation
**TRIGGER:** Multi-stage deltas/corrections/penalties/rebalancing; quota/budget/command distribution across channels.
**MUST:**
1. Each derived delta/factor/penalty/adjustment accumulates in exactly one designated variable at one stage; never fold upstream while re-applying downstream (or scaled/inverted/secondary derivative).
2. Distribution: filter active/enabled channels; divide quota strictly by N_active; never assign non-zero quota/command to disabled/non-participating channels; never divide by N_total.
3. Trace delta origin->ultimate sink before commit; no consumer reads both pre-adjusted accumulator and separate delta.
4. @@ALL-SCOPE; @@NO-EXEMPT: "small"/"conservative buffer" never excuses double-accumulation.
**EVIDENCE:** Origin-to-sink trace; single accumulation point; channel filter+N_active divisor.
**RED FLAG:** Surcharge deducted at authorization and settlement; rebates divided by total terminals.
**REFS:** R-44; R-52

### Rule 0.58 Addendum 106 / A-106 [P1] - Metric addressing & role gating
**TRIGGER:** Directional feedback/routing/moment arms/selective constraints across heterogeneous components.
**MUST:**
1. Never hardcode roles/signs/behaviors to positional indices (index 0=leader); fixed size/order no excuse; derive reactions/routing/adjustments from metric properties/coordinates/offsets to centroid (Δx=x_i-x_centroid)/capability flags; offset-centroid topos: positional sign flips invert reactions.
2. Specialized actuation/locking/buffering/throttling/transitions test each component's role/capabilities/config (read-only/read-write, active/standby, ingress/worker, primary/replica, driven/non-driven, steerable/fixed); no uniform actuation or position-assumed truncation.
3. Test odd/single-node/offset-centroid/shuffled topos: zero-offset components yield zero differential reaction.
4. @@ALL-SCOPE; @@NO-EXEMPT.
**EVIDENCE:** Coordinate/role-derived formulas+signs; role predicate; asymmetric test.
**RED FLAG:** Freeze on all nodes; migration assumes index 0=master; corrupts after sort.
**REFS:** R-52; A-100; A-102; A-107

### Rule 0.58 Addendum 107 / A-107 [P1] - Fault isolation & flow feedback
**TRIGGER:** Component fault/degradation/latency spike/exhaustion in aggregate system.
**MUST:**
1. Evaluate degraded params (throughput/latency/error budget/resistance/friction) per component; never mask with aggregate global scalar on parent.
2. Feed localized degradation/drag/backpressure closed-loop into parent's rate equations/consumption velocity/limiters/schedulers as summed explicit subtractive rate penalty/deceleration; parent at nominal rate while leaves degrade = decoupled, prohibited.
3. Telemetry/queries reflect BOTH localized leaf fault AND parent throughput reduction; neither local-only nor global-only.
4. @@ALL-SCOPE; @@NO-EXEMPT.
**EVIDENCE:** Per-component degradation; explicit subtractive coupling; dual telemetry.
**RED FLAG:** Global slowdown throttles healthy partitions while saturated socket accepts at full rate -> OOM.
**REFS:** R-52; A-099; A-105

### Rule 0.58 Addendum 108 / A-108 [P1] - Transform resolution & projection
**TRIGGER:** Accessors/telemetry/boundary probes reporting sub-component state/position/geometry in hierarchy.
**MUST:**
1. Queries implying interaction boundary/surface contact/world-space constraint evaluate full hierarchy: root frame, parent matrix, attachment offset, dynamic articulation displacement, runtime deflection/compression, projection onto boundary constraints; never substitute rigid anchor/unprojected nominal point; raw attachments named structural anchors.
2. Never return nominal rest offsets/unprojected coords leaving contacts floating/clipping; in init/constructors/rest resets resolve+project contacts onto valid boundary planes before first cycle/query; no uninitialized/zeroed (0,0,0)/floating rest points pre-execution.
3. Audit consumers (partitioners/hit-testing/triggers/telemetry/proximity): coords match boundary plane, not anchor/rest offset.
4. @@ALL-SCOPE; @@NO-EXEMPT.
**EVIDENCE:** Transform chain; init-time projection; consumer audit list.
**RED FLAG:** Hit-test omits scroll/transform scale; bounds (0,0) before layout.
**REFS:** A-034; A-011; R-63

### Rule 0.58 Addendum 109 / A-109 [P1] - Partition boundary & occlusion gating
**TRIGGER:** Partitioned/multi-tier/multi-resolution systems (tiered caches/spatial indexes/LOD/arenas) or primary+secondary signals.
**MUST:**
1. Terminal attenuation/eviction/fade-out only at outermost partition (tier == max_tier); internal interfaces keep C^0/C^1 continuity, zero attenuation/clipping/dropout; inter-tier smoothing blends adjacent samples, never decays toward default/unmasked value (e.g. 1.0) at internal seams.
2. Gate every secondary term dependent on primary visibility/active state by primary attenuation/occlusion mask; never accumulate unmasked secondary/ambient/speculative/indirect terms while primary occluded/invalidated.
3. Cross-seam probe yields constant/smoothly blended output, no spikes/dropouts/spurious triggers.
4. @@ALL-SCOPE; @@NO-EXEMPT.
**EVIDENCE:** tier==max_tier guard; primary mask on secondary terms; seam probe.
**RED FLAG:** L3 falloff hits L1/L2 seam; speculative terms leak past invalid mask.
**REFS:** A-102; A-034; A-076

### Rule 0.58 Addendum 110 / A-110 [P1] - Asymmetric topology & protocol parity
**TRIGGER:** Asymmetric topology/eccentric capacity; paired balancing; procedural binary/graph/network serialization.
**MUST:**
1. Static baseline allocations (budgets/shares/pools/quotas/slices) from lever equilibrium (ΣF=0, ΣM=0) about actual center of mass/pivot/capacity centroid; never naive 1/N across asymmetric nodes.
2. Never configure/evaluate paired balancing/dual-channel sync/cross-coupling (dual-master/differential locks/anti-roll) on unpaired asymmetrical topologies; unpaired node: coupling = zero, evaluation bypassed.
3. Procedural binary layouts/graph meshes/network frames: verify ordering parity (endianness/vertex winding/matrix layout/coordinate handedness/traversal direction) against host runtime/API standard on every primitive element; no ad-hoc inversion.
4. @@ALL-SCOPE; @@NO-EXEMPT.
**EVIDENCE:** Equilibrium-derived baseline; coupling-zero/bypass; per-primitive parity checks.
**RED FLAG:** 33.3% split across 3 asymmetric nodes; dual-master deadlocks on unpaired sidecar; LE over BE socket.
**REFS:** A-011; A-012; A-100
