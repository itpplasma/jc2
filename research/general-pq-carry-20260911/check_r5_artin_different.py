#!/usr/bin/env python3
"""R5-2 regressions; not a fixed-degree or all-degree GGV solver.

Predictions, frozen before computation:
(1) The intrinsic different ideals in two primitive-element presentations
    agree, including nonreduced factors. Their colength is N-s.
    Independent oracle: multiplication matrices, characteristic polynomial,
    polynomial Euclidean gcd, trace-pairing ranks; NOT the note's product formula.
    Ambient ramification degrees are 6 for f and 2*d-2-2*epsilon for tau.
    d=3,4,5, epsilon=0,1; symbolic nonzero a scales A. These algebra controls
    are NOT solutions of GGV and do not assert such solutions exist.
(2) Direct square-form E has zero jets 0..3 with normalized IC, for both m
    strata. Its top coefficient is (6-8d)*a**2-3*a+3/8.
(3) Direct differentiation of V on (y,q)=(f,G) gives 3*G**2*H'/8;
    the cotangent defect and the normal-slope cofactor formulas hold.
(4) m=0: every branch (f,G) is killed by
    L=4*y**2*(3*b-4*c*y)*D_y**2-6*b*y*D_y+(6*b-3*c*y).
    Lq has order k at zero and degree d+1 when ord(q)=k>=2.
    A one-point nonzero divisor would require degree at least 2d-1>d+1.
(5) Cancelling p' in a nonreduced quotient is INVALID; simple-point
    critical maps are allowed. The d=3,b=0 solution and hostile brackets
    survive and are not accidentally excluded.
No rational Groebner bases, randomized claims, or external CAS.
"""
from __future__ import annotations
import signal
import sys
from time import perf_counter
import sympy as sp

START = perf_counter()
COUNT = 0

def timeout_handler(signum, frame):
    raise TimeoutError('Checker exceeded 55 seconds')

if hasattr(signal, 'SIGALRM'):
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(55)

def check(label: str, condition) -> None:
    global COUNT
    if not bool(condition):
        print('FAIL:', label, flush=True)
        raise AssertionError(label)
    COUNT += 1
    print('PASS:', label, flush=True)

def zero(label: str, expression) -> None:
    check(label, sp.cancel(expression) == 0)

y, t, a, b, c, m = sp.symbols('y t a b c m')


def multiplication_matrix(poly, modulus, variable):
    """Matrix of multiplication in QQ[z]/modulus, from its definition."""
    modulus = sp.Poly(modulus, variable, domain=sp.QQ).monic()
    poly = sp.Poly(poly, variable, domain=sp.QQ).rem(modulus)
    n = modulus.degree()
    cols = []
    for j in range(n):
        r = (poly * sp.Poly(variable**j, variable)).rem(modulus)
        cols.append(sp.Matrix([r.nth(i) for i in range(n)]))
    return sp.Matrix.hstack(*cols)


