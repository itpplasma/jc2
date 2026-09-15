#!/usr/bin/env python3
"""R8-3 infinity reconstruction: exact regressions, NOT uniform emptiness.
Predictions, fixed before this run:
* The original square and independently differentiated reconstruction agree.
* The infinity decoder kills all F degrees above d-2 and its constant term.
* Independent descending elimination recovers the same q, m, and b.
* Both leading roots, nonreal data, repeated poles, and zero jets survive.
* The genuine d=3, b=0 family is recovered, including q_2=0 and m!=0.
* Both rational degree-48 CRT profiles fail the marked q'(0)=0 test.
* The contact norm identity holds also in a nonreduced contact algebra.
No Groebner basis, network access, file writes, or external checker imports.
Requires SymPy; hard cap 55 seconds on platforms supporting SIGALRM.
"""
from __future__ import annotations
import signal
import time
from typing import Any
import sympy as s

y = s.Symbol('y')
START = time.monotonic()
COUNT = 0


def check(condition: bool, label: str) -> None:
    global COUNT
    if not condition:
        raise AssertionError('FAIL ' + label)
    COUNT += 1
    print('PASS ' + label)


def mul(a: list[Any], b: list[Any], n: int, K: Any) -> list[Any]:
    c = [K.zero for _ in range(n + 1)]
    for i, ai in enumerate(a[:n + 1]):
        if ai:
            for j, bj in enumerate(b[:n + 1 - i]):
                if bj:
                    c[i + j] += ai * bj
    return c


def inv(a: list[Any], n: int, K: Any) -> list[Any]:
    if not a or not a[0]:
        raise ValueError('series inversion requires a unit')
    c = [K.one / a[0]]
    for i in range(1, n + 1):
        c.append(-sum((a[j] * c[i-j]
                      for j in range(1, min(i, len(a)-1)+1)), K.zero) / a[0])
    return c


def reverse(p: s.Poly, degree: int, K: Any) -> list[Any]:
    return [K.convert(p.nth(degree-i)) for i in range(degree+1)]


def candidate(P: s.Poly, N: s.Poly, d: int, K: Any):
    """Decode the unique possible monic polynomial lift; does not accept it."""
    if d < 2 or P.is_zero or N.degree() != P.degree()-1:
        raise ValueError('requires d>=2 and a nonzero theta/y leading term')
    theta = K.convert(N.LC()) / K.convert(P.LC())
    r = K.one - 2*theta
    if not theta or not r or 3*theta*theta != K(d):
        raise ValueError('incompatible leading equation')
    n, ell = 2*d-1, P.degree()
    tau = mul(reverse(N, ell-1, K), inv(reverse(P, ell, K), n, K), n, K)
    tau2 = mul(tau, tau, n, K)
    R = [r] + [-2*a for a in tau[1:]]
    u = [K.one]
    for i in range(1, d+1):
        u.append(-6*sum((tau2[j]*u[i-j] for j in range(1, i+1)), K.zero)/K(i))
    v = [a/r for a in mul(R, u, d, K)]
    w = [K.one]
    for i in range(1, d+1):
        w.append((v[i]-sum((w[j]*w[i-j] for j in range(1, i)), K.zero))/2)
    m = -theta*w[d]/r
    q = s.Poly.from_list([K.to_sympy(z) for z in w[:d]+[m]], y, domain=K)
    C0 = q*q - 2*K.to_sympy(m)*q
    Aflat = [a/4 for a in mul(reverse(C0, 2*d, K), inv(R, n, K), n, K)]
    f0 = (Aflat[n] - 6*mul(tau2, Aflat, n, K)[n]
          + K(3)*m/2*mul(tau, reverse(q, d, K), d-1, K)[d-1])
    b = r*f0/theta
    return q, m, b


def residuals(P: s.Poly, N: s.Poly, q: s.Poly, m: Any, b: Any, K: Any):
    """Compute 24 D^3 E from the ORIGINAL square, and 4 P D^2 F separately."""
    mm, bb = K.to_sympy(m), K.to_sympy(b)
    Y = s.Poly(y, y, domain=K)
    D = P-2*Y*N
    C = q*q-2*mm*q+4*bb*Y
    CP = C*P
    # A-q^2/4+mq/4-by/6 = J/(12 D).
    J = 3*CP-3*D*q*q+3*mm*D*q-2*bb*Y*D
    E24 = (D*J*J-6*Y*CP*(CP.diff()*D-CP*D.diff())
           - D**3*(3*mm*q-2*bb*Y)**2+24*bb*Y*q*q*D**3)
    # Separate differentiation of A=CP/(4D) in the full first-order equation.
    F4 = (P*(CP.diff()*D-CP*D.diff())-6*Y*N*N*C*D
          -4*bb*(P+3*Y*N)*D*D+6*mm*q*N*D*D)
    return D, C, E24, F4


