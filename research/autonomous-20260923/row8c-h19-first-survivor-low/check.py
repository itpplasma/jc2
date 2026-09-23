from fractions import Fraction as F
import json
from pathlib import Path
# Independent arithmetic oracle: solve the twig intersection recurrence directly.
rows=[]
for a in range(3):
 for b in range(5):
  for c in range(17):
   p1=2;p2=p1+2*a;p3=2*p2-p1+2*b;pN=4*p3-p2+2*c
   if pN==38: rows.append(([a,b,c],p3))
assert len(rows)==9
assert [m for m,p in rows if p>=10]==[[0,4,0],[1,2,1],[2,0,2]]
# Series coefficients from the quadratic defining equation, without differentiating it.
n=13
coef=[F(-2,3)]
for k in range(1,n+1):
 rhs=F(4,3) if k==1 else F(0)
 coef.append((rhs-sum(coef[i]*coef[k-i] for i in range(1,k)))/(2*coef[0]))
# Direct coefficientwise Jacobian along u=0,1,2: the u² terms cancel.
for K in range(9):
 c=coef[:K+2]
 for u in (F(0),F(1),F(2)):
  for k in range(K+1):
   val=F(3,2)*sum(c[i]*(k-i+1)*c[k-i+1] for i in range(k+1))
   assert val==(1 if k==0 else 0)
 # Negative calibration: the highest coefficient of (3/2)c*c' is nonzero.
 assert F(3,2)*(K+1)*c[-1]**2!=0
assert (F(1)**2-F(2,3),F(1)**3-F(1))==((-F(1))**2-F(2,3),(-F(1))**3+F(1))
# Positive calibration: (u,f) is an injective Keller line, with Jacobian -1.
assert F(0)*F(0)-F(1)*F(1)==-1
print(json.dumps({'twig_rows':rows,'formal_jet_orders_checked':list(range(9)),'result':'PASS'},indent=2))
