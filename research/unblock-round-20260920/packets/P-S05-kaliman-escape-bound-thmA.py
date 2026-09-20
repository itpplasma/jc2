#!/usr/bin/env python3
"""Exact check of Theorem A (the escape identity) on explicit controls.

Theorem A (general form).  F=(P,Q):A^2->A^2 dominant, mu=[C(x,y):C(P,Q)],
c in C with P^{-1}(c) reduced and the target line {P=c} not contained in
S_F u Disc(F).  Then
      mu = chi(F_c) + sum_{d in C} ( mu - |F^{-1}(c,d)| ),
the sum being finite.

Each control supplies an exact rational parametrisation phi:U -> F_c with
U = A^1 or U = C^*, so that psi := Q o phi.  We then compute EXACTLY
  D     = deg(psi: U -> A^1)              (generic preimage count in U)
  R_tot = sum_{t in U} (e_t - 1)          (affine ramification of psi on U)
  L_tot = multiplicity lost at t not in U (only possible for U=C^*, a=0)
  RHS   = chi(U) + R_tot + L_tot
and compare with mu, which is computed independently by counting the
distinct solutions of P=u0, Q=v0 at a random rational (u0,v0).
Note  sum_d (mu - n_d) = (mu-D)*|C| + R_tot + L_tot, so the sum is finite
iff D = mu; D < mu is exactly the forbidden case {P=c} contained in S'.
"""
import sympy as sp

x, y, t = sp.symbols('x y t')


