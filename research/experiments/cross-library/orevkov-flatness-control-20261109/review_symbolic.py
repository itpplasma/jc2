"""Reviewer check: valuations of rho on all 20 curves for SYMBOLIC alpha2, alpha3.

For each E_j (monomial valuation in its chart, as in review_valuations.py) print
the minimal weight for generic alpha and the polynomial conditions on alpha under
which every initial coefficient vanishes (the only way the order can jump).
Also print the restriction of rho to E6 and E17 (edge polynomials).  Run: python3 review_symbolic.py
"""
import sympy as sp

x, y, t, u, z, p, w, s = sp.symbols('x y t u z p w s')
A2, A3 = sp.symbols('alpha2 alpha3')
uu = x**2 * y - A2 * x - A3
tau = x * uu - 1
sig = uu**3 - 2 * x * y * uu + y + 2 * A2 * uu + A3 * x * y - A2 * A3
rho = sp.expand(sig**2 * tau**3)

W = {0: (-1, -1), 1: (-1, 0), 2: (-1, 1), 7: (0, -1), 8: (1, -1), 9: (1, -2), 10: (1, -3)}
Wtu = {4: (1, 1), 5: (2, 1), 6: (3, 1)}
Wxz = {11: (1, 1), 12: (2, 1), 13: (3, 2), 14: (4, 3), 15: (5, 4), 16: (6, 5), 17: (7, 6),
       18: (13, 11), 19: (20, 17)}


def chart(j):
    if j in W:
        return rho, (x, y), W[j]
    if j == 3:
        return sp.expand(rho.subs({x: 1 / p, y: (w + A2) * p}, simultaneous=True)), (p, w), (1, 1)
    if j in Wtu:
        return sp.expand(rho.subs({x: 1 / t, y: A2 * t + A3 * t**2 + u * t**2}, simultaneous=True)), (t, u), Wtu[j]
    return sp.expand(rho.subs(y, x**-3 / (1 + z)) * (1 + z)**30), (x, z), Wxz[j]


cache = {}
for j in range(20):
    f, (X, Y), wt = chart(j)
    key = (X, Y)
    num, den = sp.fraction(sp.together(f))
    P = sp.Poly(sp.expand(num), X, Y)
    dP = sp.Poly(sp.expand(den), X, Y)
    dmin = min(wt[0] * a + wt[1] * b for (a, b), c in dP.terms())
    byw = {}
    for (a, b), c in P.terms():
        byw.setdefault(wt[0] * a + wt[1] * b, []).append(((a, b), sp.factor(c)))
    ws = sorted(byw)
    # generic order = smallest weight with a coefficient not identically zero
    w0 = ws[0]
    coeffs = [c for _, c in byw[w0]]
    jump = sp.solve(coeffs, [A2, A3], dict=True) if all(c.free_symbols for c in coeffs) else 'never'
    print(f'E{j}: generic v(rho) = {w0 - dmin}; initial coefficients {sorted(set(map(str, coeffs)))[:4]}'
          f'{" ..." if len(set(coeffs)) > 4 else ""}; all vanish iff {jump}')
    if j == 6:
        ini = sum(c * X**a * Y**b for (a, b), c in byw[w0])
        print('   rho|E6 in s=u^3/t:', sp.factor(sp.simplify(ini.subs(t, u**3 / s))))
    if j == 17:
        ini = sum(c * X**a * Y**b for (a, b), c in byw[w0]) / den.subs(z, 0)
        print('   rho|E17 (x,z initial form):', sp.factor(ini))
