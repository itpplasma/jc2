#!/usr/bin/env python3
"""Independent exact checks for the frozen row-8c GI1/GI2 control."""
import sympy as s

x, y, t, B, z, w, q, lam = s.symbols("x y t B z w q lam")
d = s.Rational(1, 4)
alpha = 4 * s.I
A = -16 * B * (B - 1) * (B - d) ** 2


def zero(expr):
    assert s.cancel(expr) == 0, s.factor(expr)


for n in (1, 2, 3):
    beta = x**3 * y**2
    S = x * (1 - beta) * (1 - 4 * beta) ** 2
    T = x ** (3 * n + 3) * y ** (2 * n + 1) * (beta - 1) ** (3 * n + 1)
    P = S**2 + lam * T - y
    Q = S**3 + s.Rational(3, 2) * lam * S * T + S - s.Rational(3, 2) * x * y

    # Work from the original x,y expressions, rather than the candidate's
    # pre-expanded chart expressions.
    chart = {x: B / t**2, y: t**3 / B}
    Ptb = s.factor(P.subs(chart, simultaneous=True))
    Qtb = s.factor(Q.subs(chart, simultaneous=True))
    b = B ** (n + 2) * (B - 1) ** (3 * n + 1)
    zero(Ptb - (A**2 / t**4 + lam * b / t**3 - t**3 / B))
    zero(Qtb - (A**3 / t**6 + s.Rational(3, 2) * lam * A * b / t**5 + A / t**2 - s.Rational(3, 2) * t))

    jac = s.diff(P, x) * s.diff(Q, y) - s.diff(P, y) * s.diff(Q, x)
    zero(jac.subs(y, 0) - 1)
    zero(jac.subs(x, 0) - (1 - s.Rational(3, 2) * y))

    # Resolve the marked E and M restrictions directly from the chart.
    E = {B: 1 + t * z}
    M = {B: 1 + t**2 * w}
    assert s.limit(t**2 * Ptb.subs(E), t, 0) == 81 * z**2
    assert s.limit(t**3 * Qtb.subs(E), t, 0) == -729 * z**3
    assert s.limit(Ptb.subs(M), t, 0) == 81 * w**2
    assert s.limit(Qtb.subs(M), t, 0) == -729 * w**3 - 9 * w

    # At lambda=0, the first blowup B=d+t*z has the stated finite divisor map.
    S_chart = A / t**2
    Pfree = (S_chart**2 - t**3 / (d + t * z)).subs(B, d + t * z)
    Qfree = (S_chart**3 + S_chart - s.Rational(3, 2) * t).subs(B, d + t * z)
    assert s.limit(Pfree, t, 0) == 9 * z**4
    assert s.limit(Qfree, t, 0) == 27 * z**6 + 3 * z**2

    # At the cancellation weight v(t)=4, v(B-d)=1, compute the initial
    # forms directly and check their resultant is nonzero for lam != 0.
    weighted = {t: q**4, B: d + q * z}
    P0 = A**2 / t**4 + lam * b / t**3 - t**3 / B
    Q0 = A**3 / t**6 + s.Rational(3, 2) * lam * A * b / t**5 + A / t**2 - s.Rational(3, 2) * t
    pface = s.factor(s.limit(q**12 * P0.subs(weighted, simultaneous=True), q, 0))
    qface = s.factor(s.limit(q**18 * Q0.subs(weighted, simultaneous=True), q, 0))
    b_at_d = b.subs(B, d)
    zero(pface - (9 * z**4 + lam * b_at_d))
    zero(qface - (27 * z**6 + s.Rational(9, 2) * lam * b_at_d * z**2))
    res = s.factor(s.resultant(pface, qface, z))
    zero(res - s.Rational(3**12, 16) * (lam * b_at_d) ** 6)

# Verify the leading primitive in an independent rational parametrization of
# v^2=B(B-1).
Bz = 1 / (1 - z**2)
vz = z / (1 - z**2)
uz = alpha * (Bz - d) * vz
Fz = alpha * (Bz - 1) * vz / 2
zero(s.diff(Fz, z) - (uz / Bz) * s.diff(Bz, z))

# The second inverse coefficient is v2=lam*b/(4A), for both root orders
# 4 (P) and 6 (Q); this is the direct-root-expansion coefficient after
# inverting Z=u/t+constant+O(t).
Ns = s.symbols("N", positive=True, integer=True)
Hsym = B**Ns * (B - 1) ** (3 * Ns)
Hprime = s.factor(s.diff(Hsym, B))
zero(Hprime.subs(B, d))
for n in (1, 2, 3, 4):
    H = B**n * (B - 1) ** (3 * n)
    H0 = H.subs(B, d)
    L, rem = s.div(s.Poly(s.expand(H - H0), B), s.Poly((B - d) ** 2, B))
    assert rem.is_zero
    primitive = -lam / 64 * (s.integrate(L.as_expr(), B) - H0 / (B - d))
    omega = -lam * H / (64 * (B - d) ** 2)
    zero(s.diff(primitive, B) - omega)

# Mutated residue control: perturbing H by B-d destroys GI2 exactness.
Hmut = B**2 * (B - 1) ** 6 + (B - d)
omega_mut = -Hmut / (64 * (B - d) ** 2)
assert s.residue(omega_mut, B, d) == -s.Rational(1, 64)

print("PASS: original-polynomial identities, E/M restrictions, GI1/GI2, and weighted cancellation checks")
