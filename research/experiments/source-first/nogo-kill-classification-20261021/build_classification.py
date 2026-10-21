#!/usr/bin/env python3
"""Render an explicitly scoped inventory; no mathematical decisions are automated."""
from pathlib import Path
import json, collections, re
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
LIVE=ROOT/'research/experiments/source-first/idea-reservoir-rescreen-20261021/result.md'
ARCH=ROOT/'research/experiments/source-first/archived-idea-banks-rescreen-20261021'
NC='NOT COVERED'; AD='ALREADY DEAD'
def read_source(path):
    frozen=OUT/'inputs'/path.relative_to(ROOT)
    return frozen.read_text() if frozen.exists() else path.read_text()
rows=[]
def add(id, item, source, cls, clause, reason, members=None, **kw):
    rows.append(dict(id=id,item=item,source=source,classification=cls,criterion_clause=clause,
                     reason=reason,members=members or [id],realizing_family=None,
                     independent_section5_reason='None certified at the stated scope.',
                     status='VERIFIED source/scope audit; missing mathematical producers remain HYPOTHESIS',**kw))
# Fixed criterion clauses, used literally.
clauses={
 'A':'ALREADY DEAD: recorded refutation/parking; no new section-5 kill claimed.',
 'X':'NOT COVERED: exact global J, exact polynomial membership/mate, or an exact identity/germ is retained.',
 'D':'NOT COVERED: an actual polynomial degree, degree bound or termination datum is retained.',
 'I':'NOT COVERED: target-infinity or complete compactification/end data are retained.',
 'C':'NOT COVERED: several places, branches, endpoints or covering maps are coupled beyond the certified section-5 packet.',
 'N':'NOT COVERED: detector/control/methodology, with no finite affine-prime contradiction proposed.',
}
plan=[
('Stafford certificates as surjectivity producer',AD,'A','Automatic inside every Keller image; prior refutation at GS:13-22.'),
('Cyclicity of the vacuum defect',AD,'A','Cyclic for every mu; prior refutation at GS:24-27.'),
('Fixed-anchor cancellation compatibility',AD,'A','Parked: no cancellation parameter in a mixed frame; GS:59-63, pole-ratio test.'),
('Polar identity plus nonsingularity',AD,'A','Prior degree-eight exact-polar control; section 5 does not certify its exact polar ideal.'),
('Second grading on polar quotient',AD,'A','Prior genuine-automorphism failure of ideal preservation; L31.'),
('Unsigned off-fibre critical budget',AD,'A','Prior non-Keller refutation cited in PLAN:67; this is not finite affine-prime data.'),
('Positive Hamiltonian degree removes poles',AD,'A','Prior exact negative-sum resonant pole; PLAN:68.'),
('Degree-frontier casework beyond 125',AD,'A','Explicitly parked as finite-only; degree dependence is excluded from the kill criterion.'),
('Gaussian/frame/Rees shortcuts',AD,'A','Explicit parking at E:14-20,33-48; global domains and exact frames are not finite affine jets.'),
('Reservoirs: aggregate zero-admission report',NC,'N','Index to the 36 live and 47 archived groups below, not an additional proposed contradiction.'),
]
# PLAN currently has ten bridge rows (lines 62--71), not eleven.
for n,(item,cls,c,r) in enumerate(plan,1): add(f'P{n:02}',item,f'PLAN.md:{61+n}',cls,c,r)
# Exactly the 36 formulations printed in the live screen; do not split its namespaces silently.
live_specs=[
(NC,'X','Exact literal-ring monicity/descent is retained, not just its finite boundary truncation.'),
(NC,'X','Exact bracket-one pair in the surface ring and decoded plane source; no section-5 map is such a pair.'),
(NC,'X','Exact rational mate regular near the ENTIRE boundary; exact-germ premise excluded by the criterion.'),
(NC,'X','An actual trace map/kernel and exact regularity class are sought, not finite jets alone.'),
(NC,'C','Actual based words and a source-global sign require a common cover/frame, not one local control.'),
(AD,'A','Recorded K5 parking for the absent labelled boundary/cocycle; no independent section-5 gluing control.'),
(NC,'X','A globally bounded polarized solution or exact affine-fibre symmetry is additional global input.'),
(AD,'A','U:items 1-2, section 2 already reject the completeness/univalence restatement.'),
(AD,'A','U:item 3 already parks the inequality; RK satisfies it without polynomial extension.'),
(AD,'A','U:item 9 explicitly parks this global symplectic sieve; section 5 carries no required Lagrangian data.'),
(NC,'N','RK is deliberately a control factory, not a proposed finite-boundary contradiction.'),
(AD,'A','U:items 6-7 proves the displayed periods/exactness automatic; not a new section-5 kill.'),
(AD,'A','H fixed-monic-frame automorphism control already refutes the universal drift repair.'),
(NC,'I','Complete Q-ramification and height lattice, including fibre/infinity corrections, are retained.'),
(NC,'C','Exact pair action compares BOTH endpoints and their complete divisors, including infinity.'),
(AD,'A','Recorded K5 compactness parking; E:19 concerns uniform tails, not local affine missing-prime data.'),
(AD,'A','Recorded C3 countercontrol refutes only the dimension-uniform connection-extension weakening.'),
(AD,'A','E:39-48 already refutes a first nonzero exact Rees commutator/torsion producer.'),
(AD,'A','Ordinary coefficient algebra equals S at order zero; the recorded automatic-generation producer fails.'),
(NC,'X','Full iterated cotangent/adjugate cocycle uses the same global polynomial map, not finite rows alone.'),
(NC,'C','Simultaneous trace tower/Koszul complex on the COMPLETE boundary and actual polynomial lifts.'),
(NC,'X','Exact preservation of the actual finite normalization by BOTH polynomial derivations is the target.'),
(AD,'A','Recorded K4 rational commuting-flow resonance failure; it concerns both-pole balances, not section-5 mixed controls.'),
(NC,'D','Original differentiation must terminate at an actual finite polynomial degree; no uniform degree-free finite r is proposed.'),
(NC,'X','Exact monic equation over S or global keyform-denominator syzygy retains source membership.'),
(NC,'X','Full scheme-theoretic polar incidence and affine/projective closures, not finite polar jets.'),
(NC,'X','Joint global gradient ideals, exact integrability and multi-Rees syzygies retain complete polynomial input.'),
(NC,'I','One polynomial primitive on the WHOLE compactification, with every endpoint, is retained.'),
(NC,'C','All actual boundary valuations are simultaneous; per-prime section-5 models cannot be stitched.'),
(NC,'X','All-order symbol ranks and exact multiplication/connection matrices retain source identities and field data.'),
(AD,'A','Recorded automorphism refutation of polar-ideal preservation; section 5 does not add that exact premise.'),
(AD,'A','Recorded exact-polar unit countercontrol; finite polar jets do not reproduce its exact polar quotient.'),
(AD,'A','Recorded exact resonant pole refutes the negative-sum extension; no independent no-go transfer asserted.'),
(AD,'A','GS section 1 already makes certificates and cyclicity automatic inside the image algebra.'),
(AD,'A','GS section 2 already rejects generic avoidance as prescribed residue cancellation.'),
(AD,'A','Updated GS:59-63 explicitly parks the proposed transfer; the earlier live K6 predates this outcome.'),
]
live_lines=[(i,l) for i,l in enumerate(read_source(LIVE).splitlines(),1) if l.startswith('| ') and not l.startswith('| Idea')]
assert len(live_lines)==36
for n,((line,text),(cls,c,r)) in enumerate(zip(live_lines,live_specs),1):
    cells=[v.strip() for v in text.strip('|').split('|')]
    add(f'L{n:02}',cells[0],f'{LIVE.relative_to(ROOT)}:{line}',cls,c,r,original_locator=cells[1])
