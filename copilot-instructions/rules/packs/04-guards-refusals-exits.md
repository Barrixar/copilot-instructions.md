# Pack 04 - Guards, Refusals and Exit Invariants

Purpose: guard/refusal/repair/interposition/claim/exit invariants. `@@ALL-SCOPE`=all applicable artifacts/languages/platforms/callers/inputs. `@@NO-EXEMPT`=no size/age/visibility/naming/pre-existing/build exemption. `@@EVIDENCE`=inspectable artifact. `@@FAIL-SIG`=recognizable failure shape.

### Rule 18 / R-18 [P1] - Legitimate-state reachability

**TRIGGER:** valid/invalid-distinguishing check.
**MUST:** 1. Enumerate sanctioned-op states;check passes all;nominal-only unverified. 2. Re-val inherited req per new subject's state set. 3. Unreachable claim code-argued.
**EVIDENCE:** state list+verdict
**RED FLAG:** rejects legit state
**REFS:** R-2A.7;R-2A.8

### Rule 33 / R-33 [P0] - Default and degraded states

**TRIGGER:** init fails/skipped/partial;zero/cleared
**MUST:** 1. List per-stage failed-init states + decode. 2. Never decode to executable action/valid verdict != "not active";else non-colliding marker or val init. 3. Degraded path bounded + explicit signal;never-zero controls non-zero at derivation.
**EVIDENCE:** decode-state list
**RED FLAG:** zero table decodes
**REFS:** R-19;R-36

### Rule 35 / R-35 [P1] - Gate covers only consumed set

**TRIGGER:** availability gated on combined sub-mechanism/probe
**MUST:** 1. cons map per gated sub-mechanism;zero runtime callers = reserve-only. 2. Gate covers exactly consumed set or reserve-only fail self-degrades. 3. Legitimate gated fail never permanently disables consumed paths w/o signal;exhausted retry not permanent disable w/o re-enable;intentional disable recorded at site.
**EVIDENCE:** consumer map
**RED FLAG:** false all-or-nothing
**REFS:** R-19;R-2A.1

### Rule 68 / R-68 [P1] - Key transformations match

**TRIGGER:** key/id/index/tag/slot/offset/normalized form
**MUST:** 1. Producer/cons + exact transform;one shared derivation;no parallel transforms. 2. Lookup verifies stored = queried by reading;system-produced miss = finding. 3. Conditional init gate covers every producible/queryable form;silent skip = permanent default. 4. Quirk claimed intended/load-bearing: re-derive cons + removal effect.
**EVIDENCE:** transform trace
**RED FLAG:** mismatch at lookup
**REFS:** R-21;R-31

### Rule 69 / R-69 [P1] - Symptom guards

**TRIGGER:** guard/fallback/skip around null/missing/invalid result.
**MUST:** 1. Trace all producers;class external/degraded vs system-sanctioned. 2. System-sanctioned producer: fix same change;guard defense-in-depth only. Unfixable: R-15 residual + constraint + control;report guard masking. 3. Legitimate-run firing = wrong design;steady-state firing = masked defect + name producer. 4. Post-fix re-verify no firing on own ops.
**EVIDENCE:** producer class
**RED FLAG:** null wraps defect
**REFS:** R-18;R-28

### Rule 70 / R-70 [P1] - Fallbacks signal absence

**TRIGGER:** missing value;fallback/synthesized default proposed.
**MUST:** 1. Per synthesized value: every cons/effect;apply/store/key rules out synthesis. 2. Never equals valid cons key/id domain value;prove via key-domain enumeration. 3. Existing presence/validity signal: skip payload not meaning;no mirror. 4. Payload-member-keyed effects on optional entries: re-key on envelope identity. 5. Verify cons honors absence;unconditional cons + skipping producer = reversed defect;stale read = desync.
**EVIDENCE:** fallback effects
**RED FLAG:** fake placeholder
**REFS:** R-21;R-33

