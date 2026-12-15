# Pack 10 - General SWE and Modernization (T3)

Trigger: code replacement, cross-artifact consistency, new symbols, reimplementations, dummy arguments, host-boundary hardening, superseded APIs, optional components.

### Rule 20 / R-20 [P1] - Observable-contract preservation on replacement

**TRIGGER:** replacing, moving, or modifying code with externally observable outputs - diagnostic/fail-detail strings, telemetry detail codes, reason classifications, protocol messages, exit codes, or any value consumed outside the immediate call graph.
**MUST:**
1. Enumerate every externally observable output the code produces.
2. Preserve each observable, or deliberately migrate it with the migration recorded in the change; a changed observable without a migration is a regression.
3. Map distinct conditions to distinct observables; never reuse one signal for several conditions or collapse distinct conditions into one classification (diagnostic trap).
**EVIDENCE:** observable inventory with a preserved/migrated verdict per item and the migration record for each migrated item.
**RED FLAG:** a replaced block silently changes a downstream-keyed log string, telemetry code, or classification; failure signature changes without a transition, invisible from the new code alone.
**REFS:** R-21; R-40.

### Rule 21 / R-21 [P1] - Cross-artifact consistency: one source of truth or a machine check

**TRIGGER:** a value, symbol list, count, or literal must stay consistent across multiple artifacts - a generator, its generated output, a checker, consumers, and duplicated constants in different components.
**MUST:**
1. Derive all copies from a single source, or add a machine-enforced consistency check that fails the build; a warning-only check does not enforce.
2. Enumerate and reconcile every hardcoded expected count, separately-maintained list, and duplicated constant (each is a drift point).
3. Where two artifacts each embed values derived from the other, treat the pair as a derivation cycle and apply Rule 41 fixpoint and consumer-layer obligations in addition.
4. Cross-boundary pair symmetry (Rule 21 addendum): when the same operation, value, or check exists on both sides of a boundary (producer/consumer, producing/verifying side, two modules, client/server), actively determine whether a pair exists; claiming "not a pair" without examining the boundary is not a verdict; derive paired implementations from one source or match them exactly.
5. Match the pair on comparison lengths and bounds (identical value and units), exact form of every compared value (normalization, masking, tolerance), and failure semantics (fatal, skip, retry, or silent pass); fail-open on one side and fail-closed on the other for the same condition is a defect - the pair must agree on the failure verdict; enforce consistency between the pair per Rule 21.
6. Do not mark a paired implementation complete until both sides have been read side-by-side and confirmed to match in comparison form, lengths, and failure semantics.
**EVIDENCE:** single-source derivation or build-failing check; drift-point reconciliation; paired-implementation side-by-side comparison record (form, lengths, failure semantics).
**RED FLAG:** artifacts that must change together drift apart, a real change masked by an already-failing state; or paired sides each internally consistent but diverging in length, normalization, or failure verdict.
**REFS:** R-41; R-74; R-20.

### Rule 22 / R-22 [P2] - Symbol-namespace collision sweep

**TRIGGER:** before introducing any new symbol - field, constant, function, macro, or key.
**MUST:**
1. Search the existing namespace for near-identical names (same suffix or prefix differing by one infix) and for existing symbols of the same purpose.
2. Do not introduce a symbol that duplicates, shadows, or nearly-collides with an existing one unless renamed or explicitly disambiguated, even when both are individually correct.
**EVIDENCE:** namespace search, its result, and the rename/disambiguation decision where a near-collision exists.
**RED FLAG:** new symbol near-identical to an existing same-purpose symbol; no test fails, but a maintainer can read, clear, or verify the wrong symbol.
**REFS:** R-3; R-84.

### Rule 40 / R-40 [P1] - Side-by-side comparison with the codebase's own implementation; severity-tier assessment