arch_specs=[
(NC,'C','Reviewed whole-source budgets and complete action restrictions are facts/detectors, not a finite-jet contradiction.'),
(NC,'C','New branch-count/source-capacity rows require the original global point ledger; the LP is only a consumer.'),
(NC,'X','Exact dual polynomial derivations/SECOND gradient completion are explicit premises; finite rows are a weakening.'),
(AD,'A','Recorded K5 parking: lawful mixed descent missing and n-th-root move nonpolynomial; proposed repairs not disproved.'),
(NC,'I','Two source fibrations on ONE completion retain complete intersection/effectivity and infinity data.'),
(NC,'X','Actual trace/dual complexes and exact cross-prime regularity retain exact global coframe and whole boundary.'),
(NC,'X','Actual singular/index-cover descent and exact classification adapters exceed finite generic-prime observations.'),
(AD,'A','Recorded K5 parking: boundary/jet caps unproved; bounded-degree Artin and complexity variants also escape the no-go.'),
(AD,'A','Recorded K5 parking of the absent SAME-action specialization/kernel; no independent family realized in section 5.'),
(NC,'X','Full germs, intrinsic-excess ideals and actual source orbits/retained singleton markings are retained.'),
(AD,'A','Recorded K5 parking of budget shortcuts; complete adjunction, polar/infinity and all loss terms are outside the no-go.'),
(NC,'I','Actual genus/fibre periods/vanishing cycles with every infinity end, not finite generic boundary coefficients.'),
(NC,'X','Exact polynomial counterexample/bracket-one construction requires J=kappa identically.'),
(AD,'A','Recorded K5 dirty-projection/equisingularity failures; complete discriminant and infinity geometry exceed section 5.'),
(NC,'X','Newton nondegeneracy of the actual polynomial faces and lawful source change are exact global hypotheses.'),
(NC,'C','Full-source dossier includes all residue maps, infinity and the SAME global representation; not independent local models.'),
(AD,'A','Recorded K5 common-labelled-boundary/cocycle gap; parking is not impossibility of a new gluing construction.'),
(AD,'A','Recorded K5 common words/connectors/overlap gap; section 5 does not supply the action or shared budgets.'),
(NC,'I','Uniform proper tail flow at target/source infinity requires parameter-dependent tail bounds, not affine D_(K,r).'),
(NC,'I','Effective Nori divisor, intersections and source-conditioned neighbourhood index are global completion input.'),
(AD,'A','Recorded K5 missing actual attaching/slopes/all-cell maps; no section-5 complete filling supplied.'),
(NC,'X','Exact D-module, filtration, pairing or strict infinite chain is retained, not finitely many Hamiltonian iterates.'),
(NC,'D','An integral fixed-degree model and a return certificate to characteristic zero are explicit requirements.'),
(NC,'N','Coverage/control interfaces and already reviewed facts are not finite affine-prime exclusion claims.'),
(AD,'A','Recorded K5 carrier/module confusion at a CLOSED rank-zero point; section 5 does not realize that marked singular-point profile.'),
(AD,'A','Recorded K5 false/unproduced parity, Newton and cyclic-cover premises; no independent matching section-5 profile certified.'),
(AD,'A','Recorded rational both-poles unit-wedge control already refutes the local implication; section-5 mixed values do not match it.'),
(AD,'A','Recorded K5 unsupported deformation/proper-specialization bridge; section 5 supplies no such Keller family.'),
(AD,'A','Recorded K5 unsupported preservation/nilpotence/exactness at a closed point; finite generic approximations do not establish them.'),
(NC,'I','G-I02 explicitly uses the value semigroup at the unique point at INFINITY of M and actual function membership; not affine D_(K,r).'),
(AD,'A','Recorded exact finite-map duality control with nonunit different; no additional section-5 reason needed.'),
(AD,'A','Recorded exact arithmetic refutation: both semigroups contain coprime 6 and 7.'),
(AD,'A','Recorded K5 parking: e=2 reduction depends on failed/unproved semigroup/parity/residue assertions.'),
(AD,'A','Recorded K5 noncyclic singular-branch action/centrality failure; section 5 does not carry the tube representation.'),
(AD,'A','Recorded K5 missing log-etaleness, false monomial/action-linking premises; no section-5 action identification.'),
(AD,'A','Recorded exact torsion connection counterexample; it is a module implication, not finite affine-prime data.'),
(AD,'A','Recorded exact time form has zero residue and pole reduction n; it concerns fibre pole ends, not section-5 finite images.'),
(AD,'A','Recorded K5 distinction between a Jacobian ideal and a differential-operator image; exact polynomial mate remains additional input.'),
(AD,'A','Recorded K5 analytic growth/removability gap for periods on the base; not a finite affine-prime obstruction.'),
(AD,'A','Recorded K5 unidentified modules over DIFFERENT base rings; no common finite section-5 carrier certified.'),
(AD,'A','Recorded K5 zero-writhe/interval inference is false; full braid words are additional global data.'),
(AD,'A','Recorded degree-five abstract action refutes the block implication; no polynomial source claimed for that action.'),
(AD,'A','Recorded matrix [[1,1],[1,2]] refutes bare determinant arithmetic; exact boundary lattice repair remains outside scope.'),
(AD,'A','Recorded K5 failure of the plane-polynomial carrier in the Galois closure.'),
(NC,'X','Exact action on literal target generators and trace-zero transport defect retain actual global target-ring membership.'),
(NC,'C','Complete boundary/residue/degree data constrain PRIME COUNTS together; one-prime section-5 realization does not suffice.'),
(AD,'A','Recorded K5 cofactor-unit inference absent at the exact affine line; section 5 does not certify that full ratio/compactification.'),
]
screen=json.loads(read_source(ARCH/'screen.json'))
assert len(screen['rows'])==len(arch_specs)==47
for n,(old,(cls,c,r)) in enumerate(zip(screen['rows'],arch_specs),1):
    add(old['id'],old['mechanism'],f'{(ARCH/"result.md").relative_to(ROOT)}:{72+n}',cls,c,r,
        members=old['ids'],prior_first_failed_test=old['first_failed_test'],prior_reason=old['reason'])
