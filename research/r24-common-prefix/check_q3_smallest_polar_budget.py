#!/usr/bin/env python3
"""Exact scoped replay for R27 packet 13. Not a JC2 proof."""
import sympy as s

x,y,t,Z,W=s.symbols("x y t Z W")
a0,a1,a2,a3,a4,a5=s.symbols("a0 a1 a2 a3 a4 a5")
b0,b1,b2=s.symbols("b0 b1 b2")
c0,c1,c2=s.symbols("c0 c1 c2")
d0=s.symbols("d0")
ss,u=s.symbols("ss u")

A=u**6+a5*u**5+a4*u**4+a3*u**3+a2*u**2+a1*u+a0
B=b0+b1*u+b2*u**2
C=c0+c1*u+c2*u**2-2*a4*u**3-2*a5*u**4-2*u**5
D=d0-b2*u
E=u**4+a5*u**3+a4*u**2-(c2+a3)*u-(c1+a2)
Psi=A+ss*B+ss**2*C+ss**3*D+ss**4*E
P=s.expand(x**4*Psi.subs({ss:1/x,u:y}))

PP=s.Poly(P,x,y)
assert PP.degree(x)<=4 and PP.degree(y)<=6
assert PP.coeff_monomial(x**4*y**6)==1
assert PP.total_degree()==10

# Terminal q=3 normalization.
expr=s.expand(P.subs({x:t*Z,y:t**-2/Z}).subs(Z,1+t**4*W))
ser=s.series(expr,t,0,2).removeO().expand()
assert s.expand(ser.coeff(t,0)-W**2)==0
lam=b1+d0
assert s.expand(ser.coeff(t,1)-lam)==0

# Projective polar at [0:1:0].
sigma,X=s.symbols("sigma X")
Phi=s.expand(sigma**10*P.subs({x:X/sigma,y:1/sigma}))
Fx=s.diff(Phi,X)
Gy=s.expand(10*Phi-sigma*s.diff(Phi,sigma)-X*Fx)
tau=s.symbols("tau")
fs=s.expand(Fx.subs({sigma:tau**2,X:tau**3*u})/tau**9)
gs=s.expand(Gy.subs({sigma:tau**2,X:tau**3*u})/tau**12)
assert s.factor(fs.subs(tau,0)-4*u*(u-1)*(u+1))==0
assert s.factor(gs.subs(tau,0)-2*(u-1)*(u+1)*(3*u**2-2))==0
for eps in (1,-1):
    combo=s.expand(gs-s.Rational(eps,2)*fs)
    c0e=s.expand(combo.coeff(tau,0))
    assert s.expand(c0e.subs(u,eps))==0
    assert s.expand(s.diff(c0e,u).subs(u,eps))==0
    assert s.expand(combo.coeff(tau,9).subs(u,eps)+s.Rational(eps,2)*lam)==0

# Exact squarefree sample.
sample={a0:1,a1:0,a2:0,a3:0,a4:0,a5:0,
        b0:0,b1:1,b2:0,c0:0,c1:0,c2:0,d0:0}
Ps=s.expand(P.subs(sample))
assert s.factor(Ps-(x**4*y**6+x**4+x**3*y-2*x**2*y**5+y**4))==0

# Exact local projective resultant order 27 at [0:1:0].
Phi0=s.expand(sigma**10*Ps.subs({x:X/sigma,y:1/sigma}))
F0=s.diff(Phi0,X)
G0=s.expand(10*Phi0-sigma*s.diff(Phi0,sigma)-X*F0)
R0=s.factor(s.resultant(F0,G0,X))
assert s.limit(R0/sigma**27,sigma,0)!=0
assert s.limit(R0/sigma**26,sigma,0)==0

# Exact opposite order 30 at [1:0:0].
v=s.symbols("v")
Phi1=s.expand(sigma**10*Ps.subs({x:1/sigma,y:v/sigma}))
Fy=s.diff(Phi1,v)
Gx=s.expand(10*Phi1-v*Fy-sigma*s.diff(Phi1,sigma))
R1=s.factor(s.resultant(Fy,Gx,v))
assert s.limit(R1/sigma**30,sigma,0)!=0
assert s.limit(R1/sigma**29,sigma,0)==0
assert s.gcd(s.Poly(u**6+1,u),s.Poly(6*u**5,u)).degree()==0

# Affine critical scheme length 24 in the sharp sample.
Px=s.diff(Ps,x)
Py=s.diff(Ps,y)
GB=s.groebner([Px,Py],x,y,order="lex")
LM=[p.LM(order=GB.order).exponents for p in GB.polys]
assert LM==[(3,0),(2,1),(1,3),(0,20)]
length=sum(1 for i in range(3) for j in range(20)
           if not any(i>=a and j>=b for a,b in LM))
assert length==24

print("PASS R27 smallest-q3 polar budget")
print("symbolic q=3 family; lambda=b1+d0")
print("squarefree sample: projective infinity orders 27,30; affine critical length 24")
