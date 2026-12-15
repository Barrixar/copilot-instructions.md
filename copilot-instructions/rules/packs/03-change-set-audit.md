# Pack 03 - Change-Set Audit and Verification Discipline (T2)

Trigger: change-set audits, substitutions, spans, rationales, elimination verdicts, investigations, guards, contracts, proofs, artefacts, emissions, call interiors, rule applicability.

### Rule 118 / R-118 [P0] - Rank by semantic leverage
**TRIGGER:** Change-set audit/edit/review.
**MUST:**
1. Rank edits by boundary crossed; write ranking; cons-affecting outranks unreachable removal; nothing-observable=R-122 search.
2. Read surviving lines w/ changed arg/default/order/condition/return and referenced defs affecting unchanged dependants; added-line depth.
3. Read cons of each written value.
4. @@NO-EXEMPT.
**EVIDENCE:** Ranking+boundary
**RED FLAG:** Survivors skimmed/size-ranked
**REFS:** R-88,R-91,R-115,R-122,R-125

### Rule 119 / R-119 [P0] - Substituted-value equivalence
**TRIGGER:** Literal/constant/default/arg/initialiser/return/state substitution or unchanged value+changed cons.
**MUST:**
1. Enumerate every form+cons; read each; before/after+conss+difference; "no cons"=R-122 verdict.
2. Absence/default is active instruction: enumerate release/disable/reset/fallback/no-op.
3. Read callee+enumerate left-behind state+later readers incl. outside call graph.
4. Own R-125 rows/substitution; unread cons=open; verdict on consuming path at consumption.
5. @@NO-EXEMPT.
**EVIDENCE:** Substitution list
**RED FLAG:** Legitimate arg releases held state
**REFS:** R-70,R-75,R-88,R-115,R-122,R-125

### Rule 120 / R-120 [P0] - Span claim requires ordered writes
**TRIGGER:** Claim unchanged across span/"nothing between touches it"/state on arrival, incl. prose on inaction.
**MUST:**
1. State span+asserted property.
2. Enumerate execution-order writes by storage not name; read intervening stages incl. indirect; list=evidence.
3. Classify each write re-establishing/contradicting/irrelevant w/ code argument; endpoint agreement never resolves.
4. Name re-establishment site/value or prove no writer.
5. Concurrent/deferred writers inside span; serialized-only claim must say so.
**EVIDENCE:** Endpoints + interior writes
**RED FLAG:** Endpoints checked only
**REFS:** R-2,R-17,R-101

### Rule 121 / R-121 [P1] - Rationale is falsification target
**TRIGGER:** Rationale/claimed property in code/comment/description/commit/design/report/request.
**MUST:**
1. Extract verbatim; prose-only unenforced property=rationale; label R-111 class.
2. Construct+attempt falsifying condition per R-112; unconstructed=not audited.
3. Separate local/global truth; scope mismatch=unverified.
4. "Whole chain does X": name chain, read every link/stage.
5. Quantify benefit+displaced cost; neither=preference; state measured/estimated+cost moved.
**EVIDENCE:** Rationale list+quote
**RED FLAG:** Obvious rationale treated as truth
**REFS:** R-34,R-79,R-95,R-111,R-112,R-117,R-124

### Rule 122 / R-122 [P0] - Elimination verdicts on consuming path
**TRIGGER:** Verdict change cannot cause effect/is inert/line unreachable/state always set first.
**MUST:**
1. Stage-sequence model before verdict: ordered runtime stages from entry point, state consumed/produced/stage; cover success+exception/teardown/re-entry.
2. Verdict on consuming path: cons/state/stage point; no cons=>reachability search listing every edit-effect path+showing blocked.
3. Handoff chain change to effect: value writes to observation or cutoff shown absent; names state/stage/transferring code; gap/unread transfer=unverified.
4. "Set inert"=verdict w/ handoff walk from every edit not sample; reported effect is premise not candidate.
5. @@NO-EXEMPT.
**EVIDENCE:** Stage-sequence model
**RED FLAG:** Producer neighbourhood consistent
**REFS:** R-4,R-97,R-99,R-121,R-123