early=[
('Euler coefficient properness',14,'Automorphism escaping sheets refute the omitted-sheet closure; no-go adds no independent affine-prime reason.'),
('Gaussian moment integrality producer',15,'Detector parked: critical moments of x,y missing; finite Gaussian mass is global, not D_(K,r).'),
('Full-normalizer classes plus moments',16,'Recorded retained-critical-divisor/weight control; exact pointwise Keller repair explicitly remains open.'),
('First derivatives imply second-order domain',17,'Global operator-domain/spectral-gap producer parked; finite local derivatives do not establish its analytic premises.'),
('Dirichlet escape implies finite energy',18,'Parked producer: cT^2 and O(T^2) compatible; fixed-map Keller o(T^2) explicitly NOT refuted.'),
('Uniform unbounded-degree compactness',19,'Recorded lost-tail/automorphism refutation; bounded-degree and fixed-map claims explicitly preserved.'),
('Generic weighted holomorphic density',20,'Recorded four-component-weight control refutes only weaker density hypotheses, not an exact two-output Keller domain theorem.'),
('Completeness/LND of polynomial frames',33,'Recorded inverse-strength reformulation; no new producer. Exact global reconstruction remains valid.'),
('First Rees commutator/torsion producer',39,'Recorded exact zero commutator and thick automorphism torsion; all filtrations are not refuted.'),
]
for n,(item,line,r) in enumerate(early,1): add(f'E{n:02}',item,f'docs/early-rejection-20261005.md:{line}',AD,'A',r)
gs=[
('Stafford image certificates',13,AD,'A','Recorded automatic certificate in every image; no independent section-5 differential-operator claim.'),
('Vacuum-defect cyclicity',24,AD,'A','Recorded cyclicity for all mu; marked multiplicity is different and exact.'),
('Generic scalar selection cancels boundary poles',31,AD,'A','Recorded generic-open versus prescribed-closed cancellation mismatch; multiple divisors also require simultaneous ratios.'),
('Fixed-anchor gluing as an exact-colon technique',45,NC,'X','Exact colon identities with an anchor fixed are NOT finite Laurent observations; no transfer theorem is asserted.'),
('Multi-divisor cancellation compatibility transfer',52,AD,'A','Explicitly parked at GS:59-63 and pole-ratio packet; shared polynomial transformation is beyond one local control.'),
]
for n,(item,line,cls,c,r) in enumerate(gs,1): add(f'GS{n:02}',item,f'docs/generalized-stafford-intake-20261021.md:{line}',cls,c,r)
# Direct provenance of each of the 202 archived formulations, reconstructed from the snapshots.
source_index={}
for n,name in enumerate(['CR','CI','CT','CC','AT','CV','EN']):
    p=ARCH/'inputs'/f'{n:02}-{name}-ideas.md'
    for line,text in enumerate(read_source(p).splitlines(),1):
        match=re.match(r'## ('+name+r'-\d\d) ',text)
        if match: source_index[match[1]]=f'{p.relative_to(ROOT)}:{line}'
