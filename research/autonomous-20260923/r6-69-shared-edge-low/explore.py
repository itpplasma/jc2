from math import gcd
from fractions import Fraction as F
from functools import lru_cache
for j in range(1,18):
 if j%3==0:continue
 for e in range(2,21-j):
  G=gcd(e,14-j);N=e//G;A=(14-j)//G
  rec=[]
  for D in range(1,2*e+1):
   for n in range(1,D+1):
    if D%n:continue
    for r in range(D//n):
     q=D//n-r;L=n*q
     if L%N or (N*j)%q:continue
     if r==0 and gcd(D,6)!=1:continue
     for a2 in (0,1):
      for a3 in (0,1):
       if 1-F(a2,2)-F(2*a3,3)==-F(D//n,6)+r:
        rec.append((D,L,n,q,r,a2,a3))
  @lru_cache(None)
  def solve(t,D,L,start=0):
   if t==0:return [()] if D==L==0 else []
   out=[]
   for ix in range(start,len(rec)):
    z=rec[ix]
    if z[0]<=D and z[1]<=L:
     for tail in solve(t-1,D-z[0],L-z[1],ix):out.append((z,)+tail)
   return out
  stars=[]
  for k in range(G+1):
   for v in (0,1):
    if A%3==0 and v:continue
    if (2*G-k-2*v)%3:continue
    t=1+(2*G-k-2*v)//3
    if t<1:continue
    for z in solve(t,2*e,N*(G+k)):stars.append((k,v,z))
  if stars: print(j,e,G,N,A,len(stars),stars[:2])
