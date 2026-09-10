"""Hard bounded process wrapper. A timeout is unresolved, never a proof."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--source-dir',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--budget',type=int,default=1800)
    ap.add_argument('--seed',type=int,default=0)
    ap.add_argument('--max-loci',type=int,default=8)
    args=ap.parse_args()
    if args.budget<10:ap.error('budget must be at least ten seconds')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    command=[sys.executable,str(HERE/'mine.py'),'--source-dir',str(args.source_dir),
             '--certificate-dir',str(args.source_dir),
             '--output',str(args.output),'--seconds',str(max(5,args.budget-min(60,args.budget//4))),
             '--seed',str(args.seed),'--max-loci',str(args.max_loci)]
    start=time.monotonic();receipt={'command':command,'budget':args.budget}
    with args.output.with_suffix('.log').open('w') as log:
        try:
            result=subprocess.run(command,stdout=log,stderr=subprocess.STDOUT,timeout=args.budget)
            receipt.update(status='PROCESS_COMPLETE' if result.returncode==0 else 'UNRESOLVED_PROCESS_FAILURE',
                           returncode=result.returncode)
        except subprocess.TimeoutExpired:receipt['status']='UNRESOLVED_HARD_TIMEOUT'
    receipt['seconds']=time.monotonic()-start
    if args.output.exists():receipt['output_sha256']=hashlib.sha256(args.output.read_bytes()).hexdigest()
    args.output.with_suffix('.receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt),flush=True)

if __name__=='__main__':main()
