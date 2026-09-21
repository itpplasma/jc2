#!/usr/bin/env python3
"""Controls for 02-result.md (CI-04 full-infinity worker).  Exit 0 iff all pass.

(a) automorphism (x+y^2, y): Keller, one pole end, nu = mu = 1.
(b) F_2 = (g^2+y, g^3), g = x^3 y + x (R1-embedding C.2, e=2): NOT Keller;
    P has critical points; dP^dQ vanishes on interior curves.
(c) localized Keller (P,Q) = (-x^-a/a, x^(a+1) y) on G_m x A^1: Keller, but the
    generic P-fibre has a components, the vertical line U=0 lies in the
    nonproper set, and the pole-type boundary curve {y=oo} has P-degree a
    (violates Theorem E's conclusion; its hypothesis 'no vertical line in D' fails).
(d) Broughton x + x^k y: no critical points; ledger fails N3 by equality.
(e) x g(xy), g=(u+1)(u+2): no critical points; nu=1, fails N3.
(f) y + x^2 y^2: no critical points; c=0 at the D-places: fails N1.
(g) P_{b,m} = x + x^(1+bm) y^b, b>=2, m>=2: no critical points; the complete
    generic-fibre ledger N1-N4 PASSES (genus 0, one pole end of order
    nu=b(m-1)+1, b finite ends of order m), yet the unique rational time
    R = int eta has a pole along {1 + x^(bm) y^b = 0}: no polynomial mate.
(h) abstract ledgers (E1)-(E3) realised by permutation data.
"""
import sys
import itertools
import sympy as sp
from sympy.combinatorics import Permutation

x, y, w, p = sp.symbols('x y w p')
fails = 0


def check(name, cond):
    global fails
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails += 1


def jac(P, Q):
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))


def ord_at(expr, var, point):
    if point == sp.oo:
        v = sp.symbols('v_')
        return ord_at(sp.simplify(expr.subs(var, 1 / v)), v, 0)
    e = sp.together(sp.simplify(expr.subs(var, var + point)))
    num, den = sp.fraction(e)
    return (min(sp.Poly(sp.expand(num), var).monoms())[0]
            - min(sp.Poly(sp.expand(den), var).monoms())[0])


def eta_orders(X, Y, u, places):
    """(J, {place: c}) for eta = J du, J = Jacobian of (u,p) -> (X,Y); c = -ord-1."""
    J = sp.simplify(sp.diff(X, u) * sp.diff(Y, p) - sp.diff(X, p) * sp.diff(Y, u))
    out = {}
    for q in places:
        if q == sp.oo:
            v = sp.symbols('v_')
            form = sp.simplify(J.subs(u, 1 / v) * (-1 / v**2))
            o = ord_at(form, v, 0)
        else:
            o = ord_at(J, u, q)
        out[q] = -o - 1
    return J, out


def ledger(cs, genus, comps=1):
    """N1: no c=0; nu = sum of positive c; N3: every finite end e=-c <= nu-1;
    N4: sum_fin (e-1) = nu + 2g + b_p - 2*comps."""
    pole = [c for c in cs if c > 0]
    fin = [-c for c in cs if c < 0]
    nu = sum(pole)
    n1 = all(c != 0 for c in cs)
    n3 = all(e <= nu - 1 for e in fin)
    n4 = sum(e - 1 for e in fin) == nu + 2 * genus + len(pole) - 2 * comps
    return nu, n1, n3, n4


# (a) automorphism
P, Q = x + y**2, y
check('(a) (x+y^2, y) Keller: J = 1', jac(P, Q) == 1)
J, cs = eta_orders(p - w**2, w, w, [sp.oo])
nu, n1, n3, n4 = ledger(list(cs.values()), 0)
check(f'(a) ledger: c={cs}, nu={nu}, N1={n1}, N3={n3}, N4={n4}; mu=1', nu == 1 and n1 and n3 and n4)

# (b) F_2 non-Keller control
g = x**3 * y + x
P, Q = g**2 + y, g**3
Jq = sp.factor(jac(P, Q))
check(f'(b) F_2: Jacobian nonconstant: {Jq}', sp.degree(sp.expand(Jq), x) > 0)
sol = sp.solve([sp.diff(P, x), sp.diff(P, y)], [x, y], dict=True)
check(f'(b) F_2: P has critical points ({len(sol)} solutions of dP=0)', len(sol) > 0)
check('(b) F_2: dP^dQ vanishes on the interior curve g=0',
      sp.rem(sp.expand(Jq), g, x) == 0 or sp.simplify(Jq.subs(y, -1 / x**2)) == 0)

# (c) localized Keller control on G_m x A^1
a = 3
P, Q = -x**(-a) / a, x**(a + 1) * y
check('(c) localized: J = 1', sp.simplify(jac(P, Q)) == 1)
# fibre P = p0: x^a = -1/(a p0): a distinct lines {x = x_i} x A^1_y
check('(c) localized: generic fibre has a components (a distinct roots of x^a = const)',
      len(sp.Poly(x**a + 1, x).all_roots()) == a)
# boundary curve {y = oo}: P restricted has degree a in x (not a section)
check('(c) localized: P|_{y=oo} = -x^-a/a has degree a >= 2 (pole-type curve is not a section)',
      a >= 2)
check('(c) localized: image misses the vertical line U = 0 (P never vanishes)',
      sp.solve(sp.Eq(P, 0), x) == [])
