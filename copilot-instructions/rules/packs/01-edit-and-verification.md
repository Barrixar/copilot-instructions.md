# Pack 01 - Edit and Verification Kernel (T1)
Edit kernel: reads, calls, verify, gates.

### Rule 0.58 / R-0.58 [P1] - Requirement audit
**TRIGGER:** Any write; compliance audit.
**MUST:** 1. Extract sentences/clauses/constraints verbatim (standards/platform/toolchain/quality). 2. Map each to design; gap resolved pre-write. 3. Name provable evidence. 4. Pre-Write matrix pre-edit for multi-file/feature/arch/any defect/non-fast-path: verbatim req->design->evidence; no placeholders; large use implementation_plan.md. Fast-path single visible sentence exact constraint+target+zero blast radius+no disqualifier; only non-executable typos/metadata constants nothing reads (version/author/copyright/URL); functional constants (port/host/path/timeout/threshold/size/flag/permission) never. Disqualifiers: defect/edge/regression fix; logic/branch/loop/return/ternary/exception; signature/param/return/generic/member/exported const; import/dependency; new fn/class/interface/type; auth/perm/crypto/env/storage; >3 lines or >1 file; build/CI/Dockerfile/compiler config. 5. Re-audit completion against code.
**EVIDENCE:** req-matrix
**RED FLAG:** unmapped clause
**REFS:** R-5.1
### Rule 1 / R-1 [P1] - Full-block read
**TRIGGER:** Any edit of existing file/block.
**MUST:** 1. Read entire containing fn/logical block (non-fn: full self-contained unit) fresh before edit; prior read insufficient. 2. After edit re-read full block verify logical soundness/context/assumptions/regressions; confirming edit landed is insufficient.
**EVIDENCE:** full-block read
**RED FLAG:** partial read
**REFS:** R-7

