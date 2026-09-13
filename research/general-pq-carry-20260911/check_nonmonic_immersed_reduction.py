"""Behavioral controls for the nonmonic immersed squarefree reduction.

Predictions were declared before this file was executed.  These are exact
controls, NOT a finite proof of the family theorem.  None is asserted to be
an actual polynomial Keller counterexample.  In particular the final
automorphism control has rational, not polynomial, original pullbacks.
Run: python check_nonmonic_immersed_reduction.py
"""

from collections import Counter
from fractions import Fraction
import sympy as s

x, y, a, S, T, u, w, r, v, c, b = s.symbols("x y a S T u w r v c b")


def equal(left, right=0):
    assert s.cancel(left - right) == 0, (left, right)


def jac(left, right, first, second):
    return s.diff(left, first)*s.diff(right, second) - s.diff(left, second)*s.diff(right, first)


def leading(expr, parameter):
    """Exact valuation and initial coefficient of a nonzero rational function."""
    num, den = s.fraction(s.cancel(expr))
    np, dp = s.Poly(num, parameter), s.Poly(den, parameter)
    ni, di = min(k[0] for k in np.monoms()), min(k[0] for k in dp.monoms())
    return ni - di, s.cancel(np.nth(ni)/dp.nth(di))


def finite_divisor(expr, parameter):
    num, den = s.fraction(s.cancel(expr))
    result = Counter(s.roots(num, parameter))
    result.subtract(s.roots(den, parameter))
    return {point: order for point, order in result.items() if order}


def kummer_reduce(expr, radicand):
    """Reduce a Laurent polynomial in a over C(y), modulo a**2=radicand."""
    result = 0
    for term in s.Add.make_args(s.expand(expr)):
        exponent = term.as_powers_dict().get(a, s.Integer(0))
        assert exponent.is_Integer
        coefficient = s.cancel(term/a**exponent)
        assert not coefficient.has(a)
        quotient, remainder = divmod(int(exponent), 2)
        result += coefficient*radicand**quotient*a**remainder
    return s.cancel(result)


# Nontrivial coefficient cover, including the original lambda=0 stratum.
B = (y + 5)*(y - 1)**5
H = (y - 4)*(y + 5)*(y - 1)/27
C = y**3 - s.Rational(15, 2)*y + 20
equal(H, C/27 - y/2)
equal(s.diff(H, y) - H*s.diff(B, y)/(2*B), 1)
root_jet = s.series(s.sqrt((1 + 5*w)*(1 - w)**5), w, 0, 4).removeO()
equal(root_jet, 1 - s.Rational(15, 2)*w**2 + 20*w**3)
assert s.discriminant(C, y) != 0

xi = 1/(y - 1)**2
P = B**2*(x - xi)**4 + (y - 1)**4*(x - xi)**2 + (y - 1)**2*(x - xi) + y
Q = B**3*(x - xi)**6 + (y - 1)**4*(x - xi)**2 + y
P, Q = s.cancel(P), s.cancel(Q)
s.Poly(P, x, y)  # Honest polynomial source controls, but NOT a Keller pair.
s.Poly(Q, x, y)
px = s.Poly(P, x)
equal(-px.nth(3)/(4*px.nth(4)), xi)
Z = H/a
Sy = a*(x - xi)
log_derivative_a = s.diff(B, y)/(2*B)
dy = lambda f: s.diff(f, y) + a*log_derivative_a*s.diff(f, a)
equal(s.diff(Sy, x)*dy(Z) - dy(Sy)*s.diff(Z, x), 1)
normalized = []
for original in (P, Q):
    coefficients = s.Poly(s.cancel(original.subs(x, xi + S/a)), S)
    rows = [kummer_reduce(coefficients.nth(j), B) for j in range(coefficients.degree() + 1)]
    normalized.append(rows)
    for j, coefficient in enumerate(rows):
        equal(coefficient.subs(a, -a), (-1)**j*coefficient)
        invariant = kummer_reduce(coefficient/Z**j, B)
        assert not invariant.has(a)
equal(normalized[0][4], 1)
equal(normalized[0][3])
equal(normalized[1][6], 1)
equal(normalized[1][5])
equal(Z.subs(a, -a), -Z)
assert s.cancel(jac(P, Q, x, y)).has(x)  # Do not mistake this control for Keller.

# Global logarithmic geometry: degree three with a ramified zero, and
# degree two with two simple zeros.  Both have the predicted simple zero
# of dy/H at infinity and ramification index two there.
z3 = (y - 4)**2*(y + 5)/(y - 1)**3
equal(s.diff(z3, y)/z3, 2/H)
assert finite_divisor(z3, y) == {s.Integer(4): 2, s.Integer(-5): 1, s.Integer(1): -3}
assert leading((z3 - 1).subs(y, 1/w), w)[0] == 2
assert leading((1/H).subs(y, 1/w)/w**2, w)[0] == 1
lambdas = {point: s.Rational(order, 2) for point, order in s.roots(B, y).items()}
for point in (4, -5, 1):
    lam = lambdas.get(point, 0)
    equal(1/s.diff(H, y).subs(y, point), 1 - lam)
