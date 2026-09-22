#!/usr/bin/env python3
"""SI-bridge-B, script 1: exact link-at-infinity data and the coprime reproduction.

Part A. Puiseux characteristic at infinity of a one-place curve t -> (p(t), q(t)) of
        type (n1, n2) = (m'r, m's): expand q as a Laurent series in z = p^(1/n1),
        read off beta_2 (first exponent not divisible by m' with nonzero coefficient),
        kappa = n2 - beta_2, the Eisenbud--Neumann cabling parameter a_2 = m'rs - kappa,
        the genus g(K_inf) = m' g(T(r,s)) + (m'-1)(a_2-1)/2 and the braid-writhe identity
        2g = w_P - n1 + 1 with w_P = (n1-m') n2 + (m'-1) beta_2.
        D := a_2 - 1 - m'(2 g(T(r,s)) - 1) = m' a_2 - 2 g(K_inf) (Lemma Lambda of 02-result).
Part B. Coprime case m'=1: the reviewed end arithmetic (0.1) from (A,B), Theorem S's
        numbers, and the transverse-bound contradiction sl = n+e = 2g(T(A,B))-1 > 2tau-1.
Part C. Table of all two-pair (4,6) and (4,10) members (a_2 odd) with o_2, a_M for small e.
"""
import sys
from math import gcd
import sympy as sp

t, z = sp.symbols('t z')


def puiseux_at_infinity(p, q, n1, n2, mp, order=24):
    """Return dict of Laurent coefficients {exponent: coeff} of q in z = p^(1/n1),
    exponents from n2 down to n2 - order.  Exact rationals (sympy)."""
    # y = 1/z; t = (1 + S(y))/y with S = sum_{k>=1} c_k y^k; solve p(t) y^n1 = 1 order by order.
    y = sp.Symbol('y')
    N = order + 2
    S = sp.Integer(0)
    for k in range(1, N):
        c = sp.Symbol('c%d' % k)
        Tk = (1 + S + c * y**k) / y
        expr = sp.expand(p.subs(t, Tk) * y**n1)      # Laurent polynomial in y, exponents >= 0
        val = sp.expand(expr).coeff(y, k)             # linear in c
        sol = sp.solve(sp.Eq(val, 0), c)
        assert len(sol) == 1, (k, val)
        S = sp.expand(S + sol[0] * y**k)
    T = (1 + S) / y
    qs = sp.expand(q.subs(t, T) * y**(N + n2))        # polynomial in y
    P = sp.Poly(qs, y)
    return {(N + n2) - e: v for (e,), v in P.as_dict().items() if (N + n2) - e >= n2 - order}


def characteristic(p, q, n1, n2, mp, r, s, order=24):
    co = puiseux_at_infinity(p, q, n1, n2, mp, order)
    exps = sorted(co, reverse=True)
    assert co[n2] == 1, co[n2]
    beta2 = None
    for e in exps:
        if e < n2 and e % mp != 0 and co[e] != 0:
            beta2 = e
            break
    assert beta2 is not None
    kappa = n2 - beta2
    a2 = mp * r * s - kappa
    assert a2 == mp * s * (r - 1) + beta2
    g1 = (r - 1) * (s - 1) // 2
    two_g = mp * (r - 1) * (s - 1) + (mp - 1) * (a2 - 1)
    wP = (n1 - mp) * n2 + (mp - 1) * beta2
    assert two_g == wP - n1 + 1, (two_g, wP)
    D = a2 - 1 - mp * (2 * g1 - 1)
    assert D == mp * a2 - two_g
    return dict(beta2=beta2, kappa=kappa, a2=a2, g=two_g // 2, wP=wP, D=D,
                head=[(e, co[e]) for e in exps[:8]])