### Rule 2 / R-2 [P0] - Call-site read
**TRIGGER:** Pre-write fn/security check/precondition/proof.
**MUST:** 1. Grep all call sites/refs; zero=search failure unless provably unreachable; include ptr/virtual/callback/macro; read caller state+success/refusal handling. 2. Security: outermost untrusted entry, all relays, original attacker inputs, check at public entry/all frames. 3. All call paths to module entry/dispatch: confirm lock/resource/validation/error/state preconditions. 4. New/widened call: trace callees transitive to leaves/cycle-free; cycle->break/guarded default/restructure. 5. Proof fields direct output not writable re-read; void fn->signature change. 6. New call/shared write: read signature/return/error workspace/Tier1 not memory; every consumer incl external. 7. Caller use when absent/partial; indirect mechanism+handoff. 8. Create/Open/Generate/Allocate->docs Finalize/Initialize/Commit/Ready/Complete before use. 9. External claims: workspace/Tier1 file+lines; member/index semantics; trace fix. 10. Toolchain exception-handling/cleanup, inline, ABI conflicts.
**EVIDENCE:** call-site read
**RED FLAG:** stale assumptions
**REFS:** R-4
### Rule 2A / R-2A [P1] - Design-stage safeguards
**TRIGGER:** Any design/code change pre-write.
**MUST:** Apply R-2A.1-R-2A.11 classes before writing; record resolution/gap.
**EVIDENCE:** safeguard audit
**RED FLAG:** guard class skipped
**REFS:** R-5.1
### Rule 2A.1 / R-2A.1 [P1] - Retry/fallback removal
**TRIGGER:** Remove/one-shot/weaken retry-fallback-recovery.
**MUST:** Enumerate rerun reasons+single-attempt outcome; permanent disable without self-heal/signal=coverage loss; replacement cannot permanently disable or is bounded recoverable or approved; flag-clear cannot re-enable.
**EVIDENCE:** retry audit
**RED FLAG:** silent disable
**REFS:** R-5
### Rule 2A.2 / R-2A.2 [P1] - Publish order
**TRIGGER:** Publishes readiness/completion/validity signal.
**MUST:** List implied-ready values+all readers; write signal after all values; close/name concurrent observation window. Applies new code.
**EVIDENCE:** publish order
**RED FLAG:** early signal
**REFS:** R-5
### Rule 2A.3 / R-2A.3 [P1] - Fixed-bound checks
**TRIGGER:** Creates/grows fixed-size object/buffer/set.
**MUST:** Enumerate every bound; build/load enforcement (static assert/capacity/build check/alloc guard) referencing same named constant (convert literals); if unenforceable state bound+runtime loud check; confirm actual compiled size.
**EVIDENCE:** bound check
**RED FLAG:** manual size
**REFS:** R-5
### Rule 2A.4 / R-2A.4 [P1] - Re-enable control
**TRIGGER:** Re-enables mechanism disabled for reliability/stability/false-positive.
**MUST:** Read disable record (or treat deliberate); require compensating control same change or non-regressing bounded mode; never test by re-enabling; ship together if deferred.
**EVIDENCE:** re-enable proof
**RED FLAG:** control absent
**REFS:** R-9
### Rule 2A.5 / R-2A.5 [P1] - Multi-part integration
**TRIGGER:** Multi-part integration.
**MUST:** Identify external consumers; deferred consumer inert+dependency at delivery; never "complete/active"; marking bounded R-145 across equivalents; consumer genuinely future.
**EVIDENCE:** inert proof
**RED FLAG:** phantom complete
**REFS:** R-145
### Rule 2A.6 / R-2A.6 [P1] - Claim verification
**TRIGGER:** Mechanism purpose depends on verifiable property.
**MUST:** Name property; verify full input domain by read/measure; partial/unachievable surfaced pre-complete; if lands state provided vs not.
**EVIDENCE:** property proof
**RED FLAG:** unverified claim
**REFS:** R-5
### Rule 2A.7 / R-2A.7 [P1] - State enum
**TRIGGER:** Mechanism distinguishes state validity.
**MUST:** Enumerate nominal/stale/wrong-schema/poisoned/missing/relocated/reordered/environmental; per-state signal+class tamper/transient/environmental; justify silent states; code-argue impossible.
**EVIDENCE:** state enum
**RED FLAG:** missing state
**REFS:** R-5
### Rule 2A.8 / R-2A.8 [P1] - Legitimate failures
**TRIGGER:** Failure path abort/terminate/reject.
**MUST:** Enumerate legitimate conditions (version/platform/optional/transient/config/timing); legitimate->bounded degrade explicit signal unless verified control; tamper-only->fail closed; code-justify empty; security examples.
**EVIDENCE:** failure enum
**RED FLAG:** valid abort
**REFS:** R-5.2
### Rule 2A.9 / R-2A.9 [P1] - Silent-failure siblings
**TRIGGER:** Hardens one failure mode.
**MUST:** Enumerate other stages/alternate paths yielding verdict; name+verify each sibling failure signal; harden silent siblings; re-read siblings at actual sites.
**EVIDENCE:** sibling sweep
**RED FLAG:** silent sibling
**REFS:** R-79
### Rule 2A.10 / R-2A.10 [P1] - Redesign audit
**TRIGGER:** Redesign/rewrite/move state.
**MUST:** Audit new code: every acquired resource released every exit incl fault; readiness publication; scope/lifetime generations+old consumers; re-derive analysis from new code.
**EVIDENCE:** redesign audit
**RED FLAG:** old lifetime
**REFS:** R-5
### Rule 2A.11 / R-2A.11 [P1] - New guard design
**TRIGGER:** Adding guard/refusal/skip/bounds/fallback.
**MUST:** Pre-write design 9: subject primitive; refusal consumer contract R-75; dominance R-76; property+non-wrap R-77; purity R-78; reason signals+claim R-79; mechanism sweep R-80; callee precondition R-81; bound source R-82.
**EVIDENCE:** guard design
**RED FLAG:** guard obligations
**REFS:** R-83
### Rule 3 / R-3 [P1] - Pattern instances first
**TRIGGER:** Applying pattern.
**MUST:** Grep all instances; match+naming/structure+justify differences; cover must-apply locations. Addendum: sweep changeset+newly relevant pre-existing sites by subject search. Second addendum: value comparisons match established form; stricter/looser defect; absence by search; state normalization.
**EVIDENCE:** pattern sweep
**RED FLAG:** unmatched instance
**REFS:** R-5
### Rule 4 / R-4 [P1] - Post-change call trace
**TRIGGER:** Signature/behavior change/deletion.
**MUST:** Enumerate+read callers/refs args/return/removed behavior. Addendum: trace shared structures incl external; writes+consumers incl remove/restore/reapply; validate explicit+structural exclusions via external traversal. Second addendum: lifecycle gates real ready boundary, before-ready setup/block, mirrors, all phases, weaker pre-ready basis, allowed/blocked explicit, caller discriminator matrix, no metadata proxy.
**EVIDENCE:** caller trace
**RED FLAG:** missed caller
**REFS:** R-2
### Rule 5 / R-5 [P0] - Post-edit verify
**TRIGGER:** Any edit.
**MUST:** Re-read changed fn/block full; re-read signature/behavior call sites; cross-check patterns; then complete; run configured build/lint/test/typecheck; re-run defect repro; report tool parsed unit (else unverified/void); grep not substitute.
**EVIDENCE:** post-edit read
**RED FLAG:** grep-only pass
**REFS:** R-3

