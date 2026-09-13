#!/usr/bin/env python3
"""Behavioral controls for the full-parameter proof, not a cusp normal-form search."""

import sympy as s

r,w,x,y,u,v,h=s.symbols('r w x y u v h')


def jac(f,g,a,b):
    return s.expand(s.diff(f,a)*s.diff(g,b)-s.diff(f,b)*s.diff(g,a))


def zero(expr):
    return s.cancel(s.expand(expr))==0


def val(expr,clear):
    poly=s.Poly(s.expand(expr*y**clear),y)
    return min(ij[0] for ij,co in poly.terms() if co!=0)-clear


def model(a,e,ll,c):
    t=r-a+e*w
    uu=t**2+ll*w
    vv=t*w+2*t**3/(3*ll)
    alpha=1/(3*e**2)
    beta=a*ll/e**2-ll**2/(3*e**3)
    gamma=(a**2*e-a*ll+2*c*e**2)/(3*e**3)
    hh=vv**2-4*uu**3/(9*ll**2)+alpha*uu**2+beta*vv+gamma*uu
    c0=(-a**3*ll-3*a*c*e*ll+3*c**2*e**3+3*c*ll**2)/(9*e**3)
    l0=-4*a/3+2*ll/(3*e)
    b0=2*a**2/(3*e)+a*ll/(3*e**2)-ll**2/(3*e**3)+4*c/3
    d0=4*r**2/(3*e)-2*a*r/e+b0
    e0=(r-a)**4/(3*e**2)+(2*a/(3*e**2)-2*ll/(9*e**3))*(r-a)**3+gamma*(r-a)**2
    owned=2*e*w**2*(c+r*w)/3+5*(r*w)**2/3+l0*w*(c+r*w)+(r*w)*d0+e0
    assert zero(hh-owned)
    assert zero(jac(uu,vv,r,w)+ll*w)
    assert zero(t**3-3*uu*t+3*ll*vv)
    source={r:x*y**3-c*y,w:1/y}
    us=s.expand(uu.subs(source,simultaneous=True))
    vs=s.expand(vv.subs(source,simultaneous=True))
    hs=s.expand(owned.subs(source,simultaneous=True))
    s.Poly(hs,x,y)
    assert zero(hs.subs(y,0)-2*e*x/3-c0)
    assert zero(jac(us,vs,x,y)-ll)
    return us,vs,hs


count=0
for parameters in ((0,1,1,1),(2,3,5,7),(-1,2,-3,4),(0,-2,3,-5)):
    a,e,ll,c=map(s.Integer,parameters)
    us,vs,hs=model(a,e,ll,c)
    assert val(us,2)==-2
    assert val(vs,3)==-3
    assert val(hs,0)==0
    for i in range(3):
        coefficient=(hs-1)**2+hs+3
        assert val(coefficient*us**i,2*i)==-2*i
        assert val(vs*coefficient*us**i,3+2*i)==-3-2*i
        count+=2
    # Across the two basis sectors, tied leading orders are impossible.
    first=(hs+1)*us**2+hs**2
    second=vs*(hs**2+2)*us
    assert val(first+second,5)==-5
    assert val((hs+2)*us**2+vs*(hs-1),4)==-4
    count+=2
print('PASS: four exact parameter strata, full source-ring identity and original Jacobians')
print(f'PASS: {count} direct Laurent sector and cross-sector controls')
print('ALL BOUNDED CONTROLS PASS; no global cusp attachment is inferred')
