"""Independent finite-action controls for the local smoothing relation."""
from itertools import permutations

def mul(p,q):return tuple(p[q[i]] for i in range(len(p)))
def inv(p):return tuple(p.index(i) for i in range(len(p)))
def artin(a,b):return b,mul(mul(inv(b),a),b)
def power(a,b,n):
 for _ in range(n):a,b=artin(a,b)
 return a,b
def supp(p):return {i for i,j in enumerate(p) if i!=j}
def cycles(n,*cc):
 p=list(range(n))
 for c in cc:
  for i,j in zip(c,c[1:]+c[:1]):p[i]=j
 return tuple(p)
# Same cycle type; local relation sigma^4 alone really is weaker.
a=cycles(6,(0,1),(2,3));b=cycles(6,(0,2),(4,5))
assert power(a,b,4)==(a,b) and power(a,b,2)!=(a,b)
count=0
for a in permutations(range(4)):
 for b in permutations(range(4)):
  comm=mul(a,b)==mul(b,a)
  assert (power(a,b,2)==(a,b))==comm
  if not supp(a)&supp(b):
   assert comm and power(a,b,4)==(a,b)
   count+=1
print('PASS: Artin-square iff commutation on all 576 S4 pairs;',count,'disjoint-support pairs; S6 Artin-four mutation rejects smoothing')
