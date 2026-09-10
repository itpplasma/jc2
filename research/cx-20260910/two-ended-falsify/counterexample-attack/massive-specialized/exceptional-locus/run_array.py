"""Hard-bounded exact affine-line pilot; 96 distinct complex high axes."""
import argparse,hashlib,json,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--index',type=int,required=True);ap.add_argument('--budget',type=int,default=120);ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
 if not 0<=args.index<96:raise ValueError('index must lie in [0,96)')
 config,axis=divmod(args.index,6);sector,signs=divmod(config,4);alpha,beta=((5,9),(5,11),(7,9),(7,11))[sector];a,b=((1,1),(1,-1),(-1,1),(-1,-1))[signs]
 direction=[0]*6;direction[axis]=1;args.output.mkdir(parents=True,exist_ok=True);out=args.output/f'line-{args.index:02d}.json';log=args.output/f'line-{args.index:02d}.log';receipt=args.output/f'line-{args.index:02d}.receipt.json'
 if receipt.exists() and json.loads(receipt.read_text()).get('exit_code')==0:
  print('completed receipt exists; refusing duplicate',args.index);return
 cmd=[sys.executable,str(ROOT/'slice.py'),'--alpha',str(alpha),'--beta',str(beta),'--a',str(a),'--b',str(b),'--direction',json.dumps(direction),'--seconds',str(max(1,args.budget-5)),'--output',str(out)]
 t=time.monotonic();status='PROCESS_COMPLETED';code=None
 with log.open('w') as stream:
  try:code=subprocess.run(cmd,stdout=stream,stderr=subprocess.STDOUT,timeout=args.budget).returncode
  except subprocess.TimeoutExpired:status='HARD_TIMEOUT_UNRESOLVED'
 data={'index':args.index,'config':config,'axis':axis,'alpha':alpha,'beta':beta,'a':a,'b':b,'domain':'complex affine high-axis T in C; all six lows and permitted Magnus constants over C','budget_seconds':args.budget,'seconds':time.monotonic()-t,'status':status,'exit_code':code,'command':cmd,'slice_sha256':hashlib.sha256((ROOT/'slice.py').read_bytes()).hexdigest(),'output_sha256':hashlib.sha256(out.read_bytes()).hexdigest() if out.exists() else None}
 receipt.write_text(json.dumps(data,indent=2)+'\n');print(json.dumps(data),flush=True)
if __name__=='__main__':main()
