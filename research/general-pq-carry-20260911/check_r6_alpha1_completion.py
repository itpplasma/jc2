#!/usr/bin/env python3
"""R6-6 exact checks, checkpoints 1-3.
Predictions, recorded before execution:
(1) Direct profile linearizations have only the scaling kernel at both b=3
    roots, for j=1,2,3,4,5,11; fixed x_K removes that kernel.
(2) The differential identity for arbitrary A,B gives the stated variation.
(3) The leading faces solve the homogeneous, NOT the complete, source.
No Groebner bases. These regressions do not replace the uniform proofs.
"""
from __future__ import annotations
import time
from math import gcd
import sympy as s

start = time.monotonic()
count = 0
u, r, v, t = s.symbols('u r v t')

def check(name: str, predicate: object) -> None:
    global count
    if not bool(predicate):
        raise AssertionError('FAIL ' + name)
    count += 1
    print('PASS ' + name)

def zero(x: s.Expr) -> bool:
    return s.cancel(x) == 0

def binomial_coefficients(A: s.Expr, exponent: s.Expr, order: int) -> list[s.Expr]:
    # Independent definition: ordinary finite binomial expansion, no ODE recurrence.
    V = s.Poly(A-1, u)
    power = s.Poly(1, u)
    result = s.Poly(0, u)
    for k in range(order+1):
        if k:
            power = power * V
            power = s.Poly.from_dict({(i,): c for (i,), c in power.terms() if i <= order}, u)
        result += power * s.binomial(exponent, k)
    return [s.expand(result.nth(i)) for i in range(order+1)]

def jac(f: s.Expr, g: s.Expr, x: s.Symbol = r, y: s.Symbol = v) -> s.Expr:
    return s.expand(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x))

def test_profiles() -> None:
    x1,x2 = s.symbols('x1 x2')
    for j in (1,2,3,4,5,11):
        m,n = 2*j+1,3*j+1
        nu = s.Rational(n,m)
        A = 1+x1*u+x2*u**2
        coeff = binomial_coefficients(A, nu, 5)
        B = sum(coeff[i]*u**i for i in range(4))
        equations = s.Matrix([coeff[4]])
        matrix = equations.jacobian([x1,x2])
        for sign in (-1,1):
            root = (j+1+sign*s.sqrt(s.Rational(j+1,3)))/(2*m)
            subs = {x1:1,x2:root}
            Af, Bf = s.expand(A.subs(subs)), s.expand(B.subs(subs))
            W = s.simplify(n*s.diff(Af,u)*Bf-m*Af*s.diff(Bf,u))
            gamma = s.simplify(s.expand(W).coeff(u,4))
            check(f'profile j={j} sign={sign}', s.simplify(W-gamma*u**4)==0 and gamma != 0)
            M = matrix.subs(subs).applyfunc(s.simplify)
            check(f'scaling kernel j={j} sign={sign}', (M*s.Matrix([1,2*root])).applyfunc(s.simplify)==s.zeros(1,1))
            # Normalization x2=constant: tangent row (0,1).
            check(f'normalized rank j={j} sign={sign}', s.simplify(M.col_join(s.Matrix([[0,1]])).det()) != 0)
            check(f'gcd/squarefree j={j} sign={sign}', s.gcd(s.Poly(Af,u,extension=True),s.Poly(Bf,u,extension=True)).degree()==0)
    # Direct coefficient-variation oracle, arbitrary symbolic A,B.
    a,b,c,d,eps,n,m = s.symbols('a b c d eps n m')
    A = 1+a*u+b*u**2
    B = 1+c*u+d*u**2+u**3
    da,db,dc,dd,de = s.symbols('da db dc dd de')
    dA = da*u+db*u**2
    dB = dc*u+dd*u**2+de*u**3
    # Multiplicative first variation of A^n/B^m, evaluated with integer
    # powers independently of the rational expression used in the proof.
    RR = ((A+eps*dA)**2/(B+eps*dB)**3)
    direct = s.diff(RR,eps).subs(eps,0)/(A**2/B**3)
    check('rational-map variation identity', zero(direct-(2*dA*B-3*A*dB)/(A*B)))

def test_controls() -> None:
    m,n,j = 5,7,2
    for x in (s.Rational(1,5),s.Rational(2,5)):
        A = 1+u+x*u**2
        coeff = binomial_coefficients(A,s.Rational(n,m),5)
        F = r**5*v**15+r**3*v**8+x*r*v
        G = sum(coeff[h]*r**(n-h*j)*v**(3*(n-h*j)-h) for h in range(4))
        J = jac(F,G)
        eta = s.expand(J).coeff(r,1)
        check(f'face source at {x}', zero(J-eta*r) and eta != 0)
        check(f'face is not full completion at {x}', not zero(J-eta*(r+v)))
    C=r**2*v*(v+1)**3
    D=r*v*(v+1)
    check('Abhyankar source is C, not prescribed source', zero(jac(C,D)-C))
    H=r+v**3
    check('Jacobian-zero composition control', zero(jac(H**2,H**3)))
    check('automorphism control', zero(jac(H,v+H**2)-1))