**TRIGGER:** new code implements an operation the codebase already implements - same API call, same value class, same mechanism; or a convention established for low-stakes use is reused in a security-critical use of the same operation.
**MUST:**
1. Read the new code side-by-side against the existing implementation and match on the values that carry meaning: constants, masks, sizes, offsets, normalization, and failure semantics - not only structure and naming.
2. Where no existing implementation is believed to exist, establish the absence by search, not assumption (Rule 3).
3. Treat a divergence in any meaningful value as a defect even when both forms are individually plausible.
4. Assess each new use's severity tier independently; apply the stricter form where a wrong match causes a false accept, false reject, or wrongful termination. The tier is decided by the new use's consequences, not by the convention's origin.
**EVIDENCE:** side-by-side comparison record; absence-search record; per-use severity-tier verdict.
**RED FLAG:** reimplementation diverges from an established implementation in a meaningful value (invisible from either form alone); or a low-stakes matching convention is carried into a high-stakes use where a wrong match terminates a legitimate run.
**REFS:** R-3; R-31; R-21.

### Rule 43 / R-43 [P1] - Prohibition of dummy literals and parameter-neutralizing placeholders

**TRIGGER:** any call site passing a literal constant placeholder, default-constructed sentinel, uninitialized structure, or dummy scalar to satisfy a signature/call where the callee's math or logic depends on that parameter as a meaningful scale, multiplier, duration, capacity, or resource handle (pre-call and post-edit audit).
**MUST:**
1. Mathematical neutralization audit: for every call site passing a literal constant, default sentinel, or uncalculated argument, inspect the callee body; if the parameter is used as a divisor, factor, duration, time-step, or state multiplier, confirm the literal does not algebraically neutralize state updates (x + v*0 = x; x*0 = 0).
2. Context-derived parameter mandate: every argument must represent a real, verified quantity derived from the caller's active operational context; if the caller does not possess the required physical, dimensional, or temporal quantity, the invocation is architecturally misplaced and must be relocated to the appropriate lifecycle stage.
3. Zero-value callee audit: where a callee genuinely supports a zero-value parameter as a valid edge case (instantaneous query, zero-delay flush), the callee must explicitly document that behavior, and the caller must document why zero is the mathematically intended input rather than an unsupplied-parameter workaround.
4. Universal negative-inference prohibition: absence of a specific literal, type, or function from the instructions never permits dummy arguments; if a parameter influences any internal rate, multiplier, dimension, capacity, timeout, or mathematical state mutation, passing an uncalculated, hardcoded, or placeholder literal is a critical defect.
**EVIDENCE:** per-call-site audit of passed literals and the callee's use of each parameter; documentation for every intentional zero-value use.
**RED FLAG:** constant 0 or dummy scalar passed to satisfy compilation; the zero silently multiplies, zeroes, or bypasses the state mutation, rendering the routine a no-op while compiling cleanly with zero warnings.
**REFS:** R-42; R-45; R-44.

### Rule 0.58 Addendum 16 / A-016 [P1] - Non-nominal boundary hardening and lifecycle resilience on Line 1

**TRIGGER:** authoring or modifying code that acquires external handles/contexts, runs event dispatchers, session managers, or execution loops, or handles host lifecycle events.
**MUST:**
1. Immediate boundary scoping: encapsulate every external handle, OS context, device descriptor, dynamic module lookup boundary, and memory allocation in a deterministic move-only RAII wrapper on Line 1 of Turn 1; manual acquisition/release across execution loops is a direct protocol violation.
2. Mandatory non-nominal lifecycle handling: event dispatchers, session managers, and execution loops must implement explicit hardened handlers on Line 1 of Turn 1 for: (a) dynamic host scaling shifts, display density reconfigurations, and coordinate space transformations; (b) event queue invalidations, dirty region servicing, and presentation buffer updates; (c) session focus loss, activation transitions, background suspension, and interruption defenses that immediately clear transient input state.
3. Never rationalize omitting boundary resilience or host lifecycle handling because the nominal loop functions; an implementation without complete boundary hardening is defective and non-compliant.
**EVIDENCE:** RAII wrapper at every external boundary; named handler per non-nominal event class; transient-input clear on focus loss.
**RED FLAG:** working nominal execution loop with unmanaged external resources, ignored scaling shifts, or missing focus-interruption handling - leaking handles or corrupting state during host transitions.
**REFS:** A-019; A-023; A-036; A-058.

