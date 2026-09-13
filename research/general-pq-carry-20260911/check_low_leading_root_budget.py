"""Independent exact controls for the frozen low-leading-root proof.

Predictions are frozen in section 5 of the companion proof. These controls
are not full-source examples with a positive low lambda and are not a finite
proof of the universal exclusion. Run directly with Python 3 and SymPy.
"""

from fractions import Fraction
import sympy as s

x, u, T, z, V, S, t, y, a, c, fibre = s.symbols(
    "x u T z V S t y a c fibre"
)


def equal(left, right=0):
    assert s.cancel(left-right) == 0, (left, right)


def jac(F, G, first, second):
    return s.diff(F, first)*s.diff(G, second)-s.diff(F, second)*s.diff(G, first)


def valuation(expr, parameter):
    numerator, denominator = s.fraction(s.cancel(expr))
    np, dp = s.Poly(numerator, parameter), s.Poly(denominator, parameter)
    return min(k[0] for k in np.monoms())-min(k[0] for k in dp.monoms())


def root_orders(poly, root_variable, base_variable):
    """Newton lower hull computed from the literal polynomial coefficients."""
    points = sorted((monomial[0], valuation(coefficient, base_variable))
                    for monomial, coefficient in s.Poly(poly, root_variable).terms())
    hull = []
    for point in points:
        while len(hull) >= 2:
            left, right = hull[-2:]
            cross = ((right[0]-left[0])*(point[1]-right[1])
                     -(right[1]-left[1])*(point[0]-right[0]))
            if cross > 0:
                break
            hull.pop()
        hull.append(point)
    values = []
    for left, right in zip(hull, hull[1:]):
        order = -Fraction(right[1]-left[1], right[0]-left[0])
        values.extend([order]*(right[0]-left[0]))
    return sorted(values)


def ordered_resultant(left, right, parameter):
    """Literal Sylvester determinant, preserving the declared argument order.

    This environment's SymPy resultant(2*x,x**5+1,x) returns -32, while
    the ordered Sylvester determinant and root product both give +32.
    No signed universal identity below relies on that implementation.
    """
    fp, gp = s.Poly(left, parameter), s.Poly(right, parameter)
    m, n = fp.degree(), gp.degree()
    fcoeff, gcoeff = fp.all_coeffs(), gp.all_coeffs()
    rows = []
    for shift in range(n):
        rows.append([0]*shift+fcoeff+[0]*(n-shift-1))
    for shift in range(m):
        rows.append([0]*shift+gcoeff+[0]*(m-shift-1))
    return s.factor(s.Matrix(rows).det())


# A genuine polynomial automorphism has the predicted complete logarithmic
# chart, monic one-root reduction, and an integral local characteristic.
for exponent in (2, 3, 5):
    P, Q = x**exponent+u, x
    equal(jac(P, Q, x, u), -1)
    At = P.subs(x, T/u)-fibre
    Bt = Q.subs(x, T/u)
    equal(jac(At, Bt, u, T), 1/u)
    normalized = s.cancel(u**exponent*At)
    assert s.Poly(normalized, T).LC() == 1
    equal(normalized.subs(u, 0), T**exponent)
    characteristic = s.resultant(P-fibre, V-Q, x)
    equal(characteristic, V**exponent+u-fibre)
    scaled = s.cancel(z**exponent*characteristic.subs(
        {fibre: z**(-exponent), V: V/z}, simultaneous=True))
    equal(scaled.subs(z, 0), V**exponent-1)
    equal(scaled.subs(u, 0).subs(z, 0), V**exponent-1)


# A slope-one survivor has two monic specialization roots, but fails the
# exact source Keller equation. The chart's Jacobian is NOT constant/u.
badP = u*x**2+x
badQ = badP**3+u*x+1
equal(jac(badP, badQ, x, u), badP)
assert root_orders(badP-fibre, x, u) == [Fraction(-1), Fraction(0)]
badA = s.cancel(badP.subs(x, T/u)-fibre)
badB = badQ.subs(x, T/u)
equal(s.cancel(u*badA).subs(u, 0), T*(T+1))
equal(jac(badA, badB, u, T), -T*(T+1)/u**2)
equal(-s.Poly(badP, x).nth(1)/(2*s.Poly(badP, x).LC()), -1/(2*u))


