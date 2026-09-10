"""Run immutable bounded commands in a few multi-CPU jobs, preserving checkpoints."""
import argparse,concurrent.futures,fcntl,gzip,hashlib,json,os,signal,subprocess,time
from pathlib import Path

def digest(path,compressed=False):
 h=hashlib.sha256()
 with (gzip.open(path,'rb') if compressed else open(path,'rb')) as stream:
  for block in iter(lambda:stream.read(1024*1024),b''):h.update(block)
 return h.hexdigest()
def canonical(value):return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def atomic(path,value):
 temp=path.with_suffix(path.suffix+'.tmp');temp.write_text(json.dumps(value,indent=2)+'\n');temp.replace(path)
def field(data,key):
 for part in key.split('.'):data=data[part]
 return data

def completion(task):
 c=task['completion'];path=Path(c['json'])
 if not path.exists():return False,False,'receipt absent'
 claimed=False
 try:
  data=json.loads(path.read_text());claimed=field(data,c.get('status_field','status')) in c['statuses']
  if not claimed:return False,False,'worker status incomplete'
  for key,value in c.get('equals',{}).items():
   if field(data,key)!=value:return False,True,'receipt identity mismatch: '+key
  if not c.get('hashes'):return False,True,'no artifact hashes specified'
  for item in c['hashes']:
   expected=field(data,item['field'])
   if digest(item['path'],item.get('gzip',False))!=expected:return False,True,'artifact hash mismatch: '+item['path']
  for item in c.get('provenance',[]):
   proof=json.loads(Path(item['json']).read_text())
   for key,value in item['equals'].items():
    if field(proof,key)!=value:return False,True,'provenance mismatch: '+key
  return True,True,'receipt, identity and artifacts verified'
 except Exception as error:return False,claimed,'verification failed: '+repr(error)

def execute(task,state,manifest_sha):
 state=Path(state);key=hashlib.sha256(task['id'].encode()).hexdigest()[:24];lock=(state/(key+'.lock')).open('a')
 try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
 except BlockingIOError:return {'id':task['id'],'status':'ALREADY_RUNNING_NO_DUPLICATE'}
 started=time.monotonic();attempt=str(time.time_ns());record={'id':task['id'],'manifest_sha256':manifest_sha,'task_sha256':canonical(task),'batch_source_sha256':digest(__file__),'attempt':attempt,'argv':task['argv'],'timeout_seconds':task['timeout_seconds']}
 valid,claimed,reason=completion(task)
 if valid:record.update(status='SKIPPED_VERIFIED_COMPLETE',verification=reason)
 elif claimed:record.update(status='INVALID_COMPLETION_NO_REPLAY',verification=reason)
 else:
  env=dict(os.environ);env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1');env.update(task.get('env',{}))
  log=state/(key+'.'+attempt+'.log');record['log']=str(log)
  try:
   with log.open('ab') as stream:
    process=subprocess.Popen(task['argv'],cwd=task.get('cwd'),env=env,stdout=stream,stderr=subprocess.STDOUT,start_new_session=True)
    try:
     code=process.wait(timeout=task['timeout_seconds']);record['exit_code']=code
     if code:record['status']='UNRESOLVED_PROCESS_ERROR'
     else:
      valid,claimed,reason=completion(task);record.update(status='VERIFIED_COMPLETE' if valid else 'UNRESOLVED_INCOMPLETE',verification=reason)
    except subprocess.TimeoutExpired:
     try:os.killpg(process.pid,signal.SIGTERM)
     except ProcessLookupError:pass
     try:process.wait(timeout=3)
     except subprocess.TimeoutExpired:pass
     # The group leader can exit on TERM while a descendant ignores it.
     try:os.killpg(process.pid,signal.SIGKILL)
     except ProcessLookupError:pass
     process.wait()
     record.update(status='TIMEOUT_UNRESOLVED',exit_code=process.returncode)
  except Exception as error:record.update(status='UNRESOLVED_PROCESS_ERROR',error=repr(error))
 record['seconds']=time.monotonic()-started;atomic(state/(key+'.receipt.json'),record)
 with (state/(key+'.history.jsonl')).open('a') as history:history.write(json.dumps(record)+'\n')
 fcntl.flock(lock,fcntl.LOCK_UN);lock.close();return record

def main():
 ap=argparse.ArgumentParser();ap.add_argument('manifest',type=Path);ap.add_argument('--state',type=Path,required=True);ap.add_argument('--workers',type=int,default=8);ap.add_argument('--shard',type=int,default=0);ap.add_argument('--shards',type=int,default=1);args=ap.parse_args()
 data=json.loads(args.manifest.read_text());tasks=data['tasks'];manifest_sha=canonical(data)
 if args.workers<1 or not 0<=args.shard<args.shards:raise ValueError('invalid concurrency/shard')
 ids=set();commands=set()
 for t in tasks:
  if not isinstance(t['id'],str) or t['id'] in ids:raise ValueError('duplicate or invalid task ID')
  ids.add(t['id'])
  if not isinstance(t['argv'],list) or not t['argv'] or not all(isinstance(a,str) for a in t['argv']):raise ValueError('argv must be explicit strings')
  key=tuple(t['argv'])
  if key in commands:raise ValueError('duplicate command under different ID')
  commands.add(key)
  if not 0<t['timeout_seconds']<=86400:raise ValueError('task timeout outside(0,86400]')
  if not t.get('completion',{}).get('hashes') or not t['completion'].get('statuses'):raise ValueError('completion requires allowed statuses and artifact hashes')
 args.state.mkdir(parents=True,exist_ok=True);pin=args.state/'manifest.json'
 if pin.exists():
  if canonical(json.loads(pin.read_text()))!=manifest_sha:raise ValueError('state directory belongs to different manifest')
 else:atomic(pin,data)
 chosen=[t for i,t in enumerate(tasks) if i%args.shards==args.shard];counts={}
 with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as pool:
  jobs=[pool.submit(execute,t,str(args.state),manifest_sha) for t in chosen]
  for job in concurrent.futures.as_completed(jobs):
   try:result=job.result()
   except Exception as e:result={'status':'UNRESOLVED_BATCH_WORKER_ERROR','error':repr(e)}
   counts[result['status']]=counts.get(result['status'],0)+1;print(json.dumps(result),flush=True)
 atomic(args.state/f'shard-{args.shard}.summary.json',{'manifest_sha256':manifest_sha,'shard':args.shard,'shards':args.shards,'counts':counts,'tasks':len(chosen)})
if __name__=='__main__':main()
