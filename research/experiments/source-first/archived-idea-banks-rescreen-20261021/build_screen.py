#!/usr/bin/env python3
"""Expand the human screen by source ID; coverage is bookkeeping, not proof."""
from pathlib import Path
import json
import re

HERE=Path(__file__).resolve().parent
sources=json.loads((HERE/'sources.json').read_text())['sources']
entries={}
for index, bank in enumerate(['CR','CI','CT','CC','AT','CV','EN']):
    for lineno,line in enumerate((HERE/sources[index]['snapshot']).read_text().splitlines(),1):
        match=re.match(r'## ('+bank+r'-\d+) ',line)
        if match:
            entries[match[1]]=dict(source=sources[index]['path'],line=lineno)
section=None
names={'Rank-zero forcing':'R','I=2 global polar descent':'I','Same-tube generation':'S',
       'Mate cokernel':'M','Labelled transport':'T','Coupled word':'C','Universal source incompatibility':'U'}
for lineno,line in enumerate((HERE/sources[7]['snapshot']).read_text().splitlines(),1):
    if line.startswith('## '):
        section=names[line[3:]]
    match=re.match(r'(\d+)\. \*\*',line)
    if section and match:
        entries[f'G-{section}{int(match[1]):02}']=dict(source=sources[7]['path'],line=lineno)
for lineno,line in enumerate((HERE/sources[9]['snapshot']).read_text().splitlines(),1):
    match=re.match(r'### BP(2[12])-([0-9]+)\.',line)
    if match:
        entries[f'B{match[1]}-{match[2]}']=dict(source=sources[9]['path'],line=lineno)
    match=re.match(r'\| (U21-\d+) \|',line)
    if match:
        entries[match[1]]=dict(source=sources[9]['path'],line=lineno,scope='index formulation only')

rows=[]
def add(mechanism, spec, test, reason):
    ids=[]
    for block in spec.split():
        bank,numbers=block.split(':')
        for piece in numbers.split(','):
            ends=[int(n) for n in piece.split('-')]
            for n in range(ends[0],ends[-1]+1):
                ids.append(f'{bank}{n:02}' if bank.startswith('G-') else f'{bank}-{n:02}')
    rowid=f'S{len(rows)+1:02}'
    for identifier in ids:
        assert identifier in entries,identifier
        assert 'row' not in entries[identifier],identifier
        entries[identifier]['row']=rowid
    rows.append(dict(id=rowid,mechanism=mechanism,ids=ids,first_failed_test=test,
                     reason=reason,status='VERIFIED screen; unproduced mathematical premise HYPOTHESIS'))

add('Existing budgets, equality routing and coordinate detector',
    'B22:1-3,11 B21:1,3,5', 'K1',
    'Already recorded scoped restrictions/detectors; no new row or block bound. Their existing exclusions stay in BEFORE.')
add('Produce a stronger source-capacity row', 'CR:1 CC:1 CV:3', 'K6',
    'Primal/dual certificates test supplied rows; no actual new branch-count row on the present degree pair. BP23 controls §16.')
add('Use the two polynomial derivations / exact-gradient completion', 'CR:2 AT:2,11 U21:14', 'K6',
    'Most direct full-conjunction proposal, but no coefficient relation beyond determinant and integrability is given; detail A below.')
add('Minimal-coordinate pole/degree descent', 'CR:3 CI:5 CV:2,11 G-M:6 G-U:2,8 U21:9', 'K5',
    'No lawful mixed-sign decreasing move. Extracting an n-th root is not a polynomial automorphism; reviewed descent already stops at mixed signs.')
add('Two source fibrations on one completion', 'CR:4 AT:3', 'K6',
    'No simultaneous intersection/effectivity inequality excluding a residual profile; separate pencils cannot supply their coupling.')
add('Trace complex, duality and cross-prime regularity', 'CR:5 AT:1,6,8,9 B22:4,9 G-R:10 G-M:5,12', 'K6',
    'Still missing an actual map/kernel or source-forced vanishing. Detection and exact mates are already available; SYN F-TRACE/F-MARKED add no producer.')
add('Singular normalizer and classification adapters', 'CR:6 CV:1,7 EN:7,9 G-R:7', 'K6',
    'Index-cover descent and exact classification hypotheses remain missing for these consumers; repaired A1 entrance is already banked. BP23 controls §§1,12,13.')
add('Finiteness from bounded boundary labels/data', 'CR:7 CI:9 CV:6 G-R:8 G-S:5 G-C:6,7 G-U:11', 'K5',
    'The mu<=50 bound supplies none of the boundary/jet caps used by these searches; no bound adapted to (72,108) is derived. Controls §14 and joint-section review.')
add('Same-action wall specialization', 'CR:8 CI:11 CT:5,10 B22:5 B21:6 U21:7', 'K5',
    'The specialization kernel is not proved killed by the original action; equal numerical labels do not repair the known transport loss.')
add('Full-germ equality and no-singleton producer', 'CR:9 CI:1,8,10 B21:2 U21:12,13', 'K6',
    'New source orbit constraint absent. Existing germ capacities are sharp locally; a missing singleton can be unramified. Controls §§5,6.')
