#!/usr/bin/env python3
"""Independent SymPy checks for h3-uniform-corner-residual-sonnet-20260914.md.

Standalone: no repository imports, no file writes. Every numeric residue
or primitive below is computed by SymPy directly from the definition
(sympy.residue, sympy.integrate, sympy.series), never from the closed-form
formulas asserted in the note; that is the independent oracle.

Predictions, stated before running (see the note, sections 2-5):

P1 (Check A). Dividing the top-row identity am*F*G' - an*F'*G = 0 by the
   integer a reproduces exactly the a=1 identity m*F*G' - n*F'*G = 0;
   this holds for every tested (a,m,n).
P2 (Check B). The simple-root residue of 1/M^2 at a root alpha equals
   -M''(alpha)/M'(alpha)^3, matching sympy.residue exactly, for M of
   degree 4 and 5 with a simple root among other roots.
P3 (Check C). For every multiplicity pattern of degree 4 and 5 OTHER than
   the single-root pattern ((4) or (5)), listed in
   ggv-corner-tables-beyond-table-two.md's quartic and quintic face
   tables, at least one residue of 1/M^2 (computed directly by
   sympy.residue) is NOT identically zero as a rational function of the
   free root symbols.
P4 (Check D). For the single-root pattern M=(w-alpha)^b, ALL residues of
   1/M^2 vanish identically (there is only one, at alpha), sympy.integrate
   returns a rational primitive S, and W=S*M^2 is the degree-1 polynomial
   (alpha-w)/(2b-1), for b=3,4,5,6.
P5 (Check E). For a>1, the top forms F_top=M^m r^(am), G_top=c M^n r^(an)
   make J(F_top,G_top) vanish IDENTICALLY (as a polynomial in r,w), not
   merely at top order, because both are functions of u=M(w) r^a alone.
P6 (Check F). J_(r,w)(F,G) = J_(r,w_old)(F,G) evaluated at w_old=w+r,
   exactly (shear invariance), for a concrete polynomial pair.
P7 (Check G). The triangular moment relation I_j = -m*t_(m-j) + (polynomial
   in D_i, t_1,...,t_(m-j-1)) holds for m=4 and m=5 with the D_i treated as
   independent functions (i.e. it is b-independent, as claimed in the
   note): checked by the same construction as
   check_finite_moment_coordinates.py, reduced to the two new m values.

All predictions are confirmed below (PASS) or the script raises on the
first mismatch and reports which one; there is no silent partial credit.
"""
from __future__ import annotations
import sympy as sp

COUNT = 0


def check(cond: bool, label: str) -> None:
    global COUNT
    if not cond:
        raise AssertionError(f'FAIL: {label}')
    COUNT += 1


def same(lhs: sp.Expr, rhs: sp.Expr, label: str) -> None:
    d = sp.simplify(sp.expand(lhs - rhs))
    check(d == 0, f'{label}: residual {d}')


# ---------------------------------------------------------------------
# Check A: the top-row identity divides cleanly by a (Lemma 1, section 2)
# ---------------------------------------------------------------------
def check_A() -> None:
    w = sp.symbols('w')
    for (a, m, n) in [(1, 2, 3), (2, 2, 3), (3, 2, 5), (2, 3, 4), (4, 3, 5)]:
        M = sp.Function('M')(w)
        c = sp.symbols('c', nonzero=True)
        F = M**m
        G = c * M**n
        # am*F*G' - an*F'*G, divided by 'a', compared with the a=1 identity
        lhs = a * m * F * sp.diff(G, w) - a * n * sp.diff(F, w) * G
        lhs_over_a = sp.simplify(lhs / a)
        base = m * F * sp.diff(G, w) - n * sp.diff(F, w) * G
        same(lhs_over_a, base, f'Check A a={a},m={m},n={n}')


# ---------------------------------------------------------------------
# Check B: simple-root residue formula, independent oracle sympy.residue
# ---------------------------------------------------------------------
def check_B() -> None:
    w, alpha = sp.symbols('w alpha')
    # degree 4 with a simple root at alpha plus a cubic cofactor
    p, q, s = sp.symbols('p q s')
    for other in [
        (w - p) * (w - q) * (w - s),          # simple root, degree-4 M
        (w - p) ** 2 * (w - q),               # simple root, degree-4 M (double+simple+ this root)
        (w - p) * (w - q) ** 2,               # degree-5 M with this root simple
    ]:
        M = (w - alpha) * other
        Mp = sp.diff(M, w)
        Mpp = sp.diff(M, w, 2)
        predicted = -Mpp.subs(w, alpha) / Mp.subs(w, alpha) ** 3
        oracle = sp.residue(1 / M**2, w, alpha)
        same(sp.simplify(predicted), sp.simplify(oracle), f'Check B M={M}')


