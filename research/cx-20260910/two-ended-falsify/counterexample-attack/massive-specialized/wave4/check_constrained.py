"""Independent binomial-series oracle for generic restored-tail compilation."""
import json,sys
from pathlib import Path
from flint import fmpq
import constrained as c
sys.path.insert(0,str(c.ROOT));import oracle

def main():
 checks=0;sectors=[(6,9,5,9),(6,9,7,11),(8,12,9,13)]
 for p,q,alpha,beta in sectors:
  case={'p':p,'q':q,'alpha':alpha,'beta':beta,'a':1,'b':-1,'base':[0]*p,'direction':[0]*(p-1)+[1],'restored':[[1,2,'1']]}
  rows,cols,m,d,degree=c.build(case);factor={'factor':['-2','1'],'common_polynomial_y':[['-3'],['1']]};modulus,full=c.full_matrix(case,factor,65521)
  f=[v(fmpq(2)) for v in c.polynomial(case)];f[p*beta-1]+=3
  ff=[int(v.p)*pow(int(v.q),-1,65521)%65521 for v in f]
  for h in c.hs(p,q,True):
   off=beta*(q-h);K=off+p*beta-2
   expected=oracle.binomial_power(ff,(q-h)*pow(p,-1,65521)%65521,K) if K>=0 else []
   col=c.hs(p,q,True).index(h)
   for r in range(1,p*beta-1):
    want=expected[off+r] if off+r>=0 else 0
    assert int(full[r-1][col][0])==want;checks+=1
   if h in cols:
    j=cols.index(h)
    for i,row in enumerate(rows):
     val=(m[i][j]+3*d[i][j])(fmpq(2));assert int(val.p)*pow(int(val.q),-1,65521)%65521==expected[off+row];checks+=1
  # A genuine common-power control has fixed column identically zero.
  case['direction']=[0]*p;case['restored']=[]
  factor={'factor':['-2','1'],'common_polynomial_y':[['0'],['1']]};_,power=c.full_matrix(case,factor,65521)
  assert all(not row[-1] for row in power);assert c.rank_certificate(case,factor)['status']=='UNRESOLVED_NONUNIT_OR_RANK_DEFECT';checks+=2
 result={'status':'PASS','checks':checks,'sectors':sectors,'oracle':'Independent finite binomial products against QQ recurrence and full finite-algebra compiler; common-power full-tail control','source_sha256':c.sha(c.__file__)}
 (Path(__file__).parent/'constrained-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
if __name__=='__main__':main()