### Rule 71 / R-71 [P0] - Check fallible decode signal

**TRIGGER:** decode/parse/read signals fail.
**MUST:** 1. Every changed-block decode checks fail signal;discarded = finding. 2. Output safe-init pre-call;uninitialized local = defect regardless input. 3. fail stops consumption;no partial-state use;no stream/loop corruption. 4. Same check on same-pattern sibling decode sites in file, incl. out-of-scope.
**EVIDENCE:** decode fail list
**RED FLAG:** ignored decode fail
**REFS:** R-26;R-80

### Rule 72 / R-72 [P1] - Envelope identity

**TRIGGER:** positional/indexed identity + payload self-describing
**MUST:** 1. Per stateful effect: keying identity + survival across missing/skipped/synthesized entries. 2. Envelope identity for placement/effects;payload fields data only never keys. 3. Optional entries: re-verify payload-keyed cons;re-key any.
**EVIDENCE:** entry identity
**RED FLAG:** payload-keyed effect
**REFS:** R-26;R-70

### Rule 73 / R-73 [P1] - Exemplar citation sweep

**TRIGGER:** defect fixed at one site with fallible
**MUST:** 1. Search accessor/pattern name + idiom across module + all includers;remaining uses w/ read-evidence verdicts;include aliases/wrappers/helpers/overloads. 2. Same-pattern sibling fns in scope despite task-named file;same op/input/unchecked access = same finding. 3. Audited != cited;unread citation != coverage. 4. Re-run at gate;report terms + verdict/site.
**EVIDENCE:** exemplar sites
**RED FLAG:** only cited site fixed
**REFS:** R-3;R-23

### Rule 74 / R-74 [P1] - Positional/ordinal agreement

**TRIGGER:** endpoints share positions/ordinals.
**MUST:** 1. Read both endpoints for pair existence;per-side positional/ordinal assumption + def;hardcoded vs derived = finding;include implicit enums/layouts/callback+arg order. 2. One shared ordering def or machine-enforced equivalence check;hand-maintained both prohibited. 3. Shared enum order = wire/storage contract;one-side reorder breaks regardless compile.
**EVIDENCE:** endpoint order
**RED FLAG:** opposite orders
**REFS:** R-21;R-115

### Rule 75 / R-75 [P1] - Refusal satisfies consumer

**TRIGGER:** refusal/guard/early return/declined op/partial-ending
**MUST:** 1. All early-ending branches. 2. Per branch: cons artifact + read cons for absent/unchanged/partial. 3. Unconditional cons: valid artifact or relocate;partial = defect. 4. Fallback accepted, non-colliding domain value. 5. Refusal channel distinguishable from success, never presented success. 6. Record cond/post-state/contract/signal;unrecorded = unverified. 7. Mirror success init/release/commit/publish or justify asymmetry. 8. External cons: documented contract;gap + compatibility.
**EVIDENCE:** branch contract
**RED FLAG:** consumer gets partial
**REFS:** R-70;R-98.9

### Rule 76 / R-76 [P1] - Guard dominates reads

**TRIGGER:** guard/val on value + reads.
**MUST:** 1. Name value + every reader/deriver/formatter/storer. 2. fail branch dominates all: no fail-path stmt reads it;sanitization equally dominates;substitute satisfies cons contract. 3. First read/derivation in program order every reaching path incl. construction;val before it or first reader validates. 4. First read in uncontrolled callee: val above callee + no unvalidated path. 5. Wrapper/view/proxy/handle construction = read, guarded. 6. Re-run on new reader. 7. Relied-on elsewhere: name/location/dominating path.
**EVIDENCE:** reader map
**RED FLAG:** guard after read
**REFS:** R-75;R-81

### Rule 77 / R-77 [P0] - Membership test live base

