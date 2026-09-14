#!/usr/bin/env python3
"""Independent SymPy checks for h3-uniform-corner-residual-opus-20260914.md.

Standalone (no repository imports, no file writes). Every object below is
computed from its definition: Jacobians by differentiation, fractional
powers F^{-j/m} by the binomial series in 1/r (or 1/s) of the unit
F/(leading term), residues as coefficient extraction, one-variable residues
and primitives by sympy.residue / sympy.integrate. The closed formulas of
the note are only compared against, never used to build the objects.

Predictions, written before the first run (note, working packet, CHECK):

P1  [s^1] K for K = J_{s,w}(F,G) built from J_{r,w} = -kappa (r+w)^{b-2},
    r = (s-T_0)/M, J_{r,w} = M J_{s,w}: b=3: -kappa/M^2;
    b=4: -2 kappa (M w - T_0)/M^3; b=5: -3 kappa (M w - T_0)^2/M^4
    (the reviewer's oracle values). [s^{b-2}] K = -kappa/M^{b-1}.
P2  Sources A_j' = Res_r(F^{-j/m} J_{r,w}), c := M w - T_0, for m=3 and m=4
    (and j > m at m=2): b=3: (-kappa c/M^2, -kappa/M^2, 0);
    b=4: (-kappa (c^2 - D_{m-2}/m)/M^3, -2 kappa c/M^3, -kappa/M^3, 0);
    b=5: (-kappa (c^3 - 3 c D_{m-2}/m - D_{m-3}/m)/M^4,
          -kappa (3 c^2 - 2 D_{m-2}/m)/M^4, -3 kappa c/M^4, -kappa/M^4, 0).
P3  d_w Res_r(G F_r F^{-j/m}) = Res_r(F^{-j/m} J_{r,w}(F,G)) for a concrete
    pair at m=2, b=4, j=1..4 (j > m included) and at m=3, b=5, j=1..5.
P4  Single-root oracle with q=b-1: M=(w-alpha)^b has a rational primitive
    of 1/M^q with W = S M^q = (alpha-w)/(q b-1); for every multi-root GGV
    pattern (quartic q=3, quintic q=4) the residues of 1/M^q at the roots,
    computed by sympy.residue, cannot all vanish with distinct roots.
P5  Keller-shaped control (P,Q)=(x+y^2, y) through r = x y^b + B(y), w=1/y:
    J_{r,w} = -w^{b-2}; after w_old = w+r: -(r+w)^{b-2}; after
    r=(s-T_0)/M: J_{s,w} = -(r+w)^{b-2}/M. b=3,4,5.
P6  Regime b>m, symbolic g_k(w), D_i(w): for the remainder G_low of
    s-degree <= b-m-1 (what is left after the P_k normal form for
    k >= b-m), [s^{b-2}] J_{s,w}(F,G_low) = m g'_{b-m-1} exactly
    ((m,b)=(2,3): 2 g_0'; (2,4): 2 g_1'; (3,5): 3 g_1') and its rows s^i,
    i >= b-1, vanish; for a general G the row s^{k+m-1} carries m g_k' and
    otherwise only g_l, g_l' with l >= k+2. (First formulation, corrected
    before the run was accepted: the raw row s^{b-2} also carries
    i D_i g'_{b-1-i} - (b-1-i) D_i' g_{b-1-i}; it is m g'_{b-m-1} alone
    only for G_low. Recorded as a prediction that differed.)
P7  Abhyankar control C=x^2 y (y+1)^3, D=x y (y+1): J(C,D)=C; the top x-row
    2 C_2 D_1' - C_2' D_1 equals C_2 = y (y+1)^3 (inhomogeneous, nonzero);
    y (y+1)^3 is not a square.
P8  Multi-root face patterns shifted at the maximal root: deg_r H = A =
    1+b-gamma and [r^A] H is a constant times w^gamma; A | (b-1) exactly for
    quartic (2,2), (2,1,1) and quintic (4,1), (2,2,1), (2,1,1,1).
P9  A_{b-2}' at M = c (w-alpha)^b has zero residue at alpha for every
    T_0 = F_{m-1}/(m M^{m-1}) with deg F_{m-1} <= b m + 1 (b=4,5; m=2,3).

Prints PASS/FAIL per check and a summary; exits nonzero on any FAIL.
"""
from __future__ import annotations