def algebra_oracle():
    # Keeping a symbolic in D' checks scale invariance at either leading
    # root, without adjoining numerical approximations to those roots.
    for degree in (3, 4, 5):
        for eps in (0, 1):
            n = 2*degree-eps
            mm = 1-eps
            q = y**degree+mm
            profiles = [(n, 0), (n-2, 2), (1, n-1)]
            for e1, e2 in profiles:
                D0 = sp.Poly((y-1)**e1*(y-2)**e2, y)
                nroots = 1+int(e2 != 0)
                qinv = sp.invert(sp.Poly(q, y), D0)
                tau = (qinv*sp.Poly(y, y)).rem(D0)
                T = multiplication_matrix(tau.as_expr(), D0.as_expr(), y)
                p = sp.Poly(T.charpoly(t).as_expr(), t)
                # Krylov determinant tests that t actually generates R.
                one = sp.eye(n)[:, 0]
                cols, v = [], one
                for j in range(n):
                    cols.append(v)
                    v = T*v
                check(f'primitive d={degree},eps={eps},profile={e1,e2}',
                      sp.Matrix.hstack(*cols).det() != 0)
                pp = p.diff()
                pulled = sp.Poly(0, y)
                for coefficient in pp.all_coeffs():
                    pulled = (pulled*tau+sp.Poly(coefficient, y)).rem(D0)
                # Symbolic-a derivative from the actual polynomial D=a*D0.
                Dy = sp.Poly(sp.diff(a*D0.as_expr(), y), y,
                             domain=sp.QQ.frac_field(a))
                gy = sp.gcd(Dy, sp.Poly(D0.as_expr(), y,
                                       domain=sp.QQ.frac_field(a))).monic()
                gt = sp.gcd(D0, pulled).monic()
                zero('identified different ideals', gy.as_expr()-gt.as_expr())
                delta_y = gy.degree()
                delta_t = sp.gcd(p, pp).degree()
                check('different colengths N-s', delta_y == delta_t == n-nroots)
                rank_y = multiplication_matrix(D0.diff().as_expr(), D0.as_expr(), y).rank()
                rank_t = multiplication_matrix(pp.as_expr(), p.as_expr(), t).rank()
                check('independent different ideal ranks s', rank_y == rank_t == nroots)
                Y = multiplication_matrix(y,D0.as_expr(),y)
                def trace_gram(matrix):
                    traces, power = [],sp.eye(n)
                    for j in range(2*n-1):
                        traces.append(sp.trace(power))
                        power = power*matrix
                    return sp.Matrix(n,n,lambda i,j:traces[i+j])
                check('trace-pairing ranks agree with reduced support',
                      trace_gram(Y).rank()==trace_gram(T).rank()==nroots)
                # A=y^eps*D: origin is removed only for m=0.
                A = a*y**eps*D0.as_expr()
                remainder = sp.rem(sp.diff(A,y)-y**eps*sp.diff(a*D0.as_expr(),y),
                                   D0.as_expr(), y)
                zero('A-prime and D-prime differ by unit y^eps', remainder)


def reduced_algebra_oracle():
    # Entirely reduced controls supplement the mixed and primary factors.
    for degree in (3,4,5):
        for eps in (0,1):
            n=2*degree-eps
            D=sp.Poly(sp.prod(y-j for j in range(1,n+1)),y)
            q=sp.Poly(y**degree+1-eps,y)
            tau=(sp.invert(q,D)*sp.Poly(y,y)).rem(D)
            T=multiplication_matrix(tau.as_expr(),D.as_expr(),y)
            p=sp.Poly(T.charpoly(t).as_expr(),t)
            check('reduced presentations: both different colengths zero',
                  sp.gcd(D,D.diff()).degree()==sp.gcd(p,p.diff()).degree()==0)
            check('reduced quotient has primitive degree N',p.degree()==n)


def quartic_presentation_oracle():
    # Literal GGV quartic f and primitive element tau, with nonreduced
    # quotient and symbolic a. These are representation-only controls:
    # q has degree d but the normalized A degree/IC are NOT asserted.
    G = -4*a*t-4*a*t**3  # m=0, b=a, c=3/4
    f = t*G
    D = a*(y+8*a)**3
    p = (t-1)**3
    field = sp.QQ.frac_field(a)
    for degree in (3,4,5):
        q = -8*a+sp.Rational(2,3)*(y+8*a)+5*(y+8*a)**2/(432*a)+(y+8*a)**degree
        zero('literal quartic H divisible by p',sp.rem(q.subs(y,f)-G,p,t))
        zero('literal quartic D(f) divisible by p',sp.rem(D.subs(y,f),p,t))
        qinv = sp.invert(sp.Poly(q,y,domain=field),sp.Poly(D,y,domain=field))
        tau = sp.rem(y*qinv.as_expr(),D,y)
        zero('literal primitive element maps to t',sp.rem(tau.subs(y,f)-t,p,t))
        zero('literal inverse map in y algebra',sp.rem(f.subs(t,tau)-y,D,y))
        # D'(f) and p' are not equal: the exact unit is 576*a^3.
        zero('literal quartic different unit factor',
             sp.rem(sp.diff(D,y).subs(y,f)-576*a**3*sp.diff(p,t),p,t))
        check('literal quartic both different colengths two',
              sp.gcd(sp.Poly(D,y,domain=field),sp.Poly(sp.diff(D,y),y,domain=field)).degree()==
              sp.gcd(sp.Poly(p,t),sp.Poly(sp.diff(p,t),t)).degree()==2)


