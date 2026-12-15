# Pack 07 - Concurrency, Async and Lifecycle (T3)

Purpose: fault/re-entry, async lifetimes, input state, host loops, cross-boundary state, guards, teardown. Trigger: fault handlers, async drivers/workers/queues, input, message pumps, dispatch/callback lifetimes, release.

### Rule 37 / R-37 [P0] - Fault-handler cleanup re-entry

**TRIGGER:** Fault-handler cleanup releases resources.
**MUST:**
1. List every released resource and its release API.
2. Prove each release API cannot fault on the trigger condition: no broken-state dependence, no re-entry into the faulted transition, no need for corrupted shared state.
3. If a release can fault, nest a handler abandoning the resource on second fault so outer failure stays bounded.
**EVIDENCE:** Release list; nested-handler proof.
**RED FLAG:** Cleanup re-enters faulted code, faults again, escapes as termination.
**REFS:** R-38; R-65; C-B

### Rule 38 / R-38 [P0] - No throws in fault-tolerant paths

**TRIGGER:** Bounded-failure code: no-throw/SEH/error-return path.
**MUST:**
1. Contain no operation raising an unhandled exception (throwing allocation, length-changing container op, throwing conversion) unless caught into the same bounded failure path.
2. Use guarded allocation returning failure, or catch/map the exception into that bounded failure path.
3. Prevent unhandled exceptions crossing no-throw functions/structured-exception blocks, where language exceptions are not caught.
**EVIDENCE:** Throwing-op list; guard/catch proof.
**RED FLAG:** Throwing alloc under pressure terminates despite bounded contract.
**REFS:** R-37; R-2

### Rule 48 / R-48 [P0] - Async buffer lifetime & teardown

**TRIGGER:** Async host subsystems/devices/DMA/kernel queues.
**MUST:**
1. Give every submitted buffer unique ownership per in-flight transaction; never share/reuse across concurrent async operations. Keep backing memory pinned, stable against relocation/resize/reallocation while active.
2. Never deallocate/recycle/remove request header/descriptor/backing buffer from tracking just because a completion flag/callback/elapsed time suggests completion. Invoke platform formal unregistration; verify full lock-ownership relinquishment before destroy/recycle.
3. Never abruptly terminate handles/close channels with async transactions in flight. Abort, then bounded async polling drain with thread yields so drivers/queues complete pending buffers before handle destruction without deadlock.
4. Elapsed time/callback/status bit never replaces driver-level verification; keep memory pinned/valid until formal yield. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Ownership map; unregister proof; drain code.
**RED FLAG:** Shared buffer overlap or in-flight handle close: corruption/fault.
**REFS:** R-57; A-031

### Rule 50 / R-50 [P1] - Unconditional input release & priority

**TRIGGER:** Discrete triggers + continuous streams in event/command/interactive system.
**MUST:**
1. Release handlers and lifecycle interruption boundaries unconditionally clear active intent/asserted flags across every entity, client, viewport buffer. Never gate release on current mode/state.
2. With multiple modalities/streams affecting one parameter, enforce explicit priority arbitration: discrete intentional actions immediately override/suppress continuous updates; continuous tracking applies only with no active discrete command.
3. Every lifecycle boundary transition deterministically purges/resets all transient input queues and asserted flags across 100% of buffers.
4. Release/cleanup is globally idempotent and state-agnostic; never assume release occurs in the activation mode/state.
**EVIDENCE:** Release/arbitration/purge traces.
**RED FLAG:** Mode-gated release leaves held input stuck after mode switch.
**REFS:** R-55; R-66; A-018; A-033

### Rule 57 / R-57 [P1] - Multi-state async ring lifecycle

**TRIGGER:** Async hardware rings/DMA/audio queues/descriptors.
**MUST:**
1. Never model multi-state hardware queues as binary `DONE`/`NOT DONE`.
2. Model uninitialized, prepared/registered, queued/in-flight, completed/done. Wait/submission loops test explicit in-flight state (e.g., buffer actively queued), never infer busy from an unset completion flag.
3. Never poll inverted completion flags on unsubmitted/fresh buffers; deadlocks/starves queues at startup. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Four-state predicates.
**RED FLAG:** Unset pre-submit completion bit blocks forever.
**REFS:** R-48; R-58

### Rule 58 / R-58 [P1] - OS threading apartment invariants

