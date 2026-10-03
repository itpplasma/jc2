#!/usr/bin/env python3
"""Integrate the unsaturated-extension audit without mathematical promotion."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
import subprocess
import yaml

BASE='c281ada3562dfb934209986158fd9f0d1509e0e2'
PACKET='research/jobs/B0/failure-synthesis-20261003/construct-source-comparison/unsaturated-extension'
AUTHOR='B0_UNSATURATED_EXTENSION_AUTHOR_20261003'
REVIEW='B0_REVIEW_UNSATURATED_EXTENSION'
ROOT=Path(__file__).resolve().parents[3]
SOURCES=[
 'AGENTS.md','docs/target.md','docs/agent/rules.md','docs/agent/repo-safety.md',
 'docs/agent/mathematical-contract.md','docs/proof-graph.yaml','docs/queue/b0.yaml',
 'docs/research-programme.md',
 'research/jobs/B0/failure-synthesis-20261003/result.md',
 'research/jobs/B0/failure-synthesis-20261003/construct-source-comparison/filtered-gradient/result.md',
 'research/jobs/B0/failure-synthesis-20261003/construct-source-comparison/residual-cover/pivot.md',
 'research/coord-20260922/unconventional/ideas.md',
]

def git(*args):
    return subprocess.check_output(['git','-C',str(ROOT),*args],timeout=60)

def replace(text,key,value):
    pattern=r'^- id: '+re.escape(key)+r'\n.*?(?=^- id: |^[A-Za-z_][\w-]*:|\Z)'
    match=re.search(pattern,text,re.M|re.S)
    if not match: raise ValueError('Missing exact authority block: '+key)
    return text[:match.start()]+yaml.safe_dump([value],sort_keys=False,allow_unicode=True,width=108)+text[match.end():]

def main():
    git('merge-base','--is-ancestor',BASE,'HEAD')
    authority=['docs/proof-graph.yaml','docs/queue/b0.yaml','docs/research-programme.md']
    for rel in authority:
        if (ROOT/rel).read_bytes()!=git('show',BASE+':'+rel):
            raise ValueError('Reconcile changed authority before integration: '+rel)
    gp,qp,pp=[ROOT/x for x in authority]
    text=gp.read_text(); before=yaml.safe_load(text); old={n['id']:n for n in before['nodes']}
    if AUTHOR in old: raise ValueError('Already integrated')
    additions=[
      dict(id=AUTHOR,status='OPEN',kind='author-result',gate_accepted=False,review='pending',source_ref=BASE,
        statement='Author unsaturated-extension audit: explicit Yoneda representative and generic cyclic extension, point-supported Ext^2 quotient, and an all-degree actual-automorphism countercontrol to purity from integrability alone.',
        boundary='The actual automorphism point defect has length 2m^2 for NONCOPRIME exponents (2,4); this does not refute a coprime-cusp source theorem. Generic nonsplitting and formal Hamiltonian integrability supply no marked upper bound. No universal source quantifier or mathematical gate is discharged.',
        files=[PACKET+'/'+n for n in ['result.md','verify.py','checks.json','sources.md','freeze.json']]),
      dict(id=REVIEW,status='OPEN',kind='review-gate',gate_accepted=False,review='pending',source_ref=BASE,
        statement='Independently reconstruct the unsaturated Yoneda class, generic normal form, second-Ext point scheme, whole-plane noncoprime countercontrol and formal-versus-polynomial deformation distinction.',
        boundary='A scoped pass certifies only the written identities and controls, never coprime point-defect vanishing, the marked conductor upper law, or JC2.',
        files=[PACKET+'/result.md',PACKET+'/freeze.json']),
    ]
    if text.count('\nresearch_links:')!=1: raise ValueError('Ambiguous graph boundary')
    text=text.replace('\nresearch_links:','\n'+yaml.safe_dump(additions,sort_keys=False,width=108)+'research_links:',1)
    compare=dict(old['B0_MAP_COUPLED_COMPARISON'])
    compare['evidence_refs']=list(dict.fromkeys(compare.get('evidence_refs',[])+[AUTHOR]))
    compare['next_test']=('Read the unsaturated-extension audit. Do not replay generic splitting, purity from Keller integrability alone, or formal Hamiltonian deformation as a sign producer. Any new comparison must use the exact coprime complete-cusp and original-source conditions, retain B_fin/B_infinity marks and construct an additional implication; no such implication is currently supplied.')
    text=replace(text,compare['id'],compare)
    root=dict(old['B0_NEW_GLOBAL_INPUT'])
    root['evidence_refs']=list(dict.fromkeys(root.get('evidence_refs',[])+[AUTHOR]))
    root['next_test']=('Consume the failure synthesis and the residual, filtered-gradient and unsaturated-extension stops. The latest actual automorphism control has noncoprime cusp exponents: keep that distinction explicit. No automatic extension or finite-support vanishing repair is admitted. A new source-global mechanism and independent mathematical review are still required.')
    text=replace(text,root['id'],root)
    gp.write_text(text)
    qtext=qp.read_text(); queue=yaml.safe_load(qtext)
    pack=next(p for p in queue['packages'] if p['id']=='failure-synthesis-20261003')
    job=pack['jobs']['construct-source-comparison']
    if job['state']!='blocked': raise ValueError('Unexpected construction state; reconcile ownership')
    job['unsaturated_extension_result']=PACKET+'/result.md'
    job['note']=(job.get('note','')+' The controller-requested unsaturated extension is now computed in unsaturated-extension/result.md. Splitting/purity from integrability alone fail on actual automorphisms; the point-defect control is noncoprime (2,4), not an all-hypotheses counterexample to the intended cusp claim. Formal Hamiltonian completion supplies no polynomial degree bound. Construction and sign consumers stay blocked pending a genuinely new scoped comparison.')
    pack['jobs']['unsaturated-extension-review']=dict(state='open',
      task='Independently reconstruct the Yoneda cocycle, generic nonsplitting, exact point-supported second Ext and the all-degree actual automorphism control; preserve the noncoprime scope and the boundary between formal and polynomial integration.',
      structural_contract=dict(kind='review',
        claim='The unsaturated extension formulas and stated control-to-source distinctions hold at their exact hypotheses.',
        quantifiers='Every characteristic-zero polynomial plane Keller pair in the stated graded setup; the explicit point-defect family has m>=2 and exponents (2,4), not the coprime minimum-RNS cusp.',
        gain='Audit the extension computation and a precise failed purity repair; no sign or point-defect vanishing gate is thereby enabled.',
        failure='The noncoprime control is silently treated as a coprime cusp, finite-support sheaf Ext is called a finite-dimensional graded module, or formal source equivalence is promoted to polynomial automorphism.'),
      candidate=PACKET+'/result.md',review_policy='fresh-independent-Sol',review_gate=REVIEW)
    qp.write_text(replace(qtext,pack['id'],pack))
    pp.write_text(pp.read_text().rstrip()+'\n\n## Unsaturated extension and integrability audit (author-only, 2026-10-03)\n\n'
      'The continuation in `'+PACKET+'/result.md` computes the actual Yoneda class before normalization. Generically it is the standard cyclic DVR extension; its closed-point second Ext is the sheaf associated to B/(Z^nu,w1,w2)(D-1). Generic nonsplitting is not a JC2 obstruction. The actual automorphisms P=x+y^m, Q=y+P^2, at centre (1,0), have a point defect of length 2m^2 for exponents (2,4). Those exponents are NONCOPRIME and the complete curve has retained cross-factor contacts: the control refutes purity from Keller integrability alone, not a theorem using the coprime irreducible cusp.\n\n'
      'The pre-existing Hamiltonian tangent-space observation and its formal all-orders extension do not give polynomial completion or a uniform degree bound. Do not start another generic extension, purity-by-integrability or finite-jet variant. A useful continuation must construct a new implication using the coprime complete-cusp/source hypotheses and the correct finite/infinity markings; no such implication has been obtained. The construction/sign consumers remain blocked, all three global closing alternatives stay open, and independent review of the new audit remains separate.\n')
    after=yaml.safe_load(gp.read_text()); new={n['id']:n for n in after['nodes']}
    assert all((new[k]['status'],new[k].get('gate_accepted'))==(n['status'],n.get('gate_accepted')) for k,n in old.items())
    assert before['routes']==after['routes']
    assert old['GLOBAL_CLOSING_LEMMA']['requires']==new['GLOBAL_CLOSING_LEMMA']['requires']
    for rel in ['docs/target.md','PLAN.md','docs/lane-queue.yaml']:
        assert (ROOT/rel).read_bytes()==git('show',BASE+':'+rel)
    manifest=dict(read_base=BASE,independent_mathematical_review='NOT RUN',jc2_completed=False,
      scope='Author extension audit and explicitly noncoprime actual-source countercontrol; no marked upper law.',inputs={},outputs={})
    for rel in SOURCES:
        data=git('show',BASE+':'+rel)
        manifest['inputs'][rel]=dict(git_blob=git('rev-parse',BASE+':'+rel).decode().strip(),sha256=hashlib.sha256(data).hexdigest())
    for name in ['result.md','verify.py','sources.md','checks.json']:
        data=(ROOT/PACKET/name).read_bytes()
        manifest['outputs'][name]=dict(sha256=hashlib.sha256(data).hexdigest(),bytes=len(data))
    (ROOT/PACKET/'freeze.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    report=dict(base=BASE,old_statuses_preserved=len(old),routes_target_plan_priors_preserved=True,
      mathematical_gates_accepted=0,mathematical_workers_launched=0,runtime_observed=False,
      disposition='Unsaturated extension and actual-source purity control computed; coprime marked upper bound NOT obtained.')
    Path(__file__).with_name('integration.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')

if __name__=='__main__': main()