### Rule 5.1 / R-5.1 [P0] - Completion gate
**TRIGGER:** Close of coding/review/design/bug-hunt/research/advisory task; completion claim same response.
**MUST:** 1. Full unprompted gate (R-5/edit,R-5.1/close; regressions additive); both layers named evidence or "nothing found". 2. Headers 5.1.0-5.1.5 full/separate: 5.1.0 trained/none; 5.1.1 changes/failures/states/assumptions, R-4 caller+shared-data traces, external claims Tier1+threshold/comparator/variant parity, symmetry/lifecycle, exclusions, non-nominal R-8 add, residual R-15; gates R-2 back-edge, R-0.9a flag order, C-E/C-C/B/F/J/K, R-16..R-74, A-068..A-110, F-066..F-074, R-84..R-163 incl R-96 add, R-0.10.1-6+Tool Interlock (pre-act/no out-of-band/oracle+get_errors parsed unit/matrix+ledger evidence/cluster/fast-path/ordered/State0/read-only), family R-99-163 never waived/empty searched. 3. Steps2-5 R-8 four confirmations+performance; R-9 diff/lines/blame/log/perf+R-13; R-10 full+connected+conventions+author+R-14; R-11 (a)-(d); named or "nothing found". 4. Self-check 1-17 exact (artefact set; 5.1.0; 5.1.1+census+98.11+refutation; 5.1.2; 5.1.3; 5.1.4; 5.1.5; R-135-137; R-138-140; R-5.2; R-141-145; R-146-149; R-150-163; Tool Interlock; Task-State Envelope; reconciliation; exact phrase). 5. Ledger req/test/result/verdict+zero-finding re-pass; phrase after both. 6. Trace addendum cycle/formulas/constants/purpose/non-nominal/hazard/gates+derived reps. 7. Second addendum rules+artifacts verdicts. 8. Third addendum void/unbacked, backing classes or absence/NA/unverified, per-claim, generators+searches+attempts, phrase only no void, run not reword. 9. Fourth addendum central claim+refuting check largest separation, unreachable boundary, re-run, outcome, confirm-only no phrase.
**EVIDENCE:** 5.1 report
**RED FLAG:** deferred gate
**REFS:** R-5
### Rule 5 Checklist A-pre / C-A-pre [P1] - Fallback
**TRIGGER:** Writing fallback/priority chain.
**MUST:** Every assignment after first inside conditional unreachable once prior result set.
**EVIDENCE:** chain design
**RED FLAG:** override risk
**REFS:** R-5

### Rule 5 Checklist A / C-A [P1] - Override
**TRIGGER:** Re-read fallback chain.
**MUST:** Confirm every later assignment guarded against overriding set result.
**EVIDENCE:** later guard
**RED FLAG:** override risk
**REFS:** R-5

### Rule 5 Checklist B / C-B [P1] - Log re-entry
**TRIGGER:** New call on error/assert/log path.
**MUST:** Trace transitive callees for report logger; >1 frame back add thread-local guard at logger entry, not call site.
**EVIDENCE:** logger guard
**RED FLAG:** log re-entry
**REFS:** R-5

### Rule 5 Checklist C / C-C [P1] - Fault block
**TRIGGER:** Diagnostic/log call in fn.
**MUST:** Check fn fault-handling block vs cleanup/deferred constructs of new call (incl later helper merge); temporary not exempt.
**EVIDENCE:** fault block
**RED FLAG:** unwind conflict
**REFS:** R-5

### Rule 5 Checklist D-pre / C-D-pre [P1] - Pre-merge scope
**TRIGGER:** Before folding helper into caller.
**MUST:** List helper local/imported bindings; confirm declared in caller before inline point.
**EVIDENCE:** scope check
**RED FLAG:** pre-merge name
**REFS:** R-5

