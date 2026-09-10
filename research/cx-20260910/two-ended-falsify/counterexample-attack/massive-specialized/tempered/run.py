"""Bounded tempered stochastic optimization, not an equilibrium MCMC sampler."""
import argparse,gzip,hashlib,json,os,platform,subprocess,sys,time
from pathlib import Path
here=Path(__file__).resolve().parent

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def atomic(p,data):
    tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(data,indent=2)+'\n');tmp.replace(p)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=int,required=True);ap.add_argument('--seed',type=int,required=True);ap.add_argument('--seconds',type=int,default=600);ap.add_argument('--max-states',type=int,default=1000000);ap.add_argument('--plateau-window',type=int,default=4096);ap.add_argument('--numerator-bound',type=int,default=31);ap.add_argument('--output',type=Path,required=True);ap.add_argument('--kernel',type=Path,default=here/'build/tempered');args=ap.parse_args()
    if not 0<=args.config<16 or not 1<=args.seconds<=600:raise ValueError('invalid bounded pilot specification')
    root=args.output;root.mkdir(parents=True,exist_ok=False)
    sourcefiles=[here/x for x in ('kernel.cpp','build.py','run.py','check.py','exact.py')]+[here.parent/x for x in ('kernel.cpp','intersection_kernel.cpp','exact_intersection.py','refine.py','oracle.py')]
    spec={'schema':'jc2-tempered-discovery/1','algorithm':'tempered stochastic optimization; asymmetric proposals and visited-state rejection; NOT equilibrium MCMC','config':args.config,'seed':args.seed,'seconds':args.seconds,'max_states':args.max_states,'plateau_window':args.plateau_window,'numerator_bound':args.numerator_bound,'denominators':[1,2,3,4,5,6,7],'domain':'canonical rational HIGH six-vectors outside Z^6 intersect [-4,4]^6; six LOW coefficients and Magnus constants left existential over C','source_sha256':{str(p.relative_to(here.parent)):sha(p) for p in sourcefiles},'binary_sha256':sha(args.kernel),'host':platform.node(),'slurm_job_id':os.environ.get('SLURM_JOB_ID'),'slurm_array_task_id':os.environ.get('SLURM_ARRAY_TASK_ID'),'coverage_nonclaim':'visited states are discovery samples; no exhaustive coverage. Only exact gcd=1 results below are characteristic-zero family exclusions.'}
    atomic(root/'spec.json',spec)
    control=subprocess.run([sys.executable,str(here/'check.py'),'--kernel',str(args.kernel)],capture_output=True,text=True,check=True)
    atomic(root/'controls.json',json.loads(control.stdout))
    sector,sign=divmod(args.config,4);alpha,beta=((5,9),(5,11),(7,9),(7,11))[sector];a=-1 if sign<2 else 1;b=-1 if sign%2==0 else 1
    cmd=[str(args.kernel),str(args.config),str(args.seed),str(args.seconds),str(args.max_states),str(args.plateau_window),str(root/'visited.tsv'),str(args.numerator_bound)]
    started=time.monotonic();exact_excluded=0;unresolved=0;summary=None;halted=False
    with (root/'kernel.stderr').open('w') as stderr,(root/'events.jsonl').open('w') as events,(root/'exact.jsonl').open('w') as exactlog:
        proc=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=stderr,text=True,bufsize=1)
        try:
            for line in proc.stdout:
                events.write(line);events.flush();item=json.loads(line)
                if item['event']=='MODULAR_EXCEPTION':
                    try:
                        ret=subprocess.run([sys.executable,str(here/'exact.py'),'--',str(alpha),str(beta),str(a),str(b),*item['high']],capture_output=True,text=True,check=True,timeout=30)
                        result=json.loads(ret.stdout)
                    except subprocess.TimeoutExpired:result={'status':'EXACT_TIMEOUT_UNRESOLVED','high':item['high']}
                    exactlog.write(json.dumps(result)+'\n');exactlog.flush()
                    if result['status']=='EXACT_ALL_COMPLEX_LOW_EXCLUSION':exact_excluded+=1
                    else:
                        unresolved+=1;halted=True;proc.terminate()
                        print(json.dumps({'event':'EXACT_FOLLOWUP_REQUIRED','config':args.config,'seed':args.seed,'result':result}),flush=True)
                elif item['event']=='complete':summary=item
            code=proc.wait(timeout=10)
            if code and not halted:raise RuntimeError(f'kernel exit {code}')
        finally:
            if proc.poll() is None:proc.kill();proc.wait()
    visits=root/'visited.tsv';visited_sha=sha(visits)
    with visits.open('rb') as src,gzip.open(root/'visited.tsv.gz','wb') as dest:
        while data:=src.read(1024*1024):dest.write(data)
    visits.unlink()
    status={'schema':'jc2-tempered-result/1','status':'EXACT_FOLLOWUP_REQUIRED' if unresolved else 'BOUNDED_DISCOVERY_COMPLETE','kernel':summary,'exact_characteristic_zero_exclusions':exact_excluded,'unresolved_early_pencil_systems':unresolved,'seconds_with_controls_followup':time.monotonic()-started,'visited_sha256_uncompressed':visited_sha,'coverage':'heuristic visited states only; no exhaustive-domain exclusion; modular nonsurvivors not promoted to characteristic-zero exclusions','next_action':'change to algebraically solved exceptional chart before scaling' if summary and summary.get('reason')=='FLAT_EXACT_SCORE_STOP' else 'inspect exact followups and chart computation','plane_keller_candidates':0}
    atomic(root/'status.json',status);print(json.dumps(status),flush=True)
if __name__=='__main__':main()
