import argparse,datetime,hashlib,json,os,pathlib,subprocess,time
os.environ["LC_ALL"]="C"
p=argparse.ArgumentParser();p.add_argument('lane');p.add_argument('--binary',default=str(pathlib.Path.home()/'.local/bin/Singular'));p.add_argument('--seconds',type=float,default=7100);p.add_argument('--interval',type=float,default=30);a=p.parse_args()
root=pathlib.Path(__file__).resolve().parent; lane=root/a.lane; inp=lane/'input.sing';manifest=json.loads((root/'manifest.json').read_text());digest=hashlib.sha256(inp.read_bytes()).hexdigest();assert digest==manifest['inputs'][a.lane]
out=lane/'runs'/os.environ.get('SLURM_JOB_ID',str(os.getpid()));out.mkdir(parents=True,exist_ok=False)
start=time.time();record={'lane':a.lane,'input_sha256':digest,'binary_sha256':hashlib.sha256(pathlib.Path(a.binary).resolve().read_bytes()).hexdigest(),'host':os.uname().nodename,'job_id':os.environ.get('SLURM_JOB_ID'),'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'time_limit_seconds':a.seconds,'status':'running'}
logpath=out/'search.log';status=out/'status.json'
with logpath.open('w') as log,(out/'samples.jsonl').open('w') as samples:
 child=subprocess.Popen([a.binary,'-q',str(inp)],stdout=log,stderr=subprocess.STDOUT,cwd=out);record['pid']=child.pid;status.write_text(json.dumps(record,indent=2))
 while child.poll() is None:
  now=time.time();sample={'elapsed_seconds':round(now-start,2),'log_bytes':logpath.stat().st_size}
  ps=subprocess.run(['ps','-p',str(child.pid),'-o','%cpu=','-o','rss=','-o','time='],capture_output=True,text=True);fields=ps.stdout.split()
  if len(fields)>=3:sample.update(cpu_percent=float(fields[0]),rss_kib=int(fields[1]),cpu_time=fields[2])
  with logpath.open('rb') as tail:
   tail.seek(max(0,logpath.stat().st_size-2048));sample['progress_tail']=tail.read().decode(errors='replace')
  samples.write(json.dumps(sample)+'\n');samples.flush()
  remaining=a.seconds-(now-start)
  if remaining<=0:
   record['status']='timed_out';child.terminate()
   try:child.wait(timeout=10)
   except subprocess.TimeoutExpired:child.kill();child.wait()
   break
  try:child.wait(timeout=min(a.interval,remaining))
  except subprocess.TimeoutExpired:pass
 record['returncode']=child.returncode
record['elapsed_seconds']=round(time.time()-start,2);record['finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
if record['status']=='running':
 found=False;basis=False;error=False
 with logpath.open(errors='replace') as f:
  for line in f:
   found=found or 'CERTIFICATE_END' in line;basis=basis or 'BASIS_DONE' in line;error=error or line.lstrip().startswith('?')
 record.update(basis_completed=basis,certificate_emitted=found,status='certificate_emitted_unverified' if found else ('cas_error' if error or child.returncode else 'finished_without_certificate'))
status.write_text(json.dumps(record,indent=2));print(json.dumps(record))
