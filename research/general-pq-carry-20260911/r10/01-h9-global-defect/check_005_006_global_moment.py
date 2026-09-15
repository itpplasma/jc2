#!/usr/bin/env python3
"""Predictions are committed in 005 and 006 before execution.
Check polynomial tangent coordinates, the resonant constant, the global
Liouville moment, both quadratic roots, and the original R9 source identity.
Finite exact regression only; universal H9 stays OPEN.
Run beside check_002_defect_source.py with Python 3 and SymPy.
"""
import json
import time
import sympy as sp
import check_002_defect_source as core

z,t=core.z,core.t
checks=0


def ok(condition,label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks+=1


def contacts():
    p=lambda a: sp.Poly(a,z,domain=sp.QQ)
    yield core.Contact(2,3,1,1,p(z*z+1),p(z**3+sp.Rational(3,2)*z))
    yield core.Contact(2,3,1,2,p(3*(z*z+1)),p(5*(z**3+sp.Rational(3,2)*z)))
    K=sp.QQ.algebraic_field(sp.sqrt(6))
    for sign in [1,-1]:
        beta=(6+sign*sp.sqrt(6))/18
        e=4*beta/9-sp.Rational(4,81)
        h=sp.Poly(z**9+z**5+beta*z,z,domain=K)
        k=sp.Poly(z**12+sp.Rational(4,3)*z**8
                  +(sp.Rational(2,9)+4*beta/3)*z**4+e,z,domain=K)
        yield core.Contact(3,4,3,1,h,k)


def contact_checks(c):
    p=c.p
    for r in [1,c.S,c.S+3]:
        for u,v in [(p(0),p(0)),(p(7),p(0)),(p(z*z+1),p(2-z))]:
            f=c.h.diff()*u+c.m*c.D*c.h*v
            g=c.k.diff()*u+c.n*c.D*c.k*v
            ok(c.defect(f,g)==c.B.diff()*u+c.M*c.B*v,'defect tangent coordinates')
            ok(c.source(r,f,g)==(u.diff()+(c.S-r)*v).mul_ground(c.C),'source tangent coordinates')
            recovered_u=(c.n*c.D*c.k*f-c.m*c.D*c.h*g).mul_ground(1/c.C)
            recovered_v=(c.h.diff()*g-c.k.diff()*f).mul_ground(1/c.C)
            ok(recovered_u==u and recovered_v==v,'polynomial inverse matrix')
    inverse=sp.invert(c.B.diff(),c.B)
    ok((inverse*c.B.diff()).rem(c.B)==p(1),'inverse binomial derivative')
    for constant in [0,7]:
        U=p(z*z+z)
        v=p(z**2-2)
        d=c.B.diff()*(U+p(constant))+c.M*c.B*v
        moment=(inverse*d-U).rem(c.B)
        ok(moment==p(constant),'local constant moment retained')
        # In the global radial chart, choose R_old=-C*U.
        Rold=U.mul_ground(-c.C)
        marked=(d.mul_ground(c.C)+c.B.diff()*Rold).rem(c.B)
        ok(marked.is_zero==(constant==0),'global mark fixes rather than drops constant')
    d=c.B.diff()*p(z)
    ok((inverse*d).rem(c.B)==p(z),'root-dependent class rejected')
    # Full shear F=h(z+c*t^-S)t^mD, G=k(z+c*t^-S)t^nD.
    # Its exact source follows from the determinant-one shear. Its residue
    # involves only the first shear coefficient, tested independently here.
    for constant in [0,3]:
        f=c.h.diff().mul_ground(constant)
        g=c.k.diff().mul_ground(constant)
        residue=c.n*c.D*c.k*f-c.m*c.D*c.h*g
        ok(residue==p(c.C*constant),'full shear residue')
        ok(c.source(c.S,f,g).is_zero,'shear source-free resonant row')
        ok(c.defect(f,g)==c.B.diff().mul_ground(constant),'shear defect row')


def replay_original_source(sign):
    # q=x*y^4-1 and x=(q+1)/y^4. Work with exact Laurent y-rows;
    # multiplying by J_xy(q,y)=y^4 recovers the original plane Jacobian.
    q=sp.symbols('q')
    K=sp.QQ.algebraic_field(sp.sqrt(6))
    beta=(6+sign*sp.sqrt(6))/18
    e=4*beta/9-sp.Rational(4,81)
    p=lambda a: sp.Poly(a,q,domain=K)
    F={-12:p((q+1)**3*q**9),-7:p((q+1)**2*q**5),-2:p(beta*(q+1)*q)}
    G={-16:p((q+1)**4*q**12),-11:p(sp.Rational(4,3)*(q+1)**3*q**8),
       -6:p((sp.Rational(2,9)+4*beta/3)*(q+1)**2*q**4),-1:p(e*(q+1))}
    J={}
    for i,f in F.items():
        for j,g in G.items():
            power=i+j-1
            J[power]=J.get(power,p(0))+j*f.diff()*g-i*f*g.diff()
    J={i:a for i,a in J.items() if not a.is_zero}
    ok(set(J)=={-4},'all original Jacobian rows retained')
    ok(J[-4]==p(-beta*e*(q+1)),'original J_xy=-beta*e*x*y^4')
    X=1+t**16+z*t**11
    Y=t**-4
    determinant=sp.expand(core.jac(X,Y))
    ok(determinant==-4*t**6,'exact inverse-marked chart determinant')
    source=sp.expand((-beta*e*X*Y**4)*determinant)
    expected=4*beta*e*(t**6+z*t+t**-10)
    ok(sp.Poly(sp.expand((source-expected)*t**10),z,t,extension=sp.sqrt(6)).is_zero,
       'both extra source rows from original polynomial identity')


def direct_global_form_checks():
    x,y=sp.symbols('x y')
    P=x+y**2
    Q=y+P**2
    ok(sp.expand(core.jac(P,Q,x,y))==1,'polynomial automorphism source')
    a=sp.expand(P*sp.diff(Q,x))
    b=sp.expand(P*sp.diff(Q,y)-x)
    primitive=sp.integrate(a,(x,0,x))+sp.integrate(b.subs(x,0),(y,0,y))
    ok(sp.expand(sp.diff(primitive,x)-a)==0,'global primitive dx')
    ok(sp.expand(sp.diff(primitive,y)-b)==0,'global primitive dy')
    X=1+t**5+z*t**3
    Y=t**-1
    F=P.subs({x:X,y:Y},simultaneous=True)
    G=Q.subs({x:X,y:Y},simultaneous=True)
    residue=sp.expand(F*sp.diff(G,t)).coeff(t,-1)
    ok(residue==0,'global radial residue zero')
    # Exact nonzero shear flux by full finite expansion, not only tangent code.
    c=sp.Integer(3)
    F=((z+c*t**-5)**2+1)*t**2
    G=((z+c*t**-5)**3+sp.Rational(3,2)*(z+c*t**-5))*t**3
    ok(sp.expand(core.jac(F,G)+3*t**4)==0,'full finite shear preserves exact source')
    ok(sp.expand(F*sp.diff(G,t)).coeff(t,-1)==-3*c,'full finite shear forbidden residue')


def main():
    start=time.perf_counter()
    for c in contacts():
        contact_checks(c)
    replay_original_source(1)
    replay_original_source(-1)
    direct_global_form_checks()
    print(json.dumps({'status':'PASS','checks':checks,'core_constructor_checks':core.checks,
                      'both_quadratic_roots':True,'universal_H9':'OPEN',
                      'elapsed_seconds':round(time.perf_counter()-start,3)},sort_keys=True))


if __name__=='__main__':
    main()
