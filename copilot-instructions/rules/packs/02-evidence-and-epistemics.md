# Pack 02 - Evidence and Epistemics (T2)

Purpose: evidence/epistemics; tokens copilot-instructions/rules/README.md.
### Rule 24 / R-24 [P1] - Plan traceability
**TRIGGER:**plan/spec work;deviation;comp.
**MUST:**1) Implemented or site deviation+reason.2) Core-weakening deviation surfaced.3) Control real+verified+guard.4) Re-read items: implemented/deviation/open R-15;silent absence=silent deviation.
**EVIDENCE:** plan verdicts
**RED FLAG:** silent omission
**REFS:** R-15
### Rule 25 / R-25 [P1] - Runtime-dependence disclosure
**TRIGGER:**security/integrity correctness claims.
**MUST:**1) Identify runtime state/ordering/timing claims.2) Build never certifies;require runtime path.3) Impossible=unver+cond/gap told user.
**EVIDENCE:** runtime gap
**RED FLAG:** build certifies
**REFS:** R-5.1
### Rule 28 / R-28 [P1] - Masked findings;baseline review
**TRIGGER:**failure masks others;early exit pre-empts chks;review.
**MUST:**1) Hunt masked;unrun chk unassumed.2) Compare committed baseline,elsewhere conventions,existing same-purpose symbols,documented model.3) Mandatory.
**EVIDENCE:** masked review
**RED FLAG:** masked finding
**REFS:** R-13
### Rule 30 / R-30 [P0] - Verdict depends on verified data
**TRIGGER:**chk verifying data.
**MUST:**1) Accept/reject use compared vals;every-path fail/comparisonless pass=constant.2) Read vals in verdicts;unused=dead.3) Vary input: pass+fail reachable;one=constant;both R-39.
**EVIDENCE:** directional test
**RED FLAG:** constant verdict
**REFS:** R-39
### Rule 31 / R-31 [P0] - External values/claims verified not recalled
**TRIGGER:**external
**MUST:**1) Search active code same API/val class;no prose;match val/units/repr/normalization.2) None: live Tier 1 verify;directional/causal/comparative/superiority=hypothesis+adversarial falsification query;Tier 1-3 not snippets;record contradiction/null.3) Confirm width/architecture/pointer/platform/version.4) Exhausted none: never memory;gap+tools;Tier 1 or unver.
**EVIDENCE:** Tier1 verify
**RED FLAG:** recalled value
**REFS:** R-96
### Rule 32 / R-32 [P0] - Self-tests assert values,production path,can fail
**TRIGGER:**self-test/probe.
**MUST:**1) Expected-val oracle,not success+size;unknown=unvalidatable.2) Same path/source production.3) Broken state+stage fails;no constructible=fake oracle;always-fail=constant masking;prior pass confirmed.
**EVIDENCE:** value oracle
**RED FLAG:** fake self-test
**REFS:** R-30
### Rule 34 / R-34 [P1] - Behavioral claims enforced by chg
**TRIGGER:**same-chg documented behav.
**MUST:**1) List all;name+read enforcing path.2) None: enforce/remove;all behav,not only fail-closed.3) R-79 item 3 covers claimed caller/branch/state.
**EVIDENCE:** enforcing path
**RED FLAG:** doc-only claim
**REFS:** R-79
### Rule 39 / R-39 [P0] - Runtime bidirectional exercise before comp
**TRIGGER:**runtime-dependent correctness;comp;unexercised deliverable.
**MUST:**1) Pass+fail executions;fail from detected state;build=compile.2) Impossible=unver+cond/reason/control;zero verdicts="built & unver" only.3) No usable terms;R-145 bound.4) Attempt exercisable portions+report.5) Zero-warning build=compile;artf no behav evid.
**EVIDENCE:** pass+fail run
**RED FLAG:** build-only proof
**REFS:** R-25
### Rule 99 / R-99 [P1] - Audit scope = rel closure not diff
**TRIGGER:**audit/review chg/scope incl.no-chg.
**MUST:**1) Kind inventory before report: role-peers/shared writers/agreeing quantities/paired protocols/maintained-state+invalidation/side-effect calls+observers/site orderings;empty=search;omitted=unsearched.2) Subject search all reachable units;decl rel=hypothesis both ends.3) Two-ended verdict;one-ended invalid.4) Absence only written set;diff scope called diff.
**EVIDENCE:** relation map
**RED FLAG:** diff-only audit
**REFS:** R-4
### Rule 100 / R-100 [P1] - Role-peers compared on contract
**TRIGGER:**>1 same-role impl.
**MUST:**1) Find by contract role;single=record search.2) Contract not resemblance: domain/invariants+state/preconditions/reports+channel;shared name+divergence worse.3) Divergence=finding or recorded reason+caller/cond read both;else wrong peer;precedent no justification.4) Recency/authority no resolution;irreconcilable=both+callers.
**EVIDENCE:** peer contract
**RED FLAG:** false peer
**REFS:** R-102
### Rule 101 / R-101 [P1] - Maintained state needs staleness register
**TRIGGER:**maintained copy/cache/mirror/validity
**MUST:**1) Register truth/writers/events;writer-entry set not memory;none=search.2) Ver/event: reconciling path or no path=finding.3) Partial remainder: smaller/shorter/narrower leaves remainder;compared-only signal misses,reconcile remainder;signal whole requested.4) Nothing-breaks-yet no acceptance;type enforcement outranks docs;impossible=absence.5) New writer/transition/caller=new row.
**EVIDENCE:** staleness table
**RED FLAG:** stale mirror
**REFS:** R-17
### Rule 102 / R-102 [P1] - Partition domain;no silent region excl
**TRIGGER:**contract over params/read states;exit/precondition/guard.
**MUST:**1) Partition absent/null/empty-zero/min/typical/boundary/max;magnitudes both ways;collections grow+shrink;sequences duplicate+disorder;calls first/repeat/concurrent;boundaries from tested conds.2) Behavior+ver from read path not belief.3) Exit/precondition/guard=region decision: region/needing caller/intended?;legit removed=defect;excluding illegitimate not excuse legit.4) Empty+decreasing first-class.
**EVIDENCE:** domain partition
**RED FLAG:** silent exclusion
**REFS:** R-18
### Rule 103 / R-103 [P1] - Suppressing one paired-signal half creates obligation
**TRIGGER:**paired protocol;gate/filter/mode/early return/failure intercepts half.
**MUST:**1) Protocols holder+state;none=search.2) Gates one half: mode/feature/activation/focus/throttle/error early return/cond changeable.3) Balance: counterpart same path/synthesized/reset/or gate unchangeable;equal multiplicity;later-arrival not proof.4) Peer-held expl reset;believed-chgd leaves peer state.5) Teardown+interruption included.
**EVIDENCE:** paired balance
**RED FLAG:** unbalanced pair
**REFS:** R-50
### Rule 104 / R-104 [P1] - Call equivalence relative to lifecycle phase
**TRIGGER:**call removed/merged/deferred/substituted for equivalent;moved
**MUST:**1) Phases pre-first/first/repeat/after transition in-out/after peer mutation/after failure/teardown;from call sites/entries.2) Replacement every phase;subset leaves drift.3) Establish!=restore;once-path!=repeated-path identical.4) Phase set+ver;lost phase=behav chg named.5) Reorder across transition=phase chg.
**EVIDENCE:** call parity
**RED FLAG:** phase mismatch
**REFS:** R-0.9
### Rule 105 / R-105 [P1] - Side-effect call needs named observer on reachable path
**TRIGGER:**side-effect call in unit;after exit/guard/ordering chg.
**MUST:**1) Observer/call: code/location/path.2) Observer OR dead work;reporting dead!=delete permission;external only effect+contract/interface/exported surface+asserted-not-read claim else unver;observer after unsatisfiable exit/guard=dead.3) Purpose not placement;ledger evid.4) Presumed-redundant: R-104;surviving observer+paths/phases named;two observers=two obligations.5) Re-run after exit/guard/order;exit above sole observer=dead.
**EVIDENCE:** observer ledger
**RED FLAG:** unseen side effect
**REFS:** R-9
### Rule 106 / R-106 [P1] - Comparison computed in compared domain
**TRIGGER:**comparison gating update/skip/release/report/transition-expl/impl't.
**MUST:**1) Operands scale/units/quantization/range.2) No cross-encoding;meaningful/written domain,one quantity.3) Out-of-domain conversion=defect;result!=needed,may invert/satisfy;raise discharges,caught-default re-enters.4) Writers/compared field;>1 encoding each;disagree=no contract;unify/align same domain.5) Round trip lossless only representable range.
**EVIDENCE:** comparison domain
**RED FLAG:** mixed domains
**REFS:** R-3
### Rule 107 / R-107 [P1] - Property tests apply to every resource kind
**TRIGGER:**any resource kind;usability before use.
**MUST:**1) Kinds memory/buffers/files-dirs/handles-descriptors/sockets-channels/registrations-subscriptions/cache-container/indexes-ids/timers/remote-peer;unlisted handled in scope.2) First+later where decaying: valid-op prop/asserts it?/before use;decaying each use;no test=wrong-prop.3) Cheap proxy not test;proxy filter+different-prop op tests neither.4) Failure states incl.processes/threads/env tested/named guarantee.5) Per filter asserted+unasserted props.6) Same-chg re-establish;cheaper only read-confirmed;cost skip/unver fails.
**EVIDENCE:** property decay
**RED FLAG:** wrong property
**REFS:** R-85
### Rule 108 / R-108 [P1] - Expression-position guard is still guard
**TRIGGER:**alleging missing/partial guard;cond preventing use incl.
**MUST:**1) Whole expression: cond on val controls work;comparison not governing isn't guard.2) Follow first read;guard in callee/constructor/factory/accessor/adapter=location+path;one-frame only if dominates+precondition;post-access not guard;absence from frame not call site.3) Quote enclosing expression+path;contradiction=false finding;acting churns.4) False finding=audit defect;report disproving expression.5) Guarded!=sufficient;non-dominating/wrong-prop/missing-path=insufficient never "no guard".
**EVIDENCE:** guard position
**RED FLAG:** statement guard
**REFS:** R-76
### Rule 109 / R-109 [P1] - Absence claim needs generated search space
**TRIGGER:**absence claim/audit stop;rule add/renumber.
**MUST:**1) Generator first: R-98 census/R-99 inventory/R-100 peers/R-101 register/R-102 partition/R-103 protocols/R-104 phases/R-105 ledger/R-106 comparisons/R-107 kinds/or described;re-runnable ordered cands over stated scope;category/restated rule!=generator.2) List+ver/cand;list evid,count/category not.3) Generated/ungenerated scope;absence generated only.4) Gate enum current: unlisted not run;add/renumber same chg;family confirmation names each rule+report obligation;bullet names!=enum.5) Search!=finding: generator/count/vers.6) Censuses not waived: R-99..R-107 every code/data/cfg chg+no-chg review;not short/small/fix-feature/reversing/router.
**EVIDENCE:** stop condition
**RED FLAG:** endless search
**REFS:** R-99
### Rule 110 / R-110 [P1] - Quantifier obliges producing set
**TRIGGER:**all/every/each/none/no other/only/any/always/never/cannot or
**MUST:**1) Set first: generator/count/ver/mem;enum=claim,quantifier=shorthand;meaning not wording;per-mem ver=claim -> class+falsifier;non-varying=visit.2) Non-enumerable partitioned: R-102 params;else rule+regions+vers+re-runnable+boundaries from branch outcomes/axes/subject states;single/fewer-distinct=unver;unbounded=aspiration restated/partitioned.3) Rule quantifiers alike;partial real scope.4) Empty=search;comp-decl needs completeness search per meaning+every comp region.5) Sentence matches closed set;partial boundary.6) Post-edit regenerate.7) Occurrence-once=count finished text not presence;count/matcher/scope;intended repeats number+reason/site.
**EVIDENCE:** member set
**RED FLAG:** empty quantifier
**REFS:** R-79
### Rule 111 / R-111 [P0] - Every claim names evid class
**TRIGGER:**every claim report/response/delivery.
**MUST:**1) Classes+artf: read=file+range+quoted;ran=command+output/exit;searched=pattern+scope+count;reasoned=read facts derived;assumed=stated+what depends;none=not claim.2) Assumption no ver.3) Derivation weakest input;over assum=assum;weak don't compose strong.4) Contradiction downward;dependents re-derived.5) Label/claim not preamble.6) Fluency/confidence/specificity/vocabulary no class.
**EVIDENCE:** claim class
**RED FLAG:** unlabeled claim
**REFS:** R-0.59
### Rule 112 / R-112 [P1] - Claim nominates falsifier before checking
**TRIGGER:**claim verified/established/confirmed/satisfied/discharged/holding;no
**MUST:**1) Falsifier first: obs false;unproducible=wish;all registers.2) Attempt+outcome;unattempted=inspection.3) None=unfalsifiable label;reason no disconfirming not "unlooked".4) Largest-separation: cands first+separation;differs most true/false;same-either-way nothing;cheap not displace demanding.5) Covered input;one obs one case;single success!=pop.6) Fired=finding reported failed;never "most/in principle/apart".
**EVIDENCE:** falsifier plan
**RED FLAG:** unfalsifiable
**REFS:** R-110
### Rule 113 / R-113 [P1] - Non-trivial decisions record alternatives,evid,invariant
**TRIGGER:**non-trivial decision.
**MUST:**1) Reversal chgs behav/lifetime/persisted-transmitted form/ordering/access-security/accepted-rejected inputs;size/simplicity/fix-feature irrelevant;behav-identical obligation decisions.2) Alternatives;none=unexamined def.3) Selection evid+class.4) Invariant observable postcondition before/after incl.surrounding;verified re-read not design.5) Unstateable=not understood;gap;unknown=unver.6) Trade names both.7) Per decision.
**EVIDENCE:** decision record
**RED FLAG:** unrecorded choice
**REFS:** R-111
### Rule 114 / R-114 [P2] - One obligation one owner;subsumption/indexing
**TRIGGER:**add/chg/renumber rule;>1-rule/obligation reliance;delegating pointer.
**MUST:**1) Owner search by obligation meaning;exists=strengthen;record.2) New: constr over cases;covered consolidated.3) Declare overlap+governing.4) Restatement/paraphrase folded pre-landing;sibling two-new check.5) Existing overlap: precedence+cross-reference;no deletion;audit on add/chg/renumber or >1 reliance.6) Index update same chg: gate enum/numbering note/range citations;watch opening range/family paragraph/other-variant preamble/last-newest/prior-family-count.7) Growth justified redundancy/subsumption;new vs restatement.8) Pointer verified opening cited rule+obligation not recall;missing/adjacent=deletion wearing citation;repair same chg.
**EVIDENCE:** single owner
**RED FLAG:** duplicate rule
**REFS:** R-110
### Rule 115 / R-115 [P1] - Touched-entity rel record
**TRIGGER:**reporting chg correct/safe/comp/finished incl.no-chg review,every
**MUST:**1) Rows before judgment.Rows: Invocation: callers/conds/executions per process-cfg/event/iteration/loop/cycle;call graph.Artifacts owed+gating: returns/out-params/receiver/external/published/caller-depended;unset/partial cond.Peer state: driven comp/service/library/dep;retains? establish/discharge call;peer non-noticed silence;state machine until interface says;silence assum!=discharge.Mem kinds: collection/traversal/iterator/registry/stream/query/dir;yieldable vs required;discrimination+point.Positional: length/order/density transforms;meaning before/after;drop/filter/compact/reorder kills correspondence unless slot kept;position->resource/target/id/destination=compaction rebinding.Co-chg units incl.sweep-missed new disciplines.Dormant: removed-unreachable participant/rel/restorable flow/restored obs;unreachable today not purpose.Suppression windows: gate-stopped events/inputs/updates;accumulated state+discharge;closing doesn't retract.2) Record before judgment response/existing artf;no-chg owes;post-edit row changing edit=finding.3) Derived never recalled;read sites/contracts/interfaces/siblings+search;recollection=hypothesis no ver=open;empty=search.4) Ver/row satisfied/altered-and-compensated/open;no ver=unexamined.5) Regenerate post-participant chg.6) Additive R-99/R-110/R-111/R-0.58 matrix/R-4 addendum/R-101/R-103/R-107/R-95/code-review;not R-125 substitute;enum not cite.7) @@ALL-SCOPE;no textual caller=dispatcher profile;undeterminable=open.
**EVIDENCE:** entity records
**RED FLAG:** text-only verdict
**REFS:** R-60
### Rule 116 / R-116 [P1] - Verify load-bearing prop not answerable
**TRIGGER:**user-relied deliverable incl.no-code;before verifying.
**MUST:**1) Two sets: first correctness-critical props from consumer;second easy-to-measure.First non-empty behav chg;no consumer=documented contract;second never substitutes.2) Load-bearing gets fail-capable chk;none=open despite second coverage;specified-unrun not evid.3) Measurable=context;as assurance=defect.4) No exercise=finding not caveat: execution-only+unavailable=R-39/addendum unver naming cond/reason/control;general heading identifies none.5) Plan sets+first chks before run;post-fit=desc.6) Owns prop choice;R-112/R-39 addendum/R-46/R-0.58 90/R-0.59 addendum after.
**EVIDENCE:** load-bearing check
**RED FLAG:** context-only
**REFS:** R-75
### Rule 117 / R-117 [P1] - Rationale is claim;hazard not discharged by desc
**TRIGGER:**rationale val/extent/ordering/normalization/tolerance/branch
**MUST:**1) Rejected alternative+rejecting evid;load-bearing w/o rationale verified or site unevaluated assum;uncomputed=no rationale,verify/state assum;medium irrelevant.2) Only item1;name/intention/precedent/resemblance/convention/compatibility/always-held/deliberate no correctness;precedent no evid.3) Unfalsifiable=defect;preference not rationale.4) Enforce where exists;read offered facilities;none lists examined;unrepresentable same chg.5) Impossible=open+constr+read-verified control;comment no discharge;self-introduced comment never replaces enforcement;R-15 residual.6) Regression guard vs defect note;note gap not discharge;unrecorded=supply/downgrade;never delete accurate.7) Precedence R-11/R-34/R-15/R-93/R-112/R-0.58 97;owns correctness rationales+unenforced hazards.
**EVIDENCE:** rationale control
**RED FLAG:** plausible story
**REFS:** R-95
### Rule 126 / R-126 [P1] - Enumeration carries search surface+completeness control
**TRIGGER:**claim set comp-all call sites/every reader/each impl/no other
**MUST:**1) Matcher+exact surface;outside-tree stores VCS object DB incl.unreachable/dangling/stash+third parents/index/backups.2) Independent denominator: build module list/compiler-analyzer/tracked files/unit walk;partial/zero=incomplete.3) Sentinel where claimed reaches but shallower wouldn't;matcher reports;unmodifiable=reports deepest known;unable=not capable.4) Silence=query fact;zero not absence until 1-3;unvalidated "no other" void.5) Second differently shaped query concept+id;one-only-found=partial.6) Re-derive denominator after structure chg.7) Count+surface+control;none="found;completeness unver".
**EVIDENCE:** search surface
**RED FLAG:** blind search
**REFS:** R-87
### Rule 127 / R-127 [P1] - Close class not instance;scope by cause
**TRIGGER:**fixing defect/class;scope;closure.
**MUST:**1) Defining prop one sentence first: op/predicate/val class/boundary;not symptom.2) Enumerate set before closure+vers;unexamined=open.3) Instance!=class;closed needs enum;remaining stated;not summarized closed.4) Structural cause in scope: duplicate/re-derived cond/predicates/literals/registries/vocabulary/readers -> remove duplication/single owner+use;churn/tidying/unrelated/out-of-scope leaves cause;kept-out=open+blocking constr+control;not restyling;presentation outside R-98.6. 5) Ignored mems enumerated+justified R-130;special-case teaches nothing.6) Open-ended ignored/special=decl registry one place so new mem one-place chg.7) Later finding in closed-reported=premature;re-derive+name gap.
**EVIDENCE:** class closure
**RED FLAG:** single member fix
**REFS:** R-15
### Rule 128 / R-128 [P1] - Static types no runtime shape;narrow at boundaries
**TRIGGER:**val across unpoliceable boundary-other process/runtime
**MUST:**1) Boundaries+prov: local/called-read/outside-control.2) Narrow once ingestion every read: exists/primitive kind/range;one-reader narrowing while another trusts=partial.3) Absence/empty decided boundary;no trust op.4) Never throw from comp-depended routine: unnarrowable=defined path;throw=assum availability defect.5) Re-acquired revalidated use.6) Reporters/descriptors/metrics/log formatters readers;diagnostic raise=outage.7) Absence representable,not default-valid.
**EVIDENCE:** runtime shape
**RED FLAG:** type assumption
**REFS:** R-85
### Rule 129 / R-129 [P1] - Observational paths total never load-bearing
**TRIGGER:**comp-path
**MUST:**1) Read failure contract: raise/block/unbounded/I/O/silent;caller response;unread=unknown=defect.2) Reporting can't become fault: failure->containment+continue;impossible=move off path;containment not discard-failure visible;no channel=consumer-read state;never observed-if-not.3) Facility reports success driving decision;void inference blinds/unjustifies.4) Marker after attested effect;before suppresses retries;R-2A.2 readiness vs data.5) Decision-suppression vs failure distinguished+reported.6) Bound obs;non-raising desc.7) Re-audit contract on move.
**EVIDENCE:** observation paths
**RED FLAG:** blind diagnostic
**REFS:** R-130
### Rule 130 / R-130 [P1] - Suppression names path handl suppressed case
**TRIGGER:**negative cond-excl/filter/skip/"not this kind"/"handled
**MUST:**1) Handling path/case by location;none=unjustified;naming!=showing: read+case handl;present/after-discard doesn't handle.2) Excl tied justifying cond: conditional handler->repeat excl cond else silent drop.3) Model cond space not typical: combos disabled+degenerate;per combo handled/dropped;default not model.4) Reporting excl blinds diagnosis: excluded deliberate test;item1 stricter.5) Never exclude lacking expected feature;unknown=unknown not harmless;else malformed passes.6) Owner vocabulary not local;local stales/discards newly expected.7) Reporting suppression=product decision: reader-actionable why+consumer needing report;"expected" unreviewed.
**EVIDENCE:** suppression list
**RED FLAG:** silent suppress
**REFS:** R-132
### Rule 131 / R-131 [P1] - Data-flow claims trace-derived & consistent
**TRIGGER:**comment/name/docstring/message/report stating values to
**MUST:**1) Trace producers->point guards/filters/transforms;untraced=assum write/remove.2) Reconcile claims;disagree=defect;trace wrong;self-contradiction unreviewed.3) Impossibility: trace+enumerate falsifying producers/writers/callers;untraced=downgrade;guard/branch on unver=latent deletion.4) Set carries enum or mechanism not stale snapshot.5) Borrowed guarantee=false unless construct+paths named;else remove not trust.6) Re-read prose when input set chgs;stale=edit defect.
**EVIDENCE:** flow claim trace
**RED FLAG:** comment guess
**REFS:** R-126
### Rule 132 / R-132 [P1] - Verification inputs derived from boundary not author model
**TRIGGER:**designing/reporting verify corpus.
**MUST:**1) Corpus from receivable inputs indep of impl: classes producer decl/contract/branch shapes;>=1/class incl.unmentioned;R-126 list;impl-branch-only one-class fails.2) Malformed every touched boundary: absent/wrong-kind/empty/min/max/duplicate/disorder/extra;none=narrowing untested.3) Every dep facility failure+op result;success assum happy-only.4) Excluded case every suppression constructed+correctness.5) Branch coverage counted;mem each side;branch w/o mem untested.6) Prefer unchosen mem;same-either-way label not count.7) Corpus+result;"verified" w/o corpus=convenient only.
**EVIDENCE:** input provenance
**RED FLAG:** wrong test inputs
**REFS:** R-126
### Rule 133 / R-133 [P1] - Read module owning domain not neighbours
**TRIGGER:**asserting/altering domain
**MUST:**1) Owner first;read full not neighbours;none=finding+search,create owner not second local def.2) Registry=prior art model;reconcile;second partial forks.3) New vocabulary mems from owner not inference;neighbourhood subset wrong.4) Owner canonical over local;R-84 local names mirror.5) Shared predicate/classifier/constant chg: consumers R-4 addendum+R-126;per consumer previous/new/both.6) Owner docs=recorded intent;preserve or replace updating owner not cond elsewhere.
**EVIDENCE:** module vocabulary
**RED FLAG:** invented term
**REFS:** R-84
### Rule 134 / R-134 [P2] - Edits preserve structural fidelity byte-verified
**TRIGGER:**any edit.
**MUST:**1) Read conventions: indent/line endings/quote-separator/comment placement-spacing/blank-line/decl order;file props not editor preference.2) Replacement in file structure: different indent/ending/comment joined=structural defect even logic correct.3) Post-write: no line joined;comments same kind/position;indent matches;blank/ending unchanged;drift=logic severity.4) Formatter/chk oracle: run/reconcile;pre-existing whole-tree diff stated pre-existing not attributed/fixed unrelated;settle R-13;no baseline attribute chg until comparison.5) Tool convenience never reshapes;actual bytes verify comparison.6) Untouched structural chg=defect.
**EVIDENCE:** edit fidelity
**RED FLAG:** rewritten logic
**REFS:** R-13
### Rule 135 / R-135 [P1] - Settling class owes prop its word asserts
**TRIGGER:**favourable word
**MUST:**1) Predicate purpose terms not inspected;none=search finished response,list favourable sentences+subjects,count;pop before per-mem ver;no pop=open not absence.2) Class ladder weakest-first;fewer rungs than predicate dims=unver.3) Evidence/claim rung/mem;below=open;one ladder;one mem evid not transferable.4) Chk!=prop;only own predicate counts;weak-for-strong: direction/identity,presence/membership,nonempty/completeness,copy/authority,transcription/reality.5) Compound dims whole pop pre-listed;verdict/mem/dim;buckets!=dims.6) Lower rung: word=established prop,keep finding,higher open;narrowed not reused.7) @@NO-EXEMPT brief/informal/parenthetical;grouped word=per-mem claim.
**EVIDENCE:** settling class
**RED FLAG:** unsettled verdict
**REFS:** R-110
### Rule 136 / R-136 [P1] - Bound derived from extent consumer enforces
**TRIGGER:**bound/limit/capacity/threshold/extent
**MUST:**1) Candidate extents first: all within+establishing code,search val+flows not surrounding line;one unver unless further search none.2) Governing extent+enforcing consumer named/cited;rejected unenforced/more permissive;multiple all,strictest governs;loosest pass while stricter narrower=defect;"structure holds N" not governing.3) Co-admission no evid;>=2 admits proves none;green unver;coincidence recorded not justification.4) Bind constr to extent not magnitude;unlinkable=state link+detect drift.5) Open direction over-admit vs under-admit;safe enforcing.6) No-consumer=finding;produced search decides;unproduced=unver not unnecessary;none=removal+search+R-2A.1/R-0.9;unrecorded deletion=fail-open;unproven search removes claim not bound.7) @@NO-EXEMPT static/compile-time/annotation/test expectation;item 3 same.
**EVIDENCE:** bound source
**RED FLAG:** wrong bound
**REFS:** R-0.9
### Rule 137 / R-137 [P1] - Settling stmts about untouched code need set
**TRIGGER:**settling stmt
**MUST:**1) By assert closing outside-edit question;not venue/brevity.2) Set+subjects before ver;none=R-135 item1 search over outside-edit;set=census for stmts;regenerate final edit.3) Scope/stmt;all mem verified;no scope=unevaluable rewrite.4) R-135/stmt+R-136/constr;below-claim=open in response.5) Turn-stated standard=predicate immediately over every site role in unit/file/untouched;only-written=one-site authority.6) Justifying standard doesn't retire pop: failures reported regardless fix scope;fixing=chg purpose,reporting not.7) Set in comp ledger+vers;silence=no enum.8) @@NO-EXEMPT true-at-site/pre-existing/review-no-edit/outside-repo;review owes;dep-tool-external-consumer=outside claim.
**EVIDENCE:** turn summary
**RED FLAG:** overclaimed result
**REFS:** R-135
### Rule 138 / R-138 [P1] - Obligation reached by producing pop not recognizing situation
**TRIGGER:**every obligation/turn/size/language/deliverable;concluding
**MUST:**1) Convert obligation to output pop;rules in scope gate enum+applicable-rule enum not recall;reached-unconsidered=omission;per relied/satisfied/needed rule pop: asserts/bounds/limits/thresholds/extents/capacities/acceptance windows/decl props/standards/reqs/invariants/artfs-instruments cited-reused/enumerations depended;pop=discharge;"applied to task"=remembered only.2) "Not applicable"=pop claim: only produced+shown empty;"subject absent" no pop;not-relied/relevant/same.3) Per-mem not per-task: val/sentence/site/artf each;single=about size.4) Pops stated response before comp: governing=produced not judged;pop+ranged-pop+right-pop basis.5) Title!=trigger;attaches phenomenon present+unnamed;vocabulary finds vocabulary only.6) Recognition no class: "not apply"=turn-content claim;evid=pop.7) @@ALL-SCOPE;lists illustrative.
**EVIDENCE:** obligation trace
**RED FLAG:** omitted obligation
**REFS:** R-109
### Rule 139 / R-139 [P1] - Verdict is value that could have differed
**TRIGGER:**per-mem ver any format/medium/length incl.documentary-analytical.
**MUST:**1) Discriminating val per ver-divider operator/constant/extent/id/cond/ordering/obligation/exact text;identical=void,unver;reaches rules/checklists/gates/self-chks/summaries requiring ver naming none.2) Unvarying: all same word -> failing case chk would produce >=1 mem,run if runnable;unrunnable=R-39/addendum label;unconstructed=hypothesis;same either way=unperformed,pop unexamined.3) Counts=assembly not concl;volume not proof;zero findings not subject stmt.4) Val quoted artf this turn+location,never memory/turn/summary/intention.5) Group word=claim/mem;own val;weakest evid;quantified=R-110 item 1+val.6) Prose incl.reasoning: val fixed before prose.7) @@ALL-SCOPE;lists illustrative.
**EVIDENCE:** discriminating value
**RED FLAG:** constant output
**REFS:** R-112
### Rule 140 / R-140 [P1] - Artifact role is claim verified before use
**TRIGGER:**relying artf/instrument-pre-edit state/chg set/saved output/earlier
**MUST:**1) Role+scope before rely: artf/role/boundary;concl-depended not weakest;narrower=different artf.2) Concrete recorded failing-if-wrong test: known-present/absent mem/count vs indep total/boundaries/written-sought marker/second-route artf;no distinguish=tests considered+why fail;unver until.3) Name/label/path/comment/format/prior use!=test;name not state;prior use that turn.4) Instrument: demonstrate known-present before absence;else cases considered;result=instrument stmt.5) Re-verify re-use: writes/later stage/chgd question invalidate;role doesn't carry.6) Prior-turn artf=hypothesis fixed by its question;partial/filtered/stale/narrower.7) Derived inherits unver role;only-role-supported=unver.8) @@ALL-SCOPE;lists illustrative.
**EVIDENCE:** artifact role
**RED FLAG:** wrong artifact
**REFS:** R-95
### Trigger: user-requested code review / T-code-review [P1] - User-requested code review
**TRIGGER:**asks review/examine/look at/explain code/file/chgs/diff/codebase
**MUST:**1) All five steps full before findings;early=finding viol.2) **Read full:** func/class/block;cross-func/file all full;non-code whole;truncated comp.3) **Review bugs/concerns/regressions/issues** any age/authorship;categories no skip: logic;null/boundary;security OWASP Top 10;error handl;intent?;failure-class sweep R-16..R-74=R-5.1 step1.Every new-chgd mechanism/claim;declare each category.Served-pop+disclosure R-141-145: served pop+guard/mem ver;assum guard-def-extent-index+falsifying pop;read deciding-step artf/derived prop;verify survives guards/live;disclosure against ask criteria not delivered.Findings or expl "nothing found" each;undeclared=unchecked before step4.4) **Widen integration:** before caller/callee/shared accessor grep/symbol -> all-list;comp before reading;read all;adjacent finding still finding.5) **Comments+conventions R-10/R-11:** comments full R-11 protocol;conventions expl R-10;four R-10 items before step6;every viol flagged.6) **Findings severity not file order:** behav/corruption;security;style;empty category explicitly said.7) **Security relevance:** R-5.2 criteria -> full pre-pass;additive;activation assessment in response regardless.8) Self-review own chgs active;all rules no exception.
**EVIDENCE:** review steps
**RED FLAG:** partial review
**REFS:** R-7