**TRIGGER:** value names/reaches region element: ref/handle/table
**MUST:** 1. Test exact prop, never proxy. 2. bounds from canonical source at val: live base+extent, not cached;relocation/resize/free -> membership void, re-establish;non-relocatability read from code;unestablishable -> revalidate pre-access. 3. Wrap-safe: val operand sign+magnitude first;intermediates in range;state form + non-wrap proof + concrete invalid value weaker test accepts;compatible types/widths/signedness. 4. External/fn values unvalidated until membership proven;val before first read/write. 5. Platform min plausible address/size = first check. 6. Same-shaped regions distinct;reuse only after re-derivation.
**EVIDENCE:** base+extent proof
**RED FLAG:** proxy membership
**REFS:** R-82;R-26

### Rule 78 / R-78 [P1] - Predicates side-effect free

**TRIGGER:** predicate/guard/precondition/validity/admission check
**MUST:** 1. List side effects: state mutation;lifecycle change;I/O;work submission;observable allocation;allocating log;re-entrant call. 2. No live-path side effect unless idempotent/bounded/provably non-reentering;corrective action at caller/named recovery/init/teardown;predicate reports verdict only. 3. Bounded reporting: fixed/rate-limited signal;no unbounded emission/allocation. 4. Expensive: state frequency + acceptable cost. 5. Re-run per new caller. 6. State every reaching path + frequency;one-site audit unverified for others.
**EVIDENCE:** side-effect list
**RED FLAG:** acting predicate
**REFS:** R-37;R-65

### Rule 79 / R-79 [P1] - Signal each reason

**TRIGGER:** multi-reason check;behav claim in
**MUST:** 1. Per reason: observable signal + observation point;missing signal justified in writing w/ control or given one. 2. One-reason signal never covers whole check;name reason. 3. Claim names enforcing path + covers stated domain;less -> narrow + record;narrowed never supports broader claim. 4. Inferred ordering/environment/runtime claim labelled inferred or omitted;contradicted by same-region flow = defect. 5. Quantified claims checked over full domain incl. unconsidered branches.
**EVIDENCE:** per-reason signal
**RED FLAG:** partial signal
**REFS:** R-34;R-19

### Rule 80 / R-80 [P1] - Sweep by primitive op

**TRIGGER:** hunting defect class or propagating protection for op.
**MUST:** 1. Primitive op stated without fn/type/library name, before search terms. 2. Every expression variant: wrapper/inline/sibling implementations/generated+external code/operand-assembling callers. 3. Terms from primitive form, not wrapper;record terms. 4. Per site: verdict w/ read evidence + explicit unfound per variant;unread citation != coverage. 5. Repeat on new variant/caller.
**EVIDENCE:** primitive sweep
**RED FLAG:** wrapper-only sweep
**REFS:** R-73;R-23

### Rule 81 / R-81 [P1] - Establish callee precondition

**TRIGGER:** call to callee doing internal computed access.
**MUST:** 1. Read callee/spec for internal computed access depending on inputs;never infer from call site/name/ubiquity. 2. Establish precondition pre-call: membership/range vs same base+extent/non-degenerate length/non-zero divisor/valid stride/init state/held lock/required mode. 3. Wrapper/relay/adapter absence check/default != precondition for performed access. 4. Unestablishable: don't call or replace with establishable op;post-call val cannot substitute. 5. Fallback not passed where it violates preconditions. 6. Callee internal val: name + position vs access every path;after-access/partial val establishes nothing;age/use proves nothing.
**EVIDENCE:** callee precondition
**RED FLAG:** post-hoc validation
**REFS:** R-76;R-77

### Rule 82 / R-82 [P1] - Shared bounds named

**TRIGGER:** shared bound/limit/stride/threshold referenced by
**MUST:** 1. Domain-specific unique name;shared wording -> distinguishing qualifier on both. 2. Form usable every referencing ctx, no separate def/external linkage/init-order dependency;several qualify -> fewest dependencies + state choice. 3. Convert every same-bound literal to ref constant same change;list converted. 4. Derived value names derivation at site, not second literal. 5. Different regions same indexed type: bounds/validity tests distinct/domain-named;reuse = defect even if numbers coincide. 6. No universal form: state that, name unreferencing contexts, record open residual + control;silence = defect.
**EVIDENCE:** bound declaration
**RED FLAG:** duplicate literal
**REFS:** R-77;R-15

