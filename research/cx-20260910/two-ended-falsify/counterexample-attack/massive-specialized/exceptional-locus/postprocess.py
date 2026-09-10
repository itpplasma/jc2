"""Bounded in-place processing; bulk exact coefficients stay on the cluster."""
import argparse,hashlib,json,subprocess,sys,time
from fractions import Fraction
from flint import fmpq_poly, fmpq
from pathlib import Path
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parent

def highzero(data,factor):
 q=factor['factor']
 if len(q)!=2 or not Fraction(q[1]):return False
 t=-Fraction(q[0])/Fraction(q[1])
 return data['beta']>=3 and all(Fraction(u)+t*Fraction(v)==0 for u,v in zip(data['base'],data['direction']))

def leading_unit(factor):
 q=fmpq_poly([fmpq(v) for v in factor['factor']]);v=fmpq_poly([fmpq(x) for x in factor['common_polynomial_y'][-1]])
 return v.gcd(q).degree()==0

def process(path,budget):
 digest=hashlib.sha256(path.read_bytes()).hexdigest();record=path.with_suffix('.classification.json')
 if record.exists():
  old=json.loads(record.read_text())
  if old.get('input_sha256')==digest and old.get('postprocess_sha256')==hashlib.sha256(Path(__file__).read_bytes()).hexdigest():return old
 data=json.loads(path.read_text());raw=path.with_suffix('.full-tail.json');log=path.with_suffix('.full-tail.log');status='UNRESOLVED';start=time.monotonic();error=None
 if data.get('status')=='PROJECTED_LOCUS_COMPUTED':
  with log.open('w') as stream:
   try:
    r=subprocess.run([sys.executable,str(ROOT/'full_tail_locus.py'),str(path),'--output',str(raw)],stdout=stream,stderr=subprocess.STDOUT,timeout=budget)
    if r.returncode:error='full-tail process exit '+str(r.returncode)
   except subprocess.TimeoutExpired:error='full-tail hard timeout'
  cert=json.loads(raw.read_text()) if raw.exists() and not error else {'results':[]}
  byindex={v['factor_index']:v for v in cert['results']};factors=[]
  for i,f in enumerate(data.get('factors',[])):
   if highzero(data,f):kind='HIGH_ZERO_EXCLUDED_BY_LINEAR_REMAINDER_THEOREM'
   elif f.get('remaining_common_degree')==0 and leading_unit(f):kind='EXCLUDED_BY_SELECTED_TAIL_MINORS'
   elif byindex.get(i,{}).get('status')=='FULL_HIGH_TAIL_EXCLUDED_BY_UNIT_13_MINOR' and leading_unit(f):kind='FULL_HIGH_TAIL_EXCLUDED_BY_UNIT_13_MINOR'
   else:kind='UNRESOLVED';
   factors.append({'index':i,'parameter_root_count':len(f['factor'])-1,'status':kind})
  if factors and all(v['status']!='UNRESOLVED' for v in factors):status='ALL_COMPLEX_HIGH_LINE_EXCLUDED'
  elif data.get('projected_gcd') and len(data['projected_gcd'])==1:status='ALL_COMPLEX_HIGH_LINE_EXCLUDED'
 else:factors=[];error='slice lift incomplete or timed out'
 out={'input':path.name,'input_sha256':digest,'source_status':data.get('status'),'status':status,'factors':factors,'seconds':time.monotonic()-start,'budget_seconds':budget,'error':error,'full_tail_certificate_sha256':hashlib.sha256(raw.read_bytes()).hexdigest() if raw.exists() else None,'postprocess_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'full_tail_source_sha256':hashlib.sha256((ROOT/'full_tail_locus.py').read_bytes()).hexdigest()};record.write_text(json.dumps(out,indent=2)+'\n');return out

def main():
 ap=argparse.ArgumentParser();ap.add_argument('directory',type=Path);ap.add_argument('--budget',type=int,default=60);ap.add_argument('--index',type=int);args=ap.parse_args();paths=[args.directory/f'line-{args.index:02d}.json'] if args.index is not None else sorted(args.directory.glob('line-[0-9][0-9].json'))
 for path in paths:
  try:r=process(path,args.budget);print(json.dumps(r),flush=True)
  except Exception as e:print(json.dumps({'input':str(path),'status':'UNRESOLVED_PROCESS_ERROR','error':repr(e)}),flush=True)
if __name__=='__main__':main()