p=ARCH/'inputs/07-grok-ideas.md'; group=None
names={'Rank-zero forcing':'R','I=2 global polar descent':'I','Same-tube generation':'S','Mate cokernel':'M','Labelled transport':'T','Coupled word':'C','Universal source incompatibility':'U'}
for line,text in enumerate(read_source(p).splitlines(),1):
    if text.startswith('## '): group=names[text[3:]]
    m=re.match(r'(\d+)\. \*\*',text)
    if group and m: source_index[f'G-{group}{int(m[1]):02}']=f'{p.relative_to(ROOT)}:{line}'
p=ARCH/'inputs/09-unorthodox-ideas.md'
for line,text in enumerate(read_source(p).splitlines(),1):
    m=re.match(r'### BP(21|22)-(\d\d)',text)
    if m: source_index[f'B{m[1]}-{m[2]}']=f'{p.relative_to(ROOT)}:{line}'
    m=re.match(r'\| (U21-\d\d) \|',text)
    if m: source_index[m[1]]=f'{p.relative_to(ROOT)}:{line}'
expanded=[]
for row in rows:
    if row['id'].startswith('S') and row['id'][1:].isdigit():
        for member in row['members']:
            assert member in source_index, member
            expanded.append(dict(row_id=row['id'],member_id=member,source=source_index[member],classification=row['classification'],criterion_clause=row['criterion_clause'],reason=row['reason']))