def part_A():
    print("== Part A: Puiseux characteristic at infinity ==")
    members = [
        ("C/293 deepest (4,6): p=t^4+4t, q=t^6+6t^3+6t^2", t**4 + 4*t, t**6 + 6*t**3 + 6*t**2, 4, 6, 2, 2, 3),
        ("C/280 deepest (4,6): p=t^4+t, q=t^6+3/2 t^3", t**4 + t, t**6 + sp.Rational(3, 2)*t**3, 4, 6, 2, 2, 3),
        ("generic (4,6) control: p=t^4+t, q=t^6+t^5", t**4 + t, t**6 + t**5, 4, 6, 2, 2, 3),
        ("lam=3 deepest (4,10): p=t^4+4t, q=t^10+10t^7+3t^6+30t^4+18t^3-2t^2+20t",
         t**4 + 4*t, t**10 + 10*t**7 + 3*t**6 + 30*t**4 + 18*t**3 - 2*t**2 + 20*t, 4, 10, 2, 2, 5),
    ]
    for name, p, q, n1, n2, mp, r, s in members:
        c = characteristic(p, q, n1, n2, mp, r, s)
        print(name)
        print("  leading Laurent terms (exp, coeff):", c['head'])
        print("  beta_2=%d  kappa=%d  a_2=%d  g(K_inf)=%d  w_P=%d  D=m'a_2-2g=%d  K_inf=C_{%d,%d}(T(%d,%d))"
              % (c['beta2'], c['kappa'], c['a2'], c['g'], c['wP'], c['D'], mp, c['a2'], r, s))


def coprime_end(A, B):
    """Reviewed coprime end arithmetic (0.1) for cone orders A<B coprime."""
    e = 2*A*B - A - B - 1
    L0 = e + 1
    return dict(e=e, L0=L0, Efill=sp.Rational(-1, A*B), n=1 - A*B,
                g=(A-1)*(B-1)//2)


def part_B():
    print("== Part B: coprime reproduction (m'=1) ==")
    print(" (A,B) -> e=2AB-A-B-1, r+s=e+1, mu=rs(AB-1)/AB (must be integer for a source),")
    print("          n=1-AB, K_cap=T(A,-B), n+e=AB-A-B=2g(T(A,B))-1, 2tau(K_cap)-1=-2g-1")
    rows = 0
    for A in range(2, 8):
        for B in range(A + 1, 12):
            if gcd(A, B) != 1:
                continue
            d = coprime_end(A, B)
            e, L0, n, g = d['e'], d['L0'], d['n'], d['g']
            assert n + e == 2*g - 1 and n + e > 0 >= 2*(-g) - 1
            # all coprime (r,s) with r+s = L0, r<s, and the (Lambda)-consistency e | rs-2g(T(r,s))
            for r in range(2, L0 // 2 + 1):
                s = L0 - r
                if s <= r or gcd(r, s) != 1:
                    continue
                mu = sp.Rational(r*s*(A*B - 1), A*B)
                twog_rs = (r-1)*(s-1)
                lam_ok = (r*s - twog_rs) % e == 0
                a = (r + s - 1) // e
                if mu.q == 1:
                    rows += 1
                    print("  (A,B)=(%d,%d) e=%d (r,s)=(%d,%d) mu=%s d=%s n=%d n+e=%d 2tau-1=%d Lambda-int:%s a=%d"
                          % (A, B, e, r, s, mu, mu - e, n, n + e, -2*g - 1, lam_ok, a))
    print("  integer-mu rows printed:", rows)


def part_C():
    print("== Part C: all two-pair (4,6) and (4,10) members and the cap data of Lemma Lambda ==")
    for (r, s) in [(2, 3), (2, 5)]:
        mp = 2
        g1 = (r-1)*(s-1)//2
        print(" type (%d,%d) = (m'r,m's) with m'=2, g(T(r,s))=%d, JSJ fibre intersection h1.h2=-kappa" % (mp*r, mp*s, g1))
        for a2 in range(1, mp*r*s, 2):
            kappa = mp*r*s - a2
            beta2 = a2 - mp*s*(r-1)
            g = mp*g1 + (mp-1)*(a2-1)//2
            D = a2 - 1 - mp*(2*g1 - 1)
            lspace = "L-space(a2/m'>=2g1-1)" if a2 >= mp*(2*g1-1) else "not-L-space"
            lvl = "deepest" if beta2 < 0 else ("generic" if a2 == mp*r*s-1 else "level")
            cap = ["e=%d:o2=%d,aM=%d" % (e, e//gcd(e, abs(D)) if D != 0 else 1,
                                        abs(D)//gcd(e, abs(D)) if D != 0 else 0) for e in (2, 3, 4, 5, 6)]
            print("  a_2=%2d beta_2=%3d kappa=%2d g=%2d D=%3d %-8s %-24s %s" % (a2, beta2, kappa, g, D, lvl, lspace, " ".join(cap)))


if __name__ == '__main__':
    part_A(); part_B(); part_C()