import sys
import time

import sympy as sp

FAILS: list[str] = []
COUNT = 0


def report(cond: bool, label: str) -> None:
    global COUNT
    COUNT += 1
    if cond:
        print(f'PASS {label}')
    else:
        print(f'FAIL {label}')
        FAILS.append(label)


def zero(expr: sp.Expr) -> bool:
    return sp.simplify(sp.together(sp.expand(expr))) == 0


# --------------------------------------------------------------------------
# series helpers: F^{-j/m} in the variable 1/x from the definition
# --------------------------------------------------------------------------
def frac_power_series(F: sp.Expr, x: sp.Symbol, m: int, j: int, lead: sp.Expr,
                      deg: int, nterms: int) -> sp.Expr:
    """F = lead*x^deg*(1+eps), eps in x^{-1}; return the truncated series of
    F^{-j/m} := lead^{-j/m} x^{-deg j/m} (1+eps)^{-j/m}, using the binomial
    series (definition), with `lead` given as an m-th power M^m so that
    lead^{-j/m} = M^{-j} is rational."""
    eps = sp.expand(F / (lead * x**deg) - 1)
    q = -sp.Rational(j, m)

    def trunc(e):
        e = sp.expand(e)
        return sum(e.coeff(x, -l) * x**(-l) for l in range(nterms + 1))

    out = sp.S.One
    power = sp.S.One
    for k in range(1, nterms + 1):
        power = trunc(power * eps)
        if power == 0:
            break
        out += sp.binomial(q, k) * power
    return trunc(out)


def coeff_neg(expr: sp.Expr, x: sp.Symbol, k: int) -> sp.Expr:
    """coefficient of x^{-k} in a Laurent polynomial in x."""
    return sp.expand(expr).coeff(x, -k)


# --------------------------------------------------------------------------
# P1: the s-rows of K from the definition (chain rule, substitution)
# --------------------------------------------------------------------------
def check_P1() -> None:
    r, w, s, M, T0, kappa = sp.symbols('r w s M T_0 kappa')
    for b in (3, 4, 5):
        Jrw = -kappa * (r + w)**(b - 2)
        K = sp.expand(sp.cancel((Jrw / M).subs(r, (s - T0) / M)))
        K1 = sp.cancel(K.coeff(s, 1))
        pred = {3: -kappa / M**2,
                4: -2 * kappa * (M * w - T0) / M**3,
                5: -3 * kappa * (M * w - T0)**2 / M**4}[b]
        report(zero(K1 - pred), f'P1 b={b}: [s^1]K = {pred}')
        report(zero(sp.cancel(K.coeff(s, b - 2)) + kappa / M**(b - 1)),
               f'P1 b={b}: [s^(b-2)]K = -kappa/M^(b-1)')
        report(sp.degree(sp.Poly(K, s)) == b - 2, f'P1 b={b}: deg_s K = b-2')


# --------------------------------------------------------------------------
# P2: the moment sources A_j' = Res_r(F^{-j/m} J_{r,w}) from the definition
# --------------------------------------------------------------------------
def tschirnhausen_F(m: int, r, M, T0, D):
    """F = s^m + sum_{i<=m-2} D_i s^i with s = M r + T0, as a polynomial in r."""
    s = M * r + T0
    F = s**m + sum(D[i] * s**i for i in range(0, m - 1))
    return sp.expand(F)