### Rule 5 Checklist D / C-D [P1] - Post-split scope
**TRIGGER:** After split/fold.
**MUST:** Confirm every type alias/definition/local constant precedes use in same scope.
**EVIDENCE:** scope check
**RED FLAG:** post-split scope
**REFS:** R-5

### Rule 5 Checklist E / C-E [P1] - Snapshot sources
**TRIGGER:** Writes proof/snapshot/provenance record.
**MUST:** Each field from direct return/output, not re-read of writable shared memory; if re-read prove read-only window.
**EVIDENCE:** snapshot read
**RED FLAG:** writable source
**REFS:** R-5

### Rule 5 Checklist F / C-F [P1] - Handle finalize
**TRIGGER:** Adds Create/Open/Generate/Allocate call.
**MUST:** Grep creation; confirm Finalize/Initialize/Commit/Ready/Complete before usage; else read creation docs, never assume ready.
**EVIDENCE:** finalize check
**RED FLAG:** unfinalized handle
**REFS:** R-2

### Rule 5 Checklist G / C-G [P1] - Regression guard
**TRIGGER:** After change.
**MUST:** Document load-bearing non-obvious properties in site comment future edits could break.
**EVIDENCE:** regression guard
**RED FLAG:** lost guard note
**REFS:** R-11

### Rule 5 Checklist H / C-H [P1] - Teardown check
**TRIGGER:** Teardown during dispatch chain.
**MUST:** Two-stage: immediate logical removal+clear all registrations/type-specific/identity lookups; deferred physical free; queue lifecycle-managed.
**EVIDENCE:** dispatch teardown
**RED FLAG:** destroy in dispatch
**REFS:** R-5

### Rule 5 Checklist I / C-I [P1] - Post-dispatch owner
**TRIGGER:** Handler/callback can destroy owner.
**MUST:** No owner member after call without existence revalidation; capture needed values first; handler copy not capture.
**EVIDENCE:** owner revalidation
**RED FLAG:** stale owner
**REFS:** R-5

### Rule 5 Checklist J / C-J [P1] - Guard pairing
**TRIGGER:** Guard/null/validity check added.
**MUST:** Guard reads location hazard writer clears (same-named distinct); trace hazard value rejected, not nominal.
**EVIDENCE:** guard pairing
**RED FLAG:** unpaired guard
**REFS:** R-5

### Rule 5 Checklist K / C-K [P1] - Dispatch coverage
**TRIGGER:** Consumer-side guard accepted.
**MUST:** Enumerate subscribers/later slots/stages/deferred queues/handler copies; none retains subject else producer fix+guard=defense.
**EVIDENCE:** dispatch coverage
**RED FLAG:** one-hop gap
**REFS:** R-5

### Rule 5 Checklist L / C-L [P1] - Position constants
**TRIGGER:** Constant selects binary/machine-code position.
**MUST:** Derive from decoded bytes pre-author; continuation=start+re-executed instruction lengths (not replaced count); decoded boundary; write byte/length arithmetic; re-derive on rebuild.
**EVIDENCE:** byte derivation
**RED FLAG:** position constant
**REFS:** R-0.58

### Rule 5 Checklist M / C-M [P1] - Guard extent
**TRIGGER:** Byte-pattern guard over re-executed/resumed code.
**MUST:** Pattern covers replaced+re-executed+first continuation bytes; derived constants computable from pattern; one decoded source.
**EVIDENCE:** guard extent
**RED FLAG:** partial pattern
**REFS:** R-0.58

### Rule 5 Checklist N / C-N [P1] - Non-activation signal
**TRIGGER:** Conditional activation.
**MUST:** No-match branch emits explicit bounded observable distinguishable signal, or silence justified named observer+control; classify transient/environmental/drift.
**EVIDENCE:** activation signal
**RED FLAG:** silent skip
**REFS:** R-0.58

### Rule 5 Checklist O / C-O [P1] - Degrade path
**TRIGGER:** Optional/auxiliary/fallback component.
**MUST:** Failure degrades to pre-change behavior, never bails/skips/empties primary; crash/fault/report paths strictest.
**EVIDENCE:** degrade path
**RED FLAG:** optional fatal
**REFS:** R-0.58

### Rule 5 Checklist P / C-P [P1] - Derived proof
**TRIGGER:** Claim derived value verified.
**MUST:** Recompute from stated inputs, write arithmetic, resolve conflicting artifacts authority order; unverifiable=unverified gap+control.
**EVIDENCE:** derived proof
**RED FLAG:** unrecomputed proof
**REFS:** R-0.58