assert lambdas.get(4, 0) == 0
H2 = 2*y*(y**2 - 1)
z2 = (y**2 - 1)/y**2
equal(s.diff(z2, y)/z2, 4/H2)
assert finite_divisor(z2, y) == {s.Integer(-1): 1, s.Integer(1): 1, s.Integer(0): -2}
assert leading((z2 - 1).subs(y, 1/w), w)[0] == 2

# The denominator H matters simultaneously with the index of z.  One
# translation has pole orders 2*e+1 at BOTH zeros, yet zero residues there.
translation_centroid = s.cancel(z3**(-2)/H)
equal(translation_centroid, s.diff(-z3**(-2)/4, y))
for point, index in ((4, 2), (-5, 1)):
    local = translation_centroid.subs(y, point + u)
    assert leading(local, u)[0] == -(2*index + 1)
    equal(s.residue(local, u, 0))

# Genuine original polynomial descendants with lambda(4)=0.  Ramification
# e=2 still collapses both x derivatives at an original affine point.
T_original = H*x
Pcollapse = s.cancel(T_original**2/z3)
Qcollapse = s.cancel(T_original**3/z3)
s.Poly(Pcollapse, x, y)
s.Poly(Qcollapse, x, y)
assert s.Poly(Pcollapse, x).LC().subs(y, 4) != 0
equal(s.diff(Pcollapse, x).subs({x: 0, y: 4}))
equal(s.diff(Qcollapse, x).subs({x: 0, y: 4}))
equal(jac(Pcollapse, Qcollapse, x, y).subs({x: 0, y: 4}))

# A strict majority on an honest polynomial source root multiset has an
# integer pole exponent.  The centroid shift removes its entire pole.
source_roots = [s.Integer(k) for k in range(1, 5)] + [u**(-4)]
source_poly = s.expand((u**4*x - 1)*s.prod(x - k for k in range(1, 5)))
source_x = s.Poly(source_poly, x)
centroid = s.cancel(-source_x.nth(4)/(5*source_x.nth(5)))
equal(centroid, sum(source_roots)/5)
assert sum(max(0, -leading(root, u)[0]) for root in source_roots) == 4 < 5
cluster = Counter(leading(u*(root - centroid), u) for root in source_roots)
assert cluster[(-3, -s.Rational(1, 5))] == 4 > s.Rational(5, 2)
equal(centroid - 1/(5*u**4), 2)

# Noninteger majority is NOT invariant under base Puiseux monodromy;
# exactly one half IS invariant and must not be ruled out by that argument.
fractional_majority = s.expand((T + 1/u)**3*(T - 1/u)**2)
fractional_tie = s.expand((T + 1/u)**3*(T - 1/u)**3)
assert s.expand(fractional_majority - fractional_majority.subs(u, -u)) != 0
equal(fractional_tie, (T**2 - u**(-2))**3)
equal(fractional_tie, fractional_tie.subs(u, -u))

# Full conjugated involution, original determinant, and inverse chart.
d = c/y**2 + b/y**4
R = x*y**3 - c*y - b/y
V = y**(-2)
equal(R.subs({x: -x + 2*d, y: -y}, simultaneous=True), R)
equal(V.subs(y, -y), V)
equal(jac(R, V, x, y), -2)
x_inverse = c*w**2 + r*w**3 + b*w**4
equal(R.subs({x: x_inverse, y: 1/w}, simultaneous=True), r)
equal(V.subs(y, 1/w), w**2)

# Nontrivial abstract automorphism verifies all four identities.  Its
# original pullback has poles: polynomial original descent is indispensable
# to the theorem's noninvertibility argument.
Pbar = r + v**2
Qbar = v + Pbar**2
Uout, Vout = s.symbols("Uout Vout")
inverse_v = Vout - Uout**2
inverse_r = Uout - inverse_v**2
equal(jac(Pbar, Qbar, r, v), 1)
equal(inverse_r.subs({Uout: Pbar, Vout: Qbar}, simultaneous=True), r)
equal(inverse_v.subs({Uout: Pbar, Vout: Qbar}, simultaneous=True), v)
equal(Pbar.subs({r: inverse_r, v: inverse_v}, simultaneous=True), Uout)
equal(Qbar.subs({r: inverse_r, v: inverse_v}, simultaneous=True), Vout)
Ppull = Pbar.subs({r: R, v: V}, simultaneous=True)
Qpull = Qbar.subs({r: R, v: V}, simultaneous=True)
equal(jac(Ppull, Qpull, x, y), -2)
assert s.Poly(s.fraction(s.cancel(Ppull))[1], y).degree() > 0

# The universal support slack is an exact identity in symbolic counts.
Acount, Kcount, Lcount, jcount = s.symbols("Acount Kcount Lcount jcount", integer=True, nonnegative=True)
icount = Acount + Kcount + Lcount
wdegree = 2*icount - jcount + Acount + 2*Kcount
equal(2*Acount + wdegree, 5*icount - Kcount - 3*Lcount - jcount)
# Independently expand actual monomials (no assumed support-generation
# formula) and check their surviving even, nonnegative powers.
checked_terms = 0
for i in range(11):
    expanded = s.Poly(s.expand(x_inverse**i), r, w)
    for j in range(31):
        for (r_degree, raw_w_degree), coefficient in expanded.terms():
            exponent = raw_w_degree - j
            if coefficient != 0 and exponent >= 0 and exponent % 2 == 0:
                assert 2*r_degree + exponent <= 5*i
                checked_terms += 1

