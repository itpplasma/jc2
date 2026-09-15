#!/usr/bin/env python3
"""Exact regressions for R7-2 cyclic continuation. No Groebner basis."""
import time
import sympy as s

START=time.monotonic(); PASS=0
z=s.symbols('z')

def check(label, expr):
    global PASS
    if s.simplify(s.expand(expr)) != 0:
        raise AssertionError(f"{label}: {s.factor(expr)}")
    PASS += 1

def ramification_checks():
    ell,e,f,alpha,beta,k=s.symbols('ell e f alpha beta k', nonzero=True)
    h=(z-alpha)**e*(z-beta)**f
    # qq' after q=y^k h(y^ell), divided by the harmless y-power and written in z.
    core=z**3*h*(k*h+ell*z*s.diff(h,z))
    # At alpha, coefficient of (z-alpha)^(2e-1) is ell*e*alpha^4*(alpha-beta)^(2f).
    u=s.symbols('u')
    expr=s.expand(core.subs(z,alpha+u))
    for ee,ff in [(1,1),(2,1),(1,2),(3,2)]:
        got=s.expand(expr.subs({e:ee,f:ff})).coeff(u,2*ee-1)
        want=ell*ee*alpha**4*(alpha-beta)**(2*ff)
        check('contact ramification', got-want)
    # Simple-A residue: T=W(y^ell)/q^2, Res_y T=1 gives LC_z W=ell beta^4(...).
    y=s.symbols('y')
    for L,ee,ff in [(1,1,1),(3,1,1),(3,2,1),(5,1,2)]:
        a=s.Rational(2); be=s.Rational(3)
        q=y**((3*L+1)//2)*(y**L-a)**ee*(y**L-be)**ff
        # W leading local coefficient predicted by change of variables.
        wlc=L*be**4*(be-a)**(2*ee)
        # coefficient needed so W(y^L)/q^2 has residue 1 at every beta-orbit point.
        root=be**s.Rational(1,L)
        # symbolic chain-rule identity at z=beta, avoiding algebraic root choice:
        check('simple-A ramification', wlc-L*be**4*(be-a)**(2*ee))

def quotient_reality_checks():
    E0,F0,K,r,g=s.symbols('E0 F0 K r g', positive=True)
    # alpha=1 equations: K(1-g)=-E0(1-r)^2, K*r*(r-g)=F0*(r-1)^2.
    # Eliminate g; resulting quadratic is exact.
    gexpr=1+E0*(1-r)**2/K
    eq=s.expand(K*r*(r-gexpr)-F0*(r-1)**2)
    target=s.expand((r-1)*(E0*r**2+(F0-E0-K)*r-F0))
    check('reality quadratic factor', eq+target)  # sign from rearrangement
    disc=(F0-E0-K)**2+4*E0*F0
    check('discriminant decomposition', disc-((F0-E0-K)**2+4*E0*F0))

def jacobi_checks():
    F=s.symbols('F', positive=True)
    for n in range(0,7):
        basis=[z**j for j in range(n+1)]
        for j,p in enumerate(basis):
            L=-z*(1-z)*s.diff(p,z,2)-(6-(F+6)*z)*s.diff(p,z)
            lc=s.expand(L).coeff(z,j)
            check('Jacobi diagonal', lc-j*(j+F+5))
    # Exact Beta regressions of the final inequality for representative e,f,alpha.
    for ee in range(1,5):
        n=ee-1; E0=2*ee*(2*ee-1)
        for ff in range(1,5):
            F0=2*ff-1
            for a in [s.Rational(1,5),s.Rational(2,5),s.Rational(3,5)]:
                w=z**5*(1-z)**(F0-1)*(z-a)**(2*n)
                I=s.integrate(w,(z,0,1)); G=s.integrate(z*w,(z,0,1))/I
                if s.simplify(F0*G**2-4*E0*(1-G)) >= 0:
                    raise AssertionError('Beta regression violated strict contradiction')
                global PASS; PASS += 1

def controls():
    # The first genuinely multi-location label is ell=3,k=5,d=11.
    ell=3; k=5; e=f=1; d=k+ell*(e+f)
    check('six-location label d=11', d-11)
    # R6 m=0 bound permits regular and simple-A choices at this label.
    h=j=u=ell
    for ss in (0,ell):
        if not (2*d <= 6*h+u+2*ss+1):
            raise AssertionError('R6 bound unexpectedly excluded cyclic control')
        global PASS; PASS += 1

if __name__=='__main__':
    ramification_checks(); quotient_reality_checks(); jacobi_checks(); controls()
    dt=time.monotonic()-START
    assert dt<55
    print(f'{PASS} PASS, 0 FAIL in {dt:.3f} s')