### Rule 5 Checklist Q / C-Q [P1] - Position transform
**TRIGGER:** Address-space position constant.
**MUST:** Write full chain (file/section offset+virtual base+image base+load delta), verify terms, reconcile independent artifacts; identity≠location.
**EVIDENCE:** coordinate proof
**RED FLAG:** wrong address space
**REFS:** R-0.58

### Rule 5 Checklist R / C-R [P1] - Producer set
**TRIGGER:** Shared-artifact defect fix/write.
**MUST:** Enumerate every producer by search; audit/fix class each or record exemption; per-producer report verdicts; attribute by evidence.
**EVIDENCE:** producer set
**RED FLAG:** missing writer
**REFS:** R-0.58

### Rule 5 Checklist S / C-S [P1] - Unwind
**TRIGGER:** Call across non-unwinding context.
**MUST:** Enumerate throw sources transitively; contain all with written proof or avoid bridge.
**EVIDENCE:** unwind boundary
**RED FLAG:** bridge unwind
**REFS:** R-0.58

### Rule 5 Checklist T / C-T [P1] - Claim exactness
**TRIGGER:** Verification/analytical claim.
**MUST:** Asserted property=evidenced property (identity≠location, freshness levels, threshold scale, comparator, variant/tier); else narrow recorded.
**EVIDENCE:** claim precision
**RED FLAG:** property proxy
**REFS:** R-0.58
### Rule 5 Checklist U / C-U [P1] - Gate verdict
**TRIGGER:** Runtime-gated activation.
**MUST:** Record matched/failed+signal/not exercised with observation; unexercised=unverified+condition+control; re-record on change.
**EVIDENCE:** activation match
**RED FLAG:** assumed match
**REFS:** R-0.58

### Rule 5 Checklist V / C-V [P1] - Refusal output
**TRIGGER:** Added refusal/early exit/skip.
**MUST:** Read consumer of artifact on every early branch incl dispatch; produce valid artifact or relocate; fallback accepted non-colliding; refusal distinguishable on consumer channel; record post-state/signal; symmetry; unenumerable->documented contract+gap.
**EVIDENCE:** refusal output
**RED FLAG:** abstain payload
**REFS:** R-5.1

### Rule 5 Checklist W / C-W [P1] - Guard dominance
**TRIGGER:** Added guard.
**MUST:** Failure path reads no validated value; guard precedes first read/derivation incl ctor/factory/wrapper; callee-first-read validated above; name external dominating validation.
**EVIDENCE:** guard placement
**RED FLAG:** log-then-proceed
**REFS:** R-5.1

### Rule 5 Checklist X / C-X [P1] - Region membership
**TRIGGER:** Value reaches region element.
**MUST:** Test required membership (live base+extent+alignment) not single absence; wrap-safe arithmetic+compatible types; revalidate after relocation/resize; validate external/local values before first read; name invalid value weak test admits.
**EVIDENCE:** region proof
**RED FLAG:** weak containment
**REFS:** R-5.1

### Rule 5 Checklist Y / C-Y [P1] - Predicate purity
**TRIGGER:** Added/newly reached predicate/guard/precondition.
**MUST:** List side effects (mutation/lifetime/IO/submit/alloc/log/re-entry); none unless idempotent bounded non-reentrant; action outside at designed point; state frequency+call paths.
**EVIDENCE:** predicate purity
**RED FLAG:** acting predicate
**REFS:** R-5.1

### Rule 5 Checklist Z / C-Z [P1] - Signal honesty
**TRIGGER:** Multi-reason check; behavioral claim.
**MUST:** List each reason+signal (no signal->justify+control); no broader implication; claim names enforcing path covering stated quantifiers; inferred labels; no contradiction.
**EVIDENCE:** reason signals
**RED FLAG:** partial signal
**REFS:** R-5.1

### Rule 5 Checklist AA / C-AA [P1] - Mechanism sweep
**TRIGGER:** Fixing/guarding defect class.
**MUST:** Primitive operation statement; enumerate wrapper/inline/sibling/generated/external/caller-built variants; record search terms; per-site read verdict+unfound statement.
**EVIDENCE:** mechanism sweep
**RED FLAG:** wrapper-only sweep
**REFS:** R-5.1

