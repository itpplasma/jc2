import itertools,json
from fractions import Fraction as Q
# Independent finite group oracle: direct permutation multiplication, no GAP.
identity=(0,1,2,3)
a=(1,0,3,2); b=(1,2,0,3)
def mul(p,q): return tuple(p[q[j]] for j in range(4))
def inv(p): return tuple(p.index(j) for j in range(4))
def word(w):
 p=identity
 for v in w:
  q=(a,b)[abs(v)-1]; p=mul(p,q if v>0 else inv(q))
 return p
# Literal relators from unsimplified certified x-projection output.
rels=[[-1,2,1,1,-2,-1],[1,2,-1,-2]*2,[2,1,-2,-2,-2,-1,2,2]]
assert all(word(r)==identity for r in rels)
assert mul(a,b)!=mul(b,a)
H={identity};todo=[identity]
while todo:
 p=todo.pop()
 for q in (a,b):
  r=mul(p,q)
  if r not in H:H.add(r);todo.append(r)
assert len(H)==12
# Mutation control: the abelian relation fails in this same assignment.
assert word([1,2,-1,-2])!=identity
B=Q(-8,9); E2=Q(-16,729)
assert B**3+B**2+4*E2==0
assert 27*B**3+108*B**2+144*B+64+108*E2==0
assert B**3+2*B**2+8*E2!=0
print(json.dumps({'literal_relators_identity':True,'quotient_order':len(H),'nonabelian':True,'mutated_commutator_fails':True,'parameter':['-8/9','4i/27']},indent=2))