### Rule 123 / R-123 [P0] - Abduction before diagnosis
**TRIGGER:** Unexplained observed behav/artifact/symptom/irreproducible observation.
**MUST:**
1. Describe observation in state terms before cause+evidence; irreproducible classified from supplied evidence=>R-124 open finding.
2. List every mechanism producing class before examining candidates; mechanism=value+writer+reader; whole-system search not recall; class searchable+terms recorded.
3. Verdict every candidate in order w/ read evidence; unexamined=open, cause not located.
4. Enumeration=stop condition: not when plausible cause found/fixed; plausible not cause until other mechanisms excluded.
5. Reported symptom supersedes hypothesis; re-derive from it.
**EVIDENCE:** State-terms observation
**RED FLAG:** Start from latest change/familiar mode
**REFS:** R-0.57,R-96,R-97,R-99,R-112,R-122

### Rule 124 / R-124 [P0] - Unexercised behavioral falsifier is open
**TRIGGER:** Verifying behaval claims; falsifier unproducible by agent.
**MUST:**
1. Classify each claim behaval/artifact before verifying; class follows assertion not available evidence; reclassifying to fit evidence=defect.
2. Per behaval claim record R-112 falsifier+observation site; produce/record outcome if agent can; else open finding.
3. Unproducible=>R-39/addendum open finding w/ compensating control impl read; R-116 placement.
4. Artifact evidence never cited for behaval claim.
5. Never convert unexercised claim into request for someone else; unclosable=report open.
**EVIDENCE:** Claim list+class
**RED FLAG:** Clean build+artifact support behaval claim
**REFS:** R-39,R-46,R-111,R-112,R-116,R-145

### Rule 125 / R-125 [P0] - Multi-edit set audited as interacting edits
**TRIGGER:** Auditing multiple-edit change set.
**MUST:**
1. Consequence table before aggregate conclusion: row/edit+row/substituted value-cons pair. Row: edit alters; state written/cleared/withheld/displaced; cons; difference; verdict. Edit w/o row=unaudited; edit=coherent alteration not file/hunk; edit set=R-91.
2. Interaction column: other edits touching same state/ordering/cons; "no interaction"=search finding-terms+others returned.
3. Audit ends only when every row filled; aggregate impression not stop condition; R-122 derives inertness.
4. Unfillable row=open finding not blank.
5. Re-produce table after every edit.
**EVIDENCE:** Consequence table
**RED FLAG:** Edits pass singly, set reads coherent, defect produced by two-edit interaction.
**REFS:** A-029,R-0.9,R-91,R-115,R-118,R-119,R-122

### Rule 141 / R-141 [P0] - Guard must admit served population
**TRIGGER:** Guard/precond/refusal/admission test/degraded fallback added/altered/relied on.
**MUST:**
1. Derive served population from requirement never code; dimensions callers/input classes/envs/hosts/peer impls/lifecycle phases; requirement silent=>stated purpose is requirement+report silence; never narrow below admitted members; change rewriting purpose can't narrow.
2. Enumerate every guard/precond/refusal/admission test; per-member verdict; degraded/fallback withholding work=guard; admissible only if member reaches work through it; "refuses rather than corrupting" not admissibility.
3. Exclusion intended only if requirement names it; finding=served member refused.
4. Propagate through every composed stage; admitted at door refused at corridor=excluded.
5. Exclusion=behaval defect member+stage; fix; unadmittable reported R-15/R-145 w/ blocking constraint never "conservative".
**EVIDENCE:** Population/requirement
**RED FLAG:** Admission test from normal-call picture
**REFS:** R-15,R-18,R-35,R-36,R-75,R-100,R-102,R-145

### Rule 142 / R-142 [P1] - Syntax-encoded assumptions falsified
**TRIGGER:** Guard/default/init/fixed index/slot/extent/length/threshold/type/width/enum/uniqueness/ordering/presence/absence assumption/failure class.
**MUST:**
1. Enumerate encoding sites: row each.
2. State world claim each encodes not code restmt; falsifiable outside expression; handled cases not population.
3. Name falsifying population via producer/entry-point search; completeness w/ surface/denominator/R-126 control.
4. Verify against population or record unverified+dependent construct unfounded.
5. Prefer removing assumption; if unremovable record at site w/ population+status as R-117 item 6 defect note.
**EVIDENCE:** Encoding-site list
**RED FLAG:** Predicate scope/default/fixed index silently asserts producer property
**REFS:** R-5,R-11,R-111,R-117,R-126