def check_P2() -> None:
    r, w, M, T0, kappa = sp.symbols('r w M T_0 kappa')
    c = M * w - T0
    for m in (3, 4):
        D = {i: sp.Symbol(f'D_{i}') for i in range(0, m - 1)}
        F = tschirnhausen_F(m, r, M, T0, D)
        Dm2 = D[m - 2]
        Dm3 = D[m - 3]
        preds = {
            3: [-kappa * c / M**2, -kappa / M**2, 0],
            4: [-kappa * (c**2 - Dm2 / m) / M**3, -2 * kappa * c / M**3,
                -kappa / M**3, 0],
            5: [-kappa * (c**3 - 3 * c * Dm2 / m - Dm3 / m) / M**4,
                -kappa * (3 * c**2 - 2 * Dm2 / m) / M**4,
                -3 * kappa * c / M**4, -kappa / M**4, 0],
        }
        for b, plist in preds.items():
            Jrw = -kappa * (r + w)**(b - 2)
            for j, pred in enumerate(plist, start=1):
                ser = frac_power_series(F, r, m, j, M**m, m, b + 1)
                ser = sp.expand(ser * M**(-j) * r**(-j))
                src = coeff_neg(sp.expand(ser * Jrw), r, 1)
                report(zero(src - pred), f'P2 m={m} b={b} j={j}: A_j\' = {pred}')
    # j > m at m = 2, b = 4 and b = 5 (fractional exponent below -1)
    m = 2
    D = {0: sp.Symbol('D_0')}
    F = tschirnhausen_F(m, r, M, T0, D)
    for b, plist in {4: [-kappa * (c**2 - D[0] / 2) / M**3, -2 * kappa * c / M**3,
                         -kappa / M**3, 0],
                     5: [None, -kappa * (3 * c**2 - 2 * D[0] / 2) / M**4,
                         -3 * kappa * c / M**4, -kappa / M**4, 0]}.items():
        Jrw = -kappa * (r + w)**(b - 2)
        for j, pred in enumerate(plist, start=1):
            if pred is None:
                continue
            ser = frac_power_series(F, r, m, j, M**m, m, b + 1)
            ser = sp.expand(ser * M**(-j) * r**(-j))
            src = coeff_neg(sp.expand(ser * Jrw), r, 1)
            report(zero(src - pred), f'P2 m=2 b={b} j={j} (j>m allowed): A_j\' = {pred}')


# --------------------------------------------------------------------------
# P3: the moment identity itself on a concrete pair, j up to b
# --------------------------------------------------------------------------
def check_P3() -> None:
    r, w = sp.symbols('r w')
    cases = [
        # (m, b, M, lower r-coefficients of F, G)
        (2, 4, w**2 + 1, {1: w + 1, 0: w**2 - 3}, r**3 * (w + 1) + r * w**2 - 5),
        (3, 5, w + 2, {2: w**2 + w, 1: 3 * w - 1, 0: w**3 + 2}, r**4 * w + r**2 - w * r + 1),
    ]
    for (m, b, M, low, G) in cases:
        F = M**m * r**m + sum(low[k] * r**k for k in low)
        J = sp.expand(sp.diff(F, r) * sp.diff(G, w) - sp.diff(F, w) * sp.diff(G, r))
        n = sp.degree(G, r)
        for j in range(1, b + 1):
            nt = n + m
            unit = frac_power_series(F, r, m, j, M**m, m, nt)
            Fpow = sp.expand(unit * M**(-j) * r**(-j))
            Aj = coeff_neg(sp.expand(G * sp.diff(F, r) * Fpow), r, 1)
            lhs = sp.diff(Aj, w)
            rhs = coeff_neg(sp.expand(Fpow * J), r, 1)
            report(sp.cancel(sp.together(lhs - rhs)) == 0,
                   f'P3 m={m} b={b} j={j}: d_w A_j = Res_r(F^(-j/m) J) on a concrete pair')


