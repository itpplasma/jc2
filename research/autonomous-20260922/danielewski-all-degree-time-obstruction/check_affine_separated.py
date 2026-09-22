#!/usr/bin/env python3
"""Author behavioral checks for affine-separated-exclusion.md, not a review."""
from __future__ import annotations
from pathlib import Path
import hashlib
import platform
import sympy as s

x,v,w,a,u=s.symbols('x v w a u')


def zero(e: s.Expr, label: str) -> None:
    q=s.cancel(e)
    if q!=0: raise AssertionError(f'{label}: {s.factor(q)}')


def poisson(f: s.Expr,g: s.Expr) -> s.Expr:
    return (x*x*(s.diff(f,x)*s.diff(g,v)-s.diff(f,v)*s.diff(g,x))
            +(2*v-a)*(s.diff(f,x)*s.diff(g,w)-s.diff(f,w)*s.diff(g,x))
            +2*x*w*(s.diff(f,v)*s.diff(g,w)-s.diff(f,w)*s.diff(g,v)))


def chart_boundary_checks() -> None:
    p=v*(v-a)
    C=3+(x-1)**7
    B=1+x+x*x
    for q in (2,3,4):
        K=1+v*(v-a)
        H=p**q*K
        F=C*w**q*K+B
        zero(F.subs(w,p/x**2)-(C*H/x**(2*q)+B),'literal regularity')
        for vv,ww in [(x*x*u,x*x*u*u-a*u),(a+x*x*u,x*x*u*u+a*u)]:
            FF=s.expand(F.subs({v:vv,w:ww},simultaneous=True))
            zero(s.diff(FF,x).subs({x:0,u:0})-s.diff(B,x).subs(x,0),'retained transverse derivative')
            zero(s.diff(FF,u).subs({x:0,u:0}),'retained tangent derivative')
        # B'(-1/2)=0 gives a critical point on the ACTUAL v=w=0 curve.
        pt={x:-s.Rational(1,2),v:0,w:0}
        for coord in (x,v,w):
            zero(poisson(F,coord).subs(pt),'critical point from additive term')


def high_multiplicity_example() -> None:
    # F=x+(x-1)^5 w^2, a=2. The top coefficient has multiplicity 5>4,
    # beyond VL-B, and both retained restrictions have degree two.
    F=x+(x-1)**5*w*w
    D=2*x**5-10*x**3+20*x*x-15*x+4
    assert s.degree(D,x)==5 and D.subs(x,0)==4
    assert s.gcd(D,x)==1
    A=(x-1)**5/x**4
    zero(x**5*(1+s.diff(A,x))-D,'critical abscissa polynomial')
    # At v=1,w=-1/x^2, the surface relation holds. Every root of D is
    # nonzero, and the three independent generator brackets vanish there.
    pt={v:s.Integer(1),w:-1/x**2,a:s.Integer(2)}
    zero((x*x*w-v*(v-a)).subs(pt),'critical point carrier')
    for coord in (x,v,w):
        num=s.fraction(s.cancel(poisson(F,coord).subs(pt)))[0]
        zero(s.rem(num,D,x),'surface tangent critical certificate')
    # Separate chart-gradient oracle, without the Poisson routine above.
    FF=F.subs(w,x*x*u*u-2*u)
    for diff in (s.diff(FF,x),s.diff(FF,u)):
        num=s.fraction(s.cancel(diff.subs(u,1/x**2)))[0]
        zero(s.rem(num,D,x),'plane chart gradient certificate')
    assert s.cancel((x*x*w-v*(v-a)).subs({v:1,w:1/x**2,a:2}))!=0
    bad=s.fraction(s.cancel(s.diff(FF,x).subs(u,1/x**2)))[0]
    assert s.rem(bad,D+1,x)!=0


def critical_value_and_coefficient_checks() -> None:
    # H=[v(v-2)]^q has critical values 0 and (-1)^q, for every q>=2.
    for q in (2,3,5,8):
        H=(v*(v-2))**q
        zero(s.diff(H,v).subs(v,1),'nonzero critical point')
        assert H.subs(v,1)==(-1)**q
        assert H.subs(v,0)==H.subs(v,2)==0
        assert s.diff(H,v).subs(v,0)==s.diff(H,v).subs(v,2)==0
    e,b,t,c0=s.symbols('e b t c0')
    for m in (4,6,10):
        C=c0+e*x**m-b*x**(m+1)/t
        zero(s.diff(C,x)-x**(m-1)*(m*e-(m+1)*b*x/t),'forced derivative')
        # A specific forced C has squarefree roots: exact negative control
        # for trying to omit the finite-root critical-point step.
        spec=s.Poly(C.subs({c0:1,e:0,b:1,t:1}),x)
        assert s.gcd(spec,spec.diff()).degree()==0


def scope_controls() -> None:
    X,Y=s.symbols('X Y')
    f=X+X*X*Y**3
    assert list(s.groebner([s.diff(f,X),s.diff(f,Y)],X,Y))==[1]
    # Rational mate exists despite regular-pair exclusion.
    g=v/x**2
    zero(x*x*s.diff(g,v)-1,'rational mate of x')
    # The other retained line has v=a!=0, so g has a double pole there.
    zero(g.subs(v,a+x*x*u)-(a/x**2+u),'retained reciprocal pole')


def main() -> None:
    chart_boundary_checks()
    high_multiplicity_example()
    critical_value_and_coefficient_checks()
    scope_controls()
    print('PASS: literal separation, both retained gradients, actual critical points,')
    print('      high-multiplicity remainder certificate, one-root submersion and rational controls')
    print('The all-degree result is a paper proof, not a finite search or independent review.')
    print(f'Python {platform.python_version()}; SymPy {s.__version__}')
    print('sha256='+hashlib.sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=='__main__':
    main()