### Rule 143 / R-143 [P0] - Read derived properties from deciding step's output
**TRIGGER:** Property decided by compilation/generation/layout/alignment/template-macro expansion/linking/symbol resolution/build substitution/runtime loading/schema-object mapping/reflection/dependency init.
**MUST:**
1. Classify derived if decided by any step not directly executed; functional test incl. parsing/name resolution/module loading/runtime init.
2. Per derived property name step+read output; read=evidence, source=hypothesis.
3. Never present source inference as artifact fact; unobtainable output=>unverified+dependent construct unsupported; unobtainability claim names failed attempts.
4. Successful build=silence never agreement.
5. Re-read output whenever input changes: source/config/build settings/generation inputs/dependency version/target platform.
**EVIDENCE:** Derived-property list+step
**RED FLAG:** Compiler/generator/loader-decided property inferred from source, wrong in way source reading can't expose.
**REFS:** A-009,A-026,A-040,R-41,R-53,R-96

### Rule 144 / R-144 [P0] - Verification must reach mechanism
**TRIGGER:** Added/relied-on verif/probe/harness/oracle.
**MUST:**
1. Check harness against guards: enumerate admission tests/preconds/early exits from harness entry to mechanism work; prove harness inputs satisfy each; harness subject would refuse proves nothing.
2. Prove path live in artifact; distinguish mechanism ran/gate admitted nothing/config disabled/stand-in occupied place w/ distinguishing observation.
3. State verif reach: behav/boundary/inputs can or cannot observe; reach excluding cited property=no evidence.
4. Distinguish failed harness from never-ran: rejection/skip/zero-iteration/empty set/disabled path=unexercised never passing.
5. Re-run admission check when guard/precond/config gate changes.
**EVIDENCE:** Harness-to-mechanism path+guards
**RED FLAG:** Oracle built from mechanism premises
**REFS:** R-32,R-39,R-116

### Rule 145 / R-145 [P0] - Bound disclosures; diagnostic words not completion credentials
**TRIGGER:** Any disclosure route or judging completeness.
**MUST:**
1. Bound disclosure to smallest part; name it; cover no requirement-named part/no primary-path part/nothing without which deliv fails purpose; purpose-covering "disclosure"=non-delivery.
2. Measure against ask's implied acceptance criteria not delivered set: state criteria before accepting; violating disclosure=defect not residual.
3. Convert every qualitative ask bar into acceptance criteria with observable thresholds before writing/judging; design-element mapping isn't satisfaction.
4. Never reuse diagnostic vocabulary as acceptance argument: inert/unaffected/conservative/defensive/fail-safe/best-effort/by design/out of scope=signals needing checking never discharging statuses; unlisted equivalent same.
5. Union of disclosures is a result: enumerate every disclosure+state what deliv does without them; set touching deliv mechanism or leaving purpose unserved falsifies purpose.
**EVIDENCE:** Disclosure list+bound
**RED FLAG:** Every escape applied to part that mattered
**REFS:** A-029,R-5.1,R-15,R-39,R-124,R-2A.5

### Rule 146 / R-146 [P0] - Condition justified by op it protects
**TRIGGER:** Reviewing/adding guard/refusal/precond/policy; change makes unit reachable by new/diff caller.
**MUST:**
1. Write warrant "this refuses X because Y would otherwise happen to Z", Y=op this path performs; naming protected value/region/invariant isn't warrant.
2. Enumerate every op path performs with subject; compare enumerated list to warrant not easiest member; admissible only if warranted op among path ops else inapplicable-false refusal; uneumerated path=unverified.
3. Refusal's stated reason true of receiving caller; naming another caller's harm=false stmt.
4. New caller re-opens every callee policy: adding call/widening parameter/routing/making reachable=>re-derive every refusal/precond.
5. Code-written exemption established by code; name exempted path+exempting property together.
**EVIDENCE:** Warrant per guard
**RED FLAG:** Refusal for one caller kind enforced on another
**REFS:** R-75,R-76,R-81,R-83,R-85,R-102,R-147

