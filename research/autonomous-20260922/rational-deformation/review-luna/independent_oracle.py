"""Small independent exact checks for the frozen rational-intersection proof.

This deliberately does not re-run the author's checker or its radial ansatz.
The checks cover the source identities, the two exceptional fibres, the
singular-point mutation a=0, and the cubic discriminant.
"""

import sympy as sp

s, t = sp.symbols("s t")
P, v, W = sp.symbols("P v W")
T, K, tau, sigma = sp.symbols("T K tau sigma")


def jac(f, g, x, y):
    return sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x)


k = s**2 * t + 1
p = k * (3 * k - 2)
Psrc = s * p
vsrc = k**2 * (k - 1)
Qsrc = t / (3 * k - 2) ** 2
a = -sp.Rational(4, 27)
Wsrc = t * (3 * k + 1) / 27

# Independent reconstruction of the displayed source relations.
assert sp.cancel(jac(Psrc, Qsrc, s, t)) == 1
assert sp.factor(Psrc**2 * Qsrc - (k**3 - k**2)) == 0
assert sp.factor(vsrc - a - (3 * k - 2) ** 2 * (3 * k + 1) / 27) == 0
assert sp.factor(Psrc**2 * Wsrc - vsrc * (vsrc - a)) == 0
assert sp.factor(jac(Psrc, vsrc, s, t) - Psrc**2) == 0
assert sp.factor(jac(Psrc, Wsrc, s, t) - (2 * vsrc - a)) == 0
assert sp.factor(jac(vsrc, Wsrc, s, t) - 2 * Psrc * Wsrc) == 0

# Smoothness of H=P^2 W-v(v-a): the Jacobian ideal has no common zero.
H = P**2 * W - v * (v - a)
singular_ideal = sp.groebner(
    [H, sp.diff(H, P), sp.diff(H, v), sp.diff(H, W)],
    P,
    v,
    W,
    order="lex",
)
assert any(poly.as_expr() == 1 for poly in singular_ideal.polys)

# The two exact surface identifications used by the addendum.
X = P
Z = 2 * v / a - 1
R = 4 * W / a**2
assert sp.simplify(X**2 * R - (Z**2 - 1) - 4 * H / a**2) == 0
x = v / a
y = P
z = -W / a**2
assert sp.simplify(x * (x - 1) + y**2 * z + H / a**2) == 0

# Exceptional fibres, with both a positive and a negative control.
assert tuple(sp.simplify(x.subs({s: 0, t: 27 * tau / 4})) for x in (Psrc, vsrc, Wsrc)) == (
    0,
    0,
    tau,
)

v_a_branch = {s: sigma, t: -1 / (3 * sigma**2)}
assert sp.simplify(Psrc.subs(v_a_branch)) == 0
assert sp.simplify(vsrc.subs(v_a_branch) - a) == 0
assert sp.simplify(Wsrc.subs(v_a_branch) + 1 / (27 * sigma**2)) == 0
assert sp.simplify(-1 / (27 * sigma**2)) != 0

# At P=0,v=a, the only possible k-values are 2/3 and -1/3.
assert sp.factor(K**3 - K**2 - a - (K - sp.Rational(2, 3)) ** 2 * (K + sp.Rational(1, 3))) == 0
assert sp.simplify((K * (3 * K - 2)).subs(K, sp.Rational(2, 3))) == 0
assert sp.simplify((K * (3 * K - 2)).subs(K, -sp.Rational(1, 3))) == 1
# The k=-1/3 branch would force s=0 from P=0, hence k=1, a contradiction.
assert sp.simplify(k.subs({s: 0})) == 1

# A nonzero point on the v=a fibre is genuinely hit: W=1 has s^2=-1/27,t=9.
assert sp.simplify((-sp.Rational(1, 27)) * 9 + 1 - sp.Rational(2, 3)) == 0
assert sp.simplify(9 * (3 * sp.Rational(2, 3) + 1) / 27) == 1

# For P != 0, p(k)=0 can occur only at k=0 or 2/3, forcing v=0 or a.
assert sp.simplify((K**3 - K**2).subs(K, 0)) == 0
assert sp.simplify((K**3 - K**2).subs(K, sp.Rational(2, 3))) == a
# The remaining roots at those two values are good: k=1 and k=-1/3.
assert sp.simplify((T**3 - T**2).subs(T, 1)) == 0
assert sp.simplify((T**3 - T**2).subs(T, -sp.Rational(1, 3))) == a

# Exact cubic discriminant and the non-square valuation witness.
cubic = T**3 - T**2 - v
assert sp.factor(sp.discriminant(cubic, T)) == -v * (4 + 27 * v)
assert sp.factor(-v * (4 + 27 * v) + 27 * v * (v - a)) == 0

# Mutated controls: changing the sign of W breaks H, while a=0 makes the
# analogous hypersurface singular along P=v=0.
Wneg = -Wsrc
assert sp.simplify(vsrc * (vsrc - a)) != 0
assert sp.factor(Psrc**2 * Wneg - vsrc * (vsrc - a) + 2 * vsrc * (vsrc - a)) == 0
H_a0 = P**2 * W - v**2
assert tuple(sp.diff(H_a0, q).subs({P: 0, v: 0}) for q in (P, v, W)) == (0, 0, 0)

print("PASS: independent source, surface, exceptional-fibre, mutation, and cubic checks")
