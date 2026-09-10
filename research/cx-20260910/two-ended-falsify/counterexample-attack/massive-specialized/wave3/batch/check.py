"""Independent side-effect, corruption, process-group and pool behavior controls."""
import gzip,hashlib,json,os,subprocess,sys,tempfile,time
from pathlib import Path
import batch
checks=0
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);state=root/'state';state.mkdir()
 worker=root/'toy.py';worker.write_text('''import hashlib,json,os,signal,subprocess,sys,time
from pathlib import Path
root=Path(sys.argv[1]);mode=sys.argv[2];root.mkdir(exist_ok=True)
(root/'checkpoint').write_text('preserved')
if mode=='timeout':
 child="import signal,time;from pathlib import Path;signal.signal(signal.SIGTERM,signal.SIG_IGN);time.sleep(1);Path("+repr(str(root/'orphan'))+").write_text('bad')"
 subprocess.Popen([sys.executable,'-c',child]);time.sleep(5)
else:
 (root/'count').write_text(str(int((root/'count').read_text())+1) if (root/'count').exists() else '1')
 (root/'artifact').write_bytes(b'exact payload')
 (root/'receipt').write_text(json.dumps({'status':'DONE','id':root.name,'sha':hashlib.sha256(b'exact payload').hexdigest()}))
 if mode=='fail':sys.exit(3)
''')
 def task(name,mode='ok'):
  d=root/name
  return {'id':name,'argv':[sys.executable,str(worker),str(d),mode],'timeout_seconds':0.2 if mode=='timeout' else 5,'completion':{'json':str(d/'receipt'),'statuses':['DONE'],'equals':{'id':name},'hashes':[{'path':str(d/'artifact'),'field':'sha'}]}}
 t=task('success');r=batch.execute(t,state,'test');assert r['status']=='VERIFIED_COMPLETE' and (root/'success/checkpoint').exists();checks+=1
 r=batch.execute(t,state,'test');assert r['status']=='SKIPPED_VERIFIED_COMPLETE' and (root/'success/count').read_text()=='1';checks+=1
 (root/'success/artifact').write_bytes(b'corrupted');r=batch.execute(t,state,'test');assert r['status']=='INVALID_COMPLETION_NO_REPLAY' and (root/'success/count').read_text()=='1';checks+=1
 r=batch.execute(task('failure','fail'),state,'test');assert r['status']=='UNRESOLVED_PROCESS_ERROR' and (root/'failure/receipt').exists();checks+=1
 r=batch.execute(task('bounded','timeout'),state,'test');assert r['status']=='TIMEOUT_UNRESOLVED' and (root/'bounded/checkpoint').exists();time.sleep(1.1);assert not (root/'bounded/orphan').exists();checks+=1
 d=root/'compressed';d.mkdir();gzip.open(d/'artifact.gz','wb').write(b'exact payload');(d/'receipt').write_text(json.dumps({'status':'DONE','sha':hashlib.sha256(b'exact payload').hexdigest()}));t=task('compressed');t['completion']['equals']={};t['completion']['hashes']=[{'path':str(d/'artifact.gz'),'field':'sha','gzip':True}];assert batch.completion(t)[0];checks+=1
 # Actual process-pool CLI: two independent commands complete and are verified.
 manifest=root/'manifest.json';manifest.write_text(json.dumps({'tasks':[task('pool-a'),task('pool-b')]}));poolstate=root/'pool-state'
 subprocess.run([sys.executable,str(Path(batch.__file__)),str(manifest),'--state',str(poolstate),'--workers','2'],check=True,capture_output=True,text=True)
 summary=json.loads((poolstate/'shard-0.summary.json').read_text());assert summary['counts']=={'VERIFIED_COMPLETE':2};checks+=1
 # Duplicate IDs fail before execution rather than racing over an output.
 manifest.write_text(json.dumps({'tasks':[task('duplicate'),task('duplicate')]}));p=subprocess.run([sys.executable,str(Path(batch.__file__)),str(manifest),'--state',str(root/'duplicate-state')],capture_output=True,text=True);assert p.returncode and not (root/'duplicate').exists();checks+=1
out={'status':'PASS','checks':checks,'scope':'real side effects; verified skip; corruption no replay; nonzero exit despite success receipt; process-group timeout kills TERM-ignoring descendant; checkpoint retention; gzip hash; actual two-worker process pool; duplicate-ID rejection','source_sha256':hashlib.sha256(Path(batch.__file__).read_bytes()).hexdigest()};Path(__file__).with_name('evidence.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