add('Complete adjunction, polar/infinity and growing-loss budget', 'CR:10 CI:2,7 EN:3,12 G-I:4,9 G-S:6 G-U:7', 'K5',
    'No new bounded global term beyond complete degree/ramification identities; cannot discard infinity or append an unsupported cokernel length. Controls §§6,13.')
add('Produce a rational source pencil / fibre period constraint', 'CR:11 CI:3 AT:7', 'K6',
    'Neither generic genus zero nor a new obstructing period is forced. A polynomial vector field is not automatically complete.')
add('Exact changed-source construction', 'CR:12 CV:10 G-U:12', 'K6',
    'No actual polynomial pair or new all-parameter obstruction. SYN F-SURFACE keeps arbitrary mixed bracket-one coordinates open; old degree lower bounds supply no upper bound.')
add('Actual infinity/discriminant versus chosen projection', 'CI:4 CC:11 U21:6 G-T:2', 'K5',
    'No complete labelled infinity invariant or clean based certificate is produced. Constant J does not supply equisingularity of an arbitrary deformation. Controls §§3,4.')
add('Newton-nondegenerate sufficient region', 'CI:6', 'K6',
    'Need a lawful source-dependent change proving every relevant face hypothesis, or a new obstruction on its failed face; neither appears.')
add('Full-source realization dossier', 'CI:12 CC:12 B22:8', 'K6',
    'Faithful contract, without a new realization obstruction. Unrelated controls remain separate; a dossier is not a Keller source.')
add('Common boundary, cocycle and covering maps', 'CT:1-4,6,9,11,12 G-T:1,3,5-12 G-S:7,11 U21:1,3,15', 'K5',
    'No new common labelled boundary/edge maps. Tree topology cannot construct those maps. The 84-row intake PROMISING label is superseded by the explicit SYN/controls §4 gap.')
add('Peripheral/cycle words and shared connector budgets', 'CT:7 CC:2-4,7,8 B21:4 U21:4,5,10,11 G-C:1,3-5,8-12', 'K5',
    'Actual common-frame word/overlap not supplied. Archived CW review §§3,6 says even mu=7 lacks the needed line passport; detail B.')
add('Uniform tail separation at cancellation walls', 'CT:8', 'K6',
    'No leading-difference and velocity estimates on the exceptional wall; the degree frontier supplies no such estimates.')
add('Weighted Nori margin and neighbourhood indices', 'CC:5,6 B22:12', 'K6',
    'Existing sufficient geometric margin remains scoped; no new effective divisor or source-conditioned index exclusion at weak margin.')
add('Actual filling, linking and surviving homology', 'CC:9,10 EN:1,2,4-6,8,10,11 B22:10 B21:7 G-S:4,10 G-C:2', 'K5',
    'Attaching maps, source slopes or full vanishing-cycle form missing. No subcomplex class is shown to survive all attachments; controls §13.')
add('Characteristic cycle / strict D-module chain', 'AT:4,5 G-M:8,9', 'K6',
    'No actual obstruction subquotient, valid pairing, filtration or strict-chain relation. Holonomicity and a symbol alone do not force its class to vanish. Controls §14.')
add('Characteristic-p return certificate', 'AT:12', 'K6',
    'No integral model/certificate that lifts a new restriction over C; characteristic-p etaleness alone is not that input.')
add('Coverage, controls and proof-management principles', 'CV:4,8,9,12 B22:6,7 U21:2,8 G-R:12 G-U:3', 'K1',
    'Useful methodology, existing control or conditional interface; no new source theorem. Dimension-free weakening is independently killed by C3, not the plane-specific CV-09 gate itself.')
add('Differential rank versus smooth curve/graph modules', 'G-R:1,6,9,11', 'K5',
    'Confuses ranks/completions on different carriers. Smooth curve conormal does not constrain rank of pi; exact smooth finite-map control below.')
add('Conductor parity / cyclicity / Newton premise', 'G-R:2 G-I:3,7,8', 'K5',
    'No identity equates these conductor, parity, Newton or cyclic-cover data to the actual missing-prime index. The original intake already isolates each false premise.')
add('Both source-coordinate poles force wedge vanishing', 'G-R:3', 'K4',
    'The asserted purely local implication fails in an exact rational J=1 chart with unit wedge and both poles; global polynomial outputs are the absent premise, not a contradiction.')
add('Deform rank-zero / I=2 patterns through Keller sources', 'G-R:4 G-I:1', 'K5',
    'No source-faithful family, proper specialization or action-extension map. Flatness alone does not carry the claimed exclusion.')
add('Nilpotent associated graded / flatness forces exactness', 'G-R:5 G-I:10', 'K5',
    'Derivation preservation/nilpotence and coboundary/exactness have not been proved on the actual module; commuting does not supply them.')
add('Actual valuation semigroup obstruction', 'G-I:2', 'K6',
    'No semigroup or specified gap bound for the actual meromorphic source coordinates. Existing mixed unequal minima allow coprime orders; arithmetic version is refuted separately.')
