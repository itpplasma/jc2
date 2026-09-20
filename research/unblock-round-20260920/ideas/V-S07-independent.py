# Independent check of P-S07 Lemma 1, by methods NOT used in the packet.
# A: deg(image of a parametrization) via RESULTANT IMPLICITIZATION + factorisation,
#    instead of the packet's "generic line meets the image in max(a,b) points".
# B: deg S_F = M*s re-derived from CHAU04-C1's IMPLICIT normal form R_0
#    (a different characterisation than CHAU04-T1's parametrisation).
# C: brute-force integer equivalence of Jelonek-substitution with mu <= K r s (K-M').
import random, sympy as sp
from sympy import symbols, Poly, resultant, factor_list, gcd

t,u,v = symbols('t u v')
random.seed(20260920)

def image_degree_by_elimination(p, q):
    """Total degree of the REDUCED implicit equation of the image of t->(p,q)."""
    R = sp.expand(resultant(sp.Poly(u - p, t), sp.Poly(v - q, t), t))
    R = sp.Poly(R, u, v)
    rad = 1
    for f, e in sp.factor_list(R.as_expr())[1]:
        rad = rad * f
    return sp.Poly(sp.expand(rad), u, v).total_degree(), sp.Poly(R.as_expr(), u, v).total_degree()

def param_degree(p, q):
    """Degree nu of t -> (p,q) onto its image: [C(t):C(p,q)]."""
    # nu = gcd over generic fibre: compute via gcd of (p(t)-p(t0)) and (q(t)-q(t0)) degree
    t0 = sp.Rational(random.randint(3, 40))
    g = sp.gcd(sp.Poly(p - p.subs(t, t0), t), sp.Poly(q - q.subs(t, t0), t))
    return sp.Poly(g, t).degree()

print("=== A: image degree by resultant implicitization (independent of the generic-line argument) ===")
print(" r  s  m   nu  deg p  deg q | m'=m/nu  m'*s (Lemma1 claim)  deg(reduced implicit)  agree")
cases = []
for (r, s) in [(2,3), (3,5), (2,5), (3,4), (1,3)]:
    for m in [1, 2, 3]:
        for inner in [None, t**2, t**3, t**2 + 1]:
            cases.append((r, s, m, inner))
for (r, s, m, inner) in cases:
    a, b = m*r, m*s
    # random polynomial of exact degree a resp. b, with matched shape
    p = t**a + sum(random.randint(-3,3)*t**i for i in range(a))
    q = 2*t**b + sum(random.randint(-3,3)*t**i for i in range(b))
    if inner is not None:
        # force a non-proper parametrisation by substituting t -> inner(t)
        p = sp.expand(p.subs(t, inner)); q = sp.expand(q.subs(t, inner))
    if sp.Poly(p, t).degree() < 1 or sp.Poly(q, t).degree() < 1:
        continue
    nu = param_degree(p, q)
    dp, dq = sp.Poly(p, t).degree(), sp.Poly(q, t).degree()
    if dp % nu or dq % nu:
        print("  !! nu does not divide coordinate degrees -- would break the reduction")
    mprime = sp.Rational(m * (nu if inner is None else 1), 1)
    # proper exponent m' from the actual geometry: m' = (dq/nu)/s
    mprime = sp.Rational(dq, nu*s)
    claim = mprime * s
    got, raw = image_degree_by_elimination(p, q)
    ok = (sp.Rational(got) == claim) and mprime.q == 1
    print(f" {r:2d} {s:2d} {m:2d} {nu:4d} {dp:6d} {dq:6d} | {str(mprime):7s} {str(claim):19s} {got:21d}  {'OK' if ok else 'MISMATCH'}")