**TRIGGER:** Platform threading/windowing/event loops.
**MUST:**
1. Strictly enforce host platform's threading model, including single-threaded apartment isolation for UI/window message pumps.
2. Never apply multi-threaded init to single-threaded dispatchers without verifying platform message-pump contracts. Windowing/clipboard/drag-drop/UI-swapchain loops require single-threaded apartment isolation to prevent re-entrancy deadlocks.
3. Multi-threaded flag passing smoke tests still violates apartment contract and fails on modal resize/nested dispatch. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Apartment-match trace; modal check.
**RED FLAG:** Multi-threaded main flag deadlocks resize/nested modal dispatch.
**REFS:** R-57; R-64; A-035

### Rule 60 / R-60 [P1] - High-frequency loop allocation bounds

**TRIGGER:** High-frequency loops/message dispatchers/per-tick updates.
**MUST:**
1. Prohibit dynamic heap allocation (`new`, `malloc`, heap collections) inside per-event ingestion routines and high-throughput polling loops.
2. Use fixed-size compile-time-aligned stack structures or preallocated ring buffers for all variable-sized OS queries/event payloads.
3. RAII correctness never justifies heap collections; allocator contention, cache thrashing, micro-stutter. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Zero-heap hot-loop audit.
**RED FLAG:** Per-event heap alloc causes contention/stutter.
**REFS:** A-019; R-48

### Rule 64 / R-64 [P1] - Cross-boundary state observers

**TRIGGER:** Cross-module signal written/mirrored or gains reader/writer; local copy still mirrors.
**MUST:**
1. Before write/mirror/new reader/writer, enumerate every intended observer across module boundaries both directions, including unauthored: every site that must skip work, prevent re-entry, terminate, or change behavior while set, named by module/function/read path. Cover current/future observers; missing access is gap.
2. Give each observer a channel: one shared source of truth or explicit bridge (interface method/callback/shared sync primitive/message) with read path verified by reading observer code. Prohibit independent duplicates with no channel and one-sided channels.
3. Pair every writer with its observers and every observer with its writers; name both directions in response. Unseen writer is dead; unreachable observer never triggers.
4. Re-verify reachability at completion: each module observes the other's state via named channel, not its own copy.
5. No exemption via authorship/visibility/scope: private/static/local state, "obvious" observers, or responsibility elsewhere. Verify attributed channel by reading that module.
**EVIDENCE:** Writer/channel table; read paths.
**RED FLAG:** Local-only copies hide state; suppression fails, faults stack.
**REFS:** A-061; R-65; A-068

### Rule 65 / R-65 [P0] - Re-entrancy guard destructive action

**TRIGGER:** Re-entrancy/recursion/latch guard while environment runs.
**MUST:**
1. Determine re-entry guaranteed by guarded operation's continuation: enumerate pumps/loops/timers/pollers/callbacks on every thread while state persists; trace re-invoking guarded code. If guaranteed/possible, items 2-4 apply; if none, state evidence and re-verify runtime continuation at completion.
2. Make guarded work skippable on re-entry: return early, defer, or no-op it so normal continuation cannot reproduce the fault and first signal stays readable.
3. Reserve destructive actions (terminate/abort/disable/fail) for genuinely distinct new failure continuation cannot produce. If guard cannot distinguish original-cause repeat from new failure, destructive branch must not exist; documented terminate intent does not make repeat distinct.
4. Verify from user's viewpoint that purpose survived: first signal stays readable while pump/loop continues. Guard killing process on second iteration of its own loop fails its purpose.
5. No exemption via another thread, re-entry possible not guaranteed, guard predating continuation, or documented destructive behavior.
**EVIDENCE:** Continuation trace; repeat action; signal check.
**RED FLAG:** Guaranteed repeat triggers destructive branch, hides first signal.
**REFS:** R-37; A-068; C-B

### Rule 66 / R-66 [P1] - Ambient-condition entry containment

**TRIGGER:** Transient ambient blocking condition: modal loop/lock/teardown/half-init/context loss.
**MUST:**
1. Enumerate entry points from condition, not change: from trigger (pump/timer/poller/callback/message handler), trace what runs while persists: per-update/per-message/focus/activation/input routing/background drains/deferred actions. Separate from Rule 67's operation-set.
2. Gate every entry point able to reach hazardous mechanism during condition, at entry-point top, before affected-state access, on every thread that can run it. A subset leaves ungated sibling; verify attributed gate by reading that module's gate.
3. State allow/block sets explicitly in response, traced to named enforcing entry point. Path in neither set is unverified, not exempt.
4. Re-check enumeration whenever later change adds a caller; new call site reopens hole unless gated.
5. No exemption via brief/rare duration, single-threadedness, one-function scope, ownership elsewhere, performance cost.
**EVIDENCE:** Entry inventory; allow/block gates.
**RED FLAG:** Nearby-only gates leave per-update/message/focus siblings open.
**REFS:** R-67; R-50; R-55; A-071

