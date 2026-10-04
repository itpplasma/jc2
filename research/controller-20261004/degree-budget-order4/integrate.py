#!/usr/bin/env python3
"""Integrate the scoped order-four result from an honest pinned-base descendant.

No status promotion, remote write, worker launch, or bypass of a Git guard.
Existing authority bytes must still match BASE. New payload files may be staged
above BASE so CI can run this script without lying about the current commit.
"""
from __future__ import annotations
import copy
import hashlib
import json
from pathlib import Path
import re
import subprocess
import yaml

BASE='e90a7c31dc7a1cfb6c04061e6eca586ea87c3199'
PACKET='research/jobs/B0/architecture-restart-20261004/order-four'
CONTROL='research/controller-20261004/degree-budget-order4'
AUTHOR='B0_DEGREE_BUDGET_ORDER4_AUTHOR_20261004'
REVIEW='B0_REVIEW_DEGREE_BUDGET_ORDER4_20261004'
AUTHORITY=['docs/proof-graph.yaml','docs/queue/b0.yaml','docs/research-programme.md','docs/literature.md']
PROTECTED=['docs/target.md','PLAN.md','docs/lane-queue.yaml','AGENTS.md','docs/agent/rules.md']
ROOT=Path(__file__).resolve().parents[3]

class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self,node,deep=False):
        self.flatten_mapping(node)
        result={}
        for key_node,value_node in node.value:
            key=self.construct_object(key_node,deep=deep)
            if key in result: raise ValueError('Duplicate YAML key: '+str(key))
            result[key]=self.construct_object(value_node,deep=deep)
        return result

def load(text):
    return yaml.load(text,Loader=UniqueLoader)

def replace_block(text,key,value):
    pattern=r'^- id: '+re.escape(key)+r'\n.*?(?=^- id: |^[A-Za-z_][\w-]*:|\Z)'
    hits=list(re.finditer(pattern,text,re.M|re.S))
    if len(hits)!=1: raise ValueError('Expected one authority block: '+key)
    hit=hits[0]
    return text[:hit.start()]+yaml.safe_dump([value],sort_keys=False,width=106)+text[hit.end():]