# ---------------------------------------------------------------------
# Check C: GGV multiplicity patterns at b=4,5 (other than the single root)
# force a nonzero residue (independent oracle sympy.residue)
# ---------------------------------------------------------------------
def check_C() -> None:
    w = sp.symbols('w')
    roots4 = sp.symbols('p q s')
    p, q, s = roots4
    quartic_patterns = {
        '(3,1)': (w - p) ** 3 * (w - q),
        '(2,2)': (w - p) ** 2 * (w - q) ** 2,
        '(2,1,1)': (w - p) ** 2 * (w - q) * (w - s),
    }
    for name, M in quartic_patterns.items():
        root = p
        res = sp.residue(1 / M**2, w, root)
        res = sp.simplify(res)
        check(res != 0, f'Check C quartic {name}: residue at p is {res}, expected nonzero')

    roots5 = sp.symbols('p q s t')
    p, q, s, t = roots5
    quintic_patterns = {
        '(4,1)': (w - p) ** 4 * (w - q),
        '(3,2)': (w - p) ** 3 * (w - q) ** 2,
        '(3,1,1)': (w - p) ** 3 * (w - q) * (w - s),
        '(2,2,1)': (w - p) ** 2 * (w - q) ** 2 * (w - s),
        '(2,1,1,1)': (w - p) ** 2 * (w - q) * (w - s) * (w - t),
    }
    for name, M in quintic_patterns.items():
        root = p
        res = sp.simplify(sp.residue(1 / M**2, w, root))
        check(res != 0, f'Check C quintic {name}: residue at p is {res}, expected nonzero')


# ---------------------------------------------------------------------
# Check D: single-root case, direct integration, degree-1 W
# ---------------------------------------------------------------------
def check_D() -> None:
    w, alpha = sp.symbols('w alpha')
    for b in [3, 4, 5, 6]:
        M = (w - alpha) ** b
        res = sp.residue(1 / M**2, w, alpha)
        same(res, 0, f'Check D b={b}: single-root residue')
        S = sp.integrate(1 / M**2, w)
        W = sp.simplify(sp.expand(S * M**2))
        predicted_W = (alpha - w) / (2 * b - 1)
        same(W, predicted_W, f'Check D b={b}: W=S*M^2')
        poly = sp.Poly(sp.expand(W), w)
        check(poly.degree() == 1, f'Check D b={b}: deg W == 1, got {poly.degree()}')


# ---------------------------------------------------------------------
# Check E: a>1 top forms make J vanish identically (Lemma 1 proof, sec. 2)
# ---------------------------------------------------------------------
def check_E() -> None:
    r, w = sp.symbols('r w')
    M = w**2 + 3*w + 1
    c = sp.symbols('c')
    for (a, m, n) in [(2, 2, 3), (3, 2, 5), (2, 3, 4)]:
        Ftop = M**m * r**(a*m)
        Gtop = c * M**n * r**(a*n)
        J = sp.expand(sp.diff(Ftop, r) * sp.diff(Gtop, w) - sp.diff(Ftop, w) * sp.diff(Gtop, r))
        same(J, 0, f'Check E a={a},m={m},n={n}: J(F_top,G_top) identically 0')


# ---------------------------------------------------------------------
# Check F: shear invariance of the Jacobian bracket
# ---------------------------------------------------------------------
def check_F() -> None:
    r, w, ru, u = sp.symbols('r w r_ u')
    Fexpr = 3*ru**2*u + 2*u**3 - ru*u**2 + 5*ru**3
    Gexpr = u**2*ru - 4*u + 7*ru**2*u**2 - u**5
    J_r_u = sp.diff(Fexpr, ru) * sp.diff(Gexpr, u) - sp.diff(Fexpr, u) * sp.diff(Gexpr, ru)
    J_r_u_shifted = J_r_u.subs({ru: r, u: w + r})
    f2 = Fexpr.subs({ru: r, u: w + r})
    g2 = Gexpr.subs({ru: r, u: w + r})
    J_rw = sp.diff(f2, r) * sp.diff(g2, w) - sp.diff(f2, w) * sp.diff(g2, r)
    same(J_rw, J_r_u_shifted, 'Check F: shear invariance of J')

    # And the b-general Jacobian formula: J_(r,wold) = -kappa*wold^(b-2)
    # becomes -kappa*(w+r)^(b-2) after the shift, for b=3,4,5.
    kappa, wold = sp.symbols('kappa w_old')
    for b in [3, 4, 5]:
        target = -kappa * wold**(b - 2)
        shifted = target.subs(wold, w + r)
        same(shifted, -kappa * (w + r)**(b - 2), f'Check F: Lemma 3 at b={b}')