### Rule 83 / R-83 [P1] - Own-guard audit

**TRIGGER:** change adds/removes/widens/relocates any
**MUST:** 1. Before completion write nine answers per guard/refusal/predicate/bounds test/fallback, naming code element + read;quoting rule != answer;removed/widened/relocated guard same audit + former protection accounted. 2. Q1 protected op/value/region primitively? 3. Q2 cons contract on refusal path? 4. Q3 fail branch dominates all reads incl. ctors/factories/wrappers/callees? 5. Q4 tested prop = access-required prop;arithmetic overflow-safe/operand-compatible? 6. Q5 side-effect-free at path frequency every call site? 7. Q6 signals every reason;claims name enforcing path/domain? 8. Q7 op swept by mechanism codebase-wide? 9. Q8 protected call precondition pre-established? 10. Q9 bound domain-named/required form/no literals?
**EVIDENCE:** nine answers
**RED FLAG:** unwritten guard audit
**REFS:** R-75;R-76

### Rule 84 / R-84 [P1] - Prior art before naming

**TRIGGER:** new named artifact -
**MUST:** 1. Search meaning + identifier incl. spellings/synonyms/aliases across edited unit/module/headers/utilities. 2. Canonical exists: use it;local re-declaration only if unreachable for stated read-verified reason;local = semantic mirror + note naming canonical/reason;different semantics = fork. 3. Prior local mirror: don't create second;reuse/reconcile same change. 4. New predicate/validator/test matches or strengthens existing, never weakens;intentional strictness difference = reported correction w/ reason;never silent. 5. Completion report names search + canonical or states none. 6. No exemption via task size/triviality/pre-existing;one-line same module.
**EVIDENCE:** prior-art search
**RED FLAG:** blind adoption
**REFS:** R-3;R-22

### Rule 85 / R-85 [P0] - Validate required property

**TRIGGER:** every value gating access -
**MUST:** 1. Required prop in access terms val directly;non-null != membership;above-floor != in-range;one-disallowed != containment;non-zero != valid. 2. Wrap-safe vs live bounds: val operands before combining;no overflow/wrap;data-derived bound independently capped. 3. Every element access every path preceded by in-range determination;ctx != check. 4. Re-acquired/re-derived/re-selected unvalidated again: revalidate before next use every path incl. retry/fallback/recovery. 5. Unestablishable at use: restructure or refuse. 6. No exemption via origin/guard strength/prior use;guard not asserting required prop = finding even if never failed.
**EVIDENCE:** property match
**RED FLAG:** proxy guard
**REFS:** R-77

### Rule 86 / R-86 [P1] - Sweep defect class in unit

**TRIGGER:** fix/new guard lands;same class may exist in edited
**MUST:** 1. Class expressions in edited unit: sibling accesses/reselection/reset/resubmission/re-fetch after fallback/same-form arithmetic/messages on fixed cond. 2. Per-site min verdict: first accesses range-determined pre-read;re-acquisition revalidates;same-shape arithmetic safe full domain incl. extremes/negatives;messages truthful + per-state signalled. 3. Verdict fixed/already safe/explicit out-of-scope w/ reason;silence = omission. 4. Uncloseable: open sites = report findings w/ constraint + read-verified control;recorded-but-unsurfaced = open defect. 5. No exemption via small unit/one-line/pre-existing sibling;covers beside-code too.
**EVIDENCE:** unit sweep
**RED FLAG:** partial module fix
**REFS:** R-85;R-92

### Rule 87 / R-87 [P1] - Enumerate operations