### Rule 5 Checklist AB / C-AB [P1] - Callee precond
**TRIGGER:** Callee performs computed access.
**MUST:** Read callee internal access+input; establish precondition before call; wrapper/default insufficient; fallback not violating; name internal validation position or unverified.
**EVIDENCE:** callee contract
**RED FLAG:** post-hoc check
**REFS:** R-5.1

### Rule 5 Checklist AC / C-AC [P1] - Guard
**TRIGGER:** Added guard/bounds/fallback.
**MUST:** Write R-83 nine answers per guard with code elements: subject; refusal contract; dominance; property/arithmetic; purity/frequency; signals/claims; mechanism sweep; callee precondition; bound source.
**EVIDENCE:** guard audit
**RED FLAG:** unverified guard
**REFS:** R-83

### Rule 5 Checklist AD / C-AD [P1] - Condition warrant
**TRIGGER:** Guard/refusal/precondition added/moved/new caller.
**MUST:** Warrant "refuses X because Y harms Z"; enumerate path operations; admissible only if Y among them; reason true of caller; re-derive every refusal for new caller; code exemption names established property; no exemptions.
**EVIDENCE:** condition warrant
**RED FLAG:** inapplicable guard
**REFS:** R-146

### Rule 5 Checklist AE / C-AE [P1] - Spec
**TRIGGER:** Contract statement touched/relied/standing.
**MUST:** Conformance verdict (code)+independent truth verdict (source); derive implications test callers/inputs; enforced-wrong rule=finding; exemption quoted/located not composed; re-derive for grown audience.
**EVIDENCE:** spec truth
**RED FLAG:** false contract
**REFS:** R-147

### Rule 5 Checklist AF / C-AF [P1] - Proof scope
**TRIGGER:** Established result; value read/written.
**MUST:** State proposition+untouched adjacent questions; comparison discharges only compared property; value denotation->obligations independent of code->reader comparison; narrowing requires complete reader enumeration; recheck repair.
**EVIDENCE:** proof scope
**RED FLAG:** value overreach
**REFS:** R-148

### Rule 5 Checklist AG / C-AG [P1] - Branch purpose
**TRIGGER:** Branch set; mechanism; reconciled report.
**MUST:** Reachable members+input; live branch audited as whole unit; falsify success condition before reporting; claim in mechanism outcome terms; derive per-artifact questions; report/gates not evidence question adequacy.
**EVIDENCE:** branch audit
**RED FLAG:** live-branch gap
**REFS:** R-149

### Rule 5 Checklist AH / C-AH [P1] - Authored output
**TRIGGER:** Annotation/emitted value/key/chain.
**MUST:** Annotation testable+mechanism+outside-bound case refused; value derived/stated/external; key discriminating fields+omitted verdicts; candidate precedence stated+tested.
**EVIDENCE:** statement match
**RED FLAG:** annotation drift
**REFS:** R-150
### Rule 5 Checklist AI / C-AI [P1] - Dependency failures
**TRIGGER:** After any change.
**MUST:** Enumerate consumed properties owner/provided-absent, absent=defect or control; resolve rule conflict; operations failure sources+caller channel+composite granularity+result acted/discarded; silence earned.
**EVIDENCE:** dependency reach
**RED FLAG:** inherited defect
**REFS:** R-151
### Rule 5 Checklist AJ / C-AJ [P1] - Write-back resolution
**TRIGGER:** Write-back/synthesized value/invalid-zero type.
**MUST:** Real instance kinds preserved/discarded, update vs rewrite, frequency, before/after compare; synthesized value consumer+provenance observability else restructure; zero-type paths verdicts ending valid/refusal.
**EVIDENCE:** write-back audit
**RED FLAG:** lost content
**REFS:** R-154
### Rule 5 Checklist AK / C-AK [P1] - Evidence/narrative
**TRIGGER:** Annotation/report.
**MUST:** Classify annotation lines constraint/restatement/evidence, move latter, no constraint deleted; diff edit rows locate every report assertion; reverts reported; escaped defect grain+generator+repair+question.
**EVIDENCE:** evidence layout
**RED FLAG:** projected claim
**REFS:** R-157
### Rule 5 Checklist AL / C-AL [P1] - Ambient
**TRIGGER:** Unit body change/detach/release/rebind/new call.
**MUST:** Walk unit order; per op required state/establishing stmt/invalidators/verdict met/unmet/none; include unchanged stmts; quote clause or unverified attempts; restoration protects only outside window.
**EVIDENCE:** ambient census
**RED FLAG:** ambient gap
**REFS:** R-160
### Rule 5 Checklist AM / C-AM [P1] - Masked alternates
**TRIGGER:** Failure answered by alternate/substitute/skip.
**MUST:** Name behavior, observer, distinguishing observability; silent alternate dedup record op+status first emitted bounded; fallthrough refused/degradation pre-output; not retry channel.
**EVIDENCE:** masked alternate
**RED FLAG:** plausible substitute
**REFS:** R-161
### Rule 5 Checklist AN / C-AN [P1] - Predicate width
**TRIGGER:** Rule concluded inapplicable.
**MUST:** Restate invariant without categories+test; matched=category runs not satisfied; report narrowness+wider predicate applied; reach≠width.
**EVIDENCE:** predicate width
**RED FLAG:** narrow category
**REFS:** R-163
### Rule 6 / R-6 [P1] - Single-pass check
**TRIGGER:** Marking task done.
**MUST:** Mark immediately verified, not batch/end/"looks right"; reopen on inconsistent evidence.
**EVIDENCE:** single-slice read
**RED FLAG:** cascading gap
**REFS:** R-5

