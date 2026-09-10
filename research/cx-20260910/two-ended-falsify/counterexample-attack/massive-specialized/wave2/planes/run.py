"""Bounded exhaustive finite-field chart scan with an independent exact followup queue."""
import argparse,collections,concurrent.futures,gzip,hashlib,itertools,json,os,platform,subprocess,sys,time
from pathlib import Path
here=Path(__file__).resolve().parent;parent=here.parent.parent

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def atomic(p,obj):
    tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(obj,indent=2)+'\n');tmp.replace(p)
def replay(config,high):
    try:
        p=subprocess.run([sys.executable,str(here/'exact.py'),str(config),'--',*map(str,high)],capture_output=True,text=True,check=True,timeout=10)
        return json.loads(p.stdout)
    except subprocess.TimeoutExpired:return {'config':config,'high':high,'status':'EXACT_TIMEOUT_QUEUED'}
    except (subprocess.CalledProcessError,OSError,ValueError) as error:return {'config':config,'high':high,'status':'EXACT_FAILED_QUEUED','error':str(error),'stderr':getattr(error,'stderr',None)}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=int,required=True);ap.add_argument('--plane',type=int,required=True);ap.add_argument('--prime',type=int,required=True,choices=[8191,8209]);ap.add_argument('--start',type=int,default=0);ap.add_argument('--end',type=int);ap.add_argument('--seconds',type=int,default=1500);ap.add_argument('--output',type=Path,required=True);ap.add_argument('--kernel',type=Path);ap.add_argument('--exact-per-code',type=int,default=2);args=ap.parse_args()
    if not 0<=args.config<16 or not 0<=args.plane<15 or not 1<=args.seconds<=1800 or not 0<=args.exact_per_code<=16:raise ValueError('invalid bounded chart scan')
    domain=(args.prime-1)**2;end=args.end if args.end is not None else domain
    if not 0<=args.start<=end<=domain:raise ValueError('invalid interval')
    kernel=args.kernel or here/'build'/str(args.prime)/'planes';root=args.output;root.mkdir(parents=True,exist_ok=False)
    sector,sign=divmod(args.config,4);alpha,beta=((5,9),(5,11),(7,9),(7,11))[sector];a=-1 if sign<2 else 1;b=-1 if sign%2==0 else 1
    sources=[here/p for p in ('kernel.cpp','build.py','run.py','check.py','exact.py')]+[parent/p for p in ('kernel.cpp','intersection_kernel.cpp','exact_intersection.py','refine.py','oracle.py')]
    spec={'schema':'jc2-two-high-plane/1','config':args.config,'alpha':alpha,'beta':beta,'a':a,'b':b,'plane':args.plane,'coordinates':list(itertools.combinations(range(6),2))[args.plane],'prime':args.prime,'start':args.start,'end':end,'domain_size':domain,'seconds':args.seconds,'source_sha256':{str(p.relative_to(parent)):sha(p) for p in sources},'binary_sha256':sha(kernel),'host':platform.node(),'job_id':os.environ.get('SLURM_JOB_ID'),'array_task':os.environ.get('SLURM_ARRAY_TASK_ID'),'domain':'exactly two nonzero HIGH coordinates in F_p; axes excluded; all six LOW coefficients and all Magnus constants remain existential. Distinct primes are distinct finite-field experiments, not distinct characteristic-zero families.','pencil_degree_bounds':[3 if beta==11 else 4,4],'bitmap':'2 bits per state, low bits first; code0=fixed sector degree resultant nonzero;1=nonconstant common polynomial in sy;2=both pencils identically zero;3=degree-drop chart with actual gcd constant. All nonzero codes remain queued.','scope':'finite-field modular chart exploration; no global complex-plane exclusion or Keller claim'}
    atomic(root/'spec.json',spec)
    ret=subprocess.run([sys.executable,str(here/'check.py'),'--prime',str(args.prime),'--kernel',str(kernel)],capture_output=True,text=True,check=True);atomic(root/'controls.json',json.loads(ret.stdout))
    bitmap=root/'charts.bin';cmd=[str(kernel),str(args.config),str(args.plane),str(args.start),str(end),str(args.seconds),str(bitmap)]
    started=time.monotonic();summary=None;submitted=collections.Counter();futures=[];sample_count=0
    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool,(root/'kernel.stderr').open('w') as err,(root/'events.jsonl').open('w') as log,(root/'sample-followup-queue.jsonl').open('w') as queue:
        proc=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=err,text=True,bufsize=1)
        try:
            for line in proc.stdout:
                log.write(line);log.flush();item=json.loads(line)
                if item['event']=='MODULAR_CHART_SAMPLE':
                    sample_count+=1;lift=[v if v<=args.prime//2 else v-args.prime for v in item['high']]
                    closed=all(-4<=v<=4 for v in lift);item['centered_integer_lift']=lift;item['lift_in_previously_closed_integer_box']=closed
                    queue.write(json.dumps(item)+'\n');queue.flush()
                    code=item['code']
                    if not closed and submitted[code]<args.exact_per_code:
                        submitted[code]+=1;future=pool.submit(replay,args.config,lift);futures.append((item['id'],future))
                        def retain(done,idx=item['id']):
                            with (root/'exact-sample-followups.jsonl').open('a') as record:record.write(json.dumps({'id':idx,**done.result()})+'\n')
                        future.add_done_callback(retain)
                elif item['event']=='complete':summary=item
            if proc.wait()!=0:raise RuntimeError('native kernel failed')
        finally:
            if proc.poll() is None:proc.kill();proc.wait()
        exact=[{'id':idx,**future.result()} for idx,future in futures]
    assert summary and summary['prime']==args.prime and summary['config']==args.config
    raw=bitmap.read_bytes();assert len(raw)==(summary['visited']+3)//4
    counts=[0]*4
    for byte,count in collections.Counter(raw).items():
        for j in range(4):counts[(byte>>(2*j))&3]+=count
    counts[0]-=(-summary['visited'])%4
    assert counts==summary['counts'],(counts,summary)
    with gzip.open(root/'charts.bin.gz','wb',compresslevel=6) as out:out.write(raw)
    digest=hashlib.sha256(raw).hexdigest();bitmap.unlink()
    with (root/'exact-sample-followups.jsonl').open('w') as out:
        for item in exact:out.write(json.dumps(item)+'\n')
    status={'schema':'jc2-two-high-plane-result/1','status':'INTERVAL_COMPLETE' if summary['interval_complete'] else 'BOUNDED_PREFIX_COMPLETE','kernel':summary,'counts':{'modular_fixed_degree_exclusions':counts[0],'modular_sy_root_charts':counts[1],'identically_zero_pencil_charts':counts[2],'degree_drop_charts':counts[3]},'bitmap_sha256_uncompressed':digest,'bitmap_bytes_compressed':(root/'charts.bin.gz').stat().st_size,'exact_followups':len(exact),'exact_characteristic_zero_lift_exclusions':sum(r['status']=='EXACT_COMPLEX_LOW_EXCLUDED' for r in exact),'exact_algebraic_or_rank_systems_pending':sum(r['status']!='EXACT_COMPLEX_LOW_EXCLUDED' for r in exact),'queued_modular_charts':sum(counts[1:]),'queue_address':'every nonzero bitmap entry at id=start+offset; all are retained even when not duplicated in sample logs. Re-evaluate kernel eval to reconstruct its exact finite-field sy polynomial.','seconds_including_followups':time.monotonic()-started,'verified_plane_keller_candidates':0,'nonclaim':'finite-field coverage and characteristic-zero checks of specified lifts only; shared full tails, original Q descent, direct plane Jacobian and noninvertibility still required.'}
    atomic(root/'status.json',status);print(json.dumps(status),flush=True)
if __name__=='__main__':main()