### Rule 147 / R-147 [P0] - Specification is claim under test
**TRIGGER:** Reviewing/adding/modifying/relied-on/standing unit contract stmt/precond/name/message/declared type/doc block/comment.
**MUST:**
1. Two indep verdicts/stmt: conformance naming implementing code; truth naming stmt-indep source; conformance isn't truth.
2. Derive unwritten implications+test vs actual caller+input sets; excluding present caller/input=wrong contract.
3. Enforced rule itself defect=defect; enforcement site isn't fix; deliberate/documented/long-standing doesn't downgrade.
4. Exemption quoted never composed: close only by naming preventing code path or quoting auth clause+location; paraphrase/principle/plausible reading/comment intent=finding restated.
5. Contract written for one audience doesn't bind larger set that grew; re-derive for current caller/reader/mode/phase set.
**EVIDENCE:** Conformance verdict+code
**RED FLAG:** Contract implemented exactly, excludes legitimate work, all impl checks certify
**REFS:** A-090,R-34,R-79,R-117,R-131,R-146

### Rule 148 / R-148 [P0] - Proof scope and value denotation
**TRIGGER:** Relying on established result or branching on predicate/flag/mode/enum/status/option.
**MUST:**
1. Per result write proposition proved+list adjacent same-region questions proof doesn't touch; adjacent list is deliv.
2. Comparison verdict discharges only compared property: for equivalent/unchanged/same/safe/no-op/harmless name property; word can't travel to uncompared question or support broader claim.
3. Derive value denotation from meaning not use sites: state fact each predicate/flag/mode/enum/status/option denotes; enumerate fact-created obligations indep of code; compare to usages; single-purpose use/branch doesn't narrow denotation-meaning governs.
4. Usage-derived narrowing requires complete usage set over every reader incl. dispatch/persistence/config/untouched code; incomplete=>denotation=meaning not footprint.
5. Repair justified by usage re-checked against meaning.
**EVIDENCE:** Per result proposition+adjacent untouched questions
**RED FLAG:** Proof about one property read as regional clearance
**REFS:** A-090,R-79,R-106,R-115,R-135

### Rule 149 / R-149 [P0] - Scrutiny follows reachability and purpose
**TRIGGER:** Reviewing branch set/mechanism/audit report/gate/coverage ledger/question set.
**MUST:**
1. Reachable path is whole behav: sibling branches gated so only one can be true on executable paths=>single executing branch is entire behav, gets full scrutiny; sibling count measures inert members' need never live member's.
2. Establish reachability: per branch set state reachable members from production entry point+reaching input; "never armed/not configured/defaulted off/one mode"=current-build facts not branch correctness; enabling change inherits missing scrutiny.
3. Falsify success condition first: before any claim about reporting/messages/bounds/footprint/diagnostic reachability state condition for performing purpose+attempt to fail it; accurate reporting of non-performance doesn't exonerate.
4. Wrong-claim refutation isn't refutation: state claim in mechanism terms not touched artefacts.
5. Reconciled report isn't evidence about questions: gate/cell/ledger/convergence measures answers to enumerated questions not whether right questions; complete report over inadequate question set indistinguishable from adequate.
**EVIDENCE:** Per branch reachable members+input+live scrutiny
**RED FLAG:** Mechanism falsified at reporting not purpose
**REFS:** A-048,R-2A.7,R-18,R-109,R-112,R-116,R-148

### Rule 150 / R-150 [P1] - Annotation is specification stmt must satisfy
**TRIGGER:** Added/modified/standing annot stating condition/bound/invariant/ordering/guarantee about adjacent stmt.
**MUST:**
1. Pair set: row/annot/governed stmt/asserted property; unrestatable property asserts nothing-restate/remove.
2. Name establishing mechanism/row-construct: bound can't exceed/container can't grow/cmp can't admit/repr can't hold invalid state/runtime-enforced ordering; no mechanism=false contract.
3. Test against annot's prohibition: construct case annot says can't occur, push through stmt; bound no force until just-outside case refused; admitted=>annot right stmt wrong; unconstructable=>unverified.
4. Overstated annot reduced to stmt truth: strengthen stmt or weaken annot to enforced property; record direction.
5. Numeric/ordinal/domain/cardinality property inside rule.
**EVIDENCE:** Row set annot/stmt/property
**RED FLAG:** Constraint+constrained code written in same act
**REFS:** R-11,R-34,R-117,R-131