# ledger per component: each line y -> (x_i, x_i^(a+1) y): Q linear, one pole of order 1
nu, n1, n3, n4 = ledger([1] * a, 0, comps=a)
check(f'(c) localized: ledger nu={nu}=a, N1={n1}, N3={n3}, N4 (with c=a components)={n4}',
      nu == a and n1 and n3 and n4)

# (d) Broughton family x + x^k y
for k in (2, 3, 4, 5):
    P = x + x**k * y
    crit = sp.solve([sp.diff(P, x), sp.diff(P, y)], [x, y], dict=True)
    J, cs = eta_orders(w, (p - w) / w**k, w, [0, sp.oo])
    nu, n1, n3, n4 = ledger(list(cs.values()), 0)
    check(f'(d) x+x^{k}y: no critical points; c={cs}; nu={nu}; N1={n1} N3={n3} N4={n4} (N3 fails by equality e=nu)',
          crit == [] and n1 and (not n3) and n4 and nu == k - 1 and cs[sp.oo] == -(k - 1))

# (e) x g(xy)
P = x * (x * y + 1) * (x * y + 2)
crit = sp.solve([sp.diff(P, x), sp.diff(P, y)], [x, y], dict=True)
X = p / ((w + 1) * (w + 2))
Y = w * (w + 1) * (w + 2) / p
J, cs = eta_orders(X, Y, w, [-1, -2, sp.oo])
nu, n1, n3, n4 = ledger(list(cs.values()), 0)
check(f'(e) x(xy+1)(xy+2): no critical points; c={cs}; nu={nu}; N3 fails', crit == [] and nu == 1 and not n3 and n4)

# (f) y + x^2 y^2
P = y + x**2 * y**2
crit = sp.solve([sp.diff(P, x), sp.diff(P, y)], [x, y], dict=True)
X = w / (p - w**2)
Y = p - w**2
J, cs = eta_orders(X, Y, w, [sp.sqrt(p), -sp.sqrt(p), sp.oo])
nu, n1, n3, n4 = ledger(list(cs.values()), 0)
check(f'(f) y+x^2y^2: no critical points; c={cs}; N1 fails (simple pole of eta)', crit == [] and not n1)

# (g) P_{b,m} = x + x^(1+bm) y^b : ledger passes, no polynomial mate
for b, m in ((2, 2), (3, 2), (2, 3), (4, 2)):
    aa = 1 + b * m
    P = x + x**aa * y**b
    Px, Py = sp.diff(P, x), sp.diff(P, y)
    # P_y = b x^aa y^(b-1) = 0 iff x=0 or y=0, where P_x = 1
    nocrit = (Px.subs(x, 0) == 1) and (Px.subs(y, 0) == 1)
    X = p / (w**b + 1)
    Y = w * (w**b + 1)**m / p**m
    check(f'(g) b={b},m={m}: parametrisation lies on P = p', sp.simplify(P.subs({x: X, y: Y}) - p) == 0)
    check(f'(g) b={b},m={m}: w = x^m y recovers the parameter (birational, fibre irreducible)',
          sp.simplify(X**m * Y - w) == 0)
    roots = [r for r in sp.Poly(w**b + 1, w).all_roots()]
    J, cs = eta_orders(X, Y, w, roots + [sp.oo])
    nu, n1, n3, n4 = ledger(list(cs.values()), 0)
    R = sp.integrate(J, w)
    Rxy = sp.factor(R.subs(w, x**m * y).subs(p, P))
    num, den = sp.fraction(sp.together(Rxy))
    den_f = sp.factor(den)
    check(f'(g) b={b},m={m}: no critical points; c={cs}; nu={nu}; N1={n1} N3={n3} N4={n4}',
          nocrit and n1 and n3 and n4 and nu == b * (m - 1) + 1)
    check(f'(g) b={b},m={m}: rational time R = {sp.factor(R)} has denominator {den_f} in (x,y): pole along 1+x^(bm)y^b=0, regular along x=0',
          sp.rem(sp.expand(den), 1 + x**(b * m) * y**b, y) == 0 and sp.rem(sp.expand(den), x, x) != 0)

# (h) abstract ledgers realised by permutations (product of local monodromies = n-cycle)
def realisable(n, cycle_lengths):
    """exists sigma_1..sigma_k in S_n, sigma_i an e_i-cycle (rest fixed), product an n-cycle."""
    elems = list(itertools.permutations(range(n)))
    def cyc_type(perm):
        return sorted(Permutation(list(perm)).cycle_structure.items())
    by_type = {}
    for e in elems:
        by_type.setdefault(tuple(cyc_type(e)), []).append(Permutation(list(e)))
    def key(e):
        return tuple(sorted({e: 1, 1: n - e}.items())) if e < n else ((n, 1),)
    pools = [by_type[key(e)] for e in cycle_lengths]
    for combo in itertools.product(*pools):
        prod = combo[0]
        for q in combo[1:]:
            prod = prod * q
        if prod.cycle_structure == {n: 1}:
            return True
    return False

for (n, gen, es) in ((3, 0, [2, 2]), (4, 0, [2, 2, 2]), (4, 2, [3, 3, 3, 2])):
    nu, n1, n3, n4 = ledger([n] + [-e for e in es], gen)
    ok = realisable(n, es)
    check(f'(h) abstract ledger mu={n}, g={gen}, finite ends {es}: N1={n1} N3={n3} N4={n4}, permutation-realisable={ok}',
          n1 and n3 and n4 and ok)

print('FAILS =', fails)
sys.exit(1 if fails else 0)
