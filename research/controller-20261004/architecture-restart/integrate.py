#!/usr/bin/env python3
"""Apply the pinned research reset; never commit, push, launch workers, or accept a proof gate.

Default is a dry run. --apply writes the prepared changes. --validate additionally
runs the repository's actual graph/queue validator after applying. This script
must refuse a moved base rather than overwrite concurrent work.
"""
from __future__ import annotations
import argparse
import copy
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import yaml

BASE='6a43359de796a06f836c8c5915d499244a82b02d'
PACKET='research/jobs/B0/architecture-restart-20261004'
CONTROLLER='research/controller-20261004/architecture-restart'
SOURCE_ROOT=Path(__file__).resolve().parents[3]
AUTHORITY=['AGENTS.md','docs/agent/rules.md','docs/research-programme.md',
           'docs/structural-methods-literature.md','docs/proof-graph.yaml','docs/queue/b0.yaml']
PROTECTED=['docs/target.md','PLAN.md','docs/lane-queue.yaml']
PAYLOAD=['docs/research-reset-20261004.md','docs/breakthrough-methods-20261004.md',
         PACKET+'/result.md',PACKET+'/verify.py',PACKET+'/checks.json',PACKET+'/sources.json',
         PACKET+'/queue-package.yaml',PACKET+'/freeze.json',CONTROLLER+'/integrate.py','tests/test_architecture_restart.py']
AUTHOR_IDS=['B0_COORDINATE_ORBIT_AUTHOR_20261004','B0_DEGREE_BUDGET_AUTHOR_20261004']
REVIEW_IDS=['B0_REVIEW_COORDINATE_ORBIT_20261004','B0_REVIEW_DEGREE_BUDGET_20261004']

class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self,node,deep=False):
        self.flatten_mapping(node); out={}
        for kn,vn in node.value:
            k=self.construct_object(kn,deep=deep)
            if k in out: raise ValueError('Duplicate YAML key: '+str(k))
            out[k]=self.construct_object(vn,deep=deep)
        return out

def load(text): return yaml.load(text,Loader=UniqueLoader)

def git(repo,*args):
    p=subprocess.run(['git','-C',str(repo),*args],capture_output=True,timeout=60)
    if p.returncode: raise ValueError(p.stderr.decode(errors='replace').strip())
    return p.stdout

def replace_block(text,key,value):
    pat=r'^- id: '+re.escape(key)+r'\n.*?(?=^- id: |^[A-Za-z_][\w-]*:|\Z)'
    hits=list(re.finditer(pat,text,re.M|re.S))
    if len(hits)!=1: raise ValueError('Ambiguous block: '+key)
    m=hits[0]
    return text[:m.start()]+yaml.safe_dump([value],sort_keys=False,width=106)+text[m.end():]

def banner(text,note):
    if 'CURRENT RESET 2026-10-04' in text: raise ValueError('Reset already integrated')
    first,sep,rest=text.partition('\n')
    if not sep or not first.startswith('#'): raise ValueError('Expected Markdown heading')
    return first+'\n\n> **CURRENT RESET 2026-10-04.** '+note+'\n'+rest