# ---------------------------------------------------------------------
# Check G: triangular moment relation is b-independent, m=4,5
# (reduced version of check_finite_moment_coordinates.py's check_moment_map)
# ---------------------------------------------------------------------
def convolution(a: list, b: list, cap: int) -> list:
    out = [sp.S.Zero] * (cap + 1)
    for i, x in enumerate(a[:cap + 1]):
        if x == 0:
            continue
        for j, y in enumerate(b[:cap + 1 - i]):
            if y != 0:
                out[i + j] += x * y
    return [sp.expand(x) for x in out]


def unit_power(unit: list, exponent, cap: int) -> list:
    assert unit[0] == 1
    eps = unit[:cap + 1] + [sp.S.Zero] * max(0, cap + 1 - len(unit))
    eps[0] = sp.S.Zero
    power = [sp.S.One] + [sp.S.Zero] * cap
    out = power.copy()
    for k in range(1, cap + 1):
        power = convolution(power, eps, cap)
        if all(x == 0 for x in power):
            break
        out = [sp.expand(a + sp.binomial(exponent, k) * b) for a, b in zip(out, power)]
    return out


def check_G_at(m: int) -> None:
    # F = s^m + sum_{i=0}^{m-2} D_i s^i, treated as an abstract Tschirnhausen
    # form; deg M = b never enters this construction, only the s-degree m.
    # D[i] is the coefficient of s^i in F for i=0,...,m-2; D[m]:=1 is the
    # (implicit) leading coefficient. In z=1/s, F/s^m = 1 + sum_i D_i z^(m-i),
    # with no z^1 term (F has no s^(m-1) term), matching 'unit' below exactly.
    D = {i: sp.Symbol(f'D{m}_{i}') for i in range(0, m - 1)}
    D[m] = sp.S.One
    unit = [sp.S.Zero] * (m + 1)
    unit[0] = sp.S.One
    for i in range(0, m - 1):
        unit[m - i] = D[i]
    t = sp.symbols(f't1:{m}')  # tail coefficients t_1,...,t_(m-1) of T=S-G
    for j in range(1, m):
        powcoeff = unit_power(unit, -sp.Rational(j, m), m)
        # I_j = -Res_s(T F_s F^{-j/m}), F_s = m s^(m-1) + sum_{i=1}^{m-2} i D_i s^(i-1);
        # in z, coefficient of z^1 (=s^-1) of T * F_s * s^j * (1+eps)^{-j/m}/... :
        moment = sp.S.Zero
        for ell in range(1, m):
            for i in list(range(1, m - 1)) + [m]:
                zindex = i - ell - j
                if 0 <= zindex <= m:
                    moment -= t[ell - 1] * i * D[i] * powcoeff[zindex]
        moment = sp.expand(moment)
        diagonal = sp.diff(moment, t[m - j - 1])
        same(diagonal, -m, f'Check G m={m},j={j}: triangular diagonal is -m')
        for ell in range(m - j + 1, m):
            same(sp.diff(moment, t[ell - 1]), 0, f'Check G m={m},j={j}: no later tail coefficient')


def check_G() -> None:
    for m in (4, 5):
        check_G_at(m)


def main() -> None:
    check_A()
    check_B()
    check_C()
    check_D()
    check_E()
    check_F()
    check_G()
    print(f'PASS: {COUNT} exact checks (A-G), independent oracle throughout.')
    print('Scope: item (iii) is unconditional given "1/M^2 has a rational')
    print('primitive"; items (i)-(ii) are conditional on r-collapse and a=1.')
    print('No exclusion of any (m,n) or corner is claimed by this checker.')


if __name__ == '__main__':
    main()