def ramification_oracle():
    for degree in (3,4,5):
        for eps in (0,1):
            q = y**degree + (1-eps)
            finite = q-y*sp.diff(q,y) if eps==0 else sp.diff(q/y,y)
            expected = 2*degree-2-2*eps
            check('ambient tau ramification including infinity',
                  sp.degree(finite,y)+(degree-2)==expected)
    G = 2*m-4*b*t-sp.Rational(8,3)*m*c*t*t-sp.Rational(16,3)*b*c*t**3
    check('ambient quartic ramification degree six',sp.degree(sp.diff(t*G,t),t)+3==6)


def polynomial_oracle():
    z, zp = sp.symbols('z zp')
    G = 2*m-4*b*t-sp.Rational(8,3)*m*c*t*t-sp.Rational(16,3)*b*c*t**3
    f = t*G
    V = sp.Rational(3,8)*z**4-sp.Rational(3,4)*m*z**3+sp.Rational(3,2)*b*y*z*z+m*c*y*y*z+2*b*c*y**3
    Vy = sp.diff(V,y)+sp.diff(V,z)*zp
    Hprime = zp*sp.diff(f,t)-sp.diff(G,t)
    zero('direct V derivative on cubic/quartic curve',
         Vy.subs({y:f,z:G})-sp.Rational(3,8)*G*G*Hprime)
    tauprime = (1-t*zp)/G
    zero('cotangent product defect',
         1-sp.diff(f,t)*tauprime-t*Hprime/G)
    jets = sp.symbols('A3 A4 q2 q3')
    A3, A4, q2, q3 = jets
    A = -m*m/4+b*y+c*y*y+A3*y**3+A4*y**4
    q = m+q2*y*y+q3*y**3
    B = m*q/4-b*y/6
    E = sp.expand(6*(A-q*q/4+B)**2-4*y*A*sp.diff(A,y)-6*B*B+b*y*q*q+m*c*y*y*q+2*b*c*y**3)
    for j in range(4):
        zero(f'normalized square-form jet {j}', E.coeff(y,j))
    L = 3*q*q-3*m*q+2*b*y
    M = 4*y*sp.diff(A,y)-6*A+L
    zero('square form equals V-AM', E-(V.subs(z,q)-A*M))
    for degree in (3,4,5):
        for eps in (0,1):
            mm = 1-eps
            q = y**degree+y*y+mm
            A = a*y**(2*degree)+c*y*y+b*y-sp.Rational(mm*mm,4)
            B = mm*q/4-b*y/6
            E = sp.Poly(6*(A-q*q/4+B)**2-4*y*A*sp.diff(A,y)-6*B*B+b*y*q*q+mm*c*y*y*q+2*b*c*y**3,y)
            lead = (6-8*degree)*a*a-3*a+sp.Rational(3,8)
            zero('symbolic a top equation both m strata', E.nth(4*degree)-lead)
            for root in sp.solve(lead,a):
                check('both leading roots nonzero', root != 0)
                zero('top cancellation at leading root', E.nth(4*degree).subs(a,root))
    # p' is annihilated by rad(p), not cancellable.
    p = (t-1)**4*(t-2)**2
    J = sp.diff(p,t)
    rad = (t-1)*(t-2)
    zero('different annihilator control', sp.rem(J*rad,p,t))
    check('annihilator is nonzero in R', sp.rem(rad,p,t) != 0)
    # Full nilpotent slope means exactly one extra order at each root.
    for e1,e2 in ((1,1),(2,3),(5,2)):
        D = (y-1)**e1*(y-2)**e2
        rad = (y-1)*(y-2)
        U = rad*(y+3)
        zero('normal-slope radical divisibility', sp.rem(sp.diff(D,y)*U,D,y))
        zero('slope cofactor from differentiating E=D*U',
             sp.rem(sp.diff(D*U,y),D,y))
        if max(e1,e2)>1:
            check('slope does not assert D squared divides E', sp.rem(D*U,D*D,y) != 0)
    for eps in (0,1):
        n,support = 12-eps,2
        delta = n-support
        bound = delta+2*eps-5
        U = y**(4-eps)*(y-1)*(y-2)*y**bound
        check('defect degree bound exact in abstract cofactor model', sp.degree(U,y)==11)