def transform(inputs,queue_package):
    """Pure transform used by both fixture tests and real integration."""
    out=dict(inputs); before=load(inputs['docs/proof-graph.yaml'])
    nodes={n['id']:n for n in before['nodes']}
    if any(k in nodes for k in AUTHOR_IDS+REVIEW_IDS): raise ValueError('Reset nodes already present')
    statements=[
      'Author application of plane normal form: complete two-sided coordinate-orbit degree barrier for literal closed RNS rectangles, including temporary degree peaks and a scoped gcd-criterion reachability audit.',
      'Author degree-budget result: the exact quadratic second-order obstruction in a fixed polynomial degree space, its high-degree homogeneous shear consequence, and known-type degree-gap calibration.'
    ]
    bounds=[
      'No new unrestricted source exclusion. The result blocks the specified coordinate-orbit degree descent, not all source constructions or useful degree increases. Classical normal form and the existing gcd criterion are credited.',
      'Only order-two compatibility is computed generally; higher-order and arbitrary-source factorization remain unproved. Identity-base image is not transported to arbitrary Keller sources. The gap endpoint has prior art.'
    ]
    additions=[]
    for a,r,statement,boundary in zip(AUTHOR_IDS,REVIEW_IDS,statements,bounds):
        additions += [dict(id=a,status='OPEN',kind='author-result',source_ref=BASE,gate_accepted=False,
                          statement=statement,boundary=boundary,review='pending',files=[PACKET+'/result.md',PACKET+'/verify.py',PACKET+'/checks.json',PACKET+'/freeze.json']),
                      dict(id=r,status='OPEN',kind='review-gate',source_ref=BASE,gate_accepted=False,
                          statement='Independently reconstruct the exact scope and argument of '+a+'.',
                          boundary='A review may certify only the stated result; it cannot accept a global closing law or the all-order factorization premise.',review='pending',files=[PACKET+'/result.md',PACKET+'/sources.json'])]
    text=inputs['docs/proof-graph.yaml']
    if text.count('\nresearch_links:')!=1: raise ValueError('Ambiguous graph insertion point')
    text=text.replace('\nresearch_links:','\n'+yaml.safe_dump(additions,sort_keys=False,width=106)+'research_links:',1)
    root=copy.deepcopy(nodes['B0_NEW_GLOBAL_INPUT'])
    root['next_test']=('Read docs/research-reset-20261004.md before another interface or scalar-defect continuation. '
       'The completed coordinate-orbit and fixed-degree quadratic tests are author-only. '
       'Review them separately; attack a degree-controlled all-order, marked-nonescape or actual mixed-pairing discriminator. '
       'Do not infer an inverse from a tangent, finite jet, normal form outside its scope or an unproved sign.')
    root['evidence_refs']=list(dict.fromkeys(root.get('evidence_refs',[])+AUTHOR_IDS))
    text=replace_block(text,root['id'],root)
    after=load(text); anodes={n['id']:n for n in after['nodes']}
    if len(anodes)!=len(after['nodes']): raise ValueError('Duplicate node IDs')
    for key,old in nodes.items():
        if (anodes[key]['status'],anodes[key].get('gate_accepted'))!=(old['status'],old.get('gate_accepted')):
            raise ValueError('Old mathematical status changed: '+key)
    if after.get('routes')!=before.get('routes'): raise ValueError('Routes changed')
    if anodes.get('GLOBAL_CLOSING_LEMMA',{}).get('requires')!=nodes.get('GLOBAL_CLOSING_LEMMA',{}).get('requires'):
        raise ValueError('Closing OR changed')
    out['docs/proof-graph.yaml']=text
    q=load(inputs['docs/queue/b0.yaml'])
    if any(p['id']==queue_package['id'] for p in q['packages']): raise ValueError('Queue already replenished')
    out['docs/queue/b0.yaml']=inputs['docs/queue/b0.yaml'].rstrip()+'\n'+yaml.safe_dump([queue_package],sort_keys=False,width=106)
    newq=load(out['docs/queue/b0.yaml'])
    if newq['packages'][:-1]!=q['packages']: raise ValueError('Old queue packages changed')
    note='Read `docs/research-reset-20261004.md` and the primary-source `docs/breakthrough-methods-20261004.md`. No finite check or author packet accepts a theorem gate.'
    for path in AUTHORITY[:4]: out[path]=banner(inputs[path],note)
    rules='''\n## Scope of the restart protocol\n\nTreat two failures as a controller review checkpoint, not a theorem that a method\nis exhausted. A verified new premise can revive an old method. Conversely,\nchanging functors or naming a new defect is not new mathematical information.\nPermit concrete exploratory discriminators with exact source/degree budgets and\na stated potential terminal adapter; do not require discovery to assume its own\nclosing theorem. Existing review, source-preservation and ownership rules remain\nin force. Current OR routes are not an exhaustive theorem about all possible\nproofs. Any genuinely new direct inverse route still requires its full adapter.\n\nThe original unrestricted formal-Hamiltonian no-go does not cover a fixed\npolynomial degree budget. The new degree-budget theorem computes order two only,\nnot a global inverse. Read the whole-orbit barrier before promising a degree\ndescent by source and target automorphisms on a literal rectangular source.\n'''
    rt=out['docs/agent/rules.md']
    # Reconcile the older positive protocol in place, not by contradictory append-only instructions.
    a=rt.find('5. **Terminal-edge contract.**')
    b=rt.find('Apply the rule **change representation before improving the estimate**',a)
    if a<0 or b<0: raise ValueError('Paradigm protocol anchor changed; reconcile manually')
    replacement="""5. **Two-stage contract.** Distinguish an explicit bounded design discriminator
   from a proposed terminal theorem. A design must state its exact carrier,
   source/degree budget, first new mathematical question, expected possible
   consequence and falsifier. It need not assume that its final adapter already
   exists. A terminal claim must supply that adapter and all its quantifiers.
6. **Selection.** Choose one immediate mathematical mechanism. Keep genuinely
   different alternatives as explicit designs or blocked fallbacks, not cosmetic
   replicas or a quota of jobs. If none poses a new testable mathematical
   question, record the precise block instead of manufacturing filler.

"""
    rt=rt[:a]+replacement+rt[b:]
    a=rt.find('Apply the rule **change representation before improving the estimate**')
    b=rt.find('Controls are a **hypothesis-difference machine**',a)
    if a<0 or b<0: raise ValueError('Representation audit anchor changed')
    rt=rt[:a]+"""After repeated bridge failure, audit the representation BEFORE another
estimate. A substantive repair using a newly verified premise can be preferable
to a category change; historical precedent does not demand novelty of language.
Larger cutoffs or a renamed object are insufficient without new information.

"""+rt[b:]
    out['docs/agent/rules.md']=rt.rstrip()+'\n'+rules
    out['docs/research-programme.md']=out['docs/research-programme.md'].rstrip()+'''\n\n## Executed restart (2026-10-04)\n\nThe new package `research/jobs/B0/architecture-restart-20261004/result.md` executes\nthe full coordinate-orbit and fixed-degree quadratic deformation tests. Their\nstatements are author-only. The first blocks a particular orbit descent; the\nsecond distinguishes degree-bounded two-jets from unrestricted formal flows.\nNeither supplies the missing marked sign or all-order source factorization.\nThe replenished queue has exact reviews and three distinct follow-up designs,\nnot a fixed-N campaign, a new probability score, or a worker launch.\n'''
    return out

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--repo',type=Path,default=SOURCE_ROOT)
    ap.add_argument('--apply',action='store_true'); ap.add_argument('--validate',action='store_true')
    args=ap.parse_args(); repo=args.repo.resolve()
    if git(repo,'rev-parse','HEAD').decode().strip()!=BASE: raise ValueError('HEAD moved: reconcile this patch with the new main first')
    # Refuse dirty shared authority; do not inspect or modify unrelated work.
    for rel in AUTHORITY+PROTECTED:
        if (repo/rel).read_bytes()!=git(repo,'show',BASE+':'+rel): raise ValueError('Changed authority/protected path: '+rel)
    sources=json.loads((SOURCE_ROOT/PACKET/'sources.json').read_text())
    for row in sources['repo_inputs']:
        actual=git(repo,'rev-parse',BASE+':'+row['path']).decode().strip()
        if actual!=row['git_blob']: raise ValueError('Frozen source hash mismatch: '+row['path'])
    inputs={rel:(repo/rel).read_text() for rel in AUTHORITY}
    outputs=transform(inputs,load((SOURCE_ROOT/PACKET/'queue-package.yaml').read_text()))
    planned={k:v.encode() for k,v in outputs.items()}
    for rel in PAYLOAD:
        src=(SOURCE_ROOT/rel).read_bytes(); dest=repo/rel
        if dest.exists() and dest.read_bytes()!=src: raise ValueError('Existing new path differs: '+rel)
        planned[rel]=src
    if (repo/'README.md').exists():
        rel='README.md'
        if (repo/rel).read_bytes()!=git(repo,'show',BASE+':'+rel): raise ValueError('README changed')
        text=(repo/rel).read_text()
        planned[rel]=banner(text,'Start with `docs/research-reset-20261004.md`; primary-source mechanisms and the executed degree-budget test are linked there. JC2 remains unproved.').encode()
    print(json.dumps({'base':BASE,'apply':args.apply,'paths':sorted(planned),'new_queue_jobs':9,
                      'status_promotions':0,'workers_launched':0,'push_performed':False},indent=2))
    for rel in planned:
        if not (repo/rel).resolve().is_relative_to(repo): raise ValueError('Path escapes repository: '+rel)
    if not args.apply:
        if args.validate: raise ValueError('--validate requires --apply')
        return
    protected={rel:(repo/rel).read_bytes() for rel in PROTECTED}
    oldbytes={rel:(repo/rel).read_bytes() if (repo/rel).exists() else None for rel in planned}
    try:
        for rel,data in planned.items():
            path=repo/rel; path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(data)
        for rel,data in protected.items():
            if (repo/rel).read_bytes()!=data: raise ValueError('Protected path changed: '+rel)
        if args.validate:
            script="import sys;sys.path.insert(0,'scripts');from proof_context import State;s=State();r=s.validate();print(r);assert not r['errors']"
            subprocess.run([sys.executable,'-c',script],cwd=repo,check=True,timeout=120)
    except Exception:
        # Roll back ONLY our bytes; never overwrite a concurrent change.
        for rel,data in planned.items():
            path=repo/rel
            if path.exists() and path.read_bytes()==data:
                if oldbytes[rel] is None: path.unlink()
                else: path.write_bytes(oldbytes[rel])
        raise
    receipt=dict(base=BASE,applied_paths=sorted(planned),status_promotions=0,push_performed=False,
                 repository_graph_validation='PASS' if args.validate else 'NOT RUN',
                 independent_mathematical_review='NOT RUN',jc2_completed=False)
    (repo/CONTROLLER/'application.json').write_text(json.dumps(receipt,indent=2)+'\n')

if __name__=='__main__':
    try: main()
    except (ValueError,OSError,subprocess.SubprocessError) as exc:
        print('integration refused: '+str(exc),file=sys.stderr); raise SystemExit(2)
