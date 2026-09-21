"""Construct deepest members with prescribed cusps and compare the computed
non-shear dimension of V with the torsion/48 count."""
from fractions import Fraction as Fr
from sympy import Poly, diff, Rational, gcd, symbols, factor_list
from deepest_separation_directions import deepest_member, analyse, T, nullspace

def polw(p, r, j):
    return deepest_member(p, r, {j: 1})

def cusp_member(p, r, s, cusp_factors, extra=None):
    """Qt = w^s + sum_j a_j w^j (j<s, r not| j) with q' divisible by each h in
    cusp_factors (polynomials in t dividing p'). Free coefficients chosen as
    small integers where possible; returns (q, Qt)."""
    js = [j for j in range(1, s) if j % r != 0]
    # unknown coefficients a_j; conditions: for each h, q' mod h == 0 (deg h conditions)
    Pw = {j: polw(p, r, j) for j in js + [s]}
    rows = []; rhs = []
    for h in cusp_factors:
        hP = Poly(h, T)
        for j in js:
            pass
        # remainder of derivative mod h, coefficients -> conditions
        rem = {j: Poly(diff(Pw[j], T), T).rem(hP) for j in js + [s]}
        for k in range(hP.degree()):
            rows.append([Fr(int(rem[j].coeff_monomial(T**k).p), int(rem[j].coeff_monomial(T**k).q)) for j in js])
            rhs.append(-Fr(int(rem[s].coeff_monomial(T**k).p), int(rem[s].coeff_monomial(T**k).q)))
    # solve rows * a = rhs, pick particular solution with extra free coefficients = given
    import itertools
    nfree = len(js)
    # augmented system nullspace approach: [rows | -rhs] * (a,1) = 0
    aug = [r_ + [-b] for r_, b in zip(rows, rhs)]
    ns = nullspace(aug, nfree + 1)
    sol = None
    for v in ns:
        if v[-1] != 0:
            sol = [x / v[-1] for x in v[:-1]]; break
    if sol is None: return None
    # add extra nullspace directions (homogeneous) with small integer weights if provided
    hom = [v[:-1] for v in ns if v[-1] == 0]
    if extra:
        for w_, hv in zip(extra, hom):
            sol = [a + w_ * b for a, b in zip(sol, hv)]
    Qt = {s: 1}; Qt.update({j: a for j, a in zip(js, sol) if a != 0})
    return deepest_member(p, r, Qt), Qt

if __name__ == '__main__':
    p = T**4 + 4*T; r = 2
    f1 = T + 1; f2 = T**2 - T + 1
    for s in [5, 7, 9]:
        for name, cf, extra in [('1 cusp', [f1], [1, 1, 1, 1]), ('2 cusps', [f2], [1, 1, 1]), ('3 cusps', [f1, f2], [1, 1, 1])]:
            out = cusp_member(p, r, s, cf, extra)
            if out is None: print(f"s={s} {name}: no solution"); continue
            q, Qt = out
            g = gcd(Poly(diff(p, T), T), Poly(diff(q, T), T))
            print(f"=== s={s}, {name}: Qt={Qt}; gcd(p',q')={g.as_expr()}; bound s-2-floor((s-1)/r)={s-2-(s-1)//r}")
            res = analyse(p, q)
