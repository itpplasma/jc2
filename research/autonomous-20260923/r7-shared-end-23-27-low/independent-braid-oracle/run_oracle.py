"""Run from repository root; every calculation has a 120-second process limit."""
import subprocess, os, json, time, hashlib
from pathlib import Path
D=Path(__file__).parent
runs=[]
def run(args, name, settings=None):
    env=dict(os.environ,BMA='2',BMB='0',BMV='1')
    env.update(settings or {})
    start=time.monotonic()
    with (D/name).open('w') as f:
        p=subprocess.run(['timeout','120']+args,env=env,stdout=f,stderr=subprocess.STDOUT)
    runs.append({'command':['timeout','120']+args,'env':{k:env[k] for k in ['BMA','BMB','BMV','BM_PARAMETER'] if k in env},'log':name,'exit_code':p.returncode,'seconds':round(time.monotonic()-start,3)})
    (D/'runs.json').write_text(json.dumps(runs,indent=2)+'\n')
    return p.returncode
for label,settings in [('initial',{'BMA':'5/17','BMB':'-3/19','BM_PARAMETER':'0'}),('projection',{'BM_PARAMETER':'0'})]:
    rc=run(['sage','-python',str(D/'bm_oracle.py'),'A2A6',str(D/'unused_failure.g')],f'log_A2A6_{label}_failure.txt',settings)
    assert rc!=0
for case in ['A2A6','A1A6','cusp','parallel']:
    assert run(['sage','-python',str(D/'bm_oracle.py'),case,str(D/f'pres_{case}.g')],f'log_{case}.txt')==0
    assert run(['sage','--gap','-q',str(D/f'run_{case}.g')],f'gap_{case}.txt')==0
    if case in ['A2A6','A1A6']:
        assert run(['sage','--gap','-q',str(D/f'export_{case}.g')],f'words_{case}.txt')==0
assert run(['python3',str(D/'verify_words.py')],'word_certificate.json')==0
print(json.dumps({'runs':len(runs),'expected_failures':2,'successful_runs':len(runs)-2}))
