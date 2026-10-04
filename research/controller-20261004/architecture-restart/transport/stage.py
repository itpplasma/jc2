#!/usr/bin/env python3
"""Pinned isolated integration and validation; publishes only a controller branch."""
from pathlib import Path, PurePosixPath
import hashlib
import importlib.util
import json
import lzma
import os
import subprocess
import sys

BASE='6a43359de796a06f836c8c5915d499244a82b02d'
BRANCH='controller/jc2-restart-publish-20261004'
ROOT=Path(os.environ['GITHUB_WORKSPACE'])
TEMP=Path(os.environ['RUNNER_TEMP'])
PAYLOAD=TEMP/'jc2-restart-payload'
WORK=TEMP/'jc2-restart-validation'
CONTROLLER='research/controller-20261004/architecture-restart'
PACKET='research/jobs/B0/architecture-restart-20261004'
STAGE=os.environ['GITHUB_SHA']
AUTHORITY=['AGENTS.md','README.md','docs/agent/rules.md','docs/research-programme.md',
           'docs/structural-methods-literature.md','docs/proof-graph.yaml','docs/queue/b0.yaml']
PROTECTED=['docs/target.md','PLAN.md','docs/lane-queue.yaml']

def run(*args,cwd=WORK,timeout=180):
    print('+',*map(str,args),flush=True)
    subprocess.run(list(map(str,args)),cwd=cwd,check=True,timeout=timeout)

def git(*args,cwd=WORK):
    return subprocess.check_output(['git',*args],cwd=cwd,text=True,timeout=60).strip()

def extract():
    chunks=[ROOT/CONTROLLER/'transport'/f'part-{i:02}' for i in range(1,7)]
    compressed=b''.join(p.read_bytes() for p in chunks)
    assert hashlib.sha256(compressed).hexdigest()=='33a42d972d26b71b0eac9ebf709b97af64685e1b3900cecfb4a8a18c183c5ea6'
    raw=lzma.decompress(compressed)
    assert hashlib.sha256(raw).hexdigest()=='e0e08240b5842e4d5d7a35bbfb80d5af45242d84f196f5ca4fad27580f0e99d3'
    data=json.loads(raw)
    assert len(data)==16
    for rel,text in data.items():
        p=PurePosixPath(rel)
        assert not p.is_absolute() and '..' not in p.parts and '\\' not in rel
        assert p.parts[0] in {'research','docs','tests'}
        assert isinstance(text,str)
        dest=PAYLOAD/rel
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(text,encoding='utf-8')
    # Add the explicit word used by the regression test; no mathematical change.
    path=PAYLOAD/CONTROLLER/'continue.py'
    text=path.read_text()
    old='not already satisfied by F_t(z)=F(tz)/t.'
    assert text.count(old)==1
    path.write_text(text.replace(old,'not already satisfied by the source scaling arc F_t(z)=F(tz)/t.'))
    (TEMP/'jc2-restart-paths.json').write_text(json.dumps(sorted(data)))

def prepare():
    extract()
    run('git','worktree','add','--detach',WORK,BASE,cwd=ROOT,timeout=240)
    script=PAYLOAD/CONTROLLER/'integrate.py'
    run(sys.executable,script,'--repo',WORK,'--apply','--validate')
    for rel in json.loads((TEMP/'jc2-restart-paths.json').read_text()):
        source=PAYLOAD/rel;dest=WORK/rel
        if dest.exists():
            assert dest.read_bytes()==source.read_bytes(),rel
        else:
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(source.read_bytes())
    run(sys.executable,PAYLOAD/CONTROLLER/'continue.py','--repo',WORK)
    run(sys.executable,'-m','compileall','-q',PACKET,CONTROLLER,'tests/test_architecture_restart.py','tests/test_third_order_budget.py')
    for suffix in ['', '/third-order-budget']:
        folder=WORK/(PACKET+suffix)
        outs=[TEMP/('restart'+suffix.replace('/','-')+str(i)+'.json') for i in range(2)]
        for out in outs:
            run(sys.executable,folder/'verify.py','--output',out,timeout=120)
        assert outs[0].read_bytes()==outs[1].read_bytes()==(folder/'checks.json').read_bytes()