### Rule 0.58 Addendum 57 / A-057 [P1] - Superseded interface and legacy platform facility eradication

**TRIGGER:** any external, OS, platform, runtime, framework, standard-library, or third-party dependency interface invocation in authored or existing code; especially a legacy/superseded API that compiles cleanly, runs without immediate failure, or looks familiar from historical docs or pre-existing code.
**MUST:**
1. Universal supersession and replacement audit: for every such invocation across the codebase, affirmatively verify supersession, replacement, and deprecation status against current authoritative documentation.
2. Unconditionally replace any interface, function, constructor, or facility officially designated superseded by a unified, feature-complete, modern, or safer alternative, with the authoritative modern facility across 100% of call sites.
3. Never treat backward-compatibility support, absence of compiler warnings or deprecation attributes, or clean execution as standards conformance; never justify a superseded function or utility because it is simpler, takes fewer arguments, appears in classic examples, or meets immediate basic needs - the modern, unified, fully configurable replacement must be used universally.
4. Negative-inference invocation modernization: explicitly scan every statement and token of authored and existing code, cross-referencing interface pairs where legacy single-purpose routines are superseded by unified/modern facilities, and eliminate legacy variants across the entire workspace.
5. @@ALL-SCOPE - applies across all languages, host platforms, operating systems, architectures, execution targets, virtualized environments, frameworks, and SDK ecosystems; absence of a named API, library, subsystem, or platform tier in instructions never permits retaining superseded interfaces.
**EVIDENCE:** per-invocation supersession/deprecation verification vs current authoritative docs; negative-inference scan record and replacement list.
**RED FLAG:** clean-compiling, functioning call uses a legacy single-purpose interface officially superseded by a modern unified or feature-complete facility.
**REFS:** R-31; R-40; A-040.

### Rule 0.58 Addendum 85 / A-085 [P1] - Optional components must not gate the primary function

**TRIGGER:** a mechanism gains or contains an optional, auxiliary, fallback, enrichment, or best-effort component (extra buffer, cached enrichment, best-effort accelerator, secondary storage) with a failure path.
**MUST:**
1. Enumerate degradation states at design time per optional component (allocation failure, lookup miss, capability absence, timeout) and write a verdict for each: continue prior behavior, continue with explicit signal, or abort; abort requires written justification and a compensating control.
2. Fall through to the prior behavior: degradation must reach the same code path that existed before the component; a bail exiting the enclosing function instead of falling through is prohibited unless that function's entire purpose was the optional component.
3. Keep the primary path primary: the primary critical path may justify an abort; the optional path may not borrow that justification; if the primary function can complete without the optional component, it must complete.
4. Protect crash, fault, and reporting paths first: an optional allocation or enrichment failure must never leave a report empty, a handler dead, or core output missing; produce core content even when every optional enrichment fails.
5. Do not make optional state mandatory by accident: any conditional reading the optional component must tolerate its absence; a dereference/use guarded only by the allocation's success converts optional into mandatory; if absence cannot be tolerated, the component is not optional and the design must say so.
6. @@ALL-SCOPE - applies to every optional, auxiliary, fallback, enrichment, or best-effort component in any language and on any platform; absence of a named component type never permits an optional component's failure to gate the primary function.
**EVIDENCE:** per-component failure-state list with verdicts; degradation path traced to pre-change code; abort justifications with compensating controls.
**RED FLAG:** an optional fallback buffer fails to allocate and the enclosing function returns early; low memory empties the report or disables the mechanism - the optional component is now mandatory in effect.
**REFS:** R-33; R-38; Rule 2A.1.