def transform(inputs):
    result=dict(inputs)
    before=load(inputs[AUTHORITY[0]])
    nodes={n['id']:n for n in before['nodes']}
    if len(nodes)!=len(before['nodes']): raise ValueError('Duplicate existing graph IDs')
    if AUTHOR in nodes or REVIEW in nodes: raise ValueError('Already integrated')
    additions=[
        dict(id=AUTHOR,status='OPEN',kind='author-result',source_ref=BASE,
             gate_accepted=False,review='pending',
             statement='For every m>=2 the tangent (x^m,-m*x^(m-1)*y) lifts through order three in source cap 2m-1 but no choice of corrections lifts it through order four in that cap; the forced coefficient is m^4/4.',
             boundary='A scoped coefficient-arc obstruction, not a noninverse Keller source or a global source exclusion. Larger-degree exact shear curves exist. General all-order compatibility, uniform inverse-degree bounds and JC2 remain unproved. Independent reconstruction NOT RUN.',
             files=[PACKET+'/'+name for name in ['result.md','verify.py','checks.json','freeze.json','sources.md']]),
        dict(id=REVIEW,status='OPEN',kind='review-gate',source_ref=BASE,
             gate_accepted=False,review='pending',
             statement='Independently reconstruct the all-m fourth-order obstruction with every correction coefficient retained, the positive polynomial shear integrations, and the precise missing uniform inverse-degree step.',
             boundary='Certify only the stated arc scopes and prior-art adapters. Neither an author completion nor a scoped review accepts the general all-order job, a marked upper law, or JC2.',
             files=[PACKET+'/result.md',PACKET+'/sources.md',PACKET+'/freeze.json'])]
    text=inputs[AUTHORITY[0]]
    if text.count('\nresearch_links:')!=1: raise ValueError('Ambiguous graph insertion boundary')
    text=text.replace('\nresearch_links:','\n'+yaml.safe_dump(additions,sort_keys=False,width=106)+'research_links:',1)
    root=copy.deepcopy(nodes['B0_NEW_GLOBAL_INPUT'])
    root['evidence_refs']=list(dict.fromkeys(root.get('evidence_refs',[])+[AUTHOR]))
    root['next_test']=('Read the order-four continuation of architecture-restart-20261004. A genuine higher-order cap obstruction is proved at author level, but every polynomial Hamiltonian tangent can be integrated after increasing the cap. Canonical scaling already gives a bounded-degree exact arc for any Keller map. Do not infer inversion from connectedness, finite jets, or tame approximation; a uniform inverse-degree/nonescape mechanism is still missing. Keep the marked geometric alternatives and independent reviews.')
    text=replace_block(text,root['id'],root)
    result[AUTHORITY[0]]=text
    after=load(text)
    newnodes={n['id']:n for n in after['nodes']}
    if len(newnodes)!=len(after['nodes']): raise ValueError('Duplicate new graph IDs')
    for key,old in nodes.items():
        if (newnodes[key]['status'],newnodes[key].get('gate_accepted'))!=(old['status'],old.get('gate_accepted')):
            raise ValueError('Old status/gate changed: '+key)
    if before.get('routes')!=after.get('routes'): raise ValueError('Old route changed')
    if nodes['GLOBAL_CLOSING_LEMMA'].get('requires')!=newnodes['GLOBAL_CLOSING_LEMMA'].get('requires'):
        raise ValueError('Closing alternatives changed')
    queue=load(inputs[AUTHORITY[1]])
    package=copy.deepcopy(next(p for p in queue['packages'] if p['id']=='architecture-restart-20261004'))
    jobs=package['jobs']
    if 'order-four-controller-investigation' in jobs: raise ValueError('Duplicate investigation')
    jobs['higher-order-degree-budget']['order_four_result']=PACKET+'/result.md'
    jobs['higher-order-degree-budget']['note']=('The controller has computed a uniform order-four obstruction to one tangent in cap 2m-1. This does not finish the general all-order claim. BGV Section 26 already contains the parent monomial second-order mechanism. Finite tame approximations and known connectedness do not supply a uniform inverse-degree bound. Do not generate t^5,t^6 profile descendants.')
    jobs['order-four-controller-investigation']=dict(state='done',
        task='Test whether the monomial Hamiltonian tangent that first becomes order-two admissible in cap 2m-1 can remain within that cap at higher orders; retain all correction coefficients and lawful larger-cap controls.',
        structural_contract=dict(kind='theorem',
            claim='For every m>=2 this tangent admits an order-three lift in cap 2m-1 and has no order-four lift in that same cap.',
            quantifiers='All integers m>=2, all polynomial correction pairs through order four in one fixed S_(2m-1); no assertion about arbitrary Keller sources or other degree budgets.',
            gain='A real higher-order obstruction beyond the parent quadratic condition, with the exact general all-order and terminal residual left open.',
            failure='A neglected free homogeneous coefficient or mixed term cancels the forced degree-(4m-4) coefficient; or a ramified/larger-cap positive control is incorrectly ruled out.'),
        result=PACKET+'/result.md',candidate=PACKET+'/result.md',review='pending',
        outcome='Controller author investigation only; parent and new mathematical reviews NOT RUN. No old gate accepted and no worker launched.')
    jobs['independent-order-four-review']=dict(state='open',
        task='Reconstruct the coefficient projection for arbitrary m, including all free corrections, and audit the larger-degree shear controls, finite-jet approximation and canonical scaling scope.',
        structural_contract=dict(kind='review',
            claim='The all-m fourth-order obstruction and positive controls hold at exactly their stated caps and parameter orders.',
            quantifiers='Every m>=2 for the written coefficient theorem; the general arc statements use their expressly stated hypotheses and budgets.',
            gain='Accept a scoped obstruction only, not an all-order source factorization or uniform inverse bound.',
            failure='The selected witness is substituted for arbitrary corrections, degrees or parameter orders are conflated, or prior art is represented as a new source theorem.'),
        candidate=PACKET+'/result.md',review_policy='fresh-independent-Sol',review_gate=REVIEW)
    result[AUTHORITY[1]]=replace_block(inputs[AUTHORITY[1]],package['id'],package)
    nq=load(result[AUTHORITY[1]])
    for old,new in zip(queue['packages'],nq['packages']):
        if old['id']!='architecture-restart-20261004' and old!=new: raise ValueError('Unrelated package changed')
    if jobs['higher-order-degree-budget']['state']!=next(p for p in queue['packages'] if p['id']==package['id'])['jobs']['higher-order-degree-budget']['state']:
        raise ValueError('General all-order job status changed')
    result[AUTHORITY[2]]=inputs[AUTHORITY[2]].rstrip()+'''\n\n## Degree cap beyond order two (2026-10-04; author-only)\n\nThe order-four continuation under `research/jobs/B0/architecture-restart-20261004/order-four/` proves a uniform coefficient obstruction: the tangent `(x^m,-m*x^(m-1)*y)` passes orders two and three in cap `2m-1` but necessarily fails order four. It is not a Keller counterexample or a new unrestricted source exclusion. Exact polynomial shear curves with larger degree budgets exist, even with this prescribed tangent. Do not confuse failure of the autonomous exponential with failure of every integrating curve.\n\nThe primary BGV Section 26 already supplies scaling/connectedness and the related monomial order-two obstruction; Anick supplies tame approximation in the spatial formal topology. These are prior art, not fresh inverse criteria. Canonical scaling starts at the identity for every normalized Keller map in its own fixed degree cap. A bound on the inverse degrees of all approximants, uniform in matching order, would close the limit argument, but no such bound is proved. Keep the general all-order job and global closing gates open; do not replenish a t^5,t^6 finite-jet census.\n'''
    result[AUTHORITY[3]]=inputs[AUTHORITY[3]].rstrip()+'''\n\n### Degree-bounded deformation and tame limits (4 October 2026)\n\n- D. J. Anick, *Limits of tame automorphisms of k[x1,...,xN]*, Journal of Algebra 82(2) (1983), 459-468, [DOI](https://doi.org/10.1016/0021-8693(83)90160-6). Primary journal abstract, opening topology/Theorem 1 and conclusion read from the author-text copy. Tame density is in the spatial formal topology, not a uniform source/inverse-degree bound. The separate parameter-jet adapter is written in the order-four packet; no complete reconstruction of Anick's proof is claimed.\n- Additional selective read of the already registered Borisov--Gabber--Vasiu arXiv:2609.05746v1: Section 26, Proposition 26.1, Remark 26.2, Lemma 26.3, Proposition 26.7(1), Corollary 26.9, Lemma 26.10 and Theorem 26.17. Printed pp.119 and 123 inspected as page images. Scaling/connectedness, closed degree strata and the explicit monomial infinitesimal obstruction must not be rediscovered as a general JC2 theorem. The order-four packet does not claim historical priority for its coefficient extension.\n'''
    return result,len(nodes)