**TRIGGER:** op may appear direct/indirect/callback/inlined
**MUST:** 1. Define op primitively;enumerate occurrences by content in every form, not first-seen names. 2. Symbol search = start only;every load-bearing claim verified by content scan across affected units. Compiled/bundled: built artifact authoritative;intercepting uncompiled target -> byte listing authoritative. 3. Forms + per-form result: direct/indirect/inlined or duplicated/generated/independently implemented equivalents;"all cons" w/o member list + form stmt = void. 4. Re-run after inserting/replacing/intercepting op/callers. 5. Partly unsearchable: attempt all means;state gap, narrow claim, name gap-closer. 6. No exemption via peripheral op/many hits/edit-vs-addition.
**EVIDENCE:** operation enum
**RED FLAG:** symbol-only search
**REFS:** R-80;R-81

### Rule 88 / R-88 [P1] - Interposition contract

**TRIGGER:** change replaces/wraps/intercepts/substitutes what
**MUST:** 1. Classify every cons by reading: read-only vs mutating/absence-tolerant vs unconditional/identity-sensitive vs value-only/side-effect-observing;fail-capable -> dependency on fail-signalling. 2. Interposition satisfies strongest contract across reachable cons;per-cons defect: substitute to mutating cons/absence to unconditional dereferencer/value-only where identity observed. 3. Incompatible semantics: differentiate explicitly - pres original for sensitive cons while repairing others - never one behav accepting deviations. 4. "Current data harmless" prohibited;deviations = defects to eliminate;impossible -> contract change requiring explicit approval before ship;documenting != fixing. 5. Healthy inputs: original semantics exact;residual differences enumerated per cons. 6. Absent-possible + unconditional dereferencer: never absence - valid substitute or decline for path. 7. No exemption via few/internal/believed-tolerant cons;tolerance read per cons.
**EVIDENCE:** layer contract
**RED FLAG:** outer breaks inner
**REFS:** R-15;R-75

### Rule 89 / R-89 [P1] - Composition layering

**TRIGGER:** interposition at >1 layer same op chain.
**MUST:** 1. Chain + interposed layers before writing; layer each cons reaches + owns each repair;pre-existing interpositions/controls = layers too, in accounting/coverage. 2. Exactly one layer repairs each semantic change;two layers same substitution/normalization = defect. 3. Re-derive per-layer reachability after: now-unreachable bodies/paths not reaching inner interception/handled twice;coverage vs post-change graph;dead site counted protected = overclaim. 4. cons bypassing outer layer enumerated separately. 5. Report states layer diagram: layer/interception/repair owner/cons per layer. 6. No exemption via files/modules/ownership bounds;diagram covers every layer.
**EVIDENCE:** layer order
**RED FLAG:** composition hides defect
**REFS:** R-87;R-67

### Rule 90 / R-90 [P1] - Enumerations have anchors

**TRIGGER:** claim about set - "all cons"/"N sites"/"every caller".
**MUST:** 1. Per set: members w/ unique machine-verifiable anchors, defining membership prop, producing query;list+prop together. 2. Similar-name/adjacent-role/equal-size sets: disambiguate by content;equal size never proves identity. 3. Labels = verified names;approximate descriptor prohibited;unverifiable -> anchor without invented label. 4. Impact/coverage per anchored member;aggregate w/o per-member verdicts = void. 5. Later anchor wrong/missing/superseded: derived claims invalidated + re-derived. 6. No exemption via set small/familiar.
**EVIDENCE:** anchor table
**RED FLAG:** unverifiable list
**REFS:** R-0.57;R-0.59

### Rule 91 / R-91 [P1] - Change set full tree

**TRIGGER:** instruction to
**MUST:** 1. Enumerate every modified + untracked VCS artifact, categorized source/config/generated/build-deploy w/ timestamps;VCS-ignored build/deploy outputs enumerated separately;source-only incomplete. 2. Build implications: outputs embedding changed source/regeneration/deployment targets;output older than embedded source = finding;newer = includes change. 3. Built-artifact presence/absence/recency = primary change-state evidence;state inference explicitly. 4. Unestablishable provenance: say so;assumed prohibited. 5. Re-check: re-enumerate, not old list. 6. No exemption via source-only appearance;"nothing else changed" from enumeration, not diff size.
**EVIDENCE:** full-tree set
**RED FLAG:** diff-only scope
**REFS:** R-41;R-13