### Rule 67 / R-67 [P1] - Guarded-operation invocation exhaustion

**TRIGGER:** Guarded failing operation; all invoking sites/equivalents.
**MUST:**
1. Enumerate every invocation of operation/equivalents: search name and all transitively reaching methods, including commands/config/lifecycle/background paths. Equivalents: any operation producing same failure via another entry; subject is failure class, not first exhibiting function. Separate from Rule 66.
2. Guard each site or record exemption in response with reason derived from reading call path, not asserted. Argue reachability claims ("cannot occur") from traced code. Sites left unguarded as "best-effort" remain defects.
3. Prefer boundary: guard common choke point once; guard each independent path separately.
4. Re-run enumeration at completion; guard incomplete until response names every invocation site and verdict.
5. No exemption via indirection/dynamic dispatch/authorship: callbacks, virtual dispatch, reflection, config paths enumerated like direct calls; unauthored sites in scope when reaching guarded operation.
**EVIDENCE:** Invocation list; per-site verdicts.
**RED FLAG:** Primary path guarded while command/config/background path open.
**REFS:** R-66; R-64; A-072

### Rule 0.58 Addendum 18 / A-018 [P1] - Multi-source input multiplexing

**TRIGGER:** Discrete physical inputs feed aggregated intent via multiple sources/bindings.
**MUST:**
1. Two-tier input: raw handlers and polling dispatchers strictly record/store discrete physical activation state of each hardware input/signal/channel in a dedicated physical hardware state store.
2. Compute logical intents (directional vectors, continuous velocities, activation desires, action triggers) dynamically in simulation/update cycle from the aggregate store; never mutate logical intent directly in raw callbacks.
3. Releasing an alternative/duplicate/secondary physical input mapped to an action must never cancel active intent while another mapped input remains physically asserted.
4. On session focus loss or lifecycle boundary transition, deterministically clear all physical input states in the store, neutralizing derived intent vectors with no dangling state.
5. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** State writes; aggregate intent; release test.
**RED FLAG:** Alt-binding release cancels intent while primary held.
**REFS:** R-50; A-033

### Rule 0.58 Addendum 31 / A-031 [P0] - Async boundary lifetimes anti-UAF

**TRIGGER:** Host buffers/descriptors/state sent to async contexts/drivers/DMA/workers.
**MUST:**
1. When async drivers/workers/subsystems reference host buffers/structures, owning container's destructor/teardown/invalidation handler deterministically cancels, aborts, drains all in-flight async operations before deallocating underlying memory.
2. Transitions suppressing/muting/deactivating active async streams/channels immediately and synchronously issue cancellation signals halting ongoing background processing, not merely suppress future submissions while in-flight operations remain active.
3. RAII destruction insufficient if threads/drivers still run on freed memory (CWE-416). @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Cancel/abort/drain-before-free code.
**RED FLAG:** Buffer freed during worker/driver read: corruption/termination.
**REFS:** R-48; A-068; A-071

### Rule 0.58 Addendum 33 / A-033 [P1] - Sub-frame signal latching

**TRIGGER:** Momentary/edge input in variable-rate/discrete-stepped loops.
**MUST:**
1. Capture discrete interactive events/momentary triggers into a dedicated latching store at arrival; hold latched until explicitly consumed by simulation update tick. Never rely exclusively on point-in-time level polling.
2. Never drop/ignore fast interactions asserting and releasing within one frame/tick because point polling evaluates released on next tick.
3. On application/session focus loss, deterministically clear all latched and active level states to prevent sticky triggers or stale intent on resumption.
4. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Latching site; consume/focus tests.
**RED FLAG:** Sub-frame press-release reads unpressed; action lost.
**REFS:** A-018; R-50

### Rule 0.58 Addendum 35 / A-035 [P1] - Host message validation & reactive sync

**TRIGGER:** Window/presentation lifecycle messages or sleep-loop pacing.
**MUST:**
1. Platform message handlers signaling dirty regions/invalidation/presentation updates execute complete platform-specific validation sequence on line 1, preventing unvalidated message flooding and CPU starvation.
2. Execution loops coordinating host messages and real-time simulation use reactive OS event-synchronization primitives yielding CPU efficiently while waking instantaneously on hardware input/host message, eliminating artificial latency floors.
3. Never use uncalibrated sleep loops for pacing. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Validation line 1; reactive wait.
**RED FLAG:** No dirty-region validation floods; sleep pacing adds latency.
**REFS:** R-58; A-022