### Rule 7 / R-7 [P1] - No partial reads
**TRIGGER:** Edit/review/verdict.
**MUST:** Read first..last gap-free incl truncation/offset/limit; complete paging before acting; sequential gap-free reads satisfy.
**EVIDENCE:** full file read
**RED FLAG:** fragment edit
**REFS:** R-1

### Rule 8 / R-8 [P1] - Goal verification
**TRIGGER:** Any change/completion.
**MUST:** Four confirmations per change: exact ask; most correct/secure/performant (take alternative); edge/caller updates/new failures named resolved or gap; no broader design shortcoming-read files/functions/data paths incl shared consumers (or state none after trace). Addendum: degraded/attacker states exercised or unverified+reason+control; tools cover degraded; clean tool parse condition.
**EVIDENCE:** goal check
**RED FLAG:** clean but wrong
**REFS:** R-4
### Rule 9 / R-9 [P1] - Backward regression
**TRIGGER:** Changed/added/removed/moved line; pre-first-edit.
**MUST:** Pre-first-modification VCS diff (`git diff HEAD` or equivalent; zero files omit); append `.agents/worktree-diff-log.md` changes+reconstructable intent. Per line blame+commit+inline comments; no undo prior fix incl uncommitted; re-read overlapping diffs; completion re-read log; missing log->run diff+check. Baseline R-13. Never commit.
**EVIDENCE:** blame check
**RED FLAG:** reverted fix
**REFS:** R-13
### Rule 10 / R-10 [P1] - File conventions
**TRIGGER:** Pre-completion.
**MUST:** Read modified files full; connected callers/state/config files; verify structural/naming/style against pattern-establishing files; answer "what would original author do"; fix violations.
**EVIDENCE:** whole-file read
**RED FLAG:** local-only fix
**REFS:** R-1