assert len(expanded)==202 and len({r['member_id'] for r in expanded})==202
assert len(rows)==107
counts=dict(collections.Counter(r['classification'] for r in rows))
counts.update(KILLED=0, CONDITIONAL=0)
archived_member_counts=dict(collections.Counter(r['classification'] for r in expanded))
expanded_counts=dict(collections.Counter(r['classification'] for r in rows if not (r['id'].startswith('S') and r['id'][1:].isdigit())))
for name,count in archived_member_counts.items(): expanded_counts[name]=expanded_counts.get(name,0)+count
expanded_counts.update(KILLED=0, CONDITIONAL=0)
manifest=dict(read_base='51a3e9ba6a17e36e4298e8ab1b5230da1d2fa5c3',status='VERIFIED scope audit; not theorem acceptance',clauses=clauses,rows=rows,archived_formulations=expanded,counts=counts,expanded_counts=expanded_counts,archived_member_counts=archived_member_counts,
    coverage={'PLAN_section3':10,'live_formulations':36,'archived_groups':47,'archived_formulations':202,'early_rejection':9,'Stafford':5},
    consistency_gate={'verdict':'VERIFIED PASS','classification':'NOT COVERED','reviewed_scopes':['nonproper equivalence','nonproper norm budget','target-infinity gap','mixed cofactor row','balanced exclusion','weighted descent sections 3-6']})
