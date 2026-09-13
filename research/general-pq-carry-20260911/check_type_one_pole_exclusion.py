#!/usr/bin/env python3
"""Independent symbolic behavioral checks for the MC-1 author candidate.

No repository files are imported, changed, or inspected. The script only
prints results. It differentiates explicit polynomials/Laurent polynomials
and reconstructs inverse coefficients by substitution. These finite checks
are not the universal proof, which is written in candidate.md.
"""
import sympy as s

r, w, t, z, T, h, x, y = s.symbols("r w t z T h x y")
a, c, d0, AA, BB, CC, b, kap, lam, ee = s.symbols(
    "a c d0 A B C b kappa lambda e"
)
checks = []


def check(name, actual, expected=0):
    difference = s.cancel(s.expand(actual - expected))
    if difference != 0:
        raise AssertionError(f"FAIL: {name}: {difference}")
    checks.append(name)
    print(f"PASS: {name}", flush=True)


def jac(F, G, u, v):
    return s.diff(F, u) * s.diff(G, v) - s.diff(F, v) * s.diff(G, u)


def laurent_coefficient(F, variable, exponent):
    return s.expand(F).coeff(variable, exponent)


def inverse_at_infinity(poly, degree, last=3):
    """Return z=T+c0+c1/T+... by solving poly(z)=T**degree.

    Each coefficient is reconstructed from the original polynomial by
    substitution, without using the candidate's inverse-coefficient formula.
    """
    coeffs = []
    polynomial = s.Poly(poly, z)
    for k in range(last + 1):
        ck = s.Symbol(f"inverse_c{k}")
        normalized_z = 1 + sum(coeffs[j] * h ** (j + 1) for j in range(k))
        normalized_z += ck * h ** (k + 1)
        expr = 0
        for (i,), coefficient in polynomial.terms():
            if degree - i <= k + 1:
                expr += coefficient * h ** (degree - i) * s.series(
                    normalized_z ** i, h, 0, k + 2
                ).removeO()
        equation = s.expand(expr).coeff(h, k + 1)
        solutions = s.solve(equation, ck)
        if len(solutions) != 1:
            raise AssertionError(f"inverse recursion is not unique at {k}")
        coeffs.append(s.factor(solutions[0]))
    return coeffs


# Exact original source root with every retained coefficient symbolic.
D = x * y ** 3 - c * y + d0
R_source = D ** 2 + AA * x * y ** 2 + BB * x * y + CC * x + a * y + b
R_chart = (r + d0) ** 2 + AA * c + b + a / w
R_chart += (AA * r + BB * c) * w + (BB * r + CC * c) * w ** 2 + CC * r * w ** 3
check("full Type I root substitution, all coefficient strata retained",
      R_source.subs({x: c * w ** 2 + r * w ** 3, y: 1 / w}, simultaneous=True),
      R_chart)
source_x = c * t ** 4 + z * t ** 5
source_y = t ** -2
scaled_root = z ** 2 + a + 2 * d0 * z * t + (d0 ** 2 + AA * c + b) * t ** 2
scaled_root += AA * z * t ** 3 + BB * c * t ** 4 + BB * z * t ** 5
scaled_root += CC * c * t ** 6 + CC * z * t ** 7
check("moving-source full root identity",
      t ** 2 * R_source.subs({x: source_x, y: source_y}, simultaneous=True),
      scaled_root)
check("moving-source determinant", jac(source_x, source_y, t, z), 2 * t ** 2)
check("r,w rescaling determinant", jac(z / t, t ** 2, t, z), -2)

# Exact finite Laurent row oracle: differentiate the full pair first.
Frows = {j: r ** 2 + (j + 4) * r + j ** 2 + 1 for j in range(-3, 5)}
Grows = {k: r ** 3 + (k + 6) * r ** 2 - k * r + 2 for k in range(-4, 6)}
F = sum(value * w ** j for j, value in Frows.items())
G = sum(value * w ** k for k, value in Grows.items())
J = s.expand(jac(F, G, r, w))
for m in (-8, -2, -1, 0, 1, 4, 8):
    row = sum(k * s.diff(Fj, r) * Gk - j * Fj * s.diff(Gk, r)
              for j, Fj in Frows.items() for k, Gk in Grows.items() if j + k == m + 1)
    check(f"full differentiated Laurent row w^{m}", J.coeff(w, m), row)