def contact_oracle():
    G = -4*b*t-sp.Rational(16,3)*b*c*t**3
    f = t*G
    derivative = lambda r: sp.cancel(sp.diff(r,t)/sp.diff(f,t))
    operator = lambda r: 4*y*y*(3*b-4*c*y)*sp.diff(r,y,2)-6*b*y*sp.diff(r,y)+(6*b-3*c*y)*r
    zero('m=0 operator on parametrized branches',
         4*f*f*(3*b-4*c*f)*derivative(derivative(G))-6*b*f*derivative(G)+(6*b-3*c*f)*G)
    for degree in (3,4,5):
        for k in range(2,degree+1):
            q = y**degree if k==degree else y**degree+a*y**k
            Lq = sp.Poly(operator(q),y)
            zero('Lq top coefficient', Lq.nth(degree+1)+c*(4*degree-1)*(4*degree-3))
            low = 1 if k==degree else a
            zero('Lq origin coefficient', Lq.nth(k)-6*b*(2*k-1)*(k-1)*low)
            check('one-point contradiction degree', 2*degree-1>degree+1)
    # Verify exact critical image for nonzero t; no division by m.
    critical = 1+sp.Rational(8,3)*c*t*t
    zero('nonzero critical points map to ycrit',
         sp.rem(f-sp.Rational(3,4)*b/c,critical,t))
    zero('f-prime critical factor', sp.diff(f,t)+8*b*t*critical)
    zero('entire critical fiber is double',
         f-sp.Rational(3,4)*b/c+b*(8*c*t*t+3)**2/(12*c))
    # At f'=0, H' is G/t !=0, so a repeated factor p is impossible.
    zp = sp.symbols('qprime')
    zero('critical simple-point slope',
         sp.rem((zp*sp.diff(f,t)-sp.diff(G,t))-G/t,critical,t))


def hostile_oracle():
    x = sp.symbols('x')
    bracket = lambda P,Q: sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))
    for n,k in ((2,3),(3,2),(16,2)):
        P = x+y**n
        Q = y+P**k
        zero('automorphism bracket one',bracket(P,Q)-1)
        zero('composition bracket zero',bracket(P**2,P**3))
    C = x*x*y*(y+1)**3
    D = x*y*(y+1)
    zero('Abhyankar bracket C',bracket(C,D)-C)
    q = y**3+m
    A = -q*q/4
    B = m*q/4
    zero('d=3 b=0 homogeneous solution survives',
         6*(A-q*q/4+B)**2-4*y*A*sp.diff(A,y)-6*B*B)
    # A reduced point may lie at a critical point of an ambient map.
    # These are abstract algebra controls, NOT the specific GGV f,G.
    p, D = t-1, y-1
    ff, tau = 1+(t-1)**2, 1+(y-1)**2
    zero('simple-point polynomial presentations',sp.rem(ff-1,p,t))
    zero('simple-point inverse presentations',sp.rem(tau-1,D,y))
    check('both ambient derivatives may vanish at simple point',
          sp.diff(ff,t).subs(t,1)==sp.diff(tau,y).subs(y,1)==0)


def main():
    algebra_oracle()
    reduced_algebra_oracle()
    quartic_presentation_oracle()
    ramification_oracle()
    polynomial_oracle()
    contact_oracle()
    hostile_oracle()
    elapsed=perf_counter()-START
    check('runtime below 60 seconds',elapsed<60)
    print(f'ALL {COUNT} CHECKS PASS; elapsed {elapsed:.3f} s')
    print('Terminal bc!=0 exclusion: OPEN; tests are regressions only.')
    if hasattr(signal,'SIGALRM'):
        signal.alarm(0)

if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        print(f'FAIL: {exc}',file=sys.stderr)
        sys.exit(1)
