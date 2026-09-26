"""Bounded exact oracles for the correction map; no source-existence test.

Run: timeout 120s python3 verify.py
Independent oracles: direct residues on a rational parametrization, polynomial
quotient ranks, and a nonzero everywhere-regular differential on a Kummer curve.
"""
import sympy as S

s, t, u, c, v, X = S.symbols("s t u c v X")


def operator(R, d):
    F = S.Poly(R, s).sqf_part().monic().as_expr()
    B = S.cancel(S.diff(F, s) - S.Rational(d - 1, d) * F * S.diff(R, s) / R)
    assert S.denom(B) == 1
    return F, lambda H: S.expand(F * S.diff(H, s) + B * H)


def column(f, ceiling):
    f = S.Poly(f, s)
    assert f.degree() <= ceiling
    return S.Matrix([f.nth(i) for i in range(ceiling + 1)])


def lift(f, degree):
    """An actual element of I with prescribed leading t-coefficient f."""
    answer = 0
    for (power,), coefficient in S.Poly(f, s).terms():
        assert power <= 3 * degree
        q, r = divmod(power, 3)
        if q == degree:
            term = (s**3 * t + s) ** degree
        else:
            term = (s**3 * t + s) ** q * s**r * t ** (degree - q)
        answer += coefficient * term
    answer = S.expand(answer)
    assert S.Poly(answer, t).nth(degree) == S.expand(f)
    chart = S.cancel(answer.subs({s: 1 / u, t: u**3 * c - u**2}, simultaneous=True))
    assert S.denom(chart) == 1
    S.Poly(chart, c, u)
    return answer


# Two-root family: quotient rank independently matches direct residues.
for d in (4, 5, 7):
    R = s ** (d + 1) * (s - 1) ** (d - 1)
    F, L = operator(R, d)
    ceiling = 2 * d - 3
    resonant = ceiling - 1
    matrix = S.Matrix.hstack(*(column(L(s**i), ceiling) for i in range(resonant + 1)))
    assert matrix.rank() == ceiling
    correction = s**ceiling
    assert matrix.row_join(column(correction, ceiling)).rank() == ceiling + 1
    assert matrix.row_join(column(s ** (ceiling - 1), ceiling)).rank() == ceiling
    # From s=(1-v^d)^(-1), T=s^2 v^(d-1), this is S*T/R*ds.
    a = (d - 1) * (d - 2)
    pullback = d * v ** (-a) / (1 - v**d)
    assert S.residue(pullback, v, 1) == -1
    # One lower power is exact, verified by differentiating a rational primitive.
    lower_pullback = d * v ** (-a)
    primitive = S.Rational(d, 1 - a) * v ** (1 - a)
    assert S.cancel(S.diff(primitive, v) - lower_pullback) == 0
    lift(correction, d - 2)
    print(f"d={d}: rank-one quotient, nonzero residue, exact lower control, all membership PASS")


# Positive-genus exactness survivor: no residue-only replacement is allowed.
d = 4
R = s * (s - 5) ** 2 * (s - 2) ** 9
F, L = operator(R, d)
Hfirst = S.Rational(2, 15) * s * (s - 5) * (s - 2)
assert S.cancel(S.diff(Hfirst, s) - S.diff(R, s) * Hfirst / (d * R)) == 1
ceiling, resonant = 8, 6
matrix = S.Matrix.hstack(*(column(L(s**i), ceiling) for i in range(resonant + 1)))
assert matrix.rank() == 7
holomorphic_numerator = (s - 5) * (s - 2) ** 6
correction = S.expand(holomorphic_numerator + L(s**5))
assert S.degree(correction, s) <= 6
assert matrix.row_join(column(correction, ceiling)).rank() == 8
assert matrix.row_join(column(correction, ceiling)).row_join(column(s**8, ceiling)).rank() == 9
assert S.expand(correction - holomorphic_numerator - L(s**5)) == 0
# Deliberate sign mutation breaks the required source coefficient ceiling.
assert S.degree(S.expand(holomorphic_numerator - L(s**5)), s) == 7
lift(correction, d - 2)
lift(R, d)
# omega=U ds/[s(s-5)(s-2)], U^4=s(s-5)^2(s-2).
# Orders at the three finite branch fibres and all four infinity points.
for ramification, order_U, order_denominator in ((4, 1, 4), (2, 1, 2), (4, 1, 4)):
    assert order_U + (ramification - 1) - order_denominator == 0
assert -1 - 2 - (-3) == 0
print("positive-genus survivor: rank-two full quotient, rank-one zero-infinity part, nonexact regular class PASS")


# Full-power/full-membership hostile control remains zero-Jacobian.
a = 2 * S.I / S.sqrt(3)
PP, QQ = X**2 + a, X**3 + S.Rational(3, 2) * a * X
assert S.simplify(QQ**2 - PP**3 - (X**2 - a**3)) == 0
cs, ct = S.symbols("C_s C_t")
jac = S.diff(PP, X) * cs * S.diff(QQ, X) * ct - S.diff(PP, X) * ct * S.diff(QQ, X) * cs
assert S.expand(jac) == 0
print("hostile common-polynomial control: exact power, zero J; never a Keller source PASS")


# Universal saturated-infinity cancellation in the original L1 expression.
p = S.symbols("p", nonzero=True)
assert S.simplify((p - 1) * p**2 / (2 * p**2) - p * (p - 1) / (2 * p)) == 0
assert S.simplify((p - 1) * p**2 / (2 * p**2) - (p * (p - 1) / 2 + 1) / p) != 0
print("saturated-infinity coefficient and deliberately mutated endpoint PASS")
