"""Replay downloaded deformation certificates; no run-status-only promotion."""
import json,hashlib,importlib.util,collections
from pathlib import Path
from flint import nmod_poly as NP
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent
spec=importlib.util.spec_from_file_location('deform',ROOT/'wave3/interior/deform.py');d=importlib.util.module_from_spec(spec);spec.loader.exec_module(d)
def main():
 records=[]
 for path in sorted((HERE/'inputs/interior').glob('*.json')):
  if path.name.endswith('.receipt.json'):continue
  r=json.loads(path.read_text());receipt=json.loads(path.with_suffix('.json.receipt.json').read_text())
  assert receipt['output_sha256']==d.sha(path) and r['script_sha256']==d.sha(d.__file__)
  source=ROOT/'wave2/proof-miner/compact'/Path(r['input']).name
  assert d.sha(source)==r['input_sha256']
  data=json.loads(source.read_text());q,sy,f,_=d.ft.make_matrix(data,data['factors'][r['factor_index']],r['prime'])
  assert d.enc(q)==r['parameter_modulus'] and q.gcd(q.derivative()).degree()==0
  coeff=[NP(v,r['prime']) for v in r['determinant_coefficients']];assert coeff[0].gcd(q).degree()==0
  sample=r['samples'][-1];x=sample['xi'];f[r['normalized_coefficient_index']]=(f[r['normalized_coefficient_index']]+x)%q
  exact=d.division_free(d.matrix(f,data['beta'],r['rows'],q),q)
  assert d.enc(exact)==sample['determinant'] and d.evaluate(coeff,x,q)==exact
  positive=[i for i,v in enumerate(coeff) if i and v]
  assert bool(positive)==(r['status']=='NONCONSTANT_FIXED_MINOR_ON_REDUCED_PARAMETER_ALGEBRA')
  records.append({'file':path.name,'sha256':d.sha(path),'configuration':r['configuration'],'monomial':r['interior_monomial'],'status':r['status'],'degree_mod_prime':max(positive,default=0),'preliminary_residuals':[{k:v for k,v in z.items() if k in ('xi','vanishes')} for z in r['preliminary_minor_recomputed']]})
 out={'status':'REPLAY_PASS','count':len(records),'statuses':dict(collections.Counter(r['status'] for r in records)),'method':'SHA verification, independent division-free determinant at off-grid coefficient, polynomial evaluation and reduced-algebra unit checks','nonclaim':'modular constant means inconclusive in characteristic zero; no solved deformed locus','records':records}
 (HERE/'interior-replay.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='records'}))
if __name__=='__main__':main()
