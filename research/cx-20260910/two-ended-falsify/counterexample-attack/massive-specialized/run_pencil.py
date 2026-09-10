"""Solve all bounded integer roots of exact tail pencils, then full-tail refine.

A nonzero modular value rules out an integer root. Modular roots are only
algebraic discovery candidates and always receive rational refinement.
"""
import argparse,array,gzip,hashlib,json,platform,subprocess,sys,time
from pathlib import Path
from oracle import HIGH,SECTORS
from run import atomic,multiplicities,sha
from refine import refine
W2=multiplicities(2)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=int,required=True);ap.add_argument('--start',type=int,default=0);ap.add_argument('--end',type=int,default=HIGH);ap.add_argument('--kernel',default='./pencil_kernel');ap.add_argument('--output',default='pencil-runs');ap.add_argument('--refine-seconds',type=int,default=60);args=ap.parse_args()
    if not (0<=args.config<16 and 0<=args.start<=args.end<=HIGH):raise ValueError('invalid finite domain range')
    sector,sign=divmod(args.config,4);alpha,beta=SECTORS[sector];a,b=(-1 if sign<2 else 1),(-1 if sign%2==0 else 1)
    root=Path(args.output)/str(args.config);root.mkdir(parents=True,exist_ok=True)
    here=Path(__file__).resolve().parent
    spec={'schema':'jc2-solver-first-pencil/1','config':args.config,'alpha':alpha,'beta':beta,'a':a,'b':b,'high_start':args.start,'high_end':args.end,'sx_range':[-16,16],'sy_range':[-8,8],'source_sha256':{name:sha(here/name) for name in ('pencil_kernel.cpp','kernel.cpp','refine.py','run_pencil.py')},'kernel_binary_sha256':sha(args.kernel)}
    if (root/'status.json').exists():
        previous=json.loads((root/'spec.json').read_text())
        if previous!=spec:raise RuntimeError('completed run specification differs')
        print((root/'status.json').read_text());return
    atomic(root/'spec.json',spec);started=time.monotonic()
    raw=root/'pencils.bin';roots=root/'modular-roots.jsonl';log=root/'kernel.log'
    with roots.open('w') as out,log.open('w') as err:
        subprocess.run([args.kernel,str(alpha),str(beta),str(a),str(b),str(args.start),str(args.end),str(raw)],stdout=out,stderr=err,check=True)
    data=array.array('H');data.frombytes(raw.read_bytes())
    if sys.byteorder!='little':data.byteswap()
    assert len(data)==5*(args.end-args.start)
    kernel_summary=json.loads(log.read_text().splitlines()[-1]);assert kernel_summary['event']=='complete'
    counts={'high_vectors':args.end-args.start,'theorem_high_zero_vectors':kernel_summary['theorem_skipped_high_vectors'],'modular_integer_roots':0,'rational_early_excluded_roots':0,'rational_full_tail_excluded_roots':0,'unresolved_roots':0,'weighted_modular_excluded_tuples':0,'weighted_rational_excluded_tuples':0,'weighted_theorem_excluded_tuples':kernel_summary['theorem_skipped_high_vectors']*9**6,'weighted_unresolved_tuples':0}
    pending=[];records=[]
    for line in roots.read_text().splitlines():
        item=json.loads(line);high=item['high']
        for sy in item['sy']:
            counts['modular_integer_roots']+=1;cell=high+HIGH*(16+33*(sy+8));w=9**4*W2[sy+8]
            try:
                ret=subprocess.run([sys.executable,str(here/'refine.py'),str(alpha),str(beta),str(a),str(b),str(cell)],capture_output=True,text=True,check=True,timeout=args.refine_seconds);result=json.loads(ret.stdout)
            except subprocess.TimeoutExpired:result={'status':'UNRESOLVED_TIMEOUT','cell':cell}
            result.update({'high':high,'sy':sy,'all_sx_by_constant_translation':True,'tuple_weight':w})
            records.append(result)
            if result['status']=='EXACT_CELL_EXCLUDED':
                counts['rational_full_tail_excluded_roots' if result['stage']=='full_high_tail_z1' else 'rational_early_excluded_roots']+=1;counts['weighted_rational_excluded_tuples']+=w
            else:
                pending.append(result);counts['unresolved_roots']+=1;counts['weighted_unresolved_tuples']+=w
                print(json.dumps({'event':'EXACT_NONZERO_HIGH_PENCIL_SURVIVOR','config':args.config,**result}),flush=True)
    total=(args.end-args.start)*9**6
    counts['weighted_modular_excluded_tuples']=total-counts['weighted_theorem_excluded_tuples']-counts['weighted_rational_excluded_tuples']-counts['weighted_unresolved_tuples']
    assert counts['weighted_modular_excluded_tuples']>=0
    with gzip.open(root/'exact-root-results.jsonl.gz','wt') as out:
        for result in records:out.write(json.dumps(result)+'\n')
    with gzip.open(root/'pencils.bin.gz','wb') as out:out.write(raw.read_bytes())
    raw.unlink();atomic(root/'unresolved-roots.json',pending)
    status={'enumeration_complete':True,'counts':counts,'seconds':time.monotonic()-started,'host':platform.node(),'kernel':kernel_summary,'interpretation':'integer sy roots constructed from affine tail pencils; all sx handled by exact constant-translation invariance; modular roots rationally refined; no plane candidate unless full original equations are separately verified'}
    atomic(root/'status.json',status);print(json.dumps(status),flush=True)
if __name__=='__main__':main()