def verify_case(P: s.Poly, N: s.Poly, d: int, K: Any, label: str):
    q, m, b = candidate(P, N, d, K)
    D, C, E24, F4 = residuals(P, N, q, m, b, K)
    fp = F4.div(4*P*D*D)[0]  # Polynomial part at infinity, NOT the origin jet.
    check(q.degree() == d and q.LC() == 1, label+' monicity')
    check(K.convert(q.nth(0)) == m, label+' m=q(0)')
    check((E24+6*s.Poly(y, y, domain=K)*C*F4).is_zero, label+' original-square syzygy')
    check(fp.is_zero or fp.degree() <= d-2, label+' high infinity rows')
    check(fp.nth(0) == 0, label+' full-F constant row')
    check(E24.is_zero or E24.degree() <= 3*d+3*P.degree()-1, label+' original-E degree drop')
    return q, m, b, E24


def independent_decoder(P: s.Poly, N: s.Poly, d: int, K: Any):
    """No Omega, w, or series recurrence: solve high ORIGINAL-square rows."""
    ell = P.degree()
    z = s.Poly(y**d, y, domain=K)
    for power in range(d-1, 0, -1):
        mon = s.Poly(y**power, y, domain=K)
        row = 3*d+power+3*ell
        e0 = residuals(P, N, z, K.zero, K.zero, K)[2].nth(row)
        e1 = residuals(P, N, z+mon, K.zero, K.zero, K)[2].nth(row)
        pivot = K.convert(e1-e0)
        if not pivot:
            raise AssertionError('FAIL independent high-row pivot')
        z -= K.to_sympy(K.convert(e0)/pivot)*mon
    row = 3*d+3*ell
    e0 = residuals(P, N, z, K.zero, K.zero, K)[2].nth(row)
    e1 = residuals(P, N, z+1, K.one, K.zero, K)[2].nth(row)
    m = -K.convert(e0)/K.convert(e1-e0)
    q = z+K.to_sympy(m)
    # After the high E rows, use the separately differentiated full F.
    D, _, _, F0 = residuals(P, N, q, m, K.zero, K)
    F1 = residuals(P, N, q, m, K.one, K)[3]
    den = 4*P*D*D
    f0, f1 = F0.div(den)[0].nth(0), F1.div(den)[0].nth(0)
    b = -K.convert(f0)/K.convert(f1-f0)
    return q, m, b


