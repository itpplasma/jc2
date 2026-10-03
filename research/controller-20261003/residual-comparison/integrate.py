#!/usr/bin/env python3
"""Integrate the frozen residual-cover attempt without promoting mathematics."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
import subprocess
import yaml

BASE='d697b931be574742f23a3859fc31cda8d452ae6f'
PACKET='research/jobs/B0/failure-synthesis-20261003/construct-source-comparison/residual-cover'
AUTHOR='B0_RESIDUAL_COVER_COMPARISON_AUTHOR_20261003'
REVIEW='B0_REVIEW_RESIDUAL_COVER_COMPARISON'
ROOT=Path(__file__).resolve().parents[3]
SOURCES=[
 'AGENTS.md', 'docs/proof-graph.yaml', 'docs/queue/b0.yaml',
 'research/jobs/B0/failure-synthesis-20261003/result.md',
 'research/jobs/B0/source-global-sol-20261002/euler-family/diagonal-audit-20261003/result.md',
 'research/jobs/B0/nonlinear-sign-mechanisms/monodromy-sign/astra-ultra-wave-20260926/result.md',
 'research/jobs/B0/joint-factor-divisors/source-cross/consumer-lower-bound-20261001/result.md',
 'research/jobs/B0/joint-factor-divisors/source-cross/consumer-lower-bound-20261001/review.md',
 'research/jobs/B0/joint-factor-divisors/source-cross/astra-ultra-wave-20260926/result.md',
]

def git(*args):
    return subprocess.check_output(['git','-C',str(ROOT),*args],timeout=60)

def replace(text,key,value):
    pattern=r'^- id: '+re.escape(key)+r'\n.*?(?=^- id: |^[A-Za-z_][\w-]*:|\Z)'
    found=re.search(pattern,text,re.M|re.S)
    if not found: raise ValueError('Missing block: '+key)
    rendered=yaml.safe_dump([value],sort_keys=False,allow_unicode=True,width=108)
    return text[:found.start()]+rendered+text[found.end():]

def main():
    git('merge-base','--is-ancestor',BASE,'HEAD')
    authority=['docs/proof-graph.yaml','docs/queue/b0.yaml','docs/research-programme.md']
    for rel in authority:
        if (ROOT/rel).read_bytes()!=git('show',BASE+':'+rel):
            raise ValueError('Reconcile changed authority before integration: '+rel)
    gp=ROOT/authority[0]; qt=ROOT/authority[1]; pp=ROOT/authority[2]
    text=gp.read_text(); graph=yaml.safe_load(text)
    old={n['id']:n for n in graph['nodes']}
    if AUTHOR in old: raise ValueError('Already integrated')
    new_nodes=[
      dict(id=AUTHOR,status='OPEN',kind='author-result',gate_accepted=False,review='pending',source_ref=BASE,
           statement='Author comparison: A tensor_R S splits as S times a finite normal rank-mu-minus-one algebra with unchanged pulled-back trace defect and discriminant; ordered-pair ramification is nondecreasing and source configurations can acquire nonconstant units.',
           boundary='Necessary comparison and a scoped obstruction to descent, not an opposite allocation. No universal JC2 quantifier is discharged, and no independent mathematical reconstruction has run.',
           files=[PACKET+'/result.md',PACKET+'/pivot.md',PACKET+'/verify.py',PACKET+'/checks.json',PACKET+'/freeze.json']),
      dict(id=REVIEW,status='OPEN',kind='review-gate',gate_accepted=False,review='pending',source_ref=BASE,
           statement='Independently reconstruct the finite residual splitting, exact trace-discriminant base change, all-index finite/infinity comparison and source-configuration unit obstruction.',
           boundary='Acceptance concerns this comparison and its limits only. It cannot accept B0_REVIEW_MAP_COUPLED_COMPARISON or any upper-law node automatically.',
           files=[PACKET+'/result.md',PACKET+'/freeze.json']),
    ]
    if text.count('\nresearch_links:')!=1: raise ValueError('Ambiguous graph section')
    text=text.replace('\nresearch_links:','\n'+yaml.safe_dump(new_nodes,sort_keys=False,width=108)+'research_links:',1)
    compare=dict(old['B0_MAP_COUPLED_COMPARISON'])
    compare['result']=PACKET+'/result.md'
    compare['boundary']=('The residual-cover attempt constructs a genuine finite comparison, but preserves/amplifies the ramification rather than providing an upper allocation. Its rank decrease loses plane-source admissibility. The sign-producing comparison remains unproved; no gate is accepted.')
    compare['next_test']=('Read the residual-cover stop and pivot.md. A degree-filtered source-gradient/conductor design must produce an actual bounded lifting map before admission; its saturated identities or determinant alone give no sign. Alternative genuinely new comparisons remain allowed.')
    compare['evidence_refs']=list(dict.fromkeys(compare.get('evidence_refs',[])+[AUTHOR]))
    text=replace(text,compare['id'],compare)
    root=dict(old['B0_NEW_GLOBAL_INPUT'])
    root['evidence_refs']=list(dict.fromkeys(root.get('evidence_refs',[])+[AUTHOR]))
    text=replace(text,root['id'],root)
    gp.write_text(text)
    qtext=qt.read_text(); queue=yaml.safe_load(qtext)
    pack=next(p for p in queue['packages'] if p['id']=='failure-synthesis-20261003')
    job=pack['jobs']['construct-source-comparison']
    job['state']='blocked'
    job['result']=PACKET+'/result.md'
    job['review']='pending'
    job['outcome']=('Controller-requested author attempt returned an exact finite residual comparison and a source-unit obstruction. No opposite allocation or new exclusion was obtained. Do not replay the rank/discriminant mechanism or treat this record as a dispatched worker or review pass.')
    job['note']=('All existing review requirements are retained. Pivot design in residual-cover/pivot.md is not a runnable theorem until a new bounded source-filtered conductor map is specified. Frozen running ownership is not changed or inferred.')
    pack['jobs']['residual-cover-review']=dict(state='open',
      task='Independently reconstruct the exact residual algebra, trace pairing and ramification formula, the unit obstruction and cubic control; audit the stated failure to obtain a sign.',
      structural_contract=dict(kind='review',
        claim='The stated residual-cover comparison and source-scope obstruction hold at their exact hypotheses.',
        quantifiers='Every actual characteristic-zero polynomial plane Keller source; all degrees, residue degrees and ramification indices, with the stated same-centre minimum-RNS premises only for the positive bound.',
        gain='Validate a comparison and its precise stop; no vanishing or sign consumer is thereby enabled.',
        failure='A ramified base change is declared normal, square units are discarded in polynomial rather than ideal identities, or an off-diagonal source is assumed to be a plane.'),
      candidate=PACKET+'/result.md',review_policy='fresh-independent-Sol',review_gate=REVIEW)
    qt.write_text(replace(qtext,pack['id'],pack))
    pp.write_text(pp.read_text().rstrip()+'\n\n## Residual-cover comparison and pivot (author-only, 2026-10-03)\n\n'
      'The controller investigation in `'+PACKET+'/result.md` constructs the actual finite base change A tensor_R S and its residual rank-mu-minus-one algebra. Trace defect and discriminant persist; on the complete cusp pair cover, marked finite ramification is nondecreasing. Ordered source configurations can acquire nonconstant units, so the rank decrease is not a lawful Keller-source descent. No source quantifier, upper law, or vanishing gate is discharged.\n\n'
      'The rank/discriminant attempt stops. A separate review can certify only that comparison and its limits. The proposed pivot in `'+PACKET+'/pivot.md` retains the full homogeneous source Jacobian presentation and marked conductor conditions before saturation at infinity. It must construct a degree-controlled lifting map beyond the existing determinant, saturated gradient identity and total conductor/Riemann-Hurwitz bookkeeping before becoming a new runnable mechanism. The sign consumer remains gated and all three global closing alternatives remain unchanged.\n')
    after=yaml.safe_load(gp.read_text()); new={n['id']:n for n in after['nodes']}
    for key,n in old.items():
        assert (new[key]['status'],new[key].get('gate_accepted'))==(n['status'],n.get('gate_accepted'))
    assert after['routes']==graph['routes']
    assert new['GLOBAL_CLOSING_LEMMA']['requires']==old['GLOBAL_CLOSING_LEMMA']['requires']
    for rel in ['docs/target.md','PLAN.md','docs/lane-queue.yaml']:
        assert (ROOT/rel).read_bytes()==git('show',BASE+':'+rel)
    manifest=dict(read_base=BASE,independent_mathematical_review='NOT RUN',jc2_completed=False,
      scope='Author necessary comparison, exact controls and proposed pivot; no closing-law promotion.',inputs={},outputs={})
    for rel in SOURCES:
        data=git('show',BASE+':'+rel)
        manifest['inputs'][rel]=dict(git_blob=git('rev-parse',BASE+':'+rel).decode().strip(),sha256=hashlib.sha256(data).hexdigest())
    for name in ['result.md','pivot.md','sources.md','verify.py','checks.json']:
        data=(ROOT/PACKET/name).read_bytes()
        manifest['outputs'][name]=dict(sha256=hashlib.sha256(data).hexdigest(),bytes=len(data))
    (ROOT/PACKET/'freeze.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    report=dict(base=BASE,old_statuses_preserved=len(old),routes_target_plan_priors_preserved=True,
      mathematical_gates_accepted=0,mathematical_workers_launched=0,runtime_observed=False,
      disposition='Comparison constructed; opposite allocation NOT obtained; pivot is design only.')
    (Path(__file__).parent/'integration.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')

if __name__=='__main__': main()
