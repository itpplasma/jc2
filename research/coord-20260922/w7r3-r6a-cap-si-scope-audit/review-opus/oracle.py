"""Reviewer oracle (independent code path).
(1) delta2 by Abhyankar-Moh style reduction in C[t]: start G=P^s-c Q^r, subtract
    monomials P^al Q^be (al<s) matching the leading t-term while deg is divisible by m'.
    Claim under test: a := deg_t G = m' r s - j, with j from the corner series A0.
(2) j by undetermined coefficients in sympy: find s(u) with q(1/s)=u^-n2, A0=u^n1 p(1/s).
(3) numeric: uniform-in-t separation min |A_t(zeta u)-A_t(u)|/eps^j for zeta in mu_m'\\{1}.
"""
import sympy as sp, cmath, itertools
t, u = sp.symbols('t u')

def delta2(p, q, m, r, s):
    lc = lambda f: sp.Poly(f, t).LC()
    G = sp.expand(p**s - (lc(p)**s / lc(q)**r) * q**r)
    while G != 0:
        d = sp.degree(G, t)
        if d % m: return d
        dd = d // m  # d = m(al r + be s), 0<=al<s
        sol = [(al, (dd - al*r)//s) for al in range(s) if (dd - al*r) >= 0 and (dd - al*r) % s == 0]
        if not sol: return ('stuck', d)
        al, be = sol[0]
        mono = sp.expand(p**al * q**be)
        G = sp.expand(G - lc(G)/lc(mono) * mono)
    return None

def trunc(f, N):
    return sp.Poly(sum(f.as_poly(u).as_expr().coeff(u, k)*u**k for k in range(N)) if f != 0 else 0, u, domain='QQ')

def j_corner(p, q, n1, n2, m, N=16):
    # fixed point s = u * qs(s)^(1/n2)  (from u = s qs(s)^(-1/n2)), qs(s) = s^n2 q(1/s); binomial series by hand
    qc = sp.Poly(q, t).all_coeffs()  # leading first; qs(s) = sum qc[i] s^i
    pc = sp.Poly(p, t).all_coeffs()
    def ev(cfs, S):
        out = sp.Poly(0, u, domain='QQ'); pw = sp.Poly(1, u, domain='QQ')
        for c in cfs:
            out = out + pw*sp.Rational(c); pw = trunc((pw*S).as_expr(), N)
        return trunc(out.as_expr(), N)
    def binom(X, e):  # (1+X)^e, X=O(u)
        out = sp.Poly(1, u, domain='QQ'); term = sp.Poly(1, u, domain='QQ'); co = sp.Rational(1)
        for k in range(1, N):
            co = co*(e-k+1)/k; term = trunc((term*X).as_expr(), N); out = out + term*co
        return out
    S = sp.Poly(u, u, domain='QQ')
    for _ in range(N+1):
        X = ev(qc, S) - 1
        S = trunc((sp.Poly(u, u)*binom(X, sp.Rational(1, n2))).as_expr(), N)
    Y = ev(pc, S) - 1  # ps(s) = s^n1 p(1/s)
    ratio = trunc(sp.Poly(sp.expand(S.as_expr()/u), u).as_expr(), N)  # s/u
    A0 = trunc((binom(ratio-1, -n1)*(Y+1)).as_expr(), N)
    coeffs = [A0.as_expr().coeff(u, k) for k in range(N)]
    j = next(k for k in range(N) if coeffs[k] != 0 and k % m)
    return j, coeffs

def sep(coeffs, m, j, eps=5e-2):
    # termwise difference A_t(zeta x)-A_t(x) = sum_k w_k(t) c_k (zeta^k-1) x^k (no cancellation loss)
    aj = complex(coeffs[j]); best = 1e9
    for tt in [0, .25, .5, .75, 1]:
        w = [(1-tt) if k != j else 1.0 for k in range(len(coeffs))]
        for th in range(0, 360, 7):
            x = eps*cmath.exp(1j*th*cmath.pi/180)
            for kk in range(1, m):
                z = cmath.exp(2j*cmath.pi*kk/m)
                d = sum(w[k]*complex(c)*(z**k-1)*x**k for k, c in enumerate(coeffs) if k)
                best = min(best, abs(d)/eps**j)
    return round(best, 4), round(abs(aj)*min(abs(cmath.exp(2j*cmath.pi*kk*j/m)-1) for kk in range(1, m)), 4)

cases = [("C/280", t**4+t, t**6+sp.Rational(3,2)*t**3, 2,2,3),
         ("generic46", t**4+t, t**6+t**5, 2,2,3),
         ("46b", t**4+3*t**2+t, t**6-2*t**4+5*t, 2,2,3),
         ("(6,9) m'=3", t**6+t**2, t**9+t**4, 3,2,3),
         ("(6,9) m'=3 deep", t**6+t, t**9+sp.Rational(3,2)*t**6+t**2, 3,2,3),
         ("(6,10)m'=2 r=3,s=5", t**6+t, t**10+t**3, 2,3,5),
         ("(8,12)m'=4", t**8+t, t**12+t**3, 4,2,3)]
for name, p, q, m, r, s in cases:
    n1, n2 = m*r, m*s
    j, co = j_corner(p, q, n1, n2, m)
    d2 = delta2(p, q, m, r, s)
    sv = sep(co, m, j) if __import__('math').gcd(m, j) == 1 else ('gcd>1',)
    print(f"{name}: j={j} gcd(m',j)={__import__('math').gcd(m,j)} delta2={d2} m'rs-j={m*r*s-j} match={d2==m*r*s-j} sep(min,pred)={sv}")