### Rule 151 / R-151 [P0] - Inherited deficiency on dependency path belongs to change
**TRIGGER:** New/altered logic relies on existing-code property not self-established whether or not owning line edited.
**MUST:**
1. Dependency-property set: row/op/contract/invariant relied on+not self-established/owning site/provided?
2. Absent property=defect not pre-existing; remedy establish/stop consuming/R-15 open finding w/ blocking constraint+compensating control impl read.
3. Minimality governs presentation never consumed property: churn/diff/scope rules govern formatting/naming/comment prose/file organisation; larger needed edit is minimal correct edit, narrower=defect.
4. Rule conflict resolved in response never silence: state both rules/governing one+why/record choice before acting.
5. Regenerate set after final edit.
**EVIDENCE:** Dependency set+site+verdict
**RED FLAG:** Inherited op can't report failure
**REFS:** A-002,R-2A.1,R-2A.10,R-15,R-75,R-81,R-98.6

### Rule 152 / R-152 [P0] - Every authored/standing op exposes failure
**TRIGGER:** Change authors/alters/leaves standing on reachable path op performing side effect/transition/acquisition/resolution that can fail.
**MUST:**
1. Operation set: every such op; state can fail+from what.
2. Per failable op name failure channel+verdict: caller distinguishes success/failure and, where next action depends, reasons needing diff actions; collapsing reasons into one inert signal exposed only for caller acting identically.
3. Composite reports granularity caller acts on: identify failed step or before completing any step whose effects caller must undo.
4. Silence=infallibility claim earned: silent op shown unable to fail from contract/totality; failable silent op=defect regardless callers.
5. Existing callers=evidence about past not contract.
**EVIDENCE:** Operation set+sources
**RED FLAG:** Failable op reports nothing
**REFS:** R-4,R-33,R-71,R-75,R-79,R-98.1

### Rule 153 / R-153 [P1] - Emission fidelity: derive emitted values
**TRIGGER:** Emitting cons-acted value/constant/default/init/key/extent/capacity/limit/identifier/selector/chosen-source computation, candidate resolution, identifying/selecting/matching member.
**MUST:**
1. Emission set: every emitted cons-acted value.
2. Class derivation: derived=computed from held data; stated=literal/fixed choice; externally sourced=outside+verified auth; stated where identical quantity available=defect.
3. Per identification/selection/match key produce discriminator set: fields distinguishing members as set presents them; key uses every field mattering to purpose; omitted field selects wrong member while reporting success.
4. Per candidate chain state precedence+confirm code tests in it; early return before auth candidate inverts precedence.
5. Value satisfying cons acceptance window bounded against that window not surrounding extent.
**EVIDENCE:** Emission set+class
**RED FLAG:** Stated value where correct value computed nearby
**REFS:** A-036,A-044,R-82,R-106,R-135,R-136

### Rule 154 / R-154 [P0] - Write-back over non-owned artefact is lossy
**TRIGGER:** Writing/rewriting/deleting artefact other producers write or carrying model-unrepresented content.
**MUST:**
1. Write-back set: every artefact written not exclusively originated+op.
2. Obtain real in-use instance+enumerate content kinds; writer verified against schema/model/type declaration verified schema against itself.
3. Per omitted kind verdict preserved/discarded/exclusive-to-change; discard=finding even if currently unused.
4. Distinguish update from rewrite.
5. Weight by frequency: once-taken destructive path=defect; every-user-action/every-transition path repeats without limit.
**EVIDENCE:** Write-back set+op
**RED FLAG:** Rebuild from model overwrites original
**REFS:** A-088,R-4,R-70,R-119,R-125,R-152

### Rule 155 / R-155 [P0] - Non-primary value must announce provenance
**TRIGGER:** Emitting value responsible source didn't produce.
**MUST:**
1. Provenance-change set: every such value.
2. Verdict provenance-bearing or provenance-silent.
3. Provenance-silent=defect: surfaces as wrong decision not missing value.
4. Announcement distinguishable at emission by acting cons: aggregate counter/rate-limited trace/debug-only record doesn't; name cons+observation.
5. Announcing doesn't legitimise: service decided by consuming-side contract, R-70 where synthesise vs signal absence.
**EVIDENCE:** Change set+source
**RED FLAG:** Fallback fabricates plausible member into collection cons reads as observed.
**REFS:** A-084,R-33,R-70,R-75,R-92,R-125

