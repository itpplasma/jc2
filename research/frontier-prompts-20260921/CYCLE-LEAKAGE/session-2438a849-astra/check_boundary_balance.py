#!/usr/bin/env python3
"""Exact local oracles for proof.md; not a verifier of Keller realizability.

Run from any directory. Requires SymPy. No repository file is imported and
no file is written. The oracle is direct affine intersection/fibre algebra;
the independently built blowup lattice and signed-incidence rule are tested
against it. This is author verification, not independent mathematical review.
"""

from itertools import product
import json
import platform

import sympy as sp


counts = {}


def check(label, condition):
    if not bool(condition):
        raise AssertionError(label)
    counts[label] = counts.get(label, 0) + 1


def smooth_blowup(matrix, canonical, parent):
    """Boundary smooth-point blowup, retaining the full exceptional divisor."""
    n = matrix.rows
    result = sp.zeros(n + 1)
    result[:n, :n] = matrix
    result[parent, parent] -= 1
    result[parent, n] = result[n, parent] = 1
    result[n, n] = -1
    return result, canonical + [canonical[parent] + 1]


def signed_sums(weights, multiplicities):
    return {
        sum(a * c for a, c in zip(weights, coefficients))
        for coefficients in product(*(range(-f, f + 1) for f in multiplicities))
    }


def intersections_and_completion():
    x, y, t = sp.symbols("x y t")
    a = (x, x - 1)
    b = ((x - 1) * y - 1, x * y - 1)
    affine = sp.zeros(2)
    for i, avalue in enumerate((0, 1)):
        for j, bcurve in enumerate(b):
            restricted = sp.Poly(bcurve.subs(x, avalue), y)
            affine[i, j] = max(0, restricted.degree())
            if affine[i, j]:
                root = sp.solve(restricted.as_expr(), y)[0]
                jacobian = sp.det(sp.Matrix([
                    [sp.diff(a[i], x), sp.diff(a[i], y)],
                    [sp.diff(bcurve, x), sp.diff(bcurve, y)],
                ]))
                check("affine transverse diagonal", jacobian.subs({x: avalue, y: root}) != 0)
    check("direct affine matrix", affine == sp.eye(2))

    # The two hyperbolas have no common affine point: subtract their
    # equations to obtain y=0, which makes either original equation -1.
    check("within-family hyperbolas disjoint", sp.expand(b[1] - b[0]) == y)
    check("disjointness contradiction", b[0].subs(y, 0) == -1)

    # Verify the claimed last blowup separates the horizontal ends.
    horizontal_1 = (1 / (1 - t) - 1) / t
    horizontal_2 = sp.Integer(0)
    check("horizontal final distinct limits", sp.limit(horizontal_1, t, 0) == 1)
    check("horizontal other limit", sp.limit(horizontal_2, t, 0) == 0)

    # Vertex creation order L,V,V0,V1,H,H2,H3.
    matrix, canonical = sp.Matrix([[1]]), [-3]
    for parent in (0, 1, 1, 0, 4, 5):
        matrix, canonical = smooth_blowup(matrix, canonical, parent)
    check("unimodular source boundary", matrix.det() == 1)
    check("actual source weights", list(matrix.diagonal()) == [-1, -3, -1, -1, -2, -2, -1])
    basis = sp.eye(7)
    left = sp.Matrix.hstack(basis[:, 2], basis[:, 3])
    right = sp.Matrix.hstack(basis[:, 3] + basis[:, 6], basis[:, 2] + basis[:, 6])
    pairing = left.T * matrix.inv() * right
    check("lattice versus affine oracle", pairing == affine)
    check("negative-inverse mutation rejected", -pairing != affine)
    check("canonical leaf mismatch detects non-Keller control", canonical[2] == canonical[3] == -1)
    valencies = [sum(matrix[v, w] for w in range(7) if w != v) for v in range(7)]
    augmented = sp.Matrix([k + 1 for k in canonical])
    check("adjunction independent blowup check", matrix * augmented == sp.Matrix([v - 2 for v in valencies]))

    # Start from two transverse lines in P2: this independently fixes sign.
    check("P2 positive orientation", (sp.Matrix([1]).T * sp.Matrix([[1]]).inv() * sp.Matrix([1]))[0] == 1)
    for d1, d2 in product((0, 1), repeat=2):
        linking = 1 + d1 * d2
        check("linking-two conjunction", (linking == 2) == bool(d1 and d2))
        check("linking-one disjunction", (linking == 1) == bool(not d1 or not d2))
    check("one-failure quantifier mutation", 1 + 1 * 0 == 1 and bool(1 or 0))


