"""Adversarial process-boundary controls for stale outputs and corrupt state."""
import hashlib,json,subprocess,sys,tempfile
from pathlib import Path
import run_task,worker
checks=0
with tempfile.TemporaryDirectory() as tmp:
 r=Path(tmp);source=r/'source';source.mkdir();out=r/'out';out.mkdir()
 data={'alpha':5,'beta':9,'a':1,'b':1,'base':[0]*6,'direction':[0,0,0,0,0,1],'first':[['0','1']],'second':[],'projected_gcd':['0','-1','1'],'status':'PROJECTED_LOCUS_LIFT_PENDING'}
 (source/'line-00.json').write_text(json.dumps(data))
 # A stale successful output cannot override a failed worker execution.
 (out/'resume-000000000.json').write_text(json.dumps({'status':'PROJECTED_LOCUS_COMPUTED','resume_input_sha256':'wrong'}))
 cmd=[sys.executable,str(Path(run_task.__file__)),'--mode','resume','--index','0','--source',str(source),'--output',str(out),'--budget','5']
 p=subprocess.run(cmd,capture_output=True,text=True,check=True);got=json.loads(p.stdout);assert got['status']=='UNRESOLVED_PROCESS_ERROR' and got['exit_code']!=0;checks+=1
 # A partial existing projection is not accepted solely because it exists.
 (out/'line-000000000.projection.json').write_text('{broken')
 p=subprocess.run([sys.executable,str(Path(run_task.__file__)),'--mode','line','--index','0','--output',str(out),'--budget','5'],capture_output=True,text=True,check=True)
 assert json.loads(p.stdout)['status']=='UNRESOLVED_PROCESS_ERROR';checks+=1
 # Closed results with stale provenance halt without replay.
 (source/'line-00.classification.json').write_text(json.dumps({'status':'ALL_COMPLEX_HIGH_LINE_EXCLUDED','input_sha256':'wrong'}))
 p=subprocess.run(cmd,capture_output=True,text=True,check=True);assert json.loads(p.stdout)['status']=='CLOSED_PROVENANCE_NEEDS_REVIEW_NO_REPLAY';checks+=1
 # Saved state with changed algorithm identity is rejected.
 target=r/'worker-state.json';worker.resume(source/'line-00.json',target);state=json.loads(target.read_text());state['resume_source_sha256']='wrong';target.write_text(json.dumps(state))
 try:worker.resume(source/'line-00.json',target);raise RuntimeError('corrupt algorithm state accepted')
 except AssertionError:checks+=1
 # Missing old projection starts the missing stage with reconstructed metadata.
 (source/'line-24.json').write_text(json.dumps({'status':'TIMEOUT_UNRESOLVED'}))
 p=subprocess.run([sys.executable,str(Path(run_task.__file__)),'--mode','resume','--index','24','--source',str(source),'--output',str(out),'--budget','1'],capture_output=True,text=True,check=True)
 got=json.loads(p.stdout);assert got['stage']=='missing_projection_started' and got['status']=='HARD_TIMEOUT_UNRESOLVED';checks+=1
out={'status':'PASS','checks':checks,'scope':'stale-success/nonzero-exit rejection; partial projection rejection; provenance mismatch no replay; algorithm-hash mismatch rejection; missing-projection metadata recovery','sources':{Path(m.__file__).name:hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest() for m in (worker,run_task)}}
Path(__file__).with_name('boundary-evidence.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
