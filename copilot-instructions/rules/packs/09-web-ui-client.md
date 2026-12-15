# Pack 09 - Web, UI & Client (T3)

Purpose: interactive UI, presentation-pipeline, input-ingestion, windowing and rendering constraints. Trigger on modal/focus transitions, raw OS/hardware input streams, per-frame render/update loops, scalable typography/layout, host message-pump/presentation separation, or desktop process/window initialization.

### Rule 55 / R-55 [P1] - Inter-modal state transition stimulus neutralization

**TRIGGER:** A user stimulus or external event acts as an environmental or modal transition trigger (dismissing a modal screen, regaining application focus, closing an alert, transitioning viewport capture) in an interactive application, UI subsystem, modal dialog engine, or multi-state workflow.
**MUST:**
1. Consume that stimulus exclusively for the state transition and neutralize it from domain action pipelines.
2. Ensure the initial frame entering an active operational state never inherits or executes in-flight action triggers from the transition frame.
3. Clear or guard asserted intent flags during focus/modal reacquisition.
4. Never let one input event perform dual roles simultaneously on the same tick - both transitioning system focus and discharging domain payloads.
**EVIDENCE:** Code trace showing the transition stimulus is consumed only by the transition path, intent flags cleared/guarded on reacquisition, and no domain action dispatched on the transition tick.
**RED FLAG:** A focus/modal-reacquire click both acquires capture and triggers an immediate domain action (submit/transaction/discharge) on the first resume frame.
**REFS:** R-50; R-62; A-020; A-022

### Rule 62 / R-62 [P1] - Host OS input stream typematic auto-repeat filtering

**TRIGGER:** Ingesting continuous OS or hardware input streams in an interactive application.
**MUST:**
1. Distinguish initial keydown/state-assert transitions from OS-generated auto-repeat cycles using platform previous-state bitmasks (e.g., the previous key-state bit in message parameters).
2. Make state toggles, modal switches, and discrete triggers ignore repeated keystroke signals and execute strictly on the initial rising-edge transition.
3. Never treat raw input streams as discrete toggles without auto-repeat filtering.
**EVIDENCE:** Input-handling code showing previous-state-bit masking and rising-edge gating for every discrete toggle/trigger path.
**RED FLAG:** Holding a command key lets unmasked auto-repeat toggle state rapidly at the repeat rate, trapping the app in a flickering loop.
**REFS:** R-55; R-50; A-020

### Rule 0.58 Addendum 19 / A-019 [P1] - Hot-loop resource hoisting & zero-allocation presentation

**TRIGGER:** Any continuous per-frame execution, render, presentation, audio, computational, or streaming loop that uses host presentation resources, device handles, device contexts, drawing surfaces, drawing primitives, fonts, or off-screen buffers.
**MUST:**
1. Pre-allocate, instantiate, and cache all persistent graphical/computation resources (drawing tools, palettes, typography resources, drawing surfaces, off-screen buffers, pipeline state objects) in dedicated subsystem pools during initialization or resize lifecycle events.
2. Keep continuous per-frame loops operating exclusively on cached, pooled, or stack-scoped transient memory, with zero host OS handle allocation or deallocation churn during active frame cycles.
3. Never cite RAII cleanup as justification for per-frame allocations: RAII prevents leaks on scope exit but does not prevent handle-table contention, kernel context-switch overhead, or system resource exhaustion from thousands of allocations per second.
4. Never allocate, instantiate, recreate, or destroy these resources inside per-frame/render loops - on any presentation, audio, computational, or streaming loop regardless of device interface, windowing framework, or host platform.
**EVIDENCE:** Loop inspection showing resources hoisted to init/resize pools, zero per-frame OS handle allocation/deallocation, and transient data limited to cached/pooled/stack memory.
**RED FLAG:** Per-frame create/delete of drawing handles inside an inner loop within RAII scopes - zero leaks but thousands of OS handle ops per second causing stutter, latency spikes, and handle-table contention.
**REFS:** A-020; A-022; A-023; R-60

### Rule 0.58 Addendum 20 / A-020 [P1] - Universal responsive typography & scalable interface metrics

**TRIGGER:** Any scalable viewport or presentation architecture that renders font sizes, interface elements, UI glyphs, text bounding boxes, or spatial interface metrics (graphical interfaces, canvas visualizers, spatial presentation surfaces, all platforms/toolchains).
**MUST:**
1. Dynamically recalculate and recreate all font dimensions, text bounding boxes, interface spacing, and layout metrics synchronously during viewport resize, display mode changes, and environmental scale factor transitions.
2. Scale typography and interface metrics proportionally with dimensional viewport scale ratios, preventing unreadable, miniature, disproportionate, or clipped text on high-resolution, high-density, or non-standard aspect-ratio displays.
3. Anchor and clamp interface and diagnostic text coordinates relative to the active scaled presentation boundaries, preventing rendering outside visible viewport margins.
4. Never treat font sizes, interface elements, glyphs, text bounds, or spatial interface metrics as static compile-time constants.
**EVIDENCE:** Code showing font/text/layout metrics recomputed synchronously on resize, mode change, and scale transition, proportional to viewport scale, with coordinates clamped to active boundaries.
**RED FLAG:** Canvas geometry scales on resize but typography stays at static compile-time dimensions, producing disproportionate or unreadable text on high-density displays.
**REFS:** A-019; A-022; A-023; R-55

### Rule 0.58 Addendum 22 / A-022 [P1] - Host message loop & autonomous presentation pipeline separation

**TRIGGER:** All interactive applications across desktop, mobile, and web windowing architectures where OS message-driven event lifecycle handlers and autonomous high-speed presentation pipelines coexist.
**MUST:**
1. Never invoke message-specific host lifecycle APIs (e.g., paint dispatch validation mechanisms) outside their designated message handler contexts.
2. Present frames in high-speed autonomous execution loops only through dedicated presentation contexts or double-buffered swap chains.
3. Accompany autonomous presentation with clean validation to prevent host message starvation.
4. Never conflate OS message-driven event lifecycle handlers with autonomous high-speed presentation pipelines.
**EVIDENCE:** Code showing message-specific APIs confined to their message handlers, autonomous loops presenting via dedicated presentation contexts or double-buffered swap chains, and validation preventing message starvation.
**RED FLAG:** Message-specific host paint APIs invoked inside a continuous autonomous loop outside their handler, causing improper clipping calculations and host message starvation.
**REFS:** A-019; A-020; A-023; R-58

### Rule 0.58 Addendum 23 / A-023 [P1] - OS platform initialization, DPI awareness & host boundary constraints

**TRIGGER:** All native and cross-platform desktop graphical environments at process startup and window creation/resizing.
**MUST:**
1. Declare platform-level scale and DPI awareness at the earliest process entry point, before creating windows or querying system metrics.
2. Enforce minimum dimension tracking constraints in window message procedures and event listeners to prevent degenerate zero-size rendering artifacts, divide-by-zero layout errors, or presentation breakdown.
3. Never omit host platform scale awareness or leave host window dimensions unconstrained against degenerate minimal geometry.
**EVIDENCE:** Startup entry code declaring scale/DPI awareness before window creation or metric queries; window procedure/event listeners enforcing minimum dimension constraints.
**RED FLAG:** App launches on a high-density display and renders blurry bitmap-stretched UI, or is resized near zero causing division-by-zero layout breakdown.
**REFS:** A-019; A-020; A-022; R-58