(OUT/'classifications.json').write_text(json.dumps(manifest,indent=2)+'\n')
(OUT/'kills.json').write_text(json.dumps(dict(schema_version=1,read_base=manifest['read_base'],status='VERIFIED audit; no section-5 kill certified',KILLED=[r for r in rows if r['classification']=='KILLED'],CONDITIONAL=[r for r in rows if r['classification']=='CONDITIONAL'],non_realizability_lemmas=[],coverage=manifest['coverage'],counts=counts,expanded_counts=expanded_counts,archived_member_counts=archived_member_counts,full_inventory='classifications.json',reason='No unparked full formulation was verified to use ONLY D_(K,r) at the affine profiles covered by section 5.'),indent=2)+'\n')
result=(OUT/'result.md').read_text().split('## Verdict and classification convention')[0].split('## Inventory (in progress)')[0]
result+='''## Verdict and classification convention

VERIFIED audit verdict: **0 KILLED; 0 CONDITIONAL** in the requested inventories, at their full stated scopes. This is a substantive limit of this particular no-go, not a claim that the proposals work. No section-5 member was verified to satisfy every premise of an unparked finite-only contradiction. Inventing weaker finite-only versions of exact/global proposals and killing those would not classify the supplied ideas literally.

VERIFIED scope rule: an initial finite calculation is not the whole proposed argument. In particular exact polynomial termination (L24), exact full polar incidence (L26), full germs (S10), an exact second gradient (S03), all-order symbol equations (L30), a semigroup at infinity of M (S30), and a common boundary/cover (S17) cannot be replaced by a finite generic-affine observation. The section-5 theorem does not certify an arbitrary higher jet, rank-zero CLOSED point, nonlinear image, residue degree, or a prescribed collection of places. Section 4 is conditional on the hypothetical source and refutes none of those arguments.

VERIFIED status semantics: every row below is a checked source/scope comparison, NOT independent mathematical acceptance of the cited source theorem. ALREADY DEAD means the displayed old bridge was explicitly refuted, automatic as a producer, or parked with a recorded obstruction; it does not declare its entire research method impossible. A K6 missing-producer screen alone is not assigned ALREADY DEAD. NOT COVERED means precisely outside this no-go, not viable/admitted. Underlying unproved producer statements remain HYPOTHESIS.

VERIFIED precedence: recorded refutation/parking is reported first as ALREADY DEAD, as requested. For every such row the independent section-5 reason is **none certified**: the cited old reason is sufficient, and no matching whole section-5 object with its full extra premises is exhibited here. Detector/methodology rows with no contradiction are NOT COVERED. The table has 107 inventory rows; archived groups explicitly expand to all 202 source IDs in classifications.json with direct snapshot/line provenance. The 36 live rows retain the earlier screen's grouped-formulation convention. Overlapping inventory occurrences are counted separately, not advertised as distinct mathematical ideas.

VERIFIED source key: L = research/experiments/source-first/idea-reservoir-rescreen-20261021/result.md; A = research/experiments/source-first/archived-idea-banks-rescreen-20261021/result.md; E = docs/early-rejection-20261005.md; GS = docs/generalized-stafford-intake-20261021.md; U = research/coord-20260922/unconventional/ideas.md; H = docs/height-action-ideas-20261004.md. A's preserved inputs/ texts were read for all seven BP23 banks, all 84 external proposals and all 19 ledger/15 U21 index entries. U21 scope is the supplied index formulation, not an unrequested absent predecessor. Table sources are repository-relative; classifications.json additionally resolves every archived member to its actual inputs/ line. No new external literature or service was used.

VERIFIED exact criterion clauses used below: **A** recorded already-dead bridge; **X** exact global identity/membership/mate/germ; **D** degree or terminating-polynomial data; **I** infinity/full completion/end data; **C** joint places/branches/cover maps; **N** no finite-boundary contradiction (detector/control/methodology). X,D,I,C are each explicit NOT COVERED clauses in the fixed criterion. All realizing-member cells are empty because there are no KILLED rows.

## One inventory table

| Item id and formulation | Source | Class | Exact criterion clause | Section-5 member | One-line reason |
|---|---|---|---|---|---|
'''
def short(source):
    for path,alias in [(str(LIVE.relative_to(ROOT)),'L'),(str((ARCH/'result.md').relative_to(ROOT)),'A'),('docs/early-rejection-20261005.md','E'),('docs/generalized-stafford-intake-20261021.md','GS')]:
        source=source.replace(path,alias)
    return source
for r in rows:
    members=(' ['+', '.join(r['members'])+']') if r['id'].startswith('S') and r['id'][1:].isdigit() else ''
    result+=f"| {r['id']} {r['item']}{members} | {short(r['source'])} | {r['classification']} | {r['criterion_clause']}: {clauses[r['criterion_clause']]} | — | {r['reason']} |\n"
