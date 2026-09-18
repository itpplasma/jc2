#!/usr/bin/env python3
"""Native replay of the total-residual countercontrol (terminal row indices)."""
import sympy as s
x,y,t,W=s.symbols("x y t W")
z=x**2*y
H=y**2*(z-1)
P=s.expand(H**2+2*x)
Qp=s.expand(H**5+H**4+x*(5*H**3+4*H**2)+x**2*(4+s.Rational(15,2)*H))
S=s.expand(x**4*H)
Qm=s.expand(Qp-S)
def J(F,G): return s.expand(s.diff(F,x)*s.diff(G,y)-s.diff(F,y)*s.diff(G,x))
assert s.expand(J(P,Qp)-15*z*(3*z-2))==0
for F,imax,jmax in ((P,4,6),(Qp,10,15),(Qm,10,15)):
    for (i,j),c in s.Poly(F,x,y).terms():
        assert c and 0<=i<=imax and 0<=j<=jmax
zt=1+t**4*W
sub={x:t*zt,y:t**-2/zt}
def defect(Q):
    jt=s.cancel(J(P,Q).subs(sub)*t**2/zt-15*t**2/zt)
    return s.series(jt,t,0,8).removeO().expand()
em=defect(Qm); ep=defect(Qp)
# The coordinate determinant t^2/z has already been included above.
# Do not shift these terminal indices by two a second time.
for j in (0,1,2):
    assert em.coeff(t,j)==0
assert s.expand(em.coeff(t,3)-8*W**2)==0
assert s.expand(em.coeff(t,4)+2)==0
assert s.expand(em.coeff(t,5))==0
for j in range(6):
    assert s.expand(ep.coeff(t,j))==0
assert s.expand(ep.coeff(t,6)-60*W)==0
rho=s.diff(8*W**2/W,W).subs(W,0)
assert rho==8 and s.Rational(rho,4)==2
assert -2+s.Rational(rho,4)==0
print("PASS total-residual falsifier: old=-2, increment=+2, total=0")
