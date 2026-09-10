"""Consume any retained bitmap chart, with rational lifts and optional complex-line solving."""
import argparse,gzip,hashlib,json,math,subprocess,sys,time
from fractions import Fraction
from pathlib import Path
here=Path(__file__).resolve().parent

def rational_lift(v,p,bound=64):
    choices=[]
    for d in range(1,bound+1):
        n=v*d%p
        if n>p//2:n-=p
        if abs(n)<=bound and math.gcd(n,d)==1:choices.append(Fraction(n,d))
    return min(choices,key=lambda q:(max(abs(q.numerator),q.denominator),abs(q.numerator)+q.denominator)) if choices else Fraction(v if v<=p//2 else v-p)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--run',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);ap.add_argument('--limit',type=int,default=64);ap.add_argument('--seconds',type=int,default=900);ap.add_argument('--start-id',type=int);ap.add_argument('--complex-lines',type=int,default=2);ap.add_argument('--line-seconds',type=int,default=120);args=ap.parse_args()
    spec=json.loads((args.run/'spec.json').read_text());status=json.loads((args.run/'status.json').read_text());raw=gzip.decompress((args.run/'charts.bin.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==status['bitmap_sha256_uncompressed'];prime=spec['prime'];start=spec['start'];end=status['kernel']['next'];left,right=spec['coordinates'];args.output.mkdir(parents=True,exist_ok=False)
    report={'source_run':str(args.run),'source_bitmap_sha256':status['bitmap_sha256_uncompressed'],'source_spec_sha256':hashlib.sha256((args.run/'spec.json').read_bytes()).hexdigest(),'source_sha256':{str(q):hashlib.sha256(q.read_bytes()).hexdigest() for q in (here/'followup.py',here/'exact.py',here/'line.py',here.parent.parent/'exact_intersection.py',here.parent.parent/'refine.py',here.parent.parent/'oracle.py')},'limit':args.limit,'seconds':args.seconds,'lift':'minimum bounded rational height among denominator/numerator<=64, else centered integer','nonclaim':'rational lifts may miss characteristic-zero algebraic points; complex-line solver runs on exact remaining systems only'}
    (args.output/'spec.json').write_text(json.dumps(report,indent=2)+'\n')
    begun=time.monotonic();records=[];lines=set();nextid=max(start,args.start_id or start);unresolved=0;excluded=0
    with (args.output/'rational-lifts.jsonl').open('w') as out:
        while nextid<end and len(records)<args.limit and time.monotonic()-begun<args.seconds:
            idx=nextid;nextid+=1;offset=idx-start;code=(raw[offset//4]>>(2*(offset%4)))&3
            if not code:continue
            high=[Fraction(0)]*6;high[left]=rational_lift(1+idx//(prime-1),prime);high[right]=rational_lift(1+idx%(prime-1),prime)
            if all(q.denominator==1 and -4<=q<=4 for q in high):continue
            try:
                p=subprocess.run([sys.executable,str(here/'exact.py'),str(spec['config']),'--',*map(str,high)],capture_output=True,text=True,check=True,timeout=15);result=json.loads(p.stdout)
            except subprocess.TimeoutExpired:result={'status':'EXACT_TIMEOUT_QUEUED','high':list(map(str,high))}
            except (subprocess.CalledProcessError,OSError,ValueError) as error:result={'status':'EXACT_FAILED_QUEUED','high':list(map(str,high)),'error':str(error),'stderr':getattr(error,'stderr',None)}
            result.update({'id':idx,'modular_chart_code':code});records.append(result);out.write(json.dumps(result)+'\n');out.flush()
            if result['status']=='EXACT_COMPLEX_LOW_EXCLUDED':excluded+=1;continue
            unresolved+=1
            # Fixed rational left coordinate and complex right coordinate: all C, no root reconstruction claim.
            line_key=str(high[left])
            if len(lines)>=args.complex_lines or line_key in lines:continue
            lines.add(line_key);base=['0']*6;direction=[0]*6;base[left]=line_key;direction[right]=1
            solver=here/'line.py';dest=args.output/f'complex-line-{len(lines)}.json'
            if not solver.exists():continue
            command=[sys.executable,str(solver),'--alpha',str(spec['alpha']),'--beta',str(spec['beta']),'--a',str(spec['a']),'--b',str(spec['b']),'--base',json.dumps(base),'--direction',json.dumps(direction),'--seconds',str(args.line_seconds),'--output',str(dest)]
            with (args.output/f'complex-line-{len(lines)}.log').open('w') as log:
                try:
                    p=subprocess.run(command,stdout=log,stderr=subprocess.STDOUT,timeout=args.line_seconds+10)
                    if p.returncode:(args.output/f'complex-line-{len(lines)}.failure.json').write_text(json.dumps({'status':'SOLVER_FAILED_UNRESOLVED','returncode':p.returncode,'command':command})+'\n')
                except subprocess.TimeoutExpired:(args.output/f'complex-line-{len(lines)}.failure.json').write_text(json.dumps({'status':'TIMEOUT_UNRESOLVED','command':command})+'\n')
    summary={'rational_lifts_checked':len(records),'exact_exclusions':excluded,'exact_systems_or_timeouts_pending':unresolved,'next_id':nextid,'input_end':end,'queue_prefix_complete':nextid==end,'complex_line_attempts':len(lines),'seconds':time.monotonic()-begun,'plane_candidates_verified':0};(args.output/'status.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary),flush=True)
if __name__=='__main__':main()
