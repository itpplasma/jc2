"""Independent domain and restart-state behavioral controls."""
import hashlib,json,subprocess,sys,tempfile
from pathlib import Path
import domain,worker
checks=0
assert domain.TOTAL==195000000;checks+=1
seen=set()
for i,(pivot,d) in enumerate(domain.DIRECTIONS):
 assert d[pivot]==1 and all(v==0 for v in d[:pivot]) and sum(v!=0 for v in d)>=2;assert tuple(d) not in seen;seen.add(tuple(d));checks+=2
for case in (0,15,16,49999,50000,1234567,domain.TOTAL-1):
 d=domain.decode(case);assert d['base'][d['pivot']]==0;checks+=1
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);src=root/'source.json';out=root/'output.json'
 # f=T,g=0 over T(T-1): exact fibers at0 have every Y; at1 no Y.
 data={'alpha':5,'beta':9,'a':1,'b':1,'base':[0]*6,'direction':[0,0,0,0,0,1],'first':[['0','1']],'second':[],'projected_gcd':['0','-1','1'],'status':'PROJECTED_LOCUS_LIFT_PENDING'}
 src.write_text(json.dumps(data));worker.resume(src,out);got=json.loads(out.read_text());assert not got['pending'] and got['status']=='PROJECTED_LOCUS_COMPUTED';checks+=1
 fibers={}
 for f in got['factors']:
  q=[int(v) for v in f['factor']];root_value=-q[0]//q[1];fibers[root_value]=f['remaining_common_degree']
 assert fibers=={0:-1,1:0};checks+=1
 # Crash after final stratum checkpoint before final status promotion.
 got['status']='INCREMENTAL_LIFT_PENDING';out.write_text(json.dumps(got));worker.resume(src,out);assert json.loads(out.read_text())['status']=='PROJECTED_LOCUS_COMPUTED';checks+=1
 # A closed axis never reads/reconstructs absent source polynomial data.
 (root/'line-05.json').write_text('not polynomial JSON; must not be parsed for a proven closed input')
 (root/'line-05.classification.json').write_text(json.dumps({'status':'ALL_COMPLEX_HIGH_LINE_EXCLUDED','input_sha256':hashlib.sha256((root/'line-05.json').read_bytes()).hexdigest(),'postprocess_sha256':hashlib.sha256((worker.LOCUS/'postprocess.py').read_bytes()).hexdigest(),'full_tail_source_sha256':hashlib.sha256((worker.LOCUS/'full_tail_locus.py').read_bytes()).hexdigest()}))
 r=subprocess.run([sys.executable,str(Path(__file__).with_name('run_task.py')),'--mode','resume','--index','5','--source',str(root),'--output',str(root/'run'),'--budget','1'],capture_output=True,text=True,check=True)
 assert json.loads(r.stdout)['status']=='SKIPPED_PREVIOUSLY_CLOSED';checks+=1
result={'status':'PASS','checks':checks,'behavior':'unique canonical multi-high directions; exact two-point zero-divisor split; crash recovery after last factor; closed-axis skip without source access','domain_sha256':domain.DOMAIN_SHA,'sources':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path(__file__).parent.glob('*.py')}}
Path(__file__).with_name('check-evidence.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
