#!/usr/bin/env python3
"""R15-U2 exact boundary/resultant regressions.

Predictions fixed before execution: reciprocal differentiation and the
constant-unit implicit recursion preserve polynomial p-coefficients; the
lowest-weight identities retain their nonzero source row; nonmonic cubic
repeated-face formulas and the explicit critical family are exact; resultant
identities agree with native Keller differentiation; degree-one inverses have
all four compositions. Any nonzero remainder falsifies its asserted formula.
These finite tests do not prove an unrestricted no-graph or descent theorem.
"""
from __future__ import annotations
import json
import platform
from pathlib import Path
import sympy as s

x,y,z,t,p,q,U,V=s.symbols('x y z t p q U V')
count=0
categories={}

def check(expr, category):
    global count
    r=s.cancel(s.expand(expr))
    if r != 0:
        raise AssertionError((category,r))
    count+=1
    categories[category]=categories.get(category,0)+1

def truncate(expr, variable, precision):
    poly=s.Poly(s.expand(expr),variable)
    return s.Add(*(c*variable**mon[0] for mon,c in poly.terms() if mon[0]<precision))

def inv_series(expr, variable, precision):
    poly=s.Poly(expr,variable)
    a0=poly.nth(0)
    if a0==0: raise AssertionError('not a series unit')
    coeff=[1/a0]
    for n in range(1,precision):
        coeff.append(s.expand(-sum(poly.nth(j)*coeff[n-j] for j in range(1,n+1))/a0))
    return sum(coeff[j]*variable**j for j in range(precision))

# Direct reciprocal derivative oracle and truncated implicit equations.
for d in (2,3,4):
    for h in (1,2,3):
        P=t**h*y**d+y**(d-1)+(t+1)*y**(d-2)+2*t
        G=s.expand(z**d*(P.subs(y,1/z)-p))
        check(z**(d-2)*s.diff(P,y).subs(y,1/z)+s.diff(G,z)-d*G/z,
              'reciprocal_identity')
        precision=9
        zz=s.Integer(0)
        # Since G_z(0,0,p)=1, the coefficient needed at step n is literal -G_n.
        for n in range(1,precision):
            coeff=s.Poly(truncate(G.subs(z,zz),t,n+1),t).nth(n)
            zz=s.expand(zz-coeff*t**n)
        check(truncate(G.subs(z,zz),t,precision),'implicit_recursion')
        zp=s.Poly(zz,t)
        check(zp.nth(h)+1,'implicit_leading')
        for j in range(precision):
            if not s.denom(s.cancel(zp.nth(j))).is_number:
                raise AssertionError(('non-polynomial p coefficient',d,h,j))
            count+=1; categories['polynomial_coefficients']=categories.get('polynomial_coefficients',0)+1
        gz=truncate(s.diff(G,z).subs(z,zz),t,precision)
        source=truncate(zz**(d-2)*inv_series(gz,t,precision),t,precision)
        exponent=(d-2)*h
        for j in range(exponent):
            check(s.Poly(source,t).nth(j),'source_order')
        check(s.Poly(source,t).nth(exponent)-(-1)**(d-2),'source_leading')

# Arbitrary-weight identity, directly checked with a nonlinear F and monomials.
for a,b in ((1,1),(1,2),(2,1),(3,2),(2,3)):
    zz=x**a*y**b; F=zz+2*zz**3
    for i in range(4):
        for j in range(4):
            H=x**i*y**j; ell=b*i-a*j
            jac=s.diff(F,x)*s.diff(H,y)-s.diff(F,y)*s.diff(H,x)
            check(jac+ell*x**(a-1)*y**(b-1)*(1+6*zz**2)*H,'vertical_weight')