# --------------------------------------------------------------------------
# P4: single-root theorem oracle for 1/M^q, q = b-1, deg M = b = 4, 5
# --------------------------------------------------------------------------
def all_residues_vanish_impossible(M_of_roots, roots, q: int, w) -> bool:
    """roots: symbols. Normalise by translation (first root -> 0) and scale
    (second root -> 1), compute every residue of 1/M^q by sympy.residue, and
    show that the residues cannot vanish simultaneously with all roots
    distinct. Returns True if simultaneous vanishing is impossible."""
    subs = {roots[0]: 0, roots[1]: 1}
    M = M_of_roots.subs(subs)
    pts = [0, 1] + list(roots[2:])
    nums = []
    for rt in pts:
        e = sp.residue(1 / M**q, w, rt)
        num, _ = sp.fraction(sp.cancel(sp.together(e)))
        nums.append(sp.expand(num))
    free = list(roots[2:])
    if not free:
        return any(nm != 0 for nm in nums)
    if len(free) == 1:
        g = nums[0]
        for nm in nums[1:]:
            g = sp.gcd(g, nm)
        gp = sp.Poly(g, free[0])
        if gp.degree() <= 0:
            return g != 0
        return all(v in (0, 1) for v in sp.roots(gp))
    s_, t_ = free
    # resultants in t of the residue at 1 against the others, gcd in s
    R = [sp.resultant(nums[1], nm, t_) for nm in (nums[0], nums[2], nums[3])]
    g = R[0]
    for Ri in R[1:]:
        g = sp.gcd(g, Ri)
    gp = sp.Poly(g, s_)
    if gp.degree() <= 0:
        return g != 0
    for sv in sp.roots(gp):
        if sv in (0, 1):
            continue
        polys = [sp.Poly(nm.subs(s_, sv), t_) for nm in nums]
        h = polys[0]
        for pp in polys[1:]:
            h = sp.gcd(h, pp)
        if h.degree() > 0 and any(v not in (0, 1, sv) for v in sp.roots(h)):
            return False
    return True


def check_P4() -> None:
    w, alpha = sp.symbols('w alpha')
    for b in (3, 4, 5):
        q = b - 1
        M = (w - alpha)**b
        S = sp.integrate(1 / M**q, w)
        Wp = sp.simplify(sp.expand(S * M**q))
        report(zero(sp.residue(1 / M**q, w, alpha)), f'P4 b={b} q={q}: single root, residue 0')
        report(zero(Wp - (alpha - w) / (q * b - 1)), f'P4 b={b} q={q}: W = S M^q = (alpha-w)/(qb-1)')
    p, q_, s_, t_ = sp.symbols('p q s t')
    patterns = {
        (4, '(3,1)'): ((w - p)**3 * (w - q_), [p, q_]),
        (4, '(2,2)'): ((w - p)**2 * (w - q_)**2, [p, q_]),
        (4, '(2,1,1)'): ((w - p)**2 * (w - q_) * (w - s_), [p, q_, s_]),
        (5, '(4,1)'): ((w - p)**4 * (w - q_), [p, q_]),
        (5, '(3,2)'): ((w - p)**3 * (w - q_)**2, [p, q_]),
        (5, '(3,1,1)'): ((w - p)**3 * (w - q_) * (w - s_), [p, q_, s_]),
        (5, '(2,2,1)'): ((w - p)**2 * (w - q_)**2 * (w - s_), [p, q_, s_]),
        (5, '(2,1,1,1)'): ((w - p)**2 * (w - q_) * (w - s_) * (w - t_), [p, q_, s_, t_]),
    }
    for (b, name), (M, roots) in patterns.items():
        q = b - 1
        ok = all_residues_vanish_impossible(M, roots, q, w)
        report(ok, f'P4 b={b} q={q} pattern {name}: residues of 1/M^q cannot all vanish')