def main() -> None:
    theta, scale, qj, aj, adj, mj, bj = s.symbols('theta scale q A Ad m b')
    r, degree = 1-2*theta, 3*theta**2
    check(s.cancel((1-2*degree)/r-(1+3*theta)+theta/r) == 0, 'uniform nonzero b pivot identity')
    def square(q, A, Ad, m, b):
        B0 = m*q/4-b*y/6
        return 6*(A-q*q/4+B0)**2-4*y*A*Ad-6*B0**2+b*y*q*q
    Ej = square(qj, aj, adj, mj, bj)
    scaled = square(scale*qj, scale**2*aj, scale**2*adj, scale*mj, scale**2*bj)
    check(s.expand(scaled-scale**4*Ej) == 0, 'monicity is necessary: scalar scaling control')
    check(s.expand(square(mj, -mj*mj/4+bj*y, bj, mj, bj)) == 0, 'degree-zero arbitrary-b survivor')
    cases = []
    for d, theta0, K in [(4, 2*s.sqrt(3)/3, s.QQ.algebraic_field(s.sqrt(3))),
                          (11, s.Integer(24), s.GF(101)),
                          (12, s.Integer(2), s.QQ), (48, s.Integer(4), s.QQ)]:
        for sign in (1, -1):
            P = s.Poly(y**3+2*y*y-y+1, y, domain=K)
            N = s.Poly(sign*theta0*y*y, y, domain=K)
            cases.append((P, N, d, K, f'd={d} field={K} theta-sign={sign}'))
    for sign in (1, -1):
        K = s.QQ_I
        cases.append((s.Poly(y**3+(2+s.I)*y*y-y+1, y, domain=K),
                      s.Poly(2*sign*y*y, y, domain=K), 12, K, f'nonreal {sign}'))
        K, th = s.QQ, 2*sign
        cases.append((s.Poly((y-1)**4*(y+2), y, domain=K),
                      s.Poly(th*y**4+s.Rational(81-16*th,4)*y*y, y, domain=K),
                      12, K, f'repeated contact pole {sign}'))
        cases.append((s.Poly(y**5+1, y, domain=K), s.Poly(th*y**4, y, domain=K),
                      12, K, f'zero low T jets {sign}'))
    for case in cases:
        verify_case(*case)
    for m0, K in [(s.Integer(2), s.QQ), (2+s.I, s.QQ_I)]:
        P, N = s.Poly(y**3+m0, y, domain=K), s.Poly(y*y, y, domain=K)
        q, m, b, E = verify_case(P, N, 3, K, 'genuine d=3 family '+str(m0))
        check(q == P, 'd=3 recover whole q '+str(m0))
        check(m == K.convert(m0) and not b, 'd=3 recover m and b=0 '+str(m0))
        check(E.is_zero, 'd=3 full original residual '+str(m0))
        check(q.nth(2) == 0, 'd=3 m!=0 zero quadratic jet retained '+str(m0))
    for d, theta0, K in [(4, 2*s.sqrt(3)/3, s.QQ.algebraic_field(s.sqrt(3))), (12, s.Integer(2), s.QQ)]:
        for sign in (1, -1):
            P, N = s.Poly(y, y, domain=K), s.Poly(sign*theta0, y, domain=K)
            q, m, b, E = verify_case(P, N, d, K, f'homogeneous d={d} sign={sign}')
            check(q == s.Poly(y**d,y,domain=K) and not m and not b, 'homogeneous reconstruction')
            check(E.is_zero, 'homogeneous full-E survivor (origin-pole control)')
    for P, N, d, K, label in cases[4:6]+[(s.Poly(y**3+2,y),s.Poly(y*y,y),3,s.QQ,'genuine d=3')]:
        expected, actual = candidate(P,N,d,K), independent_decoder(P,N,d,K)
        for name, left, right in zip(('q','m','b'), expected, actual):
            check(left == right, 'independent ORIGINAL-square elimination '+label+' '+name)
    for H in [s.Poly((y-1)*(y+2),y), s.Poly((y-1)**2*(y+2),y)]:
        S, v = s.Poly(y-3,y), s.Poly(y+4,y)
        b = s.Rational(-3,2)
        N = (S*s.invert(v*v,H)).rem(H)
        unit = (-2*b*S*s.invert(3*N,H)).rem(H)
        check((unit-v*v).rem(H).is_zero, 'contact square in algebra degree '+str(H.degree()))
        norm = (-2*b/3)**H.degree()*s.resultant(H,S)/s.resultant(H,N)
        check(s.cancel(norm-s.resultant(H,v)**2) == 0, 'contact norm degree '+str(H.degree()))
    for beta in [s.Integer(-1),s.Rational(1,3)]:
        P,N = s.Poly((y-1)**2*(y-beta),y),s.Poly(4*y*y,y)
        q,m,b,E = verify_case(P,N,48,s.QQ,'actual degree-48 profile beta='+str(beta))
        check(q.nth(1) != 0, 'degree-48 marked derivative obstruction '+str(beta))
    P,N = s.Poly(y**3+2*y*y-y+1,y),s.Poly(2*y*y,y)
    q,m,b = candidate(P,N,12,s.QQ)
    D,_,_,F0 = residuals(P,N,q,m,b,s.QQ)
    F1 = residuals(P,N,q,m,b+1,s.QQ)[3]
    check((F1-F0).div(4*P*D*D)[0].nth(0) == s.Rational(2,3), 'changing b cannot preserve the constant row')
    if COUNT != 167:
        raise AssertionError(f'FAIL count guard: expected 167, got {COUNT}')
    print(f'{COUNT} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')
    print('Scope: exact identities and regressions; arbitrary-T emptiness NOT certified.')


if __name__ == '__main__':
    if hasattr(signal, 'SIGALRM'):
        def timeout(_signum, _frame):
            raise TimeoutError('55-second checker cap exceeded')
        signal.signal(signal.SIGALRM, timeout)
        signal.alarm(55)
    try:
        main()
    finally:
        if hasattr(signal, 'SIGALRM'):
            signal.alarm(0)