### Rule 0.58 Addendum 68 / A-068 [P0] - Synchronous destruction during dispatch

**TRIGGER:** Pipeline holds ref to synchronously destroyed object, especially self-triggered destruction.
**MUST:**
1. Two-stage destruction whenever dispatch may outlive object. Stage 1 at request: detach registrations; clear dispatcher-resolvable identity lookups; drop managed children; make inert (no output/input/events). Stage 2 may defer physical release: queue memory to safe point (idle/pump/drain) with no referencing dispatch in flight. Only stage 2 may defer; deferring stage 1 leaves live object with dead identity. Both stages required.
2. Enumerate every reference dispatcher can touch after stage 1 - per-object subscribers, observer-list memberships, copied handles, weak lookups, every registration through dispatcher interface - by reading all registration sites, not recall; clear all at stage 1.
3. Include derived/type-specific registrations: clearing base while a derived category keeps its own leaves entries late dispatch invokes; clear every registration the type can hold across all capability layers.
4. Clear identity lookups before reclamation; defer long enough recycled addresses cannot match. Every registry/map/slot/identity mapping resolving address/handle to object clears at stage 1; post-destruction lookup resolves nothing, never a different object.
5. Lifecycle-manage deferred queue: drain deterministically at shutdown and owning-scope teardown; undrained queue is leak and dangling-reference source.
6. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Two-stage; lookup clear; drain; defer proof.
**RED FLAG:** Freed object still dispatcher-held; continuations touch freed memory.
**REFS:** A-069; A-074; A-075; R-37; R-65

### Rule 0.58 Addendum 69 / A-069 [P0] - Owner-bound handler survival

**TRIGGER:** Retained owner-capturing handler; post-destroy owner access or config read.
**MUST:**
1. Prefer stateless dispatch entries not capturing owner: resolve via lookup destruction clears so late call no-ops. If owner-bound unavoidable, prove survival window shorter than owner lifetime by reading all copy/store/queue sites across call chains, registries, deferred queues, worker pools, in-flight dispatch in every retaining context.
2. Copying handler is not lifetime fix: local copy taken to survive destruction preserves binding and freed identity; snapshotting handler does not snapshot owner. Copy outliving owner is use-after-free regardless of when made.
3. After invoking any handler/callback/observer able to destroy owner, do not read/write owner members unless owner existence is revalidated. Capture continuation values before call from a valid source, or re-resolve afterward.
4. Read handler configuration (names/payloads/parameters) from the revalidated resolved entity, never the freed registering owner.
5. Identity-resolution failure is a clean defined no-op on every path resolving address/index/handle to a live object; never assume resolution succeeds.
6. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Retention sites; lifetime proof; access audit.
**RED FLAG:** Retained copy invokes freed owner; owner read after destroy call.
**REFS:** A-068; A-075; R-65; C-B

### Rule 0.58 Addendum 70 / A-070 [P1] - Guard precondition state guarantees

**TRIGGER:** Guard reads indeterminate/setup-dependent member unverified on all reachable paths.
**MUST:**
1. Every member guard reads is deterministically initialized by type's own construction (default member initializer/constructor/language-enforced initializer), or guard tolerates indeterminate state by construction.
2. Default construction initializes every predicate-observable member: readiness/validity predicates read aggregates/data holders initialized at declaration/construction. Default ctor leaving members indeterminate must not coexist with readiness checks. Member initialized on only some construction paths (conditional/guarded setup) is equally indeterminate unless predicate handles conditional init.
3. Setup-order assumptions are unverified until every path reaching guard is read and confirmed to initialize first; unread paths make guard a conditional defect.
4. Guard must not make uninitialized state safe: it hardens external conditions, not system initialization failure. Fix initialization; keep guard only as defense in depth for external state.
5. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Member init; guard-path traces.
**RED FLAG:** Predicate reads indeterminate setup state; garbage blamed on caller.
**REFS:** A-072; A-074; R-33

### Rule 0.58 Addendum 71 / A-071 [P0] - Complete ordered teardown