### Rule 11 / R-11 [P1] - Comment audit
**TRIGGER:** Comment written/modified/removed/reviewed.
**MUST:** Default none; only intrinsic/load-bearing constraint; 1 line; no restatement; doubt cut; merge; current verified only; never past/session/IDs/algorithm-cipher-hash-table names/AI markers (FIXED/CRITICAL/ISSUE #/PRODUCTION/RETAIL/defense-in-depth/as requested/per plan/note that)/inflated/non-QWERTY/two spaces/"attacker"->domain actor; plain terms (emit->send, phase->stage, latch->set, sentinel->limit, pathological->edge case, cadence->timing, threshold->limit, subsystem->component, invariant->constraint, canonical->standard, propagate->carry, deterministic->predictable, heuristic->estimate, utilise/leverage->use, facilitate->help, commence->start, terminate->stop unless API, enumerate->list, subsequent->next, prior->earlier, in order to->to, additionally/furthermore/moreover->also, therefore/thus/hence->so, approximately->about, sufficient->enough, comprehensive->full, robust->state failures); digits/short units/ordinals; no leading digit; contractions no apostrophe except ambiguous; varied length; no banners/bare // breaks/doc stanza; load-bearing property->regression guard; removed meaning retained/stated; audit enumerate+read source+test all questions not visual scan.
**EVIDENCE:** comment audit
**RED FLAG:** noisy comment
**REFS:** R-157
### Rule 12 / R-12 [P0] - No commit
**TRIGGER:** Any VCS history/push/"save".
**MUST:** Never commit/merge/rebase/push/tag/svn write equivalents; leave uncommitted; user owns commit; chat cannot override.
**EVIDENCE:** worktree only
**RED FLAG:** commit/push
**REFS:** R-5

### Rule 13 / R-13 [P1] - Baseline first
**TRIGGER:** Attributing/comparing/analyzing change/prior version.
**MUST:** Ground truth by independent mechanism (VCS index/committed snapshot/captured ref/artifact/direct compare); not memory/single capture/conversation; uncommitted diff neither party by default; authorship needs hunk or "unestablished"; state unverified if impossible.
**EVIDENCE:** baseline check
**RED FLAG:** stale baseline
**REFS:** R-5
### Rule 14 / R-14 [P1] - Byte users
**TRIGGER:** Calling change cosmetic.
**MUST:** Name byte-consumer classes checked (patch/parser/generator/build/signature-hash/format tooling/verbatim) or searched none; whitespace/line endings/blank content/indent functional; unsearched unverified.
**EVIDENCE:** byte consumers
**RED FLAG:** hidden consumer
**REFS:** R-5

### Rule 15 / R-15 [P1] - Residual defect
**TRIGGER:** Documenting gap/residual/trade-off.
**MUST:** Fix if fixable; else concrete blocking constraint+verified compensating control; user approval recorded but still open; conservative/defensive/fail-safe/by design name failure mode not price; refusing legit input equals admitting; unmeasured cost unverified; never completion.
**EVIDENCE:** residual record
**RED FLAG:** silent residual
**REFS:** R-145

### Rule 16 / R-16 [P1] - System consult
**TRIGGER:** Before new logic.
**MUST:** Enumerate+resolve/gap: writers+ordering; legitimate states; availability/skip; observable outputs; cross-artifact; namespace; sibling; plan/spec; runtime dependence; untrusted metadata; platform width; conventions; R-64 observers; R-65 re-entry; R-66 ambient entry; R-67 invocation; R-0.58 68/69/71 destruction; 74 guard-subject; 75 dispatch; 76 derived reps; 77 effect mechanisms; 78/82 position constants; 79 scan candidates; 80 last-event; 81 foreign-binary; 83 pattern; 84 non-activation; 85 optional; 86 derived verification; 87 transform; 88 producer set; 89 unwind; 90 property pairing; 91 gate verdict; R-75 refusal; R-76 dominance; R-77 membership; R-78 purity; R-79 signals; R-80 mechanism class; R-81 callee precondition; R-82 bound form; 92 control-plane; 93 slicing; 94 descriptor; 95 throttle; 96 build order; 97 threat-model; 98 leaf scope; 99 variant; 100 parity; 101 attenuation; 102 orthogonal bounds; 103 exit routing; 104 mutation; 105 accumulator; 106 addressing; 107 fault feedback; 108 transform; 109 partition; 110 equilibrium. Post-write each confirmed/corrected/open.
**EVIDENCE:** system consult
**RED FLAG:** isolated review
**REFS:** R-2
### Rule 23 / R-23 [P1] - Sibling paths
**TRIGGER:** State write/check/pattern instance design time.
**MUST:** Enumerate by search rollback/cleanup/failure, coverage/probe/accounting, observation/attestation bitmaps, paired/opposite directions; update or explicitly exempt; else incomplete.
**EVIDENCE:** sibling sweep
**RED FLAG:** missed sibling
**REFS:** R-3

### Trigger "Look for regressions" / T-regressions [P1] - Regression trigger
**TRIGGER:** Message contains "Look for regressions".
**MUST:** Four full separate `### 5.1.N` reports: 2 Goal R-8; 3 Backward R-9 lines+blame/commit+log; 4 Convention R-10 full+connected+author+R-14; 5 Comment R-11 protocol. Additive R-5.1. Security->R-5.2 prepass+assessment. No skip/merge.
**EVIDENCE:** 4 reports
**RED FLAG:** merged report
**REFS:** R-5.1
### Trigger user-reported noncompliance or scope drift / T-noncompliance [P1] - Compliance
**TRIGGER:** Message says drifted/ignored/debated scope/noncompliant.
**MUST:** Stop/reset facts untrusted; restate locked scope exactly; re-run task-start protocol (rules, State0 baseline, fresh full read R-7); brief acknowledgment no defense; no pivot; fresh R-5.2 assessment+prepass.
**EVIDENCE:** reset checks
**RED FLAG:** ignored reset
**REFS:** R-5.1
