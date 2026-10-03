#!/usr/bin/env python3
"""Publish the frozen linear-lift test; never promote its missing conductor bound."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
import subprocess
import yaml

BASE='888a53d0c20c45166a1574e396a0077d9d284e61'
PACKET='research/jobs/B0/failure-synthesis-20261003/construct-source-comparison/filtered-gradient'
AUTHOR='B0_FILTERED_GRADIENT_LIFT_AUTHOR_20261003'
REVIEW='B0_REVIEW_FILTERED_GRADIENT_LIFT'
ROOT=Path(__file__).resolve().parents[3]
SOURCES=[
 'AGENTS.md','docs/target.md','docs/agent/rules.md','docs/agent/repo-safety.md',
 'docs/agent/mathematical-contract.md','docs/proof-graph.yaml','docs/queue/b0.yaml',
 'docs/research-programme.md',
 'research/jobs/B0/failure-synthesis-20261003/result.md',
 'research/jobs/B0/failure-synthesis-20261003/construct-source-comparison/residual-cover/result.md',
 'research/jobs/B0/failure-synthesis-20261003/construct-source-comparison/residual-cover/pivot.md',
 'research/jobs/B0/joint-factor-divisors/source-cross/astra-ultra-wave-20260926/result.md',
 'research/jobs/B0/joint-factor-divisors/source-cross/consumer-lower-bound-20261001/review.md',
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
            raise ValueError('Reconcile changed authority: '+rel)
    gp,qp,pp=[ROOT/x for x in authority]
    text=gp.read_text(); before=yaml.safe_load(text); old={n['id']:n for n in before['nodes']}
    if AUTHOR in old: raise ValueError('Already integrated')
    additions=[
      dict(id=AUTHOR,status='OPEN',kind='author-result',gate_accepted=False,review='pending',source_ref=BASE,
        statement='Author all-degree interface: the cusp-gradient class in the homogeneous source-Jacobian cokernel has annihilator (Z^nu); its quotient resolution, normalized restriction/Tor kernel and primitive conormal image lengths are explicit.',
        boundary='The marked nonprimitive length is (max(p,q)-d)_+ ell and loses the ramification index. Saturation restores only the existing conductor identity. No upper law, source exclusion or universal JC2 quantifier is discharged; independent review NOT RUN.',
        files=[PACKET+'/'+n for n in ['result.md','verify.py','checks.json','sources.md','freeze.json']]),
      dict(id=REVIEW,status='OPEN',kind='review-gate',gate_accepted=False,review='pending',source_ref=BASE,
        statement='Independently reconstruct the exact gradient lift, full annihilator, graded relation module, correct Tor term and total-conductor primitive-gradient orders on every complete marked branch.',
        boundary='Accept only this interface and its exact scope. Neither completion of the author job nor a scoped review accepts the separate map-coupled sign comparison or upper-law gate.',
        files=[PACKET+'/result.md',PACKET+'/freeze.json']),
    ]
    if text.count('\nresearch_links:')!=1: raise ValueError('Ambiguous graph boundary')
    text=text.replace('\nresearch_links:','\n'+yaml.safe_dump(additions,sort_keys=False,width=108)+'research_links:',1)
    compare=dict(old['B0_MAP_COUPLED_COMPARISON'])
    compare['evidence_refs']=list(dict.fromkeys(compare.get('evidence_refs',[])+[AUTHOR]))
    compare['next_test']=('Read the filtered-gradient result. The linear preimage, annihilator and normalized image are now explicit; do not rerun that test. A further same-source comparison must use additional information in the unsaturated integrable extension and prove a new marked distribution bound, not rephrase the conductor identity. No such bound is supplied.')
    text=replace(text,compare['id'],compare)
    root=dict(old['B0_NEW_GLOBAL_INPUT'])
    root['evidence_refs']=list(dict.fromkeys(root.get('evidence_refs',[])+[AUTHOR]))
    root['next_test']=('Consume the failure synthesis, residual-cover stop and filtered-gradient linear-lift computation. A genuine new whole-source restriction is still required for the marked upper/vanishing/finite-structure alternatives. Neither a normalized gradient lift nor the existing conductor equality supplies it.')
    text=replace(text,root['id'],root)
    gp.write_text(text)
    qtext=qp.read_text(); queue=yaml.safe_load(qtext)
    pack=next(p for p in queue['packages'] if p['id']=='failure-synthesis-20261003')
    job=pack['jobs']['construct-source-comparison']
    job['filtered_gradient_result']=PACKET+'/result.md'
    job['note']=(job.get('note','')+' The subsequent controller-requested linear gradient test is completed in filtered-gradient/result.md. It supplies exact lifting/Tor interfaces but no opposite marked allocation. That linear mechanism is not to be replayed; a new unsaturated integrability consequence must be specified before fresh construction is admitted.')
    pack['jobs']['filtered-gradient-review']=dict(state='open',
      task='Reconstruct the all-degree annihilator, quotient presentation, normalized Tor kernel and primitive conormal formulas; retain both source columns, complete conductors, infinity terms and the explicit absence of a sign theorem.',
      structural_contract=dict(kind='review',
        claim='The stated homogeneous lift and normalized conductor interfaces hold at their exact source hypotheses.',
        quantifiers='Every actual characteristic-zero polynomial plane Keller pair, all degrees and cancellations; same clean-centre and reduced complete-cusp assumptions only in the marked sections.',
        gain='Certify a completed linear-lifting calculation and its scope, not a conductor upper bound or new source exclusion.',
        failure='A nonzero quotient Tor kernel is discarded, a self-conductor replaces the total conductor, or normalized lift vanishing is promoted to a ramification upper bound.'),
      candidate=PACKET+'/result.md',review_policy='fresh-independent-Sol',review_gate=REVIEW)
    qp.write_text(replace(qtext,pack['id'],pack))
    pp.write_text(pp.read_text().rstrip()+'\n\n## Degree-filtered gradient test (author-only, 2026-10-03)\n\n'
      'The explicit computation in `'+PACKET+'/result.md` solves the proposed linear gradient lift: its unique preimage is w/Z^nu, its cyclic annihilator is (Z^nu), and a two-step presentation identifies the quotient whose Tor kernel appears after normalization. At each marked finite-target branch the nonprimitive image has length (max(p,q)-d)_+ ell; it can vanish automatically without detecting ramification. Saturating the conormal restores the index only through the existing conductor identity. The marked upper bound has not been obtained.\n\n'
      'Do not repeat determinant, Hilbert-function or normalized linear-lift variants. A further repair must extract a genuinely new marked restriction from the unsaturated two-column integrable extension before normalization; no such restriction has been supplied. This remains a blocked research direction, not a new runnable theorem. Independent review of the written interfaces is separate, and all global closing routes and acceptance gates remain unchanged.\n')
    after=yaml.safe_load(gp.read_text()); new={n['id']:n for n in after['nodes']}
    assert all((new[k]['status'],new[k].get('gate_accepted'))==(n['status'],n.get('gate_accepted')) for k,n in old.items())
    assert before['routes']==after['routes']
    assert old['GLOBAL_CLOSING_LEMMA']['requires']==new['GLOBAL_CLOSING_LEMMA']['requires']
    for rel in ['docs/target.md','PLAN.md','docs/lane-queue.yaml']:
        assert (ROOT/rel).read_bytes()==git('show',BASE+':'+rel)
    manifest=dict(read_base=BASE,independent_mathematical_review='NOT RUN',jc2_completed=False,
      scope='Author homogeneous/normalized linear-lift interface, not a new conductor bound or inverse theorem.',inputs={},outputs={})
    for rel in SOURCES:
        data=git('show',BASE+':'+rel)
        manifest['inputs'][rel]=dict(git_blob=git('rev-parse',BASE+':'+rel).decode().strip(),sha256=hashlib.sha256(data).hexdigest())
    for name in ['result.md','verify.py','sources.md','checks.json']:
        data=(ROOT/PACKET/name).read_bytes()
        manifest['outputs'][name]=dict(sha256=hashlib.sha256(data).hexdigest(),bytes=len(data))
    (ROOT/PACKET/'freeze.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    report=dict(base=BASE,old_statuses_preserved=len(old),routes_target_plan_priors_preserved=True,
      mathematical_gates_accepted=0,mathematical_workers_launched=0,runtime_observed=False,
      disposition='Linear lift and normalized Tor/conductor interfaces computed; marked upper bound NOT obtained.')
    Path(__file__).with_name('integration.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')

if __name__=='__main__': main()
