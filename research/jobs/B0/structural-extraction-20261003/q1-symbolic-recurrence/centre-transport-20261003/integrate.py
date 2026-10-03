#!/usr/bin/env python3
"""Surgical author-result integration; no mathematical promotion."""
from __future__ import annotations
import copy
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import yaml
BASE='26c3682f2c71ec08bcfe08eae85e6bbc91eb9932'
PACKET='research/jobs/B0/structural-extraction-20261003/q1-symbolic-recurrence/centre-transport-20261003'
NODE='B0_CENTER_TRANSPORT_20261003'
GATE='B0_REVIEW_CENTER_TRANSPORT'

def git(*args):
    return subprocess.check_output(['git',*args],text=True)

def block(text,ident,edit):
    pat=re.compile(r'^- id: '+re.escape(ident)+r'\n.*?(?=^- id: |\Z)',re.M|re.S)
    found=list(pat.finditer(text))
    assert len(found)==1,(ident,len(found))
    m=found[0]
    data=yaml.safe_load(m.group())[0]
    edit(data)
    return text[:m.start()]+yaml.safe_dump([data],sort_keys=False,allow_unicode=True,width=100)+text[m.end():]

def main():
    paths=['docs/proof-graph.yaml','docs/queue/b0.yaml','docs/research-programme.md']
    initial={p:Path(p).read_text() for p in paths}
    for p in paths:
        assert initial[p]==git('show',f'{BASE}:{p}'),f'Changed canonical input: {p}'
    before=yaml.safe_load(initial[paths[0]])
    old_status={n['id']:n.get('status') for n in before['nodes']}
    assert NODE not in old_status and GATE not in old_status
    target=Path('docs/target.md').read_bytes()
    prior=Path('docs/lane-queue.yaml').read_bytes()
    added=[{'id':NODE,'status':'OPEN','kind':'author-result','gate_accepted':False,
        'statement':'Author all-N centre-transport theorem: the same-source target translations preserve R,A,I,T,IT,mu and every gcd-breaking exponent/coefficient, while N has an exact at-most-three-stratum centre law and N<d can occur only at one distinguished centre.',
        'boundary':'Independent mathematical review NOT RUN. This classifies centres of one source, not all sources. No low-N selector, full-fibre guarantee at the distinguished centre, IT vanishing, or JC2 closure is proved.',
        'next_test':'Reconstruct the binomial cutoff, source-gap preservation, invariant full/precritical flags and isolated low-N centre before using this to refine a universal source obstruction.',
        'evidence_refs':['B0_Q1_COMMON_SOURCE_GAP','B0_GENERAL_PHI_EXACT_INITIAL_RING'],
        'review':'pending','files':[PACKET+'/result.md',PACKET+'/transport.py',PACKET+'/verify.py',PACKET+'/freeze.json']},
        {'id':GATE,'status':'OPEN','kind':'review-gate','gate_accepted':False,
        'statement':'Fresh independent reconstruction of the all-N centre-transport packet, including actual-source cutoff uniqueness and full-fibre scope.',
        'boundary':'Controller derivation, exact checks and a completed job do not accept this gate.',
        'evidence_refs':[NODE],'review':'pending','files':[PACKET+'/result.md',PACKET+'/freeze.json']}]
    graph=initial[paths[0]]
    assert graph.count('\nnodes:\n')==1
    graph=graph.replace('\nnodes:\n','\nnodes:\n'+yaml.safe_dump(added,sort_keys=False,allow_unicode=True,width=100),1)
    def consumer(n):
        n.setdefault('evidence_refs',[]).append(NODE)
    graph=block(graph,'B0_NEW_GLOBAL_INPUT',consumer)
    qtext=initial[paths[1]]
    oldq=yaml.safe_load(qtext)
    oldjobs={f"{p['id']}/{j}":copy.deepcopy(v) for p in oldq['packages'] for j,v in p['jobs'].items()}
    def extraction(p):
        j=p['jobs']['q1-symbolic-recurrence']
        j.update(state='narrowed',candidate=PACKET+'/result.md',result=PACKET+'/result.md',review='pending',
            outcome='Author exact all-N centering action and characteristic-flag invariance obtained. No source excluded; arbitrary-N obstruction and IT=0 remain unproved.',
            task='After the exact centre-transport theorem is independently reconstructed, derive a uniform source restriction on the unchanged characteristic flag and the full-fibre marking of the distinguished centre; do not assume target translations lower that flag.')
        j.setdefault('requires',[]).append(GATE)
        j['structural_contract'].update(
            claim='A source-specific restriction on centre-invariant characteristic data yields a uniform q=1 obstruction or a lawful reduction outside mere target translations.',
            gain='The centre-transport interface is explicit; discharge the remaining source selector or boundary constraint rather than enumerate N.',
            failure='A finite partition of centres is called a finite source classification, or the distinguished centre is assumed to contain all mu sheets.')
        p['jobs']['q1-n3-falsifier']['note']+=' The centre-transport author result must be reviewed; changing centre cannot silently preserve N. No new fixed-N search is admitted.'
    qtext=block(qtext,'structural-extraction-20261003',extraction)
    def reviews(p):
        p['target']='Independently reconstruct exact author packets before any canonical consumption; finite tests do not supply review.'
        assert 'centre-transport' not in p['jobs']
        p['jobs']['centre-transport']={'state':'open',
            'task':'Independently reconstruct the exact target-centre action, preservation of the actual common gap, invariance of full and precritical characteristic flags, and the low-N single-centre theorem; check the fibre guard and do not promote a source classification.',
            'structural_contract':{'kind':'review','claim':'The attached all-N theorem is independently reconstructed at its exact source and coefficient hypotheses.',
                'quantifiers':'Every admitted common-gap polynomial Keller source, all d,e and all target translations; formal controls are not source realizations.',
                'gain':'Certify one uniform centre-transport interface for the symbolic source programme, not another isolated-N exclusion.',
                'failure':'A discarded tail reenters the cutoff, a characteristic coefficient changes, or a full retained fibre at the distinguished centre is assumed.'},
            'candidate':PACKET+'/result.md','review_policy':'fresh-independent-Sol','review_gate':GATE}
    qtext=block(qtext,'structural-reviews-20261003',reviews)
    addition='''\n## Exact centre-transport continuation (author-only, 2026-10-03)\n\nThe new packet under `research/jobs/B0/structural-extraction-20261003/q1-symbolic-recurrence/centre-transport-20261003/` derives the finite binomial action on every common-Phi coefficient. Target translations preserve the literal R, A, I, T and IT as well as the full and precritical gcd-breaking flags, but can change N. The author proof gives at most three centre strata: generic centres have N>=e, and N<d is possible at only one distinguished centre. This classifies centres of ONE source, not hypothetical sources.\n\nDo not combine an N=2 or N=3 result with a generic full-fibre recentering without the exact adapter. This does not refute a conditional N=2 theorem at its original full centre. The remaining low-N selector and full-fibre premise are separate obligations. Structural extraction targets the invariant characteristic data and fibre marking, not an N-descent under translations. The new packet and its review gate remain OPEN; no IT-vanishing or upper-law theorem was obtained.\n'''
    Path(paths[0]).write_text(graph)
    Path(paths[1]).write_text(qtext)
    Path(paths[2]).write_text(initial[paths[2]].rstrip()+'\n'+addition)
    inputs=['research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md',
            'research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-audit.md',
            'research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/projectable-euler-20261002/result.md',
            'research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/linear-euler-fibre-20261003/result.md',
            'research/jobs/B0/structural-global-20261003/ramification-dictionary/result.md']
    freeze={'base_commit':BASE,'input_sha256':{p:hashlib.sha256(git('show',f'{BASE}:{p}').encode()).hexdigest() for p in inputs},
        'packet_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path(PACKET).glob('*.py')},
        'author_result_sha256':hashlib.sha256(Path(PACKET+'/result.md').read_bytes()).hexdigest(),
        'independent_mathematical_review':'NOT RUN','JC2':'OPEN'}
    Path(PACKET+'/freeze.json').write_text(json.dumps(freeze,indent=2)+'\n')
    idx={n['id']:n for n in yaml.safe_load(graph)['nodes']}
    assert all(idx[k].get('status')==s for k,s in old_status.items())
    assert not idx[NODE]['gate_accepted'] and not idx[GATE]['gate_accepted']
    assert Path('docs/target.md').read_bytes()==target and Path('docs/lane-queue.yaml').read_bytes()==prior
    newq=yaml.safe_load(qtext)
    newjobs={f"{p['id']}/{j}":v for p in newq['packages'] for j,v in p['jobs'].items()}
    assert oldjobs.keys()<=newjobs.keys()
    changed={'structural-extraction-20261003/q1-symbolic-recurrence','structural-extraction-20261003/q1-n3-falsifier'}
    assert all(v==newjobs[k] for k,v in oldjobs.items() if k not in changed)
    sys.path.insert(0,'scripts')
    from proof_context import State
    state=State(); validation=state.validate()
    assert not validation['errors'],validation['errors']
    assert not state.accepted(NODE) and not state.accepted(GATE)
    key='B0/structural-extraction-20261003/q1-symbolic-recurrence'
    assert 'gate:'+GATE in state.lane_queue.readiness(state.lane_queue.jobs[key])['blocked_by']
    receipt={'base_commit':BASE,'graph_and_queue_errors':validation['errors'],
        'existing_statuses_preserved':True,'target_and_priors_preserved':True,'existing_job_ids_preserved':True,
        'new_author_result':NODE,'new_review_gate':GATE,'review_gate_accepted':False,
        'independent_mathematical_review':'NOT RUN','unrestricted_proof_obtained':False,'agents_launched':0}
    Path(PACKET+'/integration-validation.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,indent=2))

if __name__=='__main__':
    main()
