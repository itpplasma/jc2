#!/usr/bin/env python3
"""Pinned-source integration using real Git; no theorem gate is accepted."""
from __future__ import annotations
import copy
import hashlib
import json
from pathlib import Path
import re
import subprocess
import yaml

BASE='2677a2a100519a17d92bae41c77fc40dfc3516f5'
ARCHIVE='4bf6992e6c5577dfd34301ce336bffeda775a045'
PACKET='research/jobs/B0/architecture-restart-20261004/global-completion'
CONTROL='research/controller-20261004/global-completion'
AUTHOR='B0_TWO_LAYER_INVERSE_AUTHOR_20261004'
REVIEW='B0_REVIEW_TWO_LAYER_INVERSE_20261004'
AUTHORITY=['docs/proof-graph.yaml','docs/queue/b0.yaml','docs/research-programme.md']
PROTECTED=['docs/target.md','PLAN.md','docs/lane-queue.yaml','AGENTS.md','docs/agent/rules.md','docs/literature.md']
ROOT=Path(__file__).resolve().parents[3]

class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self,node,deep=False):
        self.flatten_mapping(node); result={}
        for key_node,value_node in node.value:
            key=self.construct_object(key_node,deep=deep)
            if key in result: raise ValueError('Duplicate YAML key: '+str(key))
            result[key]=self.construct_object(value_node,deep=deep)
        return result

def load(text): return yaml.load(text,Loader=UniqueLoader)

def replace_block(text,key,value):
    pattern=r'^- id: '+re.escape(key)+r'\n.*?(?=^- id: |^[A-Za-z_][\w-]*:|\Z)'
    hits=list(re.finditer(pattern,text,re.M|re.S))
    if len(hits)!=1: raise ValueError('Expected one block: '+key)
    h=hits[0]
    return text[:h.start()]+yaml.safe_dump([value],sort_keys=False,width=106)+text[h.end():]

def contract(kind,claim,quantifiers,gain,failure):
    return dict(kind=kind,claim=claim,quantifiers=quantifiers,gain=gain,failure=failure)