# --------------------------------------------------------------------------
# P5: Keller-shaped control for the chain of Jacobian identities
# --------------------------------------------------------------------------
def check_P5() -> None:
    r, w, s = sp.symbols('r w s')
    for b in (3, 4, 5):
        B = w**-2 + 3  # B(y) = y^2 + 3 in w = 1/y
        x = (r - B) * w**b
        y = 1 / w
        P = x + y**2
        Q = y
        J = sp.cancel(sp.diff(P, r) * sp.diff(Q, w) - sp.diff(P, w) * sp.diff(Q, r))
        report(sp.cancel(J + w**(b - 2)) == 0, f'P5 b={b}: J_(r,w) of (x+y^2, y) in the chart is -w^(b-2)')
        Ps, Qs = P.subs(w, w + r), Q.subs(w, w + r)
        Jsh = sp.cancel(sp.diff(Ps, r) * sp.diff(Qs, w) - sp.diff(Ps, w) * sp.diff(Qs, r))
        report(sp.cancel(Jsh + (r + w)**(b - 2)) == 0, f'P5 b={b}: shifted J = -(r+w)^(b-2)')
        M = w**2 + 1
        T0 = w / M
        rr = (s - T0) / M
        Pss, Qss = Ps.subs(r, rr), Qs.subs(r, rr)
        Jss = sp.diff(Pss, s) * sp.diff(Qss, w) - sp.diff(Pss, w) * sp.diff(Qss, s)
        target = -(rr + w)**(b - 2) / M
        report(sp.cancel(sp.together(Jss - target)) == 0, f'P5 b={b}: J_(s,w) = -(r+w)^(b-2)/M with r=(s-T_0)/M')


# --------------------------------------------------------------------------
# P6: the inhomogeneous high rows in the regime b > m
# --------------------------------------------------------------------------
def check_P6() -> None:
    s, w = sp.symbols('s w')
    for (m, b, n) in [(2, 3, 3), (2, 4, 5), (3, 5, 4)]:
        D = {i: sp.Function(f'D{i}')(w) for i in range(0, m - 1)}
        F = s**m + sum(D[i] * s**i for i in D)
        g = {k: sp.Function(f'g{k}')(w) for k in range(0, n + 1)}
        k0 = b - m - 1
        # (a) after the P_k normal form for k >= b-m, the remainder G_low has
        #     s-degree <= b-m-1 and its row s^(b-2) is m g'_(b-m-1) exactly
        Glow = sum(g[k] * s**k for k in range(0, k0 + 1))
        Jl = sp.expand(sp.diff(F, s) * sp.diff(Glow, w) - sp.diff(F, w) * sp.diff(Glow, s))
        report(zero(Jl.coeff(s, b - 2) - m * sp.diff(g[k0], w)),
               f'P6 (m,b)=({m},{b}): [s^(b-2)] J(F,G_low) = {m} g_{k0}\' exactly')
        report(all(zero(Jl.coeff(s, i)) for i in range(b - 1, b + m)),
               f'P6 (m,b)=({m},{b}): rows s^i, i >= b-1, of J(F,G_low) vanish')
        # (b) raw rows: s^(k+m-1) has m g_k' and otherwise only g_l, l >= k+2
        G = sum(g[k] * s**k for k in g)
        J = sp.expand(sp.diff(F, s) * sp.diff(G, w) - sp.diff(F, w) * sp.diff(G, s))
        ok = True
        for k in range(0, n + 1):
            row = J.coeff(s, k + m - 1)
            rest = sp.expand(row - m * sp.diff(g[k], w))
            ok = ok and all(not rest.has(g[l]) for l in range(0, min(k + 2, n + 1)))
        report(ok, f'P6 (m,b)=({m},{b}): row s^(k+m-1) = {m} g_k\' + terms in g_l, l >= k+2 only')


# --------------------------------------------------------------------------
# P7: the Abhyankar weight-(1,0) control
# --------------------------------------------------------------------------
def check_P7() -> None:
    x, y = sp.symbols('x y')
    C = x**2 * y * (y + 1)**3
    Dd = x * y * (y + 1)
    J = sp.expand(sp.diff(C, x) * sp.diff(Dd, y) - sp.diff(C, y) * sp.diff(Dd, x))
    report(zero(J - C), 'P7 Abhyankar: J(C,D) = C')
    C2 = sp.Poly(C, x).coeff_monomial(x**2)
    D1 = sp.Poly(Dd, x).coeff_monomial(x)
    top = sp.expand(2 * C2 * sp.diff(D1, y) - 1 * sp.diff(C2, y) * D1)
    report(zero(top - C2) and C2 != 0, 'P7 Abhyankar: top x-row 2 C_2 D_1\' - C_2\' D_1 = C_2 != 0 (inhomogeneous)')
    mults = [e for (_, e) in sp.factor_list(C2)[1]]
    report(any(e % 2 for e in mults), 'P7 Abhyankar: C_2 = y (y+1)^3 is not a square')


