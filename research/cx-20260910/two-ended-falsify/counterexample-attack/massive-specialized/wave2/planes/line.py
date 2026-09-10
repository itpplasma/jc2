"""Rational-base adapter to the existing exact complex affine-line solver."""
import argparse,hashlib,json,signal,sys
from pathlib import Path
here=Path(__file__).resolve().parent;solver=here.parent.parent/'exceptional-locus/slice_v2.py'
sys.path.insert(0,str(solver.parent))
import slice_v2
from flint import fmpq

def main():
    ap=argparse.ArgumentParser()
    for name in ('alpha','beta','a','b'):ap.add_argument('--'+name,type=int,required=True)
    ap.add_argument('--base',required=True);ap.add_argument('--direction',required=True);ap.add_argument('--seconds',type=int,default=120);ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
    base=[fmpq(str(v)) for v in json.loads(args.base)];direction=[fmpq(str(v)) for v in json.loads(args.direction)]
    signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError()));signal.alarm(args.seconds)
    try:result=slice_v2.run(args.alpha,args.beta,args.a,args.b,base,direction)
    except TimeoutError:result={'status':'TIMEOUT_UNRESOLVED','base':base,'direction':direction,'budget_seconds':args.seconds}
    finally:signal.alarm(0)
    result['solver_sha256']=hashlib.sha256(solver.read_bytes()).hexdigest();result['adapter_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(result,default=str,indent=2)+'\n');print(json.dumps({'status':result['status'],'output':str(args.output)}),flush=True)
if __name__=='__main__':main()
