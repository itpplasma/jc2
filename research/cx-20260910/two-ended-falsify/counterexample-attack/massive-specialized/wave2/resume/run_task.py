"""Hard-budget, provenance-checked locus continuation and new-line entrypoint."""
import argparse,hashlib,json,subprocess,sys,time
from pathlib import Path
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
import domain
ROOT=Path(__file__).resolve().parent
LOCUS=ROOT.parents[1]/'exceptional-locus'

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def atomic(path,data):
 temp=path.with_suffix(path.suffix+'.install');temp.write_text(json.dumps(data,indent=2)+'\n');temp.replace(path)
def valid_projection(path):
 data=json.loads(path.read_text())
 required=('alpha','beta','a','b','base','direction','projected_gcd','first','second')
 if not all(k in data for k in required):raise ValueError('incomplete projection JSON')
 if len(data['base'])!=6 or len(data['direction'])!=6:raise ValueError('invalid coefficient shape')
 if not isinstance(data['projected_gcd'],list) or not all(isinstance(v,list) for v in data['first']+data['second']):raise ValueError('invalid projection polynomial shape')
 return data

def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--mode',choices=('resume','line'),required=True)
 ap.add_argument('--index',type=int,required=True)
 ap.add_argument('--source',type=Path)
 ap.add_argument('--output',type=Path,required=True)
 ap.add_argument('--budget',type=int,default=1800)
 ap.add_argument('--pilot-index',action='store_true')
 args=ap.parse_args()
 if args.pilot_index:
  if args.mode!='line':raise ValueError('pilot-index requires line mode')
  args.index=json.loads((ROOT/'pilot-240.json').read_text())['cases'][args.index]['case']
 args.output.mkdir(parents=True,exist_ok=True)
 start=time.monotonic();key=f'{args.mode}-{args.index:09d}'
 out=args.output/f'{key}.json';log=args.output/f'{key}.log';receipt=args.output/f'{key}.receipt.json'
 stage='saved_projection_continuation';status='UNRESOLVED';exitcode=None;error=None;source=None
 with log.open('a') as stream:
  try:
   needs_projection=False
   if args.mode=='resume':
    if args.source is None:raise ValueError('resume requires source directory')
    source=args.source/f'line-{args.index:02d}.json';classification=args.source/f'line-{args.index:02d}.classification.json'
    if classification.exists():
     closed=json.loads(classification.read_text())
     if closed.get('status')=='ALL_COMPLEX_HIGH_LINE_EXCLUDED':
      verified=(source.exists() and closed.get('input_sha256')==sha(source)
       and closed.get('postprocess_sha256')==sha(LOCUS/'postprocess.py')
       and closed.get('full_tail_source_sha256')==sha(LOCUS/'full_tail_locus.py'))
      status='SKIPPED_PREVIOUSLY_CLOSED' if verified else 'CLOSED_PROVENANCE_NEEDS_REVIEW_NO_REPLAY'
      data={'index':args.index,'status':status,'source':str(source),'seconds':time.monotonic()-start};atomic(receipt,data);print(json.dumps(data));return
    prior=json.loads(source.read_text());config,axis=divmod(args.index,6);sector,signs=divmod(config,4)
    alpha,beta=((5,9),(5,11),(7,9),(7,11))[sector];a,b=((1,1),(1,-1),(-1,1),(-1,-1))[signs]
    direction=[0]*6;direction[axis]=1;case={'alpha':alpha,'beta':beta,'a':a,'b':b,'base':[0]*6,'direction':direction}
    if not all(k in prior for k in ('projected_gcd','first','second')):
     stage='missing_projection_started';source=args.output/f'{key}.projection.json'
     if source.exists():valid_projection(source)
     else:needs_projection=True
    elif not all(k in prior for k in case):
     recovered={**case,**prior,'metadata_recovered_from_axis_index':args.index,'original_record_sha256':sha(source)}
     source=args.output/f'{key}.projection.json'
     if source.exists():valid_projection(source)
     else:atomic(source,recovered);valid_projection(source)
    else:valid_projection(source)
   else:
    case=domain.decode(args.index);source=args.output/f'{key}.projection.json'
    if source.exists():valid_projection(source)
    else:needs_projection=True;stage='new_multi_high_projection'
   if needs_projection:
    pending=source.with_suffix(source.suffix+'.pending')
    script="import sys,json;sys.path.insert(0,sys.argv[1]);import slice_v2 as s;c=json.loads(sys.argv[2]);s.run(*(c[k] for k in ('alpha','beta','a','b','base','direction')),projection_only=True,checkpoint=sys.argv[3])"
    remaining=args.budget-(time.monotonic()-start)
    if remaining<=0:raise subprocess.TimeoutExpired('projection',args.budget)
    subprocess.run([sys.executable,'-c',script,str(LOCUS),json.dumps(case),str(pending)],stdout=stream,stderr=subprocess.STDOUT,timeout=remaining,check=True)
    valid_projection(pending);pending.replace(source)
   remaining=args.budget-(time.monotonic()-start)
   if remaining<=0:raise subprocess.TimeoutExpired('resume',args.budget)
   command=[sys.executable,str(ROOT/'worker.py'),str(source),str(out)]
   r=subprocess.run(command,stdout=stream,stderr=subprocess.STDOUT,timeout=remaining);exitcode=r.returncode
   if exitcode:status='UNRESOLVED_PROCESS_ERROR'
   elif out.exists():status=json.loads(out.read_text()).get('status','UNRESOLVED_INVALID_CHECKPOINT')
   else:status='UNRESOLVED_NO_CHECKPOINT'
  except subprocess.TimeoutExpired:status='HARD_TIMEOUT_UNRESOLVED'
  except Exception as e:status='UNRESOLVED_PROCESS_ERROR';error=repr(e);print(error,file=stream,flush=True)
 data={'mode':args.mode,'index':args.index,'status':status,'exit_code':exitcode,'seconds':time.monotonic()-start,'budget':args.budget,'output':str(out),'output_sha256':sha(out) if out.exists() else None,'domain_sha256':domain.DOMAIN_SHA if args.mode=='line' else None,'projection_replayed':False,'stage':stage,'error':error,'runner_sha256':sha(Path(__file__)),'worker_sha256':sha(ROOT/'worker.py')}
 atomic(receipt,data);print(json.dumps(data),flush=True)
if __name__=='__main__':main()