### Rule 156 / R-156 [P0] - Domain-invalid zero must not be reachable
**TRIGGER:** Constructing/defaulting/member-initialising/returning/forwarding type whose zeroed state isn't valid member of cons domain.
**MUST:**
1. Domain-zero set: every such type+invalid-zero meaning.
2. Per type enumerate invalid-state paths: construction/default init/failed resolution leaving output untouched/missed lookup/aggregate by value/default-inserted element/partial write/move-from.
3. Verdict/path: unreachable by construction/reachable+refused before use/reachable=finding; guarded only in one cons while another reads=reachable for other.
4. Every resolution chain terminates in domain-valid value or observable refusal; chain ending in zero=indistinguishable; no valid resolution=>refusal never zero.
5. Prefer unrepresentable invalid state.
**EVIDENCE:** Domain-zero set+meaning
**RED FLAG:** Failed resolution returns type default
**REFS:** R-33,R-71,R-75,R-77,R-117,R-142

### Rule 157 / R-157 [P1] - Evidence in report; source carries only constraint
**TRIGGER:** Adding/enlarging annot carrying derivation/verdict/rejected alternative/check output/tested case/rationale.
**MUST:**
1. Classify every added annot line: constraint/restmt/evidence.
2. Restmt/evidence don't belong in source; remove both, move evidence to already-owed report.
3. Constraint carries reason not history.
4. Consecutive stmts needing same justification get one block-governing note.
5. Measure edit not intention: annot several times stmt size becomes next reader's artefact while constraint didn't grow.
**EVIDENCE:** Annotation inventory+class
**RED FLAG:** Every obligation discharged at site
**REFS:** R-11,R-93,R-117

### Rule 158 / R-158 [P0] - Delivery narrative projects diff, not intent
**TRIGGER:** Completion report/response asserting what change set did, esp. before attestation.
**MUST:**
1. Diff-derived edit rows from VCS record: one row/coherent alteration w/ location+before/after; rows from diff.
2. Locate every report assertion about change did in diff+verdict: present/absent/unverifiable.
3. Reverted edit stays in narrative only as revert with reason; calling attempt delivered or omitting while reason rests on it=same defect.
4. Reconcile every summary sentence against rows member-by-member; summary stands only for weakest covered edit.
5. Diff reconciliation precedes attestation.
**EVIDENCE:** Diff-derived rows
**RED FLAG:** Design-intent report describes edit never authored or authored+reverted.
**REFS:** R-0.59,R-91,R-93,R-111,R-139

### Rule 159 / R-159 [P0] - Post-completion defect re-derives question set
**TRIGGER:** Defect discovered in work reported complete.
**MUST:**
1. Per defect state grain: stmt/stmt pair/value/path/artefact/edit/change set/call chain/lifecycle phase/repr/narrative; no generator reached it=grain uncovered.
2. Identify covering generator+verdict: present-and-failed or absent.
3. Name generator now reaching it; add if none; failed covering generator=>strengthen owning rule not parallel; new rule states own grain.
4. Classify defect by whose constraint: author conduct=process finding; author-uncontrolled constraint=report with needed resource, never counted among first.
5. Recurrence test=output: state question applied to original change would have produced defect before delivery; now reachable by generator not recollection.
**EVIDENCE:** Defect list+grain
**RED FLAG:** Defect survives all passes, owner finds it, repaired, audit re-run next change with same questions.
**REFS:** R-0.57,R-109,R-114,R-149