def transform(inputs):
    outputs=dict(inputs); graph=load(inputs[AUTHORITY[0]])
    nodes={v['id']:v for v in graph['nodes']}
    if len(nodes)!=len(graph['nodes']): raise ValueError('Duplicate graph node')
    if AUTHOR in nodes or REVIEW in nodes: raise ValueError('Already integrated')
    additions=[
        dict(id=AUTHOR,status='OPEN',kind='author-result',source_ref=BASE,gate_accepted=False,review='pending',
             statement='An actual normalized polynomial plane Keller map with at most two nonlinear homogeneous layers of arbitrary degrees is a single shear. The proof includes n=2m-1 and gives both polynomial inverse compositions with the original affine adapter.',
             boundary='Restricted support theorem only, reconstructed from the preceding conversation artifact. No reduction of an arbitrary Keller source to two layers and no new unrestricted source exclusion are proved. Independent reconstruction NOT RUN; no historical priority claim.',
             files=[PACKET+'/'+n for n in ['result.md','verify.py','checks.json','freeze.json']]),
        dict(id=REVIEW,status='OPEN',kind='review-gate',source_ref=BASE,gate_accepted=False,review='pending',
             statement='Independently reconstruct the complete two-layer theorem, including homogeneous dependence, the n=2m-1 resonance, affine normalization, both inverse compositions and the three-layer automorphism control.',
             boundary='A scoped pass accepts only the two-layer inverse theorem, not a universal producer of its support condition, a marked sign or the JC2 target.',
             files=[PACKET+'/result.md',PACKET+'/freeze.json'])]
    text=inputs[AUTHORITY[0]]
    if text.count('\nresearch_links:')!=1: raise ValueError('Ambiguous graph insertion')
    text=text.replace('\nresearch_links:','\n'+yaml.safe_dump(additions,sort_keys=False,width=106)+'research_links:',1)
    root=copy.deepcopy(nodes['B0_NEW_GLOBAL_INPUT'])
    root['evidence_refs']=list(dict.fromkeys(root.get('evidence_refs',[])+[AUTHOR]))
    root['next_test']=('The two-layer inverse is author-only and supplies no arbitrary-source support reduction. Read the global-completion audit before consuming nonescape or mixed-intersection claims: the hyperplane-only calculation gives (H.D)^2 <= (d^2-mu)(-D^2), not a marked sign, and nonzero effective source-exceptional cycles are not nef. Homotopy escape was already proved in the September 9 archive; the fixed-target three-variable control is a refinement, not a new mechanism. Require a new plane-specific marked constraint; retain general degree-budget and geometric alternatives and all review gates.')
    text=replace_block(text,root['id'],root); outputs[AUTHORITY[0]]=text
    newgraph=load(text); newnodes={v['id']:v for v in newgraph['nodes']}
    if len(newnodes)!=len(newgraph['nodes']): raise ValueError('Duplicate new node')
    for key,old in nodes.items():
        if (old['status'],old.get('gate_accepted'))!=(newnodes[key]['status'],newnodes[key].get('gate_accepted')):
            raise ValueError('Prior status changed: '+key)
        if key!='B0_NEW_GLOBAL_INPUT' and newnodes[key]!=old: raise ValueError('Unrelated graph node changed')
    if graph.get('routes')!=newgraph.get('routes'): raise ValueError('Route changed')
    queue=load(inputs[AUTHORITY[1]])
    p=copy.deepcopy(next(p for p in queue['packages'] if p['id']=='architecture-restart-20261004'))
    jobs=p['jobs']
    if 'two-layer-controller-result' in jobs: raise ValueError('Duplicate job')
    jobs['marked-intersection-pairing']['hyperplane_only_result']=PACKET+'/result.md#2-the-mixed-hyperplane-test-on-the-actual-resolved-map'
    jobs['marked-intersection-pairing']['scope_audit']=('The source/target hyperplane calculation is complete at author level: it yields the classical quadratic norm bound, without a bound on the marked exceptional norm or a ramification sign. Effectivity of a nonzero source-exceptional cycle does not imply nefness. This does not close or refute an additional genuinely marked pairing.')
    jobs['marked-nonescape-criterion']['fixed_target_control']=PACKET+'/result.md#3-whole-polynomial-families-a-fixed-target-can-lose-inverse-branches'
    jobs['marked-nonescape-criterion']['archive_warning']=('The September 9 archive already proves the full homotopy escape identity. The exact whole-polynomial three-variable fixed-target fibre has ring C[t] x C[t,t^-1]^2 and cap seven. This blocks dimension-free nonescape from forward bounds, not a new plane-specific theorem. Keep source dimension and every marking explicit.')
    jobs['two-layer-controller-result']=dict(state='done',
        task='Reconstruct the two-homogeneous-layer polynomial inverse theorem including resonance, and preserve its exact support scope.',
        structural_contract=contract('theorem','Every normalized plane Keller map with at most two nonlinear ordinary homogeneous degrees is a single shear with explicit polynomial inverse.','All integers 2<=m<n, including n=2m-1, over C; original affine source and target; no claim to produce this support for arbitrary sources.','A complete inverse on the stated infinite support class, not a new exclusion of the entire minimum-RNS domain.','A resonant coefficient survives, the original affine adapter fails, or the third nonlinear layer of a genuine automorphism is silently discarded.'),
        result=PACKET+'/result.md',candidate=PACKET+'/result.md',review='pending',
        outcome='Author reconstruction only; no independent review or universal closing lemma claimed.')
    jobs['independent-two-layer-review']=dict(state='open',
        task='Reconstruct the two-layer proof from the original homogeneous equations and audit all scopes without accepting a source reduction.',
        structural_contract=contract('review','The two-layer inverse and both affine-transported inverse compositions are valid at exactly the written support hypothesis.','Every complex polynomial plane pair at the stated arbitrary-degree two-layer scope.','Certify only a scoped inverse theorem; leave JC2 and support-production unproved.','An algebraic dependence or resonant case is assumed, or a scoped pass is used to accept the unrestricted target.'),
        candidate=PACKET+'/result.md',review_policy='fresh-independent-Sol',review_gate=REVIEW)
    jobs['global-completion-controller-test']=dict(state='done',
        task='Execute the actual two-hyperplane comparison and a complete fixed-target polynomial escape control before using them in a global proof.',
        structural_contract=contract('falsifier','The tested nonescape and positivity inferences require additional hypotheses beyond bounded forward degree or an effective exceptional cycle.','All common plane resolutions for the explicit intersection identity; one exact whole three-variable polynomial family for the complete fixed-target fibre. These are separate scopes.','Expose the exact missing sign and nonescape bridges and recover archive provenance; no new general carrier or terminal claim.','The three-variable control is called a plane counterexample, classical homotopy escape is presented as new, or hyperplane totals are used as a ramification inequality.'),
        tests_claim='B0/architecture-restart-20261004/marked-nonescape-criterion',
        result=PACKET+'/result.md',candidate=PACKET+'/result.md',review='pending',
        outcome='Scoped controller audit only. General marked-nonescape and marked-intersection jobs stay open. No further finite-jet or layer census admitted.')
    outputs[AUTHORITY[1]]=replace_block(inputs[AUTHORITY[1]],p['id'],p)
    nq=load(outputs[AUTHORITY[1]])
    for old,new in zip(queue['packages'],nq['packages']):
        if old['id']!=p['id'] and old!=new: raise ValueError('Unrelated queue changed')
    for oldid,oldjob in next(k for k in queue['packages'] if k['id']==p['id'])['jobs'].items():
        if jobs[oldid]['state']!=oldjob['state']: raise ValueError('Old job state changed: '+oldid)
        if jobs[oldid].get('requires')!=oldjob.get('requires'): raise ValueError('Old review prerequisite changed')
    outputs[AUTHORITY[2]]=inputs[AUTHORITY[2]].rstrip()+'''\n\n## Global completion tests (2026-10-04; no unrestricted conclusion)\n\nThe `global-completion/` packet under `research/jobs/B0/architecture-restart-20261004/` reconstructs an explicit inverse theorem for at most two nonlinear homogeneous layers, including the resonance n=2m-1. Its support hypothesis has not been produced for an arbitrary Keller source; the result is author-only and has a separate review gate. It is not another completed sector toward an assumed finite cover.\n\nThe mixed-hyperplane calculation gives exactly `(H.D)^2 <= (d^2-mu)(-D^2)`. A nonzero effective source-exceptional cycle is not nef. No additional bound on the correctly marked cycle, same-centre conductor sign, or universal exclusion follows. Keep the full marked-pairing task open, but do not repeat this classical norm identity as its missing positivity theorem.\n\nThe September 9 `DIAGONAL.md`/`ATTEMPT.md` archive already proves the homotopy escape algebra. The new explicit fixed-target calculation on the inherited three-variable source has ring `C[t] x C[t,t^-1]^2`, source cap seven and constant Jacobian one. It reinforces the exact dimension boundary, not a new escape mechanism: formal vanishing and bounded forward degree do not by themselves give nonescape. An actual plane-specific marked constraint is still required. No canonical theorem status or review gate is promoted.\n'''
    return outputs,len(nodes)

