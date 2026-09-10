"""Repair only nonregular v1 gcd strata; preserve original projection artifacts."""
import argparse,hashlib,itertools,json,sys
from pathlib import Path
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
import slice_v2 as s

def main():
 ap=argparse.ArgumentParser();ap.add_argument('input');ap.add_argument('--output',required=True);args=ap.parse_args();path=Path(args.input);data=json.loads(path.read_text());repaired=[];bad=[]
 for i,f in enumerate(data.get('factors',[])):
  common=[s.dec(v) for v in f['common_polynomial_y']];q=s.dec(f['factor'])
  if common and common[-1].gcd(q).degree()>0:bad.append((i,f))
  else:repaired.append(f)
 if bad:
  rows,m,d=s.build(*(data[k] for k in ('alpha','beta','a','b','base','direction')));F=[s.dec(v) for v in data['first']];G=[s.dec(v) for v in data['second']];cache={}
  for oldindex,factor in bad:
   pending=[s.dec(factor['factor'])]
   while pending:
    q=pending.pop()
    try:
     common=s.ygcd(F,G,q);tested=2
     for indices in itertools.combinations(range(len(rows)),8):
      if len(common)==1:break
      if indices not in cache:cache[indices]=s.minor(m,d,indices)
      common=s.ygcd(common,cache[indices],q);tested+=1
     repaired.append({'factor':s.enc(q),'multiplicity':factor['multiplicity'],'remaining_common_degree':len(common)-1,'common_polynomial_y':[s.enc(v) for v in common],'all_selected_minors_tested':tested,'status':'EXCLUDED_BY_SELECTED_TAIL_MINORS' if len(common)==1 else 'NECESSARY_LOCUS_REMAINS','repaired_v1_factor':oldindex})
    except s.SplitLocus as split:pending.extend((split.args[0],q//split.args[0]))
 data.update({'factors':repaired,'repair_input_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'repair_source_sha256':hashlib.sha256(Path(s.__file__).read_bytes()).hexdigest(),'repaired_factor_count':len(bad)});Path(args.output).write_text(json.dumps(data,indent=2)+'\n');print(json.dumps({'repaired_factor_count':len(bad),'output':args.output}))
if __name__=='__main__':main()
