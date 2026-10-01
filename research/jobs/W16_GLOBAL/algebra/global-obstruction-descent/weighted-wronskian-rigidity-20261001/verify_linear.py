#!/usr/bin/env python3
"""Exact independent controls; bounded eigenspaces are not universal proof."""
import sympy as s
x,y,z=s.symbols('x y z')
n,m=s.symbols('n m',positive=True,integer=True)
P=s.Function('P')(x,y); Q=s.Function('Q')(x,y)
J=s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)
W=n*P*s.diff(Q,x)-m*s.diff(P,x)*Q
V=n*P*s.diff(Q,y)-m*s.diff(P,y)*Q
def zero(f):
    assert s.expand(f)==0, f
zero(s.diff(V,x)-s.diff(W,y)-(n+m)*J)
zero(V*s.diff(P,x)-W*s.diff(P,y)-n*P*J)
zero(V*s.diff(Q,x)-W*s.diff(Q,y)-m*Q*J)
def jac(p,q):
    return s.expand(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x))
def wr(p,q):
    return s.expand(s.degree(p,x)*p*s.diff(q,x)-s.degree(q,x)*s.diff(p,x)*q)
# Sharp actual Keller boundary with both degrees >=2.
p=x*x+y; q=p*p+x
zero(jac(p,q)+1); zero(wr(p,q)-(2*y-6*x*x))
n0,m0=2,4
v=n0*p*s.diff(q,y)-m0*s.diff(p,y)*q
w=wr(p,q)
e=s.Matrix([v,-w]); A=e.jacobian([x,y]).subs({x:0,y:0})
T=s.Matrix([p,q]).jacobian([x,y]).subs({x:0,y:0})
assert T.det()!=0
assert T*A==s.diag(-n0,-m0)*T
# Each removed premise has an exact independent source control.
p=x; q=x*x+x+y
zero(jac(p,q)-1); zero(wr(p,q)+x+2*y)
p=x*x+y; q=x*x-y
zero(jac(p,q)+4*x); zero(wr(p,q)-8*x*y)
# Reciprocal derivatives sum to zero at all roots, not just selected roots.
B=y**3-y
terms=[1/s.diff(B,y).subs(y,r) for r in [-1,0,1]]
assert sum(terms)==0 and len(set(terms))>1
# A nonlinear constant-damping field has a polynomial eigenfunction;
# one eigenfunction is insufficient for the two-output proof.
lam,beta=s.symbols('lam beta',nonzero=True)
f=(z-lam*y/3)**2+beta*y**4
force=-2*lam**2*y/9-2*beta*y**3
zero(z*s.diff(f,y)+(lam*z+force)*s.diff(f,z)-4*lam*f/3)
# Distinct affine weights: eigenvalue 2 has only a linear polynomial.
basis=[1,y,z,y*y,y*z,z*z]
unknown=s.symbols('u0:6'); f=sum(u*b for u,b in zip(unknown,basis))
D=z*s.diff(f,y)+(6*z-8*y)*s.diff(f,z)
rows=s.Poly(D-2*f,y,z).coeffs()
mat,_=s.linear_eq_to_matrix(rows,unknown)
ker=mat.nullspace(); assert len(ker)==1
f0=s.expand(sum(c*b for c,b in zip(ker[0],basis)))
assert s.Poly(f0,y,z).total_degree()==1
print('PASS: full Euler identities; sharp Keller and two premise mutations.')
print('PASS: equilibrium conjugacy; complete-root residues; affine eigenspace.')
print('PASS: nonlinear single-eigenfunction control prevents a weaker false inference.')