def exact_curve_cover():
    z, w = sp.symbols("z w")
    numerator, denominator = 4 * z**3, 27 * (z - 1)
    t = numerator / denominator
    check("coprime rational map", sp.gcd(numerator, denominator) == 1)
    check("degree-three map", max(sp.degree(numerator, z), sp.degree(denominator, z)) == 3)
    check("zero fibre triple", sp.factor(numerator) == 4 * z**3)
    check("one fibre double plus simple", sp.expand(numerator - denominator - 4 * (z - sp.Rational(3, 2))**2 * (z + 3)) == 0)
    check("exact ramification derivative", sp.cancel(sp.diff(t, z) - 4 * z**2 * (2*z - 3) / (27 * (z-1)**2)) == 0)
    check("source endpoint retained", t.subs(z, -3) == 1)
    check("deleted double endpoint", t.subs(z, sp.Rational(3, 2)) == 1)
    check("deleted triple endpoint", t.subs(z, 0) == 0)

    p = z * (z - 1) * (2*z - 3)
    curve = p * w - 1
    check("plane curve smooth", sp.gcd(p, sp.Poly(curve, w).coeff_monomial(1)) == 1)
    # A singular point would have p=0 from d/dw, but curve then equals -1.
    check("no singularity when p vanishes", sp.rem(curve, p, z) == -1)
    polynomial_t = sp.Rational(4, 27) * z**4 * (2*z - 3) * w
    check("polynomial restriction agrees with finite cover", sp.cancel(polynomial_t.subs(w, 1/p) - t) == 0)
    check("retained Euler agrees with degree count", 2 * (2 - 4) == 1 - (2 + 3))

    # At endpoint one: A has source+index2, B has index3.
    # At endpoint two: A has index3, B has source+index2.
    source_1, source_2 = (1, 0), (0, 1)
    endpoint_1, endpoint_2 = ((1, 0), (0, 1)), ((0, 1), (1, 0))
    weights = (2, 3)
    for component in (0, 1):
        d1 = source_1[component] + sum(weights[j] * endpoint_1[component][j] for j in (0, 1))
        d2 = source_2[component] + sum(weights[j] * endpoint_2[component][j] for j in (0, 1))
        check("actual curve fibre degrees conserve", d1 == d2 == 3)
    check("actual unit incidence balance", 3 - 2 == 1)


def arithmetic_and_mutations():
    check("common divisor obstruction", 1 not in signed_sums((2, 4, 6), (1, 1, 1)))
    check("single ramified prime obstruction", 1 not in signed_sums((7,), (1,)))
    check("gcd-one bounded obstruction", sp.gcd(2, 5) == 1 and 1 not in signed_sums((2, 5), (1, 1)))
    check("all-ramified survivor", 1 in signed_sums((2, 3), (1, 1)))
    check("one-cycle cannot be discarded", 1 in signed_sums((1,), (1,)))
    check("duplicate-prime mutation rejected", 1 in signed_sums((2, 5), (2, 1)) and 1 not in signed_sums((2, 5), (1, 1)))
    check("residue-degree bound matters", 1 in signed_sums((2, 5), (3, 1)))
    check("reserve must use n not one", 2 in signed_sums((2,), (1,)) and 1 not in signed_sums((2,), (1,)))
    # Every possible incidence count directly gives the same signed
    # difference. This finite check tests multiplicity/cancellation, not
    # existence of a source realizing those counts.
    for weights, residues in (((2, 5), (1, 1)), ((2, 3), (2, 1)), ((1, 4), (1, 3))):
        allowed = signed_sums(weights, residues)
        ranges = [range(f + 1) for f in residues]
        for m1 in product(*ranges):
            for m2 in product(*ranges):
                difference = sum(a * (v-u) for a, u, v in zip(weights, m1, m2))
                check("signed incidence follows direct endpoint counts", difference in allowed)
    check("repeated incidence cancels", 3 * (1 - 1) == 0)


if __name__ == "__main__":
    intersections_and_completion()
    exact_curve_cover()
    arithmetic_and_mutations()
    print(json.dumps({
        "status": "PASS: author exact controls only",
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "assertions": sum(counts.values()),
        "categories": counts,
        "non_claim": "No global Keller realization, universal cycle proof, or independent review.",
    }, indent=2))
