#!/usr/bin/env python3
"""Independent exact checks of the pinned R16 local and boundary identities.
Finite checks do not establish FE, lattice existence, or unrestricted JC2.
"""
from __future__ import annotations
import json
import sympy as s
x,y,p,t,z,u,w,U,V=s.symbols('x y p t z u w U V')
counts={}
def zero(expr, group):
    val=s.cancel(s.expand(expr))
    if val!=0: raise AssertionError((group,s.factor(val)))
    counts[group]=counts.get(group,0)+1
J=lambda f,g,a,b:s.diff(f,a)*s.diff(g,b)-s.diff(f,b)*s.diff(g,a)
# D1: matrix traces, full dual basis and discriminant; not assumed from a formula.
for e in range(1,8):
    M=s.zeros(e)
    for i in range(e-1): M[i+1,i]=1
    M[0,e-1]=z
    powers={i:M**i for i in range(-e+1,2*e-1)}
    gram=s.Matrix(e,e,lambda i,j:s.trace(powers[i+j]))
    for i in range(e):
        for j in range(e):
            zero(s.trace(powers[i-j])/e-(1 if i==j else 0),'D1-dual')
    zero(gram.det()-(-1)**((e-1)*(e-2)//2)*e**e*z**(e-1),'D1-discriminant')
    for n in range(8):
        f=t**n/(e*t**(e-1))
        primitive=t**(n+1)/s.Integer(n+1)
        zero(f*e*t**(e-1)-s.diff(primitive,t),'D1-regular-differential')
# G1: exact ORIGINAL field control, not a polynomial mate.
for e in range(1,7):
    P=x+x**(e+1)*y; q0=1/(e*x**e); H=(1+x**e*y)**e/e
    zero(J(P,q0,x,y)-1,'G1-rational-J')
    zero(J(P,H,x,y)-P**e,'G1-polynomial-source')
    native={x:1/t,y:p*t**(e+1)-t**e}
    zero(P.subs(native, simultaneous=True)-p,'G1-uniformizer')
    zero(q0.subs(native, simultaneous=True)-t**e/e,'G1-uniformizer')
    zero(-s.diff(1/t,t)/(s.diff(P,y).subs(native,simultaneous=True))-t**(e-1),'G1-time-form')
    for N in range(5):
        Tn=sum((-1)**j*s.binomial(e+j-1,j)*(p-1)**j for j in range(N+1))
        zero(s.rem(s.expand(p**e*Tn-1),(p-1)**(N+1),p),'G1-finite-jet')
# X3: direct native decoder and Kummer controls from 25d2004, notes 01-02.
D=1+x*x*y
q=x*D; ww=D**2; rr=2*y+x*x*y*y
zero(q*q*rr-ww*(ww-1),'X3-decoder')
zero(J(q,ww,x,y)-2*q*q,'X3-decoder')
zero(J(q,rr,x,y)-2*(2*ww-1),'X3-decoder')
zero(J(ww,rr,x,y)-4*q*rr,'X3-decoder')
T=w*(w-1)
for h,v in [(w**3*(w-1),2*T),(T*(2*w-1)**4,2*T*(2*w-1))]:
    zero(2*h*s.diff(v,w)-s.diff(h,w)*v-2*h,'X3-Kummer')
h=T*(2*w-1)**4; v=2*T*(2*w-1)
zero(s.diff(v,w).subs(w,0)-2,'X3-marked-root')
zero(s.diff(v,w).subs(w,1)-2,'X3-marked-root')
zero(s.diff(v,w).subs(w,s.Rational(1,2))+1,'X3-marked-root')
# P3: local Jacobian, literal reduced-image pullback, and selected component identities.
P=u+w**3-3*w-1; Q=u*w+s.Rational(3,4)*w**4-s.Rational(3,2)*w**2
zero(J(P,Q,u,w)-u,'P3-local')
zero(J(u,1/u+u*w,u,w)-u,'P3-local')
r0=P+1
image=-27*r0**4-216*r0**2*Q+54*r0**2+64*Q**3-288*Q**2+324*Q
R=27*u**2+44*u*w**3-108*u*w+18*w**6-90*w**4+126*w**2-54
zero(image+u*u*R,'P3-image')
zero(R.subs(u,0)-18*(w-1)**2*(w+1)**2*(w*w-3),'P3-image')
zero(2*(-8)+2+0+6+6+2,'P3-selected-tree')
zero(2*(-8)+5+5+5+3-(4-2),'P3-selected-tree')
zero(5-1-1+1-(2+4-2),'P3-selected-tree')
# The original affine x=0 prime actually has poles, not a polynomial source.
Pn=s.cancel(P.subs({u:x,w:(x*y-1)/x**2},simultaneous=True))
Qn=s.cancel(Q.subs({u:x,w:(x*y-1)/x**2},simultaneous=True))
zero(s.cancel(Pn*x**6).subs(x,0)+1,'P3-affine-poles')
zero(s.cancel(Qn*x**8).subs(x,0)-s.Rational(3,4),'P3-affine-poles')
# FE consumer calibration: all four identities are separate tests.
P=x+y*y; Q=y+P**3; A=U-(V-U**3)**2; B=V-U**3
zero(A.subs({U:P,V:Q},simultaneous=True)-x,'four-inverse-identities')
zero(B.subs({U:P,V:Q},simultaneous=True)-y,'four-inverse-identities')
zero(P.subs({x:A,y:B},simultaneous=True)-U,'four-inverse-identities')
zero(Q.subs({x:A,y:B},simultaneous=True)-V,'four-inverse-identities')
print(json.dumps({'status':'PASS','assertions':sum(counts.values()),'groups':counts,
 'not_claimed':['universal FE','finite stable lattice for arbitrary Keller pair',
 'P3 global polynomial realization','unrestricted JC2','repository-wide gate']},indent=2))
