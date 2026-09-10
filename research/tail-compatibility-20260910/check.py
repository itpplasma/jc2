from sage.all import *
import json,hashlib
R=PowerSeriesRing(QQ,'t',default_prec=24); t=R.gen()
checks=0
for n,m,g in [(4,6,2),(6,9,3),(6,10,2),(8,12,4)]:
 V=1+t**2
 B=V**(n//g)
 direct=sum((binomial(QQ(m)/n,j)*(B-1)**j for j in range(12)),R(0))
 expected=V**(m//g)
 for k in range(24):
  assert direct[k]==expected[k]; checks+=1
 assert all(direct[k]==0 for k in range(m+1,m+n)); checks+=1
# Coprime nonconstant binomial controls cannot have zero block.
for n in range(2,9):
 for m in range(2,10):
  if gcd(n,m)!=1: continue
  for j in range(2,n+1):
   B=1+t**j
   direct=sum((binomial(QQ(m)/n,l)*(B-1)**l for l in range(20)),R(0))
   assert any(direct[k]!=0 for k in range(m+1,m+n)); checks+=1
out={'status':'PASS','checks':checks,'scope':'bounded independent binomial checks of coprime blocks and noncoprime obstruction; proof is in recurrence-lane.md','checker_sha256':hashlib.sha256(open(__file__,'rb').read()).hexdigest()}
open(__import__('pathlib').Path(__file__).with_name('evidence.json'),'w').write(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