### Rule 92 / R-92 [P1] - Repair paths truthful

**TRIGGER:** automatic repair -
**MUST:** 1. Every distinct broken state gets own label;different causes never merged even on shared path. 2. Signal records broken-state + substitute identities locating source data from field reports. 3. Message fires only when repair happened + reports actually-changed values;unconditional on possibly-unrepaired = false record. 4. Bounded repetition + guaranteed coverage: first occurrence each distinct state always emitted;repetition limited per state;suppressing first/narrowing taxonomy = defect. 5. Logging call matches existing call-site convention verified pre-add. 6. Hot-path repairs satisfy 1-4;bounded repetition not observability. 7. No exemption via cosmetic/rare repair.
**EVIDENCE:** repair states
**RED FLAG:** silent repair
**REFS:** R-79

### Rule 93 / R-93 [P1] - Prose claims are claims

**TRIGGER:** sentence in comment/report/delivery message asserting
**MUST:** 1. Coverage/count/impact backed by same-task anchored enumeration or omitted;unciteable not written. 2. Comments state invariants future change could break;not speculative lists/fix histories/narratives. 3. Later contradicting evidence: correction part completion, not deferred. 4. Delivery messages mark verified/inferred/open such;inference fact = defect. 5. behav claim names enforcing path;unread path -> unverified/removed. 6. No exemption via "just comment"/internal-only;every claim channel.
**EVIDENCE:** claim backing
**RED FLAG:** prose-only proof
**REFS:** R-90;R-79

### Rule 94 / R-94 [P1] - Repair terminates

**TRIGGER:** repair - substitution/fallback/clamp/skip/degraded
**MUST:** 1. Trace repaired artifact through every reachable cons's complete use: every read/derivation/comparison/indexing/side effect on artifact + referenced data onward through receivers;verified only when hazard cannot reach failing step anywhere. 2. Coverage = cons-by-state matrix per cell: reachable cons + hazard state -> served artifact + trace verdict;cell verified only if hazard cannot reach failing step;observed-state/one-cons leaves other cells unverified;unverified cells = named report findings, never blanks. 3. No valid substitute: pres original output - never fail mode original could not produce;new fail mode = defect;pres-fail = unverified finding;"nothing valid" proven by substitute search. 4. Minimization != termination: reducing probability/size/blast radius fails;eliminate every cell or state remaining unverified findings w/ constraint + read control. 5. Re-run when repair/cons/state set changes;matrix re-derived. 6. @@ALL-SCOPE every substitution/fallback/clamp/skip/degraded path. 7. No exemption via cosmetic/rare/valid-looking/believed-tolerant;tolerance per cell by trace.
**EVIDENCE:** termination proof
**RED FLAG:** repair spins
**REFS:** R-15;R-75

### Rule 95 / R-95 [P1] - Referenced code audited

**TRIGGER:** existing impl referenced model or adopted by prior-art
**MUST:** 1. ref = intent pointer not validity;verify by reading code, never reputation/age: val strength/arithmetic domains/fail-absence semantics/effect direction/signal truthfulness. 2. Correct deficiency same change, never inherit: new use strengthens/corrects/replaces + fix ref itself wherever same req governs. 3. Precedent never evidence: not cited justification;sufficiency shown by asserted prop + admitted values against actual use. 4. Convention vs semantics: struct/naming/placement conventions required;semantic props only where already satisfying new use;conflict -> required prop wins + divergence reason. 5. Re-audit every new use/ref change;prior clean verdict doesn't transfer. 6. @@ALL-SCOPE referenced/adopted/mirrored/inherited. 7. No exemption via pointer/age/ubiquity/previously accepted/believed correct.
**EVIDENCE:** referenced code read
**RED FLAG:** trusted reference
**REFS:** R-15;R-84