### Rule 160 / R-160 [P0] - Trace call's ambient precond through routine interior
**TRIGGER:** Operation in enclosing unit whose correctness depends on ambient state neither received nor checked. Unit=innermost scope establishing/invalidating that state.
**MUST:**
1. Ordered census for unit: state span+named re-runnable enumeration method; entry/op in execution order: reqd ambient state; establishing stmt location; every intervening changing stmt; verdict met/unmet/no requirement.
2. Pre-existing interior primary suspect+in scope: unchanged stmt for diff purpose unaware of later reader; delta-only census misses class in unit.
3. Read contract not name: enumerate refusal/degradation/undefinedness conditions in specification terms; check against call state; holding condition=defect at call site.
4. Establish/re-establish/don't call: absent state at call=>establish above call, or re-establish after last invalidating stmt before call, or don't call+refuse on cons-observable contract; counts only if dominates call; branch establishment doesn't cover other branch; post-call result check can't supply reqd state.
5. Later restoration doesn't protect window: detach-then-restore protects outside only; inside evaluated at that stmt.
**EVIDENCE:** Unit-span precondition trace
**RED FLAG:** Routine legitimately detaches/releases/disables/redirects/rebinds/reconfigures shared ambient resource
**REFS:** R-0.9,R-2,R-16,R-66,R-76,R-77,R-81,R-85,R-96,R-97,R-98.1,R-98.11,R-120

### Rule 161 / R-161 [P0] - Plausible alternate behav is not recovery
**TRIGGER:** Failable op in unit+branch where failure isn't propagated but replaced by substitute/default/previous state/empty collection/skipped stage/result via another route.
**MUST:**
1. Alternate-behav list: per failable op+non-propagating branch name behav produced instead.
2. Name observer reading outputs where symptom appears; state can distinguish alternate from primary; indistinguishable=silent by construction.
3. Every silent alternate carries durable record of op+reported status: names both; deduplicated per op+status, first occurrence each pair always emitted, repetition bounded per R-92 item 4.
4. Fallthrough isn't degraded mode: control leaving failed composite into unrelated path shares entry point with incompatible behav; refused explicitly or reported as degradation before alternate outputs.
5. Recovery restoring primary not interchangeable with substitution; second not reported via same channel/wording/classification.
**EVIDENCE:** Alternate list
**RED FLAG:** Failure treated as recovery
**REFS:** A-084,R-33,R-70,R-79,R-92,R-94,R-98.1,R-98.7,R-129,R-152,R-155

### Rule 162 / R-162 [P1] - Investigate by discriminating observation
**TRIGGER:** Any multi-round investigation/search over hypotheses.
**MUST:**
1. Write live hypothesis set before+after each round: each mechanism+location paired with eliminating observation; set=state of investigation, prose isn't.
2. Justify each round by separation: name >=2 members observation can distinguish+expected outcome each; same-result-under-all observation advances nothing.
3. Progress by set never effort: set strictly shrinks or replaced by strictly smaller set; two consecutive non-shrinking rounds without new discriminating observation=wrong method; next round changes channel.
4. No static observation separates live members=>instrument is deliv: path emitting fact hypotheses differ on; authorized work scoped to hypothesis set; permanent quality, retained/removed by explicit decision.
5. Silence bounds last instrumented event not failure point: absence=evidence only if every path that could have continued would emit; enumerate non-emitting paths first.
**EVIDENCE:** Hypothesis set+separating observation+expected outcome per round
**RED FLAG:** Same evidence re-read
**REFS:** R-39,R-112,R-116,R-122,R-123,R-139,R-149

### Rule 163 / R-163 [P0] - Rule's named category is not class it protects
**TRIGGER:** Concluding any rule inapplicable, or relying on rule's named category/property as obligation boundary.
**MUST:**
1. Per inapplicable rule restate protected invariant in one sentence without named categories, test against case; applicability decided by invariant never vocabulary.
2. Matched category decides rule runs never that it's satisfied; protection decided only by evaluating invariant.
3. Narrow predicate=defect in rule reported: trigger/test/worked example narrower than invariant=>faithful application excludes protected case; name wider predicate reaching case, apply immediately.
4. Reach mechanism can't widen predicate: population procedure never proves rule's test selects right members; exhaustive population over wrong-property predicate excludes case with complete-looking record; search exhaustiveness+test correctness separate.
5. Same discipline where rule names property: op needing diff property of same subject=>rule applies to that property; unnamed property not permission to leave unexamined.
**EVIDENCE:** Per inapplicable rule invariant without categories+test result
**RED FLAG:** Rule read as inapplicable
**REFS:** A-048,R-114,R-138,R-141,R-149