print("PASS: Kummer normalization and characters; cubic pole geometry and zero-lambda collapse")
print("PASS: centroid denominator/residue control; integer majority and fractional tie discriminator")
print("PASS: conjugated quotient, original Jacobian, four inverse identities, and descent nonclaim")
print(f"PASS: universal symbolic support slack and {checked_terms} exact expanded support terms")


# Independent-review controls retained here without duplicating its other
# parity, determinant, or monomial checks. Newton slopes are computed from
# the literal original polynomial, not from the predicted root list.
def root_orders(poly, root_variable, base_variable, point):
    points = sorted(
        (power[0], leading(coefficient.subs(base_variable, point + u), u)[0])
        for power, coefficient in s.Poly(poly, root_variable).terms()
    )
    hull = []
    for point in points:
        while len(hull) >= 2:
            left, right = hull[-2:]
            cross = ((right[0] - left[0])*(point[1] - right[1])
                     - (right[1] - left[1])*(point[0] - right[0]))
            if cross > 0:
                break
            hull.pop()
        hull.append(point)
    values = []
    for left, right in zip(hull, hull[1:]):
        values.extend([-Fraction(right[1] - left[1], right[0] - left[0])]
                      * (right[0] - left[0]))
    return sorted(values)


# Local index two need not mean global degree two, even on the coefficient
# curve v0^3=1-w^2 with the faithful mu_3 action and K=C(v0^2).
v0 = s.symbols('v0')
assert s.gcd(1-v0**3, s.diff(1-v0**3, v0)) == 1
H4 = s.Rational(3, 4)*y*(y**2-1)
A4 = y**14*(y**2-1)**2
equal(s.diff(H4, y)-H4*s.diff(A4, y)/(6*A4), 1)
z4 = (y**2-1)**2/y**4
equal(s.diff(z4, y)/z4, 3/H4)
assert finite_divisor(z4, y) == {s.Integer(-1): 2, s.Integer(1): 2, s.Integer(0): -4}
assert leading((z4-1).subs(y, 1/w), w)[0] == 2


# A nonmonic original degree-six polynomial tests simultaneous removal
# at BOTH zeros. The two nonzero and fully zero centroid strata survive.
zvar, fibre_value = s.symbols('zvar fibre_value')
H6, zy = y*(y**2-1), (y**2-1)/y**2
A6, X6 = y**12*(y**2-1)**3, x-1/y**2
for b2, b1, expected in (
    (1, 3, [Fraction(-3)]+[Fraction(0)]*5),
    (0, 3, [Fraction(-2)]+[Fraction(-1, 5)]*5),
    (0, 0, [Fraction(-1, 2)]*6),
):
    shift = b2/zvar**2+b1/zvar
    centroid = 1/y**2+shift.subs(zvar, zy)/H6
    original = s.cancel(A6*X6**6-6*(b2*y**15+b1*y**13*(y**2-1))*X6**5)
    assert s.Poly(original, x, y).degree(x) == 6
    assert s.Poly(original, x, y).degree(y) == 18
    equal(-s.Poly(original, x).nth(5)/(6*A6), centroid)
    base_poly = (T+shift)**5*(T-5*shift)/zvar**3
    equal(base_poly.subs({T: H6*(x-centroid), zvar: zy}, simultaneous=True), original)
    for point in (-1, 1):
        equal(s.residue(centroid, y, point))
        valuations = root_orders(original-fibre_value, x, y, point)
        assert valuations == sorted(expected), (point, valuations)
        assert -sum(valuations) == 3 < 6
        equal(centroid-shift.subs(zvar, zy)/H6, 1/y**2)
    transported = original.subs({x: w**2+r*w**3, y: 1/w}, simultaneous=True)
    s.Poly(s.cancel(transported), r, w)


# The b/y^4 term is necessary even for honest original polynomial descent.
# This single-component control is not asserted to have a Keller mate.
quartic_centroid = 1/y**2+b/y**4
original = (y**2-1)*(y**4*x**2-2*(y**2+b)*x+1)
equal(-s.Poly(original, x).nth(1)/(2*s.Poly(original, x).LC()), quartic_centroid)
equal(original.subs({x: -x+2*quartic_centroid, y: -y}, simultaneous=True), original)
raw = s.cancel(original.subs({x: w**2+r*w**3, y: 1/w}, simultaneous=True))
assert s.expand(raw).coeff(w, 1) == -2*b*r
shifted = original.subs({x: w**2+r*w**3+b*w**4, y: 1/w}, simultaneous=True)
equal(shifted, (1-w**2)*(r**2-2*b-b**2*w**2))
print('PASS: local-index/global-degree separation, simultaneous nonmonic majority removal, and necessary quartic centroid')
