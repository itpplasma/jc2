"""All-complex lower-coefficient solver-first campaign; finite high-vector index."""
import argparse,gzip,json,platform,subprocess,sys,time
from pathlib import Path
from oracle import HIGH,SECTORS
from run import atomic,sha

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=int,required=True);ap.add_argument('--start',type=int,default=0);ap.add_argument('--end',type=int,default=HIGH);ap.add_argument('--kernel',default='./intersection_kernel');ap.add_argument('--output',default='intersection-runs');ap.add_argument('--seconds-per-system',type=int,default=60);args=ap.parse_args()
    if not 0<=args.config<16 or not 0<=args.start<=args.end<=HIGH:raise ValueError('invalid canonical domain interval')
    sector,sign=divmod(args.config,4);alpha,beta=SECTORS[sector];a,b=(-1 if sign<2 else 1),(-1 if sign%2==0 else 1)
    root=Path(args.output)/str(args.config);root.mkdir(parents=True,exist_ok=True);here=Path(__file__).resolve().parent
    spec={'schema':'jc2-complex-pencil-intersection/1','config':args.config,'alpha':alpha,'beta':beta,'a':a,'b':b,'high_start':args.start,'high_end':args.end,'lower_coefficients':'ALL C^6, no bounded alphabet','source_sha256':{name:sha(here/name) for name in ('intersection_kernel.cpp','kernel.cpp','exact_intersection.py','run_intersection.py')},'kernel_binary_sha256':sha(args.kernel)}
    if (root/'status.json').exists():
        if json.loads((root/'spec.json').read_text())!=spec:raise RuntimeError('existing result has different immutable specification')
        print((root/'status.json').read_text());return
    atomic(root/'spec.json',spec);started=time.monotonic();raw=root/'resultants.bin';systems=root/'modular-common-roots.jsonl';log=root/'kernel.log'
    with systems.open('w') as out,log.open('w') as err:
        subprocess.run([args.kernel,str(alpha),str(beta),str(a),str(b),str(args.start),str(args.end),str(raw)],stdout=out,stderr=err,check=True)
    assert raw.stat().st_size==2*(args.end-args.start)
    summary=json.loads(log.read_text().splitlines()[-1]);assert summary['event']=='complete'
    counts={'complex_six_parameter_families':args.end-args.start,'modularly_excluded_families':summary['all_complex_low_families_excluded'],'rationally_excluded_families':0,'theorem_excluded_families':summary['theorem_skipped'],'unresolved_families':0}
    pending=[];records=[]
    for line in systems.read_text().splitlines():
        item=json.loads(line);high=item['high']
        try:
            ret=subprocess.run([sys.executable,str(here/'exact_intersection.py'),str(alpha),str(beta),str(a),str(b),str(high)],capture_output=True,text=True,check=True,timeout=args.seconds_per_system);result=json.loads(ret.stdout)
        except subprocess.TimeoutExpired:result={'status':'UNRESOLVED_TIMEOUT','high':high}
        records.append(result)
        if result['status']=='ALL_COMPLEX_LOW_EXCLUDED':counts['rationally_excluded_families']+=1
        else:
            counts['unresolved_families']+=1;pending.append(result)
            print(json.dumps({'event':'EXACT_NONZERO_HIGH_COMMON_ROOT_SYSTEM','config':args.config,**result}),flush=True)
    assert sum(counts[k] for k in ('modularly_excluded_families','rationally_excluded_families','theorem_excluded_families','unresolved_families'))==counts['complex_six_parameter_families']
    with gzip.open(root/'exact-common-roots.jsonl.gz','wt') as out:
        for result in records:out.write(json.dumps(result)+'\n')
    with gzip.open(root/'resultants.bin.gz','wb') as out:out.write(raw.read_bytes())
    raw.unlink();atomic(root/'unresolved-systems.json',pending)
    status={'enumeration_complete':True,'counts':counts,'seconds':time.monotonic()-started,'host':platform.node(),'kernel':summary,'new_scope':'each successful certificate excludes ALL six complex lower coefficients and ALL complex Magnus constants in the declared q=9 sector','nonclaim':'a common-root system is not a Keller map; full tails, original Q descent, and exact plane Jacobian remain required for any survivor'}
    atomic(root/'status.json',status);print(json.dumps(status),flush=True)
if __name__=='__main__':main()
