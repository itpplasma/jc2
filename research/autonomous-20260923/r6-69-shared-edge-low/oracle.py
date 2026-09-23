"""Exact behavioral oracle: degrees/cone Euler data, not hand congruences."""
from math import gcd
from fractions import Fraction as F
from functools import lru_cache
import json

def records(j,e,N):
 out=[]
 for D in range(1,2*e+1):
  for n in range(1,D+1):
   if D%n:continue
   for r in range(D//n):
    q=D//n-r; L=n*q
    if L%N or (N*j)%q:continue
    if r==0 and (gcd(n,6)!=1 or n//gcd(n,18-j)!=N):continue
    if any(1-F(a2,2)-F(2*a3,3)==-F(D//n,6)+r for a2 in (0,1) for a3 in (0,1)):
     out.append((D,L,n,q,r))
 return out

def stars(j,e):
 G=gcd(e,14-j);N=e//G;A=(14-j)//G; rec=records(j,e,N)
 @lru_cache(None)
 def solve(t,D,L,start):
  if t==0:return 1 if D==L==0 else 0
  return sum(solve(t-1,D-z[0],L-z[1],ix) for ix,z in enumerate(rec) if ix>=start and z[0]<=D and z[1]<=L)
 answer=0
 for k in range(G+1):
  for v in (0,1):
   if A%3==0 and v:continue
   # Direct orbifold equation, no integer cap characterization.
   for t in range(1,2*e+1):
    if 1-t-F(2*v,3)!=F(G+k,3)-G:continue
    answer+=solve(t,2*e,N*(G+k),0)
 return answer

closed={j:[stars(j,e) for e in range(2,21-j)] for j in (1,7,13,17)}
assert all(not any(z) for z in closed.values())
# Independent gap count for the infinity delta, explicitly enumerate semigroup.
gaps={}
for j in range(1,18):
 if j%3==0:continue
 d=9+j; missing=[v for v in range(2*d) if not any((v-b*d)>=0 and (v-b*d)%3==0 for b in range(3))]
 assert len(missing)==8+j
 gaps[j]=len(missing)
# Real trefoil action, with multiplication applied right first.
def mul(x,y):return tuple(x[y[i]] for i in range(len(x)))
def power(x,n):
 ans=tuple(range(len(x)))
 for _ in range(n):ans=mul(ans,x)
 return ans
x=(1,0,2);y=(1,2,0);identity=(0,1,2)
assert power(x,2)==power(y,3)==identity
meridian=mul(x,power(y,2))
assert power(meridian,2)==identity and meridian!=identity
assert all({i,meridian[i],y[i],mul(y,y)[i]}=={0,1,2} for i in range(3))
# On <2m,ell>, slope order is 2/gcd(2, meridional coefficient).
order=lambda slope:2//gcd(2,slope[0])
assert order((16,3))==order((6,1))==1
assert order((17,3))==2 # mutated j=1 edge fails N=1
assert stars(2,3)>0
print(json.dumps({'closed_levels_star_counts':closed,'infinity_gap_counts':gaps,'control':{'j':2,'e':3,'stars':stars(2,3),'trefoil_meridian':meridian,'edge_index':2,'hC_order':1,'h0_order':1,'mutated_hC_order':2}},indent=2))