**TRIGGER:** Destructor/teardown/shutdown releases resources.
**MUST:**
1. Before writing teardown, enumerate every owned resource across members/arrays/nested holders and release each exactly once from every acquisition site: multi-slot arrays, per-child holders, variants/inactive alternatives, base-class members, non-owned child references.
2. Destroy consumers before referenced resources: detach/destroy any child registered to present/notify/read a resource before releasing it.
3. Remove/detach children before destroying parent container; destroying parent while children remain registered for later destruction is incomplete by construction.
4. Teardown is idempotent: null/clear every reference on release so repeated/re-entered teardown cannot double-release; safe-only-if-called-once is latent double-free.
5. Non-owned references: transfer ownership to one owner or clear referrer's reference during teardown; non-owning references silently outliving the resource are defects.
6. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Release map; order proof.
**RED FLAG:** Teardown skips slots/non-owned, frees with live child, or double-releases.
**REFS:** A-031; A-068; R-37

### Rule 0.58 Addendum 72 / A-072 [P1] - Fallible-accessor guard coverage

**TRIGGER:** Fallible accessor guarded in function/class/sibling; all accessor sites in scope.
**MUST:**
1. If any resolution/dereference is guarded, every one of that accessor in same function, class, every sibling function using pattern carries an equivalent guard, including first access (most commonly unguarded).
2. Guard paired/parallel sibling handlers (enter/leave, up/down, start/stop, before/after) identically; one direction unguarded equals no direction guarded.
3. Sweep by search, not memory: search accessor name and idiomatic variants across unit and includers. Claim that two sites use different value classes needing different guarding must be established by reading both, not asserted.
4. Guarding only second of two accesses is signature defect: guard first too, or restructure so first does not exist.
5. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Search terms; equal guards; read-both.
**RED FLAG:** Second-use guard only; first use/siblings open.
**REFS:** A-074; R-67; R-64

### Rule 0.58 Addendum 74 / A-074 [P0] - Guard-subject coupling & hazard trace

**TRIGGER:** Guard/null/identity/validity check: verify read location and hazard rejection.
**MUST:**
1. Identify exact location hazard path writes/clears/neutralizes; read both sides confirming guard reads same location. Same logical role on different objects = distinct locations. If hazard path clears no location guard reads, guard cannot fire: make producer clear one guard reads, guard read cleared location, or drop claim.
2. Disambiguate same-named accessors on different objects: two layers with same-name accessors are distinct subjects; verify which producer clears and guard that one. State pairing explicitly; unstated assumption "the" accessor is right is defect.
3. Pair every neutralization write with its guards and every guard with its neutralization write. After producer fix clears identity, every consumer guard reads cleared location; adjacent-location guard leaves stale value observable, so consumer still resolves freed subject.
4. Trace hazard through guard: construct bad value/state hazard produces, substitute through guard, state in writing whether rejected. Verdict guard filters hazard valid only if hazard value traced and rejected; nominal-only traces prove nothing.
5. Exercise guard on broken state it exists to stop. If failure value cannot be constructed/derived, report per Rule 8 addendum and Rule 39 with untested condition and compensating control, not protection; runtime both-direction execution is Rule 39.
6. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Writer/guard pairing; hazard rejection.
**RED FLAG:** Conflated accessors read uncleared location; stale value passes.
**REFS:** A-072; A-070; A-068; A-069; R-64

### Rule 0.58 Addendum 75 / A-075 [P1] - Dispatch-continuation guard coverage

**TRIGGER:** One-hop guard accepted while dispatcher continues past it.
**MUST:**
1. Before accepting guard, read dispatcher and list every post-guard part that can reference subject: per-object subscribers, later slots, local event stages, deferred queues, pools, handler copies. Derive by dispatcher read + registration search, not guard's hop.
2. Confirm guard covers subject at every continuation hop or it is not closure. Each point holds subject address, bound-handler copy, or later-resolved identity. Any hop retaining subject past guard's read requires producer-side lifetime fix (A-068); guard is defense in depth, reported as such.
3. Pair identity-clearing defenses with every later resolution: when identity clear makes lookup no-op, enumerate every later lookup and confirm it reads cleared location. Uncleared slot keeps resolving freed subject. Earlier captured identity copy is not re-read and not covered; copies outliving clear fall to A-069.
4. Guard's own result stays live until last dispatch consumer finishes: free/invalidation after guard's read does not retroactively protect output. Confirm from item 1 enumeration, not assertion, that guarded value valid for every consumer after guard same dispatch.
5. @@ALL-SCOPE @@NO-EXEMPT
**EVIDENCE:** Continuation inventory; output lifetime.
**RED FLAG:** One-hop guard accepted; later continuation touches freed subject.
**REFS:** A-068; A-069; A-074