result+='\n## Counts and the open-lemma list\n\n'
result+='VERIFIED inventory counts: '+', '.join(f'{k} = {v}' for k,v in counts.items())+'. Coverage: 10 PLAN bridge rows, 36 live formulations, 47 archived groups (202 individual formulations), 9 early-rejection entries (7 packet rows plus frame-completeness and Rees bridges), 5 Stafford entries (including the exact technique separately from its parked transfer). This is 107 table rows, or 262 occurrences after expanding the archived groups: ALREADY DEAD 170, NOT COVERED 92, KILLED 0, CONDITIONAL 0. Within the 202 archived formulations alone the counts are ALREADY DEAD 131 and NOT COVERED 71. The six reviewed consistency scopes are additional NOT COVERED checks, not new idea occurrences.\n\n'
result+='VERIFIED deduplicated CONDITIONAL non-realizability lemmas: **empty**. No supplied unparked full formulation was established to be finite-only at an unrealized profile. In particular S30 is not placed here merely because it says semigroup: its stated semigroup concerns infinity of the missing curve and actual meromorphic source membership. S03 is not placed here merely because its first test computes principal parts: it explicitly retains both exact polynomial derivations. There is no justification for manufacturing a general all-profile non-realizability programme from an empty conditional list.\n\n'
result+='''## Reproducibility correction

VERIFIED execution event: the first checker stopped at check.py:44 when the PLAN.md hash changed concurrently. The original read base remains 51a3e9ba6a17e36e4298e8ab1b5230da1d2fa5c3; observed later HEAD was a21b751e07bf16ae20e39428af88e90fa0a2e4b3. Git diff locates the change at PLAN.md:163 (a new strategy paragraph/table after the assigned sections). Sections 2-4 and their classification did not change. The original PLAN bytes were recovered by read-only git show at the read base, verified against the initial SHA256, and saved under owned inputs/. Every audit input is now locally snapshotted and hash-checked, so replays do not require a stationary controller workspace. This was a source-freezing failure, not a mathematical counterexample or a reason to change the read base. No shared file was changed.

VERIFIED rendering correction: the first rebuild duplicated the report because build_classification.py:193 only recognized the initial in-progress marker (duplicate table headings at result.md:35 and :180). The builder now extracts the fixed consistency prefix using the final verdict heading as well, so regeneration replaces the report body and leaves exactly one inventory table. This formatting failure did not change the machine classifications or mathematical checks.

## Exact calibration and its limits

VERIFIED proof of the calibration's normalization marking (the same section-5 argument, not a new classification theorem): for any constructed pair (g,H_N), R_N is contained in O_v, hence its integral closure A_N in L is contained in O_v because O_v is integrally closed. The center p has residue transcendence degree one since g has transcendental residue z. Finiteness of A_N/R_N and dominance (J has residue 1) give ht(p)=1. The DVR (A_N)_p is dominated by the SAME O_v and has fraction field L; a proper overring of a DVR in its field is the whole field, so the two valuation rings coincide. The negative value of s makes S not contained in this ring, hence the prime is missing. H_N has positive value b=a+(n-1)M and g has residue z, so its image is H_N=0, residue degree one and normal index b. This keeps the actual FULL normalization of each pair; no selected old normalizer is reused. For general coprime M,a the marked binomial-series embedding in section 5 has value group Z and residue C(z); its uniformizer is not silently replaced by s^-1 when M>1.

VERIFIED exact executable scope: check.py rederives the polynomial Jacobian recurrence (5.1), checks representative coprime mixed profiles including unequal signs and index one, checks the balanced closed formula (5.3) and finite original-derivative jets, and rejects a wrong-constant mutation and the uncorrected non-Keller negative control. A rational exact-mate chart has J=1 but Q=1/s is NOT polynomial: it verifies the exact-versus-finite boundary without being treated as a polynomial source. Genuine two-shear polynomial automorphisms calibrate J=1 and all four inverse identities. No automorphism is used to test a premise requiring a missing prime. Empty KILLED/CONDITIONAL lists are intentional: no executable claims to validate a killed row that was never established.

VERIFIED all universal approximation and normalization assertions above follow from the displayed algebra/section-5 proof, not the finite parameter samples. The executable is a regression/calibration and inventory coverage check, not proof of non-realizability, a bound on degree, an independent reconstruction by another reviewer, or theorem promotion.

VERIFIED what was learned: the fixed criterion does not justify any ADDITIONAL kill of the supplied full formulations. Exact/global and already-recorded failure boundaries account for every requested entry, including every archived source ID. Balanced exclusion is consistent with arbitrary finite-order balanced e=1 controls.

VERIFIED what did NOT follow: no new Keller restriction, no all-profile realization theorem, no exclusion of exact-germ/local-global methods, no new admission of a parked route, and no proof of JC2. BEFORE/AFTER: unchanged.

HYPOTHESIS / first unproved mathematical implication left: the SAME global polynomial Keller outputs force an additional relation, beyond finite affine boundary observations, that excludes a stated surviving mixed-sign class. No candidate in this audit supplies that relation. Recommended next step: controller review of this scope classification, especially exact-versus-finite and parked-versus-refuted wording; retain the explicit existing gaps. Reopen a specific bridge only with changed input, rather than launching another jet or profile campaign.
'''
(OUT/'result.md').write_text(result)
print(json.dumps({'rows':len(rows),'expanded_archived':len(expanded),'counts':counts}))
