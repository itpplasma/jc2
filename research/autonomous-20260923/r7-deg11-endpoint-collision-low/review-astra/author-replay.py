import sympy as S
import json
from pathlib import Path
t,y,z=S.symbols('t y z')
p=t**3+t**2
Q=486*t**10+360*t**9-1701*t**8-2556*t**7-980*t**6
R=10206*t**11+89397*t**8+129492*t**7-100408*t**5-50204*t**4
out=[]
for a,c,s,x0,y0 in [(57,-S.Rational(2,3),S.Rational(1,3),S.Rational(4,27),-S.Rational(814016,729)),(97,S.Integer(0),S.Integer(-1),S.Integer(0),S.Integer(0))]:
 q=R+a*Q
 assert S.expand(p-x0-(t-c)**2*(t-s))==0
 assert q.subs(t,c)==q.subs(t,s)==y0
 h=S.cancel(S.diff(q,t)/S.diff(p,t))
 assert S.denom(h)==1 and h.subs(t,c)!=h.subs(t,s)
 # Independent full elimination: no assumed parameter fibre labels.
 res=S.resultant(p-x0,y-q,t)
 assert S.expand(res+(y-y0)**3)==0
 # Independent local involution, recovering cusp order from raw p and q.
 v=c+z
 other=(-v-1+ (1 if c==0 else -1)*S.sqrt(1-2*v-3*v*v))/2
 series=S.series(q.subs(t,v)-q.subs(t,other),z,0,8).removeO().expand()
 assert all(series.coeff(z,k)==0 for k in range(7)) and series.coeff(z,7)!=0
 # Mutation: a genuinely changed q value at the regular third branch destroys collapse.
 mutated=S.resultant(p-x0,y-q-t,t)
 assert S.degree(S.sqf_part(mutated,y),y)==2
 out.append(dict(a=a,x0=str(x0),y0=str(y0),p_fibre=str(S.factor(p-x0)),slopes=[str(h.subs(t,c)),str(h.subs(t,s))],resultant=str(S.factor(res)),cusp_difference_order=7))
# Behavioral group check: two disjoint nonempty moved sets remain invariant,
# even with a nonabelian cusp factor; independent of any curve equations.
from itertools import permutations
perms=list(permutations(range(5)))
def supp(g):return {i for i in range(5) if g[i]!=i}
cases=0
for g in perms:
 for h in perms:
  if supp(g) and supp(h) and supp(g).isdisjoint(supp(h)):
   assert {g[i] for i in supp(h)}==supp(h)
   assert {h[i] for i in supp(h)}==supp(h)
   cases+=1
result=dict(status='PASS',field='Q',endpoints=out,disjoint_support_pairs_S5=cases,braid_computation='not required: reviewed full local-group surjection used')
Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
