"""Checkpointed exact locus work; no previously completed projection is replayed."""
import argparse,hashlib,itertools,json,sys,time
from pathlib import Path
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent;LOCUS=HERE.parents[1]/'exceptional-locus'
sys.path.insert(0,str(LOCUS));import slice_v2 as s

def write(path,data):
 path=Path(path);tmp=path.with_suffix(path.suffix+'.tmp');tmp.write_text(json.dumps(data,indent=2)+'\n');tmp.replace(path)

def resume(source,output):
 source=Path(source);output=Path(output);digest=hashlib.sha256(source.read_bytes()).hexdigest();data=json.loads(source.read_text())
 if output.exists():
  state=json.loads(output.read_text());assert state['resume_input_sha256']==digest
  assert state['resume_source_sha256']==hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'worker algorithm hash changed'
  assert state['regular_gcd_source_sha256']==hashlib.sha256(Path(s.__file__).read_bytes()).hexdigest(),'regular-gcd algorithm hash changed'
 else:
  projected=s.dec(data.get('projected_gcd',[]))
  if not projected:
   write(output,{**data,'status':'UNRESOLVED_ZERO_PROJECTION','resume_input_sha256':digest});return
  _,factors=projected.factor_squarefree()
  completed=[];pending=[{'factor':s.enc(s.monic(q)),'multiplicity':mult,'stage':'two_pencils'} for q,mult in factors]
  if data.get('status')=='PROJECTED_LOCUS_COMPUTED' and data.get('factors'):
   pending=[]
   for record in data['factors']:
    common=[s.dec(v) for v in record['common_polynomial_y']];q=s.dec(record['factor'])
    if not common or common[-1].gcd(q).degree()==0:completed.append(record)
    else:pending.append({'factor':record['factor'],'multiplicity':record['multiplicity'],'stage':'two_pencils'})
  state={**data,'status':'INCREMENTAL_LIFT_PENDING','resume_input_sha256':digest,'resume_source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'regular_gcd_source_sha256':hashlib.sha256(Path(s.__file__).read_bytes()).hexdigest(),'pending':pending,'factors':completed,'projection_replayed':False}
  write(output,state)
 if not state.get('pending'):
  state['status']='PROJECTED_LOCUS_COMPUTED';write(output,state);return
 F=[s.dec(v) for v in data['first']];G=[s.dec(v) for v in data['second']];cache={};built=None;start=time.monotonic()
 while state['pending']:
  item=state['pending'][-1];q=s.dec(item['factor']);mult=item['multiplicity']
  try:
   if 'common' in item:common=[s.dec(v) for v in item['common']]
   else:
    common=s.ygcd(F,G,q);item.update({'common':[s.enc(v) for v in common],'stage':'additional_minors','next_minor':0});write(output,state)
   if len(common)>1:
    if built is None:built=s.build(*(data[k] for k in ('alpha','beta','a','b','base','direction')))
    rows,m,d=built;choices=list(itertools.combinations(range(len(rows)),8))
    for j in range(item.get('next_minor',0),len(choices)):
     indices=choices[j]
     if indices not in cache:cache[indices]=s.minor(m,d,indices)
     common=s.ygcd(common,cache[indices],q);item.update({'common':[s.enc(v) for v in common],'next_minor':j+1});write(output,state)
     if len(common)==1:break
   state['factors'].append({'factor':s.enc(q),'multiplicity':mult,'remaining_common_degree':len(common)-1,'common_polynomial_y':[s.enc(v) for v in common],'status':'EXCLUDED_BY_SELECTED_TAIL_MINORS' if len(common)==1 else 'NECESSARY_LOCUS_REMAINS'});state['pending'].pop();state['seconds_this_resume']=time.monotonic()-start;write(output,state)
   print(json.dumps({'completed_strata':len(state['factors']),'pending_strata':len(state['pending']),'degree':q.degree(),'sy_degree':len(common)-1}),flush=True)
  except s.SplitLocus as split:
   divisor=split.args[0];quotient,remainder=divmod(q,divisor);assert not remainder and divisor.degree()>0 and quotient.degree()>0
   state['pending'].pop();state['pending'].extend({'factor':s.enc(s.monic(v)),'multiplicity':mult,'stage':'two_pencils'} for v in (divisor,quotient));write(output,state)
 state['status']='PROJECTED_LOCUS_COMPUTED';write(output,state)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('source');ap.add_argument('output');args=ap.parse_args();resume(args.source,args.output)
if __name__=='__main__':main()