# The genuine exceptional cubic's last row uses weights -2,1.
X,Z,delta=s.symbols('X Z delta')
for i in range(6):
    for j in range(6):
        H=X**i*Z**j; ell=-2*i+j
        jac=s.diff(3*X*Z**2,X)*s.diff(H,Z)-s.diff(3*X*Z**2,Z)*s.diff(H,X)
        check(jac-3*ell*Z*H,'cubic_weight')

# Repeated nonmonic cubic: exact equation without licensing the localization.
a,b,C,D,Hh,u=s.symbols('a b C D Hh u', nonzero=True)
r=-b/(2*a); TT=C-b**2/(4*a)
check((r+u)*(a*u**2+TT)-(a*(r+u)**3+b*(r+u)**2+C*(r+u)),
      'repeated_cubic')
P=a*Hh**2*y**3+Hh*b*y**2+C*y+D
check(a*(Hh*y)**3+b*(Hh*y)**2+C*Hh*y+Hh*(D-p)-Hh*(P-p),
      'nonmonic_lattice')

# Independent critical-point equations for the all-h all-D excluded family.
for h in range(1,9):
    for dd in (s.Integer(0),x,x**2+2*x,x**5+1):
        P=y*(x**h*y-1)**2+dd
        check(s.diff(P,y)-(x**h*y-1)*(3*x**h*y-1),'critical_factor')
        check(s.diff(P,y).subs(y,1/(3*x**h)),'critical_y')
        check(27*x**(h+1)*s.diff(P,x).subs(y,1/(3*x**h))
              -(27*x**(h+1)*s.diff(dd,x)-4*h),'critical_x')
        if dd==0:
            check(s.diff(P,x).subs(y,x**(-h)),'critical_constant_D')

# Rational mate guard: unit Jacobian is not polynomial membership.
P=x*y**2+y; Q=-1/y
check(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)-1,'rational_guard')

# Exact resultant PDEs tested independently against native Jacobians.
for d in (2,3,4):
    P=x+y**d; Q=y+P**2
    R=s.resultant(P-p,Q-q,y)
    check(R-(-1)**d*(x+(q-p**2)**d-p),'resultant_value')
    sub={p:P,q:Q}
    check(s.diff(R,p).subs(sub, simultaneous=True)+s.diff(Q,y)*s.diff(R,x).subs(sub,simultaneous=True),
          'resultant_PDE')
    check(s.diff(R,q).subs(sub, simultaneous=True)-s.diff(P,y)*s.diff(R,x).subs(sub,simultaneous=True),
          'resultant_PDE')

# Discriminant of a bad primitive model may vanish on an unramified cover.
vv,uu,xx=s.symbols('vv uu xx')
model=xx**2-uu*(uu-1)**2
check(s.discriminant(model,xx)-4*uu*(uu-1)**2,'normalization_guard')
check(s.rem(model.subs(xx,(uu-1)*vv),vv**2-uu,vv),'normalization_guard')

# Literal degree-one classification and inverse assembly.
for aa,kk in ((1,1),(2,3),(-1,2)):
    for bb in (x,x**3+x+1):
        hh=lambda w:w**2+w+1
        P=aa*y+bb; Q=-s.Rational(kk,aa)*x+hh(P)
        A=s.Rational(aa,kk)*(hh(U)-V); B=(U-bb.subs(x,A))/aa
        check(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)-kk,'linear_Keller')
        check(A.subs({U:P,V:Q},simultaneous=True)-x,'linear_inverse')
        check(B.subs({U:P,V:Q},simultaneous=True)-y,'linear_inverse')
        PP=aa*B+bb.subs(x,A)
        QQ=-s.Rational(kk,aa)*A+hh(PP)
        check(PP-U,'linear_inverse'); check(QQ-V,'linear_inverse')

out={'status':'PASS','assertions':count,'categories':categories,
     'python':platform.python_version(),'sympy':s.__version__,
     'scope':'finite exact calibration, not universal JC2 or independent proof review'}
base=Path(__file__).resolve().parent.parent
(base/'boundary-resultant-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
