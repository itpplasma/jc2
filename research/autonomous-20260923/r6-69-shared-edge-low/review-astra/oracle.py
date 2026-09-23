"""Independent behavioral checks: actual group actions and finite torus quotients."""
from itertools import permutations
from math import gcd
import json

def mul(a,b): return tuple(a[b[i]] for i in range(len(a)))
def power(a,n):
 r=tuple(range(len(a)))
 for _ in range(n): r=mul(r,a)
 return r

def cycles(a):
 unseen=set(range(len(a))); out=[]
 while unseen:
  x=min(unseen); c=[]
  while x in unseen:
   unseen.remove(x);c.append(x);x=a[x]
  out.append(c)
 return out

# Enumerate actual degree-three trefoil representations, not (q,r) data.
reps=[]
for x in permutations(range(3)):
 for y in permutations(range(3)):
  h=power(x,2)
  if h!=power(y,3): continue
  orb={0}
  while True:
   new=orb|{x[i] for i in orb}|{y[i] for i in orb}
   if new==orb: break
   orb=new
  if len(orb)!=3: continue
  # Positive meridian in abelianization: [x]=3, [y]=2.
  m=mul(x,power(y,2)) # y inverse for these order-three representations
  if h==tuple(range(3)) and sorted(map(len,cycles(m)))==[1,2]:
   ell=mul(h,power(m,6)) # m^-6=m^6 since m has order two
   assert ell==tuple(range(3))
   cable=mul(power(m,16),power(ell,3))
   mutation=mul(power(m,17),power(ell,3))
   assert cable==tuple(range(3)) and mutation!=cable
   reps.append((x,y))
assert len(reps)==6

# Enumerate Hermite-normal lattices, computing vector orders by repeated
# membership; never assume the determinant divisibility as a filter.
checks=0
for L in range(1,31):
 for d in range(1,L+1):
  if L%d: continue
  c=L//d
  for b in range(d):
   def inside(v):
    u,w=v
    return w%c==0 and (u-b*(w//c))%d==0
   def order(v):
    return next(k for k in range(1,L+1) if inside((k*v[0],k*v[1])))
   for j in range(1,18):
    if j%3==0: continue
    N=order((18-j,3));n=order((6,1));q=L//n
    assert L%N==0 and L%n==0 and (N*j)%q==0
    checks+=1

# The elementary ordinary-companion action is independently constructed
# on a cyclic set via x=m^3, y=m^2, h=m^6.
ordinary=0
for n in range(1,39):
 m=tuple((i+1)%n for i in range(n));x=power(m,3);y=power(m,2)
 assert power(x,2)==power(y,3)
 if len(cycles(power(x,2)))!=1: continue
 assert gcd(n,6)==1
 for j in (1,7,13,17):
  assert len(cycles(power(m,18-j))[0])==n//gcd(n,18-j)
  ordinary+=1

# Infinity semigroup from actual reachability, not the genus formula.
gaps={}
for j in range(1,18):
 if j%3==0: continue
 bound=3*(9+j); reach={3*a+(9+j)*b for a in range(bound) for b in range(bound)}
 count=sum(i not in reach for i in range(bound))
 assert count==8+j
 gaps[j]=count
print(json.dumps({'transitive_control_representations':len(reps),'hnf_order_checks':checks,'ordinary_action_checks':ordinary,'semigroup_gaps':gaps,'mutated_cable_coefficient_rejected':True},indent=2))