# Exact rational slope 3/2, with all roots and the full original pole
# budget retained. This is an initial-face power control, NOT a Keller pair.
face = x**2*(u**3*x**2-1)
Pface, Qface = face**2, face**3
equal(jac(Pface, Qface, x, u), 0)
orders = root_orders(Pface-fibre, x, u)
assert orders == [Fraction(-3, 2)]*4+[Fraction(0)]*4
assert -sum(orders) == 6
assert valuation(s.Poly(Pface, x).LC(), u) == 6
assert s.degree(Pface, x) == 8 and s.degree(Qface, x) == 12
assert Fraction(3, 2) <= 4*Fraction(6, 8)


# First faces at unequal maxima cannot commute. Their literal determinant
# has exactly the negative weight predicted in the proof.
mono = u**2*x**4
nonmono = u**3*x**6+u**2*x**5
defect = s.expand(jac(mono, nonmono, x, u))
assert defect != 0
weights = {monomial[1]-monomial[0]
           for monomial, coefficient in s.Poly(defect, x, u).terms()
           if coefficient != 0}
assert weights == {-5}


# Complete Jac=t controls: derivative common divisors can have arbitrary
# multiplicity. Direct resultants detect that full multiplicity.
for multiplicity in (1, 2, 4):
    f = S**(multiplicity+1)
    F = f+t
    G = t*S+S*f-s.integrate(f, S)
    equal(jac(F, G, S, t), -t)
    common = s.gcd(s.diff(F, S).subs(t, 0), s.diff(G, S).subs(t, 0))
    assert s.degree(common, S) == multiplicity
    gradient_resultant = s.resultant(s.diff(F, S), s.diff(G, S), S)
    assert valuation(gradient_resultant, t) == multiplicity

f = S**4+S
F, G = f+t, t*S+S*f-s.integrate(f, S)
common = s.gcd(s.diff(F, S).subs(t, 0), s.diff(G, S).subs(t, 0))
assert s.degree(common, S) == 3
assert s.gcd(common, s.diff(common, S)) == 1
assert valuation(s.resultant(s.diff(F, S), s.diff(G, S), S), t) == 3


# Generic-degree gradient reciprocity checked on two actual constant-
# Jacobian pairs. The second has an explicit rational source pole.
U, W = x*y**2, -1/y
rationalP, rationalQ = U**2+W, (U**2+W)**3+U
polynomialP = (x+y**2)**2+y
polynomialQ = polynomialP**3+x+y**2
for P, Q, rational in ((polynomialP, polynomialQ, False),
                       (rationalP, rationalQ, True)):
    kappa = s.cancel(jac(P, Q, x, y))
    assert not kappa.free_symbols and kappa != 0
    p, q = s.degree(P, x), s.degree(Q, x)
    A = s.Poly(P, x).LC()
    derivative_degree = s.degree(s.diff(P, y), x)
    R1 = ordered_resultant(s.diff(P, x), s.diff(Q, x), x)
    R2 = ordered_resultant(s.diff(P, x), s.diff(P, y), x)
    equal(R1*R2, (-kappa)**(p-1)*(p*A)**(q-1+derivative_degree))
    if rational:
        assert s.Poly(s.fraction(s.cancel(P))[1], y).degree() > 0
        assert derivative_degree == p


# Reconstruct the balanced scalar data, including its zero-multiplicity
# H root. This checks the concrete conclusion, not the text of the proof.
tau = -1/a**2
H = tau*y*(y**2-a**2)
C = y**3-s.Rational(3, 2)*a**2*y
equal(H, tau*C-y/2)
log_derivative_a = 3*y/(y**2-a**2)
equal(s.diff(H, y)-log_derivative_a*H, 1)
for point, lam in ((0, 0), (a, s.Rational(3, 2)), (-a, s.Rational(3, 2))):
    equal(1/s.diff(H, y).subs(y, point), 1-lam)
assert s.factor(s.discriminant(C, y)) != 0

print('PASS: exact logarithmic charts, monic normalization, and local characteristic specialization')
print('PASS: slope-one hostile control, rational slope 3/2, complete pole budget, and face misalignment')
print('PASS: full cusp multiplicities and exact generic-degree gradient reciprocity')
print('PASS: balanced squarefree scalar data with the zero-multiplicity root retained')