check("w^-1 row is the derivative of the complete mixed sum", J.coeff(w, -1),
      -s.diff(sum(j * Fj * Grows.get(-j, 0) for j, Fj in Frows.items()), r))

# The normalized chain identity is tested on actual original polynomials.
P_original = x ** 3 * y ** 2 + x * y + y ** 2 + 3
Q_original = x ** 2 * y ** 4 + y + x ** 2
p_test, q_test = 3, 2
P_sub = P_original.subs({x: source_x, y: source_y}, simultaneous=True)
Q_sub = Q_original.subs({x: source_x, y: source_y}, simultaneous=True)
An = t ** p_test * P_sub
Bn = t ** q_test * Q_sub
weighted = t * jac(An, Bn, t, z) - p_test * An * s.diff(Bn, z) + q_test * s.diff(An, z) * Bn
rhs = 2 * t ** (p_test + q_test + 3) * jac(P_original, Q_original, x, y).subs(
    {x: source_x, y: source_y}, simultaneous=True)
check("normalized Jacobian identity on actual original polynomials", weighted, rhs)

# Reconstruct the resonance coefficient directly from complete initial polynomials.
for pp, qq in ((8, 12), (12, 18), (12, 20), (20, 28)):
    inverse = inverse_at_infinity((z ** 2 + a) ** (pp // 2), pp)
    Ztr = T + sum(inverse[k] * T ** (-k) for k in range(4))
    resonant_coefficient = s.expand(s.diff(Ztr, T)).coeff(T, -4)
    check(f"quadratic power inverse resonance p={pp},q={qq}",
          resonant_coefficient, 3 * a ** 2 / 8)
    LL = pp + qq + 3
    basis = t ** LL * T ** (qq - LL)
    check(f"Euler operator annihilates the resonant monomial p={pp},q={qq}",
          t * s.diff(basis, t) + T * s.diff(basis, T) - qq * basis)
    check(f"nonzero forcing coefficient p={pp},q={qq}",
          -s.Rational(2, pp) * kap * resonant_coefficient,
          -s.Rational(3, 4 * pp) * kap * a ** 2)

# Independent coefficient-coordinate reconstruction of the same residue.
u, v, ss = s.symbols("u v s4")
for pp in (4, 8):
    P_depressed = z ** pp + u * z ** (pp - 2) + v * z ** (pp - 3) + ss * z ** (pp - 4)
    inverse = inverse_at_infinity(P_depressed, pp)
    check(f"inverse cubic coefficient from actual depressed polynomial p={pp}",
          inverse[3], s.Rational(pp - 3, 2 * pp ** 2) * u ** 2 - ss / pp)
    check(f"polar inverse cubic coefficient p={pp}",
          inverse[3].subs({u: pp * a / (2 * w), ss: pp * (pp - 2) * a ** 2 / (8 * w ** 2)}),
          -a ** 2 / (8 * w ** 2))

# Required Jacobian-zero controls: the pole survives because kappa=0.
for extra_power in (8, 4):
    P_control = R_chart ** 6 + 1
    Q_control = R_chart ** 9 + R_chart ** extra_power
    # Differentiation uses the explicit all-parameter Laurent root.
    Jcontrol = s.factor(jac(P_control, Q_control, r, w))
    check(f"composition control R^6+1, R^9+R^{extra_power}", Jcontrol)

# Stronger local control: both requested rows and the scalar row allow a!=0
# if the remaining determinant rows are not imposed.
R_small = r ** 2 + a / w
P_low = R_small ** 4 + 1
Q_low = R_small ** 6 + R_small ** 5 - kap * r * w ** 6 / (4 * a ** 4)
J_low = s.expand(jac(P_low, Q_low, r, w))
check("nonzero scalar control leaves w^-1 row zero", J_low.coeff(w, -1))
check("nonzero scalar control leaves w^0 row zero", J_low.coeff(w, 0))
check("nonzero scalar control has prescribed w^1 row", J_low.coeff(w, 1), -kap)
check("first failed low-control row is exactly w^2", J_low.coeff(w, 2), -15 * kap * r ** 2 / a)
check("complete factored low-control determinant", J_low,
      -kap * w * (1 + r ** 2 * w / a) ** 3 * (1 + 12 * r ** 2 * w / a))
if s.cancel(J_low + kap * w) == 0:
    raise AssertionError("low-row control unexpectedly satisfies the complete determinant")
checks.append("low-row control fails a later determinant row, as required")
print("PASS: low-row control fails a later determinant row, as required", flush=True)

# Retain every source-root coefficient in the same low-row control.
J_full_low = jac(R_chart ** 4 + 1, -kap * r * w ** 6 / (4 * a ** 4), r, w)
J_full_low_series = s.series(J_full_low, w, 0, 2).removeO().expand()
check("all-parameter low-control w^-1 row", J_full_low_series.coeff(w, -1))
check("all-parameter low-control w^0 row", J_full_low_series.coeff(w, 0))
check("all-parameter low-control scalar row", J_full_low_series.coeff(w, 1), -kap)

# Exact polynomial cusp controls: the resonance must not falsely exclude them.
for pp in (2, 3, 4):
    F_cusp = r ** pp + lam * w
    G_cusp = r ** (pp + 1) + s.Rational(pp + 1, pp) * lam * r * w
    expected = -s.Rational(pp + 1, pp) * lam ** 2 * w
    check(f"regular cusp family complete determinant p={pp}",
          jac(F_cusp, G_cusp, r, w), expected)
    shifted_F = F_cusp.subs(r, r + ee / w)
    shifted_G = G_cusp.subs(r, r + ee / w)
    check(f"meromorphic translated cusp complete determinant p={pp}",
          jac(shifted_F, shifted_G, r, w), expected)
    check(f"meromorphic cusp violates half-degree pole bound p={pp}",
          s.expand(shifted_F).coeff(w, -pp), ee ** pp)

# Required genuine rational Keller control, with the exact failed premise shown.
P_rat = x ** 3 * y ** 6 - x ** 2 * y ** 3
Q_rat = 1 / (x * y ** 2)
check("required rational Keller control has J_xy=1", jac(P_rat, Q_rat, x, y), 1)
Q_rat_sub = s.cancel(Q_rat.subs({x: source_x, y: source_y}, simultaneous=True))
check("rational control transformed Q has a z-dependent denominator",
      Q_rat_sub, 1 / (c + z * t))
if s.denom(Q_rat_sub).as_poly(z).degree() <= 0:
    raise AssertionError("rational control polynomiality falsifier was lost")

# Required automorphism controls remain genuine Keller pairs.
for nn, kk in ((2, 2), (3, 2), (4, 3)):
    P_auto = x + y ** nn
    Q_auto = y + P_auto ** kk
    check(f"required automorphism control n={nn},k={kk}",
          jac(P_auto, Q_auto, x, y), 1)
    if s.Poly(P_auto, x).LC() == y ** (3 * s.degree(P_auto, x)):
        raise AssertionError("automorphism unexpectedly meets the pure Type I x edge")

# Type II is deliberately not excluded: its analogous leading resonance is zero.
H_II = (z ** 3 - 3 * c * z) ** 2 - 4 * c ** 3
inverse_II = inverse_at_infinity(H_II, 6)
check("Type II inverse cubic coefficient is zero", inverse_II[3])
check("Type II inverse linear coefficient retained", inverse_II[1], c)

print(f"PASS: {len(checks)} exact symbolic checks; 0 failures. SymPy {s.__version__}.")
print("Scope: behavioral checks only; universal proof and source transfer are in candidate.md.")