add('Free dualizing module forces a unit different', 'G-I:6', 'K5',
    'False finite-map implication: C[u,z] over C[u^3,z] has free canonical module and nonunit different 3u^2; it is not Keller.')
add('Two branch semigroups intersect only in multiples of 6', 'G-I:11', 'K5',
    'Exact refutation: <2,3> and <3,4> both contain consecutive coprime integers 6 and 7. No plane-source claim follows.')
add('I=2 collapses to e=2 and one small chart', 'G-I:12', 'K5',
    'Depends on unproved/refuted semigroup, parity and residue reductions. e is not forced to 2 by the actual hypotheses.')
add('Same tube / centrality forces cyclic action', 'G-S:1,3,9', 'K5',
    'Foreign-meridian triviality and a central peripheral element do not make the singular branch image cyclic; controls §§3,5 and intake §Same-tube.')
add('Splice/log/linking scalars force geometric action', 'G-S:2,8,12', 'K5',
    'Source log-etaleness, monomial degree identity and action/linking-matrix identification are absent. Scalar graph data cannot replace a based source representation.')
add('Connection alone kills cokernel torsion', 'G-M:1', 'K5',
    'Bare module bridge false: C[t,t^-1]/C[t] has torsion and [d/dt,t]=1. Finite generation and the actual Keller-cokernel adapter are separate; detail C.')
add('Pole filtration lowers by one / residues equal orders', 'G-M:2-4 G-U:5', 'K5',
    'At Q=t^-n and H_P(Q)=-1, H_P=t^(n+1)/n d/dt, with exact time form n t^(-n-1)dt and zero residue. The original intake already warns of the shift.')
add('Jacobian unit ideal equals differential-operator image', 'G-M:7', 'K5',
    'An ideal membership certificate does not solve H_P(g)=f with integrable polynomial g; the missing mate-cokernel producer is unchanged.')
add('Constant end limits force all fibre periods constant', 'G-M:10', 'K5',
    'No global growth/removable-singularity theorem for the base-period function; the original intake rejects this analytic inference.')
add('Identify two cokernels over different base rings', 'G-M:11', 'K5',
    'No common module/identification or finiteness proof. Finiteness over C[P] and C[Q] cannot be asserted for an unidentified shared object.')
add('Zero writhe or contractible interval kills braid', 'G-T:4', 'K5',
    'A braid is not determined by writhe, and an integral along an interval need not vanish. Full boundary maps still required.')
add('Missing orbits imply blocks / primitive contradiction', 'G-U:1,6,9', 'K5',
    'Foreign-generator invariance is not a block condition for the full group; degree-five exact control below. Neither intermediate field nor Galois closure gives a polynomial plane factor.')
add('Joint pole-section contact matrix forces permutation', 'G-U:4', 'K5',
    'Bare arithmetic false even at total mu=5; the actual reviewed boundary discriminant formula is different and its universal exclusion remains open. Detail D.')
add('Galois closure is another polynomial plane source', 'G-U:10', 'K5',
    'Conjugate functions do not produce two global polynomial generators of a plane. Carrier loss occurs before the constant-J identity can be used.')
add('Descend actual source action to literal target generators', 'AT:10', 'K6',
    'No new equation annihilates the trace-zero transport defect on P,Q; normalizer stability and a Hamiltonian average do not imply R preservation. Controls §10.')
add('Force small prime/component counts from the full source', 'CV:5', 'K6',
    'No source-global compression beyond the present degree budgets; a bound on mu or one e does not determine prime/residue counts.')
add('Ratio of contractions is a unit on the missing line', 'G-I:5', 'K5',
    'No implication from the source Keller identity to the asserted regular unit ratio at the missing boundary. The original intake explicitly isolates this failed inference.')

assert len(entries)==202,len(entries)
missing=[identifier for identifier,item in entries.items() if 'row' not in item]
assert not missing,missing
(HERE/'screen.json').write_text(json.dumps(dict(status='VERIFIED source audit',
    coverage={'BP23':84,'external':84,'BP22':12,'BP21':7,'U21_index_only':15},
    admissions=[],rows=rows,entries=entries),indent=2)+'\n')
table='| Idea/formulation assessed | Source IDs | First failed test | Reason / nearest receipt |\n|---|---|---|---|\n'
for row in rows:
    table+='| '+row['id']+' '+row['mechanism']+' | '+', '.join(row['ids'])+' | '+row['first_failed_test']+' | '+row['reason']+' |\n'
result=HERE/'result.md'
text=result.read_text()
start='<!-- TABLE -->'
end='<!-- END TABLE -->'
if end in text:
    before,tail=text.split(start,1)
    _,after=tail.split(end,1)
    text=before+start+'\n'+table+end+after
else:
    text=text.replace(start,start+'\n'+table+end)
result.write_text(text)
print(f'PASS: {len(entries)} formulations assigned exactly once to {len(rows)} missing-implication groups; zero admissions')