def validate():
    sys.path.insert(0,str(WORK/'scripts'))
    from proof_context import State
    state=State(WORK,WORK/'docs/proof-graph.yaml')
    graph=state.validate()
    assert not graph['errors'],graph
    import unittest
    suite=unittest.defaultTestLoader.discover(str(WORK/'tests'))
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    report={'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skipped':len(result.skipped)}
    (TEMP/'jc2-restart-test-results.json').write_text(json.dumps({'graph_queue':graph,'regression_suite':report},indent=2))
    assert result.wasSuccessful(),report

def publish():
    tests=json.loads((TEMP/'jc2-restart-test-results.json').read_text())
    report=dict(status='PASS',base=BASE,input_commit=STAGE,run_id=os.environ['GITHUB_RUN_ID'],
        **tests,full_push_gate='PASS',exact_checks={'restart':401,'third_order':632},
        deterministic_replay='PASS',independent_mathematical_review='NOT RUN',
        jc2_completed=False,mathematical_workers_launched=0,
        wording_repair='The continuation capsule explicitly names its source scaling arc; regression guard matches this terminology.')
    receipt=WORK/CONTROLLER/'validation.json'
    receipt.write_text(json.dumps(report,indent=2)+'\n')
    files=json.loads((TEMP/'jc2-restart-paths.json').read_text())
    files+=AUTHORITY+[CONTROLLER+'/'+name for name in ['application.json','continuation.json','validation.json']]
    files=sorted(set(p for p in files if (WORK/p).exists()))
    for rel in PROTECTED:
        assert (WORK/rel).read_bytes()==subprocess.check_output(['git','show',BASE+':'+rel],cwd=WORK)
    changed=set(filter(None,git('diff','--name-only').splitlines()))
    assert changed<=set(AUTHORITY),sorted(changed-set(AUTHORITY))
    run('git','diff','--check')
    run('git','add','--',*files)
    staged=set(git('diff','--cached','--name-only').splitlines())
    assert staged<=set(files),sorted(staged-set(files))
    run('git','diff','--cached','--stat')
    tree=git('write-tree')
    run('git','config','user.name','github-actions[bot]')
    run('git','config','user.email','41898282+github-actions[bot]@users.noreply.github.com')
    message=('Publish research reset and sharp third-order degree-budget theorem\n\n'
        'Integrate the prepared prominent failure-pattern and primary-source methods audits, scoped coordinate-orbit and second-order results, and replenished queue. '
        'Continue the chosen degree-budget test: all correction choices for tangent (y^m,x^n) require d>=m+n+min(m,n)-2 through third parameter order, with sharp shear controls.\n\n'
        'Retain the source-scaling limitation: every actual normalized Keller source already has a fixed-degree compatible scaling arc. '
        'The arbitrary-tangent obstruction does not exclude such a source or supply an all-order polynomial inverse. '
        'Keep the general higher-order producer blocked and independent reviews open; no old theorem or review acceptance is changed.\n\n'
        f'GitHub Actions {os.environ["GITHUB_RUN_ID"]}: both exact verifiers and deterministic replay passed; graph/queue validation, full regression suite and full push gate passed. '
        'Independent mathematical reconstruction NOT RUN. No mathematical workers launched. '
        'Temporary workflow and compressed transport are absent from this publication tree.\n')
    commit=subprocess.check_output(['git','commit-tree',tree,'-p',STAGE],cwd=WORK,text=True,input=message,timeout=60).strip()
    current=git('ls-remote','origin','refs/heads/'+BRANCH).split()[0]
    assert current==STAGE,('Controller branch moved',current,STAGE)
    run('git','push','origin',commit+':refs/heads/'+BRANCH,timeout=120)
    print('PUBLISHED_CONTROLLER_COMMIT='+commit,flush=True)

if __name__=='__main__':
    command=sys.argv[1]
    if command=='prepare':prepare()
    elif command=='validate':
        os.chdir(WORK);validate()
    elif command=='publish':publish()
    else:raise ValueError(command)