### Rule 96 / R-96 [P1] - Disk source sole truth

**TRIGGER:** behav/threshold/constant/version/mechanism/enum/protoco
**MUST:** 1. Docs/README/comments/prompts = unverified, zero weight;inspect active disk source/scripts/schemas first. 2. Compute enums/constants from def block, base offset through all members/macros/conditionals;N contiguous entries fix max bound alone;docs/tickets claiming higher threshold = breach. 3. Three-point audit: P1 concrete logic in active source;P2 wired into dispatch/routing/handler map for target id;P3 enabled in runtime config + active build/exec, no disabling switch/inert flag;included/evaluated not orphaned/legacy;dormant stated dormant. 4. Config = desired input;trace key ingest/parse/val/assign to active var;unparsed/deprecated = zero effect. 5. Live source beats docs;report divergence/overclaim/drift;never warp behav to prose. 6. Pre-plan/pre-author verify foundational dependencies in source. 7. R-143: non-executed step -> source hypothesis, artifact evidence. R-160: external contract primary;disagreement -> contract governs + reported;unobtainable -> state absence + failed attempts;quote clause. 8. @@ALL-SCOPE;binds investigation/review/bug hunt/design/planning/coding. @@NO-EXEMPT. 9. Tier1 canonical source/headers/schemas/normative specs/errata/controlled primary measurements vs neutral baselines;Tier2 micro-benchmarks/proxy metrics vs degraded comparators;Tier3 secondary prose/summaries/blogs/snippets/forum = zero authority unless primary data/comparator/regime verified. Ranking/plausibility/prompt framing never elevates Tier2/3;conflict -> Tier1 + divergence. Joint R-31/A-090.
**EVIDENCE:** disk source proof
**RED FLAG:** docs override code
**REFS:** R-143;R-160

### Rule 97 / R-97 [P0] - End-to-end chain

**TRIGGER:** analyzing/modifying/relying on defensive gate/rate
**MUST:** 1. Full handler + caller-to-callee trace from root ingestion bound to terminal exit;isolated snippet/ctor/helper/guard cannot establish correctness/security/behav;effect determined by topological position. 2. Audit prior early returns/rejections/error branches + nested subroutines;earlier rejection/val/duplicate-id/format filter terminating before target? Free-Rejection/Uncharged-Bypass: limiter/quota/throttle downstream recording-free rejection lets rejected inputs evade charging/ban -> zero-cost spam/DoS;inspect helpers/macros for returns/throws/drops bypassing accounting. 3. Ordering/resource asymmetry: rate/admission/length checks before decompression/parse/allocation/DB/crypto;rejection strictly cheaper than rejected request;no allocation/counter/slot/resource binding before all validations pass unless all-or-nothing rollback on every fail exit;refusal releases partial state/bufs/pending jobs. 4. Limiter key: client-controlled/randomizable key lets bucket rotation;shared key allows collateral quota DoS;key authenticated/spoof-resistant/scoped to fail domain. 5. All sibling ingestion routes traced;one-route verification missing sibling bypass = security fail. 6. Downstream dispatch/gates: cons reached in all valid states;buffering/async handoffs/interceptors/worker queues/timeouts introduce no stalls/silent drops/unhandled fails. 7. @@ALL-SCOPE any language. 8. No exemption via constructor config/obvious name/self-contained impl.
**EVIDENCE:** full call chain
**RED FLAG:** helper-only proof
**REFS:** R-1;R-2

### Rule 98 / R-98 [P0] - Fallible-op census