def git(*args):
    return subprocess.check_output(['git','-C',str(ROOT),*args],stderr=subprocess.STDOUT,timeout=60)

def main():
    git('merge-base','--is-ancestor',BASE,'HEAD')
    for path in AUTHORITY+PROTECTED:
        if (ROOT/path).read_bytes()!=git('show',BASE+':'+path):
            raise ValueError('Reconcile changed authority first: '+path)
    inputs={p:(ROOT/p).read_text() for p in AUTHORITY}
    outputs,count=transform(inputs)
    manifest=dict(read_base=BASE,staged_input_commit=git('rev-parse','HEAD').decode().strip(),
                  independent_mathematical_review='NOT RUN',jc2_completed=False,inputs={},outputs={})
    for path in AUTHORITY+PROTECTED+['docs/full-normalization-ruling.md','docs/control-normalization.md','docs/research-reset-20261004.md']:
        data=git('show',BASE+':'+path)
        manifest['inputs'][path]=dict(ref=BASE,git_blob=git('rev-parse',BASE+':'+path).decode().strip(),sha256=hashlib.sha256(data).hexdigest())
    for name in ['DIAGONAL.md','ATTEMPT.md']:
        path='research/stafford-generalization-20260909/'+name
        data=git('show',ARCHIVE+':'+path)
        manifest['inputs'][path]=dict(ref=ARCHIVE,git_blob=git('rev-parse',ARCHIVE+':'+path).decode().strip(),sha256=hashlib.sha256(data).hexdigest())
    for name in ['result.md','verify.py','checks.json']:
        data=(ROOT/PACKET/name).read_bytes()
        manifest['outputs'][name]=dict(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    for path,text in outputs.items():
        if (ROOT/path).read_text()!=inputs[path]: raise ValueError('Concurrent file change: '+path)
    for path,text in outputs.items(): (ROOT/path).write_text(text)
    for path in PROTECTED:
        if (ROOT/path).read_bytes()!=git('show',BASE+':'+path): raise ValueError('Protected bytes changed')
    (ROOT/PACKET/'freeze.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    receipt=dict(base=BASE,old_statuses_preserved=count,new_author_nodes=1,new_review_gates=1,
                 mathematical_gates_accepted=0,old_job_states_and_prerequisites_preserved=True,
                 routes_target_plan_priors_preserved=True,mathematical_workers_launched=0,jc2_completed=False)
    (ROOT/CONTROL/'integration.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    print(json.dumps(receipt,sort_keys=True))

if __name__=='__main__': main()
