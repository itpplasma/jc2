#!/usr/bin/env python3
"""Exact checks of an explicit A3 countercontrol, not a proof of plane JC2.

The symbolic identities below are complete polynomial identities. Separate
rational-point controls verify the reconstructed expressions against the
original map. No AI agents, independent reviews or repository CI are launched.
"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json
import os
import time
import sympy as sp

x,y,z,U,V,W,T,v,C0 = sp.symbols('x y z U V W T v C0')
A=(1+x*y)**3*z+y**2*(1+x*y)*(4+3*x*y)
B=y+3*x*(1+x*y)**2*z+3*x*y**2*(4+3*x*y)
C=2*x-3*x**2*y-x**3*z
F=(A,B,C)
D=27*U**2*W**2-18*U*V*W+16*U+V**3*W-V**2
H=D*T**3+(4-3*V*W)*T-2*W
Delta=sp.diff(H,T)
source={U:A,V:B,W:C,T:x}
r0=(D*x*x+4-3*V*W)/2
r1=(D*x-3*V*r0)/2
c=3*r0*(1+V*x)-4
m=3*(r1+r0*V)
ell=3*r1+V*(3*r0+1)-9*r0*U*x
q=(-ell-m*(V*x-1))/2
p=-m*(V-3*U*x)/2
beta=-m**4*(1+V*x)/64
theta=(c**4-4*c**3-8*c**2+64*c-112)/64
j1=-3*x**4*r0
j0=-x**3*(3*r0-2)
y0=theta*ell-beta*j0
y1=beta
z0=U+(3*r1*x+5)*p+(r1*x*x+2*x)*q*p
z1=3*r1+(3*r1*x+5)*q+(r1*x*x+2*x)*(q*q+p)


def zero(expr):
    assert sp.cancel(sp.expand(expr)) == 0


def report(name, n):
    return {'name':name,'assertions':n,'pid':os.getpid(),'status':'PASS'}


def source_identities():
    J=sp.Matrix(F).jacobian((x,y,z))
    zero(J.det()+2)
    a=(sp.diff(B,y)*sp.diff(C,z)-sp.diff(B,z)*sp.diff(C,y))/(-2)
    a0=x**3*(3*x**3*y*z+9*x*x*y*y+3*x*x*z+3*x*y-4)
    zero(a-a0)
    r0s=2-3*x*y-x*x*z
    r1s=-3*y-x*z
    zero(r0.subs(source, simultaneous=True)-r0s)
    zero(r1.subs(source, simultaneous=True)-r1s)
    ss={U:A,V:B,W:C}
    zero((x*y*y+(1-V*x)*y+3*U*x-V).subs(ss, simultaneous=True))
    cs=3*r0s*(1+B*x)-4
    ms=3*(r1s+r0s*B)
    ls=3*r1s+B*(3*r0s+1)-9*r0s*A*x
    zero(cs-2-x*ms)
    zero(cs*y+ls)
    zero(a0-(-3*x**4*r0s*y-x**3*(3*r0s-2)))
    zero(z-(A+3*r1s*y+(3*r1s*x+5)*y*y+(r1s*x*x+2*x)*y**3))
    zero(H.subs(source, simultaneous=True))
    return report('whole_source_identities',10)


def abstract_reconstruction():
    # All reductions here take place over a symbolic coefficient ring.
    b0,b1,l0,cc,qq,pp,bb,tt=sp.symbols('b0 b1 l0 cc qq pp bb tt')
    zero(((C0-2)**4*(C0+4)-64)-C0*(C0**4-4*C0**3-8*C0**2+64*C0-112))
    # beta*j1=1+c*theta, c*y=-ell imply y=beta*a+theta*ell-beta*j0.
    expr=bb*(b1*y+b0)+tt*l0-bb*b0-y
    expr=sp.expand(expr.subs(l0,-cc*y)).subs(bb*b1,1+cc*tt)
    zero(expr)
    # Monic quadratic plus original reduction gives a linear z expression.
    expr=U+3*r1*y+(3*r1*x+5)*y*y+(r1*x*x+2*x)*y**3
    reduced=sp.rem(expr,y*y-qq*y-pp,y)
    expected=U+(3*r1*x+5)*pp+(r1*x*x+2*x)*qq*pp+(3*r1+(3*r1*x+5)*qq+(r1*x*x+2*x)*(qq*qq+pp))*y
    zero(reduced-expected)
    assert sp.expand(((C0-2)**4*(C0+4)-64)-C0*(C0**4-4*C0**3-8*C0**2+64*C0-111)) != 0
    return report('universal_polynomial_certificate',4)


def field_and_conductor():
    f=W*v**3-2*v*v+V*v-2*U
    zero(sp.discriminant(f,v)+4*D)
    N=27*U*W*W-9*V*W+8
    zero(sp.discriminant(H,T)+4*D*N*N)
    zero(sp.resultant(f,T*sp.diff(f,v)-2,v)-4*W*H)
    # Reverse reconstruction of the original source over the etale open.
    xr=2/sp.diff(f,v); yr=v-1/xr; zr=(2*xr-3*xr*xr*yr-W)/xr**3
    for expr,target in zip(F,(U,V,W)):
        val=sp.cancel(expr.subs({x:xr,y:yr,z:zr}, simultaneous=True)-target)
        num=sp.fraction(val)[0]
        zero(sp.rem(num,f,v))
    DD=sp.symbols('DD')
    HH=DD*T**3+(4-3*V*W)*T-2*W
    De=sp.diff(HH,T)
    zero(De*(De+4)-32-9*DD*T*HH-9*W*(DD*V*T*T+2*DD*T+V*V*W-4*V))
    for extra in (DD,W):
        assert list(sp.groebner([HH,De,extra],T,DD,V,W)) == [1]
    E=9*x**6*y*y*z*z+54*x**5*y**3*z+18*x**5*y*z*z+81*x**4*y**4+72*x**4*y*y*z+9*x**4*z*z+54*x**3*y**3-6*x**3*y*z-63*x*x*y*y-15*x*x*z+3*x*y-2
    zero(Delta.subs(source, simultaneous=True)+2*E)
    zero(sp.discriminant(E,z)-27*x**4*(8*x*y+11))
    coeffs=sp.Poly(E,z).all_coeffs()
    assert sp.gcd_list(coeffs) == 1
    return report('field_and_conductor_identities',12)


def numerical_fibres():
    J=sp.Matrix(F).jacobian((x,y,z))
    points=[(0,0,0),(0,sp.Rational(2,3),-3),(1,0,2),(-2,1,sp.Rational(3,5)),(1,-sp.Rational(4,3),5),(1,sp.Rational(2,3),-1),(-2,sp.Rational(7,6),sp.Rational(19,8))]
    n=0
    for xx,yy,zz in points:
        d0={x:xx,y:yy,z:zz}
        u0,v0,w0=[sp.expand(g).subs(d0) for g in F]
        coeff={x:xx,U:u0,V:v0,W:w0}
        av=J.subs(d0).inv()[0,0]
        assert yy**2 == (q*y+p).subs(coeff).subs(y,yy); n+=1
        assert yy == (y0+y1*av).subs(coeff); n+=1
        assert zz == (z0+z1*yy).subs(coeff); n+=1
        assert zz == (z0+z1*(y0+y1*av)).subs(coeff); n+=1
        assert J.subs(d0).det() == -2; n+=1
    fibre=points[-3:]
    images=[tuple(sp.expand(g).subs(dict(zip((x,y,z),pt))) for g in F) for pt in fibre]
    assert len(set(images))==1; n+=1
    assert fibre[0][0]==fibre[1][0] and fibre[0][1]!=fibre[1][1]; n+=1
    assert J.subs(dict(zip((x,y,z),fibre[0]))).inv()[0,0] != J.subs(dict(zip((x,y,z),fibre[1]))).inv()[0,0]; n+=1
    return report('independent_rational_fibre_checks',n)


def run_named(name):
    return globals()[name]()


if __name__=='__main__':
    start=time.monotonic()
    jobs=[source_identities,abstract_reconstruction,field_and_conductor,numerical_fibres]
    with ProcessPoolExecutor(max_workers=4) as pool:
        rows=list(pool.map(run_named,[f.__name__ for f in jobs]))
    result={'status':'PASS','groups':rows,'assertions':sum(r['assertions'] for r in rows),'worker_processes_observed':len({r['pid'] for r in rows}),'elapsed_seconds':round(time.monotonic()-start,3),'sympy_version':sp.__version__,'scope':'Exact identities for the specified A3 control; no plane W16 closure or independent mathematical review.','ai_agents_launched':0,'independent_reviews':0,'full_repository_ci':False}
    Path(__file__).with_name('checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