**TRIGGER:** any edit/review/audit unit, with or without defect
**MUST:** **98.1 Census:** before completion enumerate every fallible unit op in visible response. Ordered site list, source order, line span, method named;count/category != census. One verdict/site: handled = reaches demonstrable handler/retried per stated cond/observed outcome;exempt = contract can't fail or unreachable from all entries;open = unexamined/no handled outcome. Required even for single-defect tasks;finding never enumerates unit. No-fail routine not entry unless performing class primitive;fail swallowed one frame down = same defect one down.
**98.2 Class by mechanism:** pair before search. Class by op not symptom: same discarded fail = one class across termination/wrong output/leak/silent success. Search expression forms workspace-wide;record terms;unread citation != coverage (R-73);duplicated/vendored/generated/sibling copies in scope.
**98.3 pres value:** per assignment into live var: contract says input pres or replaced on fail;unknown -> pres. pres: separate result, retain original till success, report fail;out-params same (A-060). Record class one line;classification sets check shape;unclassified = unverified. R-2 reads contract;this classifies.
**98.4 Partial composite:** incremental composite failing partway remains valid/usable;discard before cons or prove completeness first;state + enforcing stmt;partial-as-data unreported downstream.
**98.5 Absence != empty:** absence may use default-looking value;usable appearance != presence;establish presence before first read/deref/forward/store incl. construction/adaptation/diagnostics;record stmt per acquisition.
**98.6 Behavioural > minimality:** behavioural = value/branch/ordering/error/lifetime/run timing;presentation = whitespace/naming/comments/layout. In-unit in-class closure = behavioural, in scope, not churn;minimality/scope rules govern presentation only;file/topic/order scope still binds;ambiguity -> behavioural.
**98.7 Silent degradation:** exec-terminating discarded fail no more defective than well-formed incomplete/missing/substituted result;state observer-visible effect per open site;fix correctness defect (R-0.56 Add item 3), not deferred.
**98.8 Closure:** valid only if 98.1 census written/all verdicts/open fixed or reported w/ constraint + control (R-15);name scope;narrow scope says class unswept beyond;count/category/unit-read assurance supports only named sites.
**98.9 Post-exit cons:** adding/moving/widening early exit or removing/reordering/conditionalizing dependent write -> enumerate cons observing post-exit state by search (R-4 Add): cleanup/teardown/finaliser/retry/re-init/caller. Any cons reading later-written state in scope;confirm each consumed member/handle/struct defined on path;tolerance != proof. Releasing acquisitions doesn't discharge;later-written state may unassigned. init cleanup depends on contract: defined at declaration/every path before cons, before exit added. Comments/docs no remedy.
**98.10 Verification aim:** valid only if names change-created/left-reachable fail mode + shows addressed. Derive from every altered value write/branch/ordering/lifetime/work-run point;address every reachable mode;exclusions code-argued;convenient-only = void. Added/moved exit: fail mode = post-exit exec;pre-exit evidence tests other prop. Added acquisition: fail mode = acquisition fail, not value shape. True-but-unviolatable prop != verification.
**98.11 Exit set + declaration:** trigger 98.9 set + newly reachable existing exit via conditionalization;one-guard edits and no-change reviews. One-sentence invariant over every exit for post-exit state: members unset/valid resource, counts in range, registrations released, bufs empty;name operated-on/passed/published state;no member named != invariant;single-exit includes error/fault/propagation exits;no cons -> state absence. Per member declaration verdict: defined at declaration or not;if not, observed pre-assignment value = construction/language value;defect exactly when chosen by no construction/init stage;unavailable declaration state that, treat unsupplied;"no declaration value" != verdict;remedy A-070. 98.9 trace from every exit w/ concrete member values per cons;untraced = named open finding;written values = artefact. Guard fail branch ending block/skipping/propagating creates exit;its own audit (R-76/A-074/R-83) scoped to guarded value only, proves nothing about other members;verified-guard report can hide defect. Finding = correctness defect: unreliable member alters cons value -> behavioural, fixed per R-0.56 Add item 3.
**EVIDENCE:** 98.1 census
**RED FLAG:** unswept fallible op
**REFS:** R-73;R-86