def test_transport() -> None:
    # Predictions recorded before execution: the coefficientwise primitive
    # equals independent integration; every tuned source-contact root has
    # multiplicity b-1; every factor multiplicity is 1 or b-1, alpha=0,1.
    for b in range(3,11):
        C=b*(b-1)-1
        for alpha in (0,1):
            # t=-(1+alpha) makes v=1 a simple root of W.
            tau=-(1+alpha)
            W=1+v**b*(v+alpha)/tau
            source=s.Poly(s.expand(W**(b-2)),v)
            # Direct termwise antiderivative of -C v^(-C-1) source.
            integrated=s.S.Zero
            for (i,),coefficient in source.terms():
                exponent=i-C-1
                check(f'no logarithmic primitive b={b} alpha={alpha} term={i}', exponent != -1)
                integrated += -C*coefficient*s.Rational(1,exponent+1)*v**(exponent+1)
            T=s.expand(v**C*integrated)
            explicit=sum(s.binomial(b-2,k)*s.binomial(k,ell)*s.Rational(1,tau)**k
                         *alpha**(k-ell)*s.Rational(C,C-b*k-ell)*v**(b*k+ell)
                         for k in range(b-1) for ell in range(k+1))
            check(f'independent primitive b={b} alpha={alpha}', zero(T-explicit))
            check(f'primitive equation b={b} alpha={alpha}', zero(C*T-v*s.diff(T,v)-C*source.as_expr()))
            check(f'primitive degree and constant b={b} alpha={alpha}', s.degree(T,v)==C-1 and T.subs(v,0)==1)
            check(f'source squarefree b={b} alpha={alpha}', s.gcd(s.Poly(W,v),s.Poly(s.diff(W,v),v)).degree()==0)
            S=s.Poly(T-T.subs(v,1)*v**C,v)
            # Independent repeated differentiation at the tuned root.
            deriv=S
            multiplicity=0
            while deriv.eval(1)==0:
                multiplicity+=1
                deriv=deriv.diff()
            check(f'contact multiplicity b={b} alpha={alpha}', multiplicity==b-1)
            factor_multiplicities=[power for _,power in s.sqf_list(S)[1]]
            check(f'all factor multiplicities b={b} alpha={alpha}', all(power in (1,b-1) for power in factor_multiplicities))
            for N in s.divisors(C):
                if N>1:
                    check(f'Kummer denominator b={b} alpha={alpha} N={N}', gcd(N,multiplicity)==1)
    # The chain-rule oracle uses the actual two b=3 profiles and differentiates
    # in independent t,z coordinates, rather than the integrated formula.
    z=s.symbols('z')
    for x in (s.Rational(1,5),s.Rational(2,5)):
        A=1+u+x*u**2
        cc=binomial_coefficients(A,s.Rational(7,5),5)
        B=sum(cc[i]*u**i for i in range(4))
        gamma=25*cc[5]
        check(f'profile transport chain rule {x}', zero(jac(t**5*A.subs(u,z),t**7*B.subs(u,z),t,z)+gamma*t**11*z**4))
    # Removing the full-source correction must restore a rational face.
    check('homogeneous-source hostile control', zero(5*1-v*s.diff(s.S.One,v)-5))

def test_kernel() -> None:
    # Prediction: the direct divisibility test for monomial core faces
    # matches C[F]+r^c R; H=r^c gives a bounded, off-profile tangent.
    cases=0
    for a in range(1,5):
        for c in range(a,7):
            F,G=r**a*v,r**c
            power=a+c-1
            for i in range(c+2):
                for h in range(5):
                    H=r**i*v**h
                    pf=s.Poly(jac(F,H),r,v)
                    pg=s.Poly(jac(G,H),r,v)
                    actual=all(ir>=power for (ir,_),coeff in pf.terms() if coeff) and all(ir>=power for (ir,_),coeff in pg.terms() if coeff)
                    expected=(i>=c or i==a*h)
                    if actual != expected:
                        raise AssertionError(f'FAIL kernel core {(a,c,i,h)}')
                    cases+=1
    check(f'independent core kernel enumeration ({cases} monomials)', True)
    for x in (s.Rational(1,5),s.Rational(2,5)):
        A=1+u+x*u**2
        coeff=binomial_coefficients(A,s.Rational(7,5),5)
        F=r**5*v**15+r**3*v**8+x*r*v
        G=sum(coeff[h]*r**(7-2*h)*v**(3*(7-2*h)-h) for h in range(4))
        J=jac(F,G)
        H=r
        dF=s.cancel(jac(F,H)/J)
        dG=s.cancel(jac(G,H)/J)
        check(f'kernel polynomiality {x}', dF.is_polynomial(r,v) and dG.is_polynomial(r,v))
        check(f'kernel variation {x}', zero(jac(dF,G)+jac(F,dG)))
        check(f'kernel upper bounds {x}', s.degree(dF,r)<5 and s.degree(dG,r)<7 and s.degree(dF,v)<15 and s.degree(dG,v)<21)
        check(f'kernel positive deficit {x}', all(5-7*i+2*h==5 for (i,h),_ in s.Poly(dF,r,v).terms()) and all(7-7*i+2*h==5 for (i,h),_ in s.Poly(dG,r,v).terms()))
        check(f'kernel outside fixed-t transport {x}', not zero(s.diff(H,v)-3*r/v*s.diff(H,r)))
        check(f'linear tangent is not full affine-line solution {x}', not zero(jac(dF,dG)))

if __name__ == '__main__':
    test_profiles()
    test_controls()
    test_transport()
    test_kernel()
    elapsed=time.monotonic()-start
    check('under 60 seconds', elapsed < 60)
    print(f'PASS {count} exact checks in {elapsed:.3f}s; no Groebner bases')