def git(*args):
    return subprocess.check_output(['git','-C',str(ROOT),*args],stderr=subprocess.STDOUT,timeout=60)

def main():
    git('merge-base','--is-ancestor',BASE,'HEAD')
    for path in AUTHORITY+PROTECTED:
        if (ROOT/path).read_bytes()!=git('show',BASE+':'+path):
            raise ValueError('Reconcile changed authority before integration: '+path)
    inputs={p:(ROOT/p).read_text() for p in AUTHORITY}
    outputs,count=transform(inputs)
    sources=AUTHORITY+PROTECTED+['research/jobs/B0/architecture-restart-20261004/result.md','research/jobs/B0/architecture-restart-20261004/queue-package.yaml']
    manifest=dict(read_base=BASE,staged_input_commit=git('rev-parse','HEAD').decode().strip(),
                  independent_mathematical_review='NOT RUN',jc2_completed=False,inputs={},outputs={})
    for path in sources:
        content=git('show',BASE+':'+path)
        manifest['inputs'][path]=dict(git_blob=git('rev-parse',BASE+':'+path).decode().strip(),sha256=hashlib.sha256(content).hexdigest())
    for name in ['result.md','verify.py','checks.json','sources.md']:
        content=(ROOT/PACKET/name).read_bytes()
        manifest['outputs'][name]=dict(sha256=hashlib.sha256(content).hexdigest(),bytes=len(content))
    for path,text in outputs.items():
        if (ROOT/path).read_text()!=inputs[path]: raise ValueError('Concurrent modification: '+path)
    for path,text in outputs.items(): (ROOT/path).write_text(text)
    for path in PROTECTED:
        if (ROOT/path).read_bytes()!=git('show',BASE+':'+path): raise ValueError('Protected bytes changed: '+path)
    (ROOT/PACKET/'freeze.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    receipt=dict(base=BASE,old_statuses_preserved=count,new_author_nodes=1,new_review_gates=1,
                 mathematical_gates_accepted=0,routes_target_plan_priors_preserved=True,
                 mathematical_workers_launched=0,jc2_completed=False,
                 disposition='Order-four fixed-cap obstruction proved at author level; no uniform inverse-degree bound or general all-order theorem.')
    (ROOT/CONTROL/'integration.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    print(json.dumps(receipt,sort_keys=True))

if __name__=='__main__': main()