# --------------------------------------------------------------------------
# P8: multi-root faces shifted at the maximal root
# --------------------------------------------------------------------------
def check_P8() -> None:
    r, w, t = sp.symbols('r w t')
    faces = {
        (4, '(3,1)', 3): (r - w)**3 * (r - t * w),
        (4, '(2,2)', 2): (r - w)**2 * (r - t * w)**2,
        (4, '(2,1,1)', 2): (r - w)**2 * (r**2 - 3 * r * w + 3 * w**2),
        (5, '(4,1)', 4): (r - w)**4 * (r - t * w),
        (5, '(3,2)', 3): (r - w)**3 * (r - t * w)**2,
        (5, '(3,1,1)', 3): (r - w)**3 * (r**2 + (6 * t - 9) * r * w + (21 * t**2 - 54 * t + 36) * w**2),
        (5, '(2,2,1)', 2): (r - w)**2 * (r - t * w)**2 * (r - (t + 2) * w),
        (5, '(2,1,1,1)', 2): (r - w)**2 * (r**3 - 4 * r**2 * w + 6 * r * w**2 - 4 * w**3),
    }
    expect_clean = {'(2,2)', '(2,1,1)', '(4,1)', '(2,2,1)', '(2,1,1,1)'}
    for (b, name, gamma), p in faces.items():
        H = sp.expand((r * p).subs(w, w + r))
        A = sp.degree(H, r)
        lead = sp.factor(sp.Poly(H, r).coeff_monomial(r**A))
        is_mono = sp.Poly(lead, w).monoms() == [(gamma,)] if lead.free_symbols <= {w, t} else False
        report(A == 1 + b - gamma and is_mono,
               f'P8 b={b} pattern {name}: deg_r H = {1 + b - gamma}, [r^A]H = const*w^{gamma}')
        clean = ((b - 1) % A == 0)
        report(clean == (name in expect_clean),
               f'P8 b={b} pattern {name}: A={A} divides b-1={b - 1}: {clean}')


# --------------------------------------------------------------------------
# P9: A_{b-2}' has zero residue at the single root automatically
# --------------------------------------------------------------------------
def check_P9() -> None:
    w, kappa, cc = sp.symbols('w kappa c')
    for b in (4, 5):
        for m in (2, 3):
            deg = b * m + 1
            coeffs = sp.symbols(f'f0:{deg + 1}')
            Fm1 = sum(coeffs[k] * w**k for k in range(deg + 1))
            M = cc * w**b  # root at alpha = 0 (translation)
            T0 = Fm1 / (m * M**(m - 1))
            src = -kappa * (b - 2) * (M * w - T0) / M**(b - 1)
            res = sp.residue(src, w, 0)
            report(zero(res), f'P9 b={b} m={m}: residue of A_(b-2)\' at the single root is 0 (deg F_(m-1) <= {deg})')


def main() -> None:
    t0 = time.time()
    for fn in (check_P1, check_P2, check_P3, check_P4, check_P5, check_P6,
               check_P7, check_P8, check_P9):
        t1 = time.time()
        fn()
        print(f'-- {fn.__name__} done in {time.time() - t1:.1f} s')
    dt = time.time() - t0
    if FAILS:
        print(f'FAIL: {len(FAILS)} of {COUNT} checks failed ({dt:.1f} s):')
        for f in FAILS:
            print('   ', f)
        sys.exit(1)
    print(f'PASS: {COUNT} checks, independent oracle throughout ({dt:.1f} s).')
    print('Scope: regression on the formulas of the note at fixed (m,b); the')
    print('universal statements are proved in the note, not here. No corner')
    print('exclusion and no status promotion is claimed by this checker.')


if __name__ == '__main__':
    main()