def geometric_degree(P, Q, seed=0):
    """mu = number of distinct solutions of P=u0, Q=v0 at random rational (u0,v0).

    For generic (u0,v0) the fibre is reduced and misses S_F, so the number of
    distinct affine solutions is exactly the geometric degree mu.  The median
    over several random points guards against an unlucky special point.
    """
    import random
    rnd = random.Random(1234 + seed)
    vals = []
    while len(vals) < 5:
        u0 = sp.Rational(rnd.randint(-40, 40), rnd.randint(1, 7))
        v0 = sp.Rational(rnd.randint(-40, 40), rnd.randint(1, 7))
        sols = sp.solve([sp.expand(P - u0), sp.expand(Q - v0)], [x, y],
                        dict=True)
        pts = set()
        for sd in sols:
            if x in sd and y in sd:
                pts.add((sp.simplify(sd[x]), sp.simplify(sd[y])))
        if pts:
            vals.append(len(pts))
    vals.sort()
    return vals[len(vals) // 2]


def analyse(psi_expr, kind):
    """Return (D, R_tot, L_tot, chiU) for psi: U -> A^1, U = 'A1' or 'Cstar'."""
    psi = sp.cancel(sp.together(psi_expr))
    if kind == 'A1':
        p = sp.Poly(sp.expand(psi), t)
        D = p.degree()
        dp = sp.Poly(sp.expand(sp.diff(psi, t)), t)
        R_tot = dp.degree() if dp.degree() >= 0 else 0
        return D, R_tot, 0, 1
    # Laurent on C^*
    num, den = sp.fraction(psi)
    num = sp.Poly(sp.expand(num), t)
    den = sp.Poly(sp.expand(den), t)
    dc = den.LC()
    den = sp.Poly(sp.expand(den.as_expr() / dc), t)
    num = sp.Poly(sp.expand(num.as_expr() / dc), t)
    assert den.as_expr() == t ** den.degree() or den.degree() == 0, den
    a = den.degree()                       # psi = num(t)/t^a
    b = num.degree() - a                   # top Laurent exponent
    D = a + b if b > 0 else a              # degree of the map C^* -> A^1
    if a > 0:
        assert num.eval(0) != 0
        D = a + b
        dpsi = sp.cancel(sp.diff(psi, t))
        dn, dd = sp.fraction(sp.together(dpsi))
        dnp = sp.Poly(sp.expand(dn), t)
        # zeros in C^*: drop the t=0 factor
        z0 = 0
        while dnp.degree() > 0 and dnp.eval(0) == 0:
            dnp = sp.Poly(sp.quo(dnp.as_expr(), t, t), t)
            z0 += 1
        R_tot = dnp.degree()
        L_tot = 0
    else:
        p = sp.Poly(sp.expand(psi), t)
        D = p.degree()
        shifted = sp.Poly(sp.expand(psi - p.eval(0)), t)
        L_tot = 0
        while shifted.degree() > 0 and shifted.eval(0) == 0:
            shifted = sp.Poly(sp.quo(shifted.as_expr(), t, t), t)
            L_tot += 1
        dp = sp.Poly(sp.expand(sp.diff(psi, t)), t)
        R_tot = 0
        if dp.degree() >= 0:
            R_tot = dp.degree()
            q = dp
            while q.degree() > 0 and q.eval(0) == 0:
                q = sp.Poly(sp.quo(q.as_expr(), t, t), t)
                R_tot -= 1
    return D, R_tot, L_tot, 0


CONTROLS = [
    # (name, P, Q, c, phi_x, phi_y, kind)
    ("identity (x,y), c=0",        x, y,              0, sp.Integer(0), t, 'A1'),
    ("shear (x,y+x^5), c=2",       x, y + x**5,       2, sp.Integer(2), t, 'A1'),
    ("F_2=(x,xy^2+y), c=1",        x, x*y**2 + y,     1, sp.Integer(1), t, 'A1'),
    ("F_2=(x,xy^2+y), c=0  [NEG]", x, x*y**2 + y,     0, sp.Integer(0), t, 'A1'),
    ("F_3=(x,xy^3+y), c=1",        x, x*y**3 + y,     1, sp.Integer(1), t, 'A1'),
    ("(x,y^3+xy), c=1",            x, y**3 + x*y,     1, sp.Integer(1), t, 'A1'),
    ("(x,y^2), c=1 [not etale]",   x, y**2,           1, sp.Integer(1), t, 'A1'),
    ("(xy,y), c=1",                x*y, y,            1, 1/t,            t, 'Cstar'),
    ("G_2=(xy,y^2), c=1",          x*y, y**2,         1, 1/t,            t, 'Cstar'),
    ("G_3=(xy,y^3), c=1",          x*y, y**3,         1, 1/t,            t, 'Cstar'),
    ("(x^2-y^2,y), c=1",           x**2 - y**2, y,    1, (t + 1/t)/2, (1/t - t)/2, 'Cstar'),
    ("(x^2-y^2,y), c=4",           x**2 - y**2, y,    4, (t + 4/t)/2, (4/t - t)/2, 'Cstar'),
]

print("== Theorem A: mu ?= chi(U) + R_tot + L_tot   (valid iff D == mu) ==")
print(f"{'control':30s} {'mu':>3s} {'D':>3s} {'chiU':>4s} {'R':>3s} {'L':>3s} {'RHS':>4s}  verdict")
results = []
for name, P, Q, c, px, py, kind in CONTROLS:
    # check the parametrisation really lies in the fibre
    assert sp.simplify(P.subs({x: px, y: py}) - c) == 0, name
    psi = sp.cancel(sp.together(Q.subs({x: px, y: py})))
    mu = geometric_degree(P, Q)
    D, R, L, chiU = analyse(psi, kind)
    rhs = chiU + R + L
    if D != mu:
        verdict = f"SUM INFINITE (D={D}<mu={mu}): line in S'"
    else:
        verdict = "OK" if rhs == mu else "FAIL"
    results.append((name, mu, D, chiU, R, L, rhs, verdict))
    print(f"{name:30s} {mu:3d} {D:3d} {chiU:4d} {R:3d} {L:3d} {rhs:4d}  {verdict}")

print()
print("== MUTATION 1: count preimages WITH multiplicity (drop R_tot) ==")
bad = 0
for name, mu, D, chiU, R, L, rhs, verdict in results:
    if D != mu:
        continue
    m = chiU + L
    if m != mu:
        bad += 1
print(f"  mutated identity fails on {bad} of "
      f"{sum(1 for r in results if r[2] == r[1])} admissible controls")

print("== MUTATION 2: drop the chi(F_c) term ==")
bad = 0
for name, mu, D, chiU, R, L, rhs, verdict in results:
    if D != mu:
        continue
    if R + L != mu:
        bad += 1
print(f"  mutated identity fails on {bad} of "
      f"{sum(1 for r in results if r[2] == r[1])} admissible controls")

print("== MUTATION 3: replace chi(F_c) by chi of the projective completion (=2) ==")
bad = 0
for name, mu, D, chiU, R, L, rhs, verdict in results:
    if D != mu:
        continue
    if 2 + R + L != mu:
        bad += 1
print(f"  mutated identity fails on {bad} of "
      f"{sum(1 for r in results if r[2] == r[1])} admissible controls")
