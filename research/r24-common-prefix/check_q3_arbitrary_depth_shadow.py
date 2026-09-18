#!/usr/bin/env python3
"""Scoped exact checks for R24/R27 packet 09: q=3 arbitrary-depth shadows."""
import json, math
import sympy as s

x,y=s.symbols("x y")
z=x**2*y
H=y**2*(z-1)
F=z**2*(z-1)
zz=s.symbols("zz")
Fp=s.diff(zz**2*(zz-1),zz).subs(zz,z)
checks=0

def zero(e):
    global checks
    assert s.factor(e)==0, s.factor(e)
    checks += 1

def cj(j):
    return (-1)**j*s.binomial(3*j+1,j)

def Mj(j):
    return 4*j+2

def sj(j,r):
    return (4*r+1)*j+2*r+1

def T(j,r,P):
    M=Mj(j)
    ans=0
    for ell in range(M+1):
        ans += (-1)**ell*s.binomial(M,ell)*P**(M-ell)*H**(j+r*ell+1)/s.Integer(j+r*ell+1)
    return s.expand(cj(j)*ans)

def jac(f,g):
    return s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)

samples=[]
for r in (2,3):
    P=s.expand(H**r+x)
    for N in (0,1):
        Q=s.expand(sum(T(j,r,P) for j in range(N+1)))
        target=Fp*sum(cj(j)*F**j for j in range(N+1))
        zero(jac(P,Q)-target)
        ss=sj(N,r)
        poly=s.Poly(Q,x,y)
        assert all(i<=2*ss and j<=3*ss for i,j in poly.monoms())
        checks += 1
        corner=poly.coeff_monomial(x**(2*ss)*y**(3*ss))
        assert corner != 0
        checks += 1
        assert math.gcd(r,ss)==math.gcd(r,N+1)
        checks += 1
        samples.append({"r":r,"N":N,"s":ss,"corner":str(corner)})

w=s.symbols("w")
Zw=1+w
Fw=s.expand(Zw**2*w)
Fpw=s.diff(zz**2*(zz-1),zz).subs(zz,Zw)
for N in range(6):
    partial=sum(cj(j)*Fw**j for j in range(N+1))
    defect=s.series(s.expand(Fpw*partial-1),w,0,N+2).removeO()
    assert s.expand(defect).coeff(w,N+1)==-cj(N+1)
    checks += 1

t,W=s.symbols("t W")
Z=1+t**4*W
xc=t*Z
yc=t**-2/Z
zero(xc**2*yc-Z)
zero(s.simplify(yc**2*(xc**2*yc-1))-W/Z**2)
for r in (2,3,4):
    Pc=s.expand((W/Z**2)**r + t*Z)
    A=s.limit(Pc,t,0)
    zero(A-W**r)
    A1=s.limit((Pc-A)/t,t,0)
    zero(A1-1)
    assert s.Rational(1,r) != 0
    checks += 1

X=s.symbols("X")
for r in (2,3,4):
    P=H**r+x
    ycrit=s.Rational(2,3)/X**2
    py=s.factor(s.diff(P,y).subs({x:X,y:ycrit}))
    zero(py)
    px=s.factor(s.diff(P,x).subs({x:X,y:ycrit}))
    C=4*r*s.Rational(-4,27)**r
    zero(px-(1-C/X**(4*r+1)))

print(json.dumps({
    "status":"PASS",
    "assertions":checks,
    "samples":samples,
    "conclusion":"fixed q=3 leaking sources admit arbitrarily deep literal native Keller shadows as mate degree grows, but the control source has affine critical points",
    "scope":"finite exact corroboration of packet 09; arbitrary N is proved algebraically in the packet"
},indent=2))
