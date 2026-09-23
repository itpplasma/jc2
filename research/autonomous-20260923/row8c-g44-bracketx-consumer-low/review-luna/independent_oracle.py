"""Independent sparse-monomial oracle for the frozen G44 face control."""
import json
from pathlib import Path
import sympy as sp
r=sp.Symbol('r')
h=1291756832812537*r**2-314828451840*r+150994944

def field(c):
    c=sp.cancel(sp.sympify(c))
    n,d=sp.fraction(c)
    n=sp.Poly(n,r,domain=sp.QQ); d=sp.Poly(d,r,domain=sp.QQ)
    rem=sp.rem(n,sp.Poly(h,r,domain=sp.QQ),domain=sp.QQ)
    # Invert denominator in Q[r]/(h), rather than reduce the rational expression.
    inv=sp.invert(d,sp.Poly(h,r,domain=sp.QQ))
    return sp.rem(rem*inv,sp.Poly(h,r,domain=sp.QQ),domain=sp.QQ).as_expr()

def add(A,B):
    C=dict(A)
    for e,c in B.items(): C[e]=field(C.get(e,0)+c)
    return {e:c for e,c in C.items() if c!=0}
def scale(A,c): return {e:field(c*v) for e,v in A.items() if field(c*v)!=0}
def mul(A,B):
    C={}
    for (i,j),a in A.items():
      for (k,l),b in B.items(): C[(i+k,j+l)]=field(C.get((i+k,j+l),0)+a*b)
    return {e:c for e,c in C.items() if c!=0}
def deriv(A,n):
    C={}
    for (i,j),c in A.items():
      if n=='x' and i: C[(i-1,j)]=field(i*c)
      if n=='y' and j: C[(i,j-1)]=field(j*c)
    return C
def bracket(A,B): return add(mul(deriv(A,'x'),deriv(B,'y')),scale(mul(deriv(A,'y'),deriv(B,'x')),-1))

data=json.loads(Path(__file__).parents[1].joinpath('control.json').read_text())
a=[field(v) for v in data['a']]
b=[field(v) for v in data['b']]
# Construct the bivariate outputs directly from their monomial supports.
P={(k+1,3*k+1):c for k,c in enumerate(a) if c!=0}
Q={(k+1,3*k):c for k,c in enumerate(b) if c!=0}
J=add(bracket(P,Q),{(1,0):1})
assert not J, J
assert max(i+j for i,j in P)==22 and max(i+j for i,j in Q)==33
assert max(i for i,j in P)==6 and max(i for i,j in Q)==9
# The G44 claimed top forms have seven and ten nonzero monomials when alpha != 0.
Ptop={e:c for e,c in P.items() if sum(e)==22}
Qtop={e:c for e,c in Q.items() if sum(e)==33}
assert set(Ptop)=={(6,16)} and set(Qtop)=={(9,24)}
assert len(Ptop)<7 and len(Qtop)<10
assert field(Ptop[(6,16)])==a[5] and field(Qtop[(9,24)])==b[8]
# Mutations: wrong sign and adding x to the mate both fail the same target identity.
wrong=add(bracket(P,Q),{(1,0):-1})
assert wrong
mutQ=add(Q,{(1,0):1})
assert add(bracket(P,mutQ),{(1,0):1})
# Independent endpoint arithmetic for A=(5,2) and (13,5).
# Prop. 8.2(2) gives unordered endpoints {(-1,0),(2,1)} for k=1.
# Calculate edge normals from mA,nA for both assignments (m,n)=(2,3).
def normal(start,end):
    dx=end[0]-start[0]; dy=end[1]-start[1]
    g=sp.gcd(abs(dx),abs(dy))
    nx,ny=(-dy//g,dx//g)
    return (nx,ny) if nx<0 else (-nx,-ny) # orient into rho<0,sigma>0
for A in [(5,2),(13,5)]:
    starts=[(2*A[0],2*A[1]),(3*A[0],3*A[1])]
    assignments=[(( -1,0),(2,1)),((2,1),(-1,0))]
    normals=[]
    for ep,eq in assignments:
        normals.append((normal(starts[0],ep),normal(starts[1],eq)))
    # Assignment one gives distinct successor normals; assignment two gives current (-3,8) twice.
    assert normals[1]==((-3,8),(-3,8)), (A,normals)
    assert normals[0][0]!=normals[0][1], (A,normals)
print('PASS: exact sparse bracket -x over Q[r]/(h); degrees and columns verified; prescribed G44 top forms absent; both bracket mutations rejected; both endpoint assignments audited.')
