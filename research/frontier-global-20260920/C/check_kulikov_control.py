#!/usr/bin/env python3
"""Exact algebra and divisor-class controls for the Kulikov construction.

The source theorem supplies the affine, smooth, simply-connected surface and
the degree-three unramified map.  This script checks only the displayed
quadrics, their base point/Jacobian, the nodal tangent cone, and blowup-
intersection arithmetic.  It does not prove the imported geometric theorem.
"""

from itertools import product

import sympy as sp


x1, x2, x3 = sp.symbols("X1 X2 X3")
u, v = sp.symbols("u v")
X = (x1, x2, x3)
cross = x1 * x2 + x1 * x3 + x2 * x3
Q = [3 * xi**2 - cross for xi in X]
R = sum(
    xi**2 * xj
    for i, xi in enumerate(X)
    for j, xj in enumerate(X)
    if i != j
) - 6 * x1 * x2 * x3


def local_coordinates(poly: sp.Expr) -> sp.Expr:
    return sp.expand(poly.subs({x1: 1 + u, x2: 1 + v, x3: 1}))


def homogeneous_part(poly: sp.Expr, degree: int) -> sp.Expr:
    terms = sp.Poly(sp.expand(poly), u, v).terms()
    return sp.expand(sum(
        coefficient * u**exponents[0] * v**exponents[1]
        for exponents, coefficient in terms
        if sum(exponents) == degree
    ))


def base_point_and_node() -> tuple[sp.Matrix, sp.Expr, sp.Expr]:
    # The differences force X1^2=X2^2=X3^2 at a common zero.  The all-zero
    # case is not projective; normalizing X1=1 leaves only four sign cases.
    for i, j in ((0, 1), (0, 2), (1, 2)):
        assert sp.expand(Q[i] - Q[j] - 3 * (X[i] ** 2 - X[j] ** 2)) == 0
    normalized_solutions = []
    for s2, s3 in product((1, -1), repeat=2):
        values = {x1: 1, x2: s2, x3: s3}
        if all(q.subs(values) == 0 for q in Q):
            normalized_solutions.append((1, s2, s3))
    assert normalized_solutions == [(1, 1, 1)]

    local_Q = [local_coordinates(q) for q in Q]
    linear = sp.Matrix([
        [sp.diff(q, z).subs({u: 0, v: 0}) for z in (u, v)]
        for q in local_Q
    ])
    assert linear[:2, :].det() == 12
    assert linear.rank() == 2  # simple base point in the chart X3 = 1

    jacobian = sp.Matrix([[sp.diff(q, x) for x in X] for q in Q])
    determinant = sp.factor(jacobian.det())
    assert sp.expand(determinant + 36 * R) == 0
    point = {x1: 1, x2: 1, x3: 1}
    assert determinant.subs(point) == 0
    assert jacobian.subs(point).rank() == 2

    local_R = local_coordinates(R)
    assert local_R.subs({u: 0, v: 0}) == 0
    assert all(sp.diff(R, z).subs(point) == 0 for z in X)
    tangent = homogeneous_part(local_R, 2)
    assert tangent == 2 * (u**2 - u * v + v**2)
    # Distinct complex tangent lines: the quadratic discriminant is nonzero.
    assert sp.factor(sp.discriminant(tangent, u)) == -12 * v**2
    return jacobian, determinant, tangent


def global_singularity_control() -> None:
    partials = [sp.diff(R, z) for z in X]
    affine = [poly.subs({x3: 1}) for poly in [R, *partials]]
    affine_basis = sp.groebner(affine, x1, x2, order="lex")
    assert [poly.as_expr() for poly in affine_basis.polys] == [x1 - 1, x2 - 1]

    # At infinity, the x1=1 chart has no common zero; the x1=0 chart is
    # represented by (x2:x3)=(1:0), where dR/dX1 is already nonzero.
    infinity_x1 = [poly.subs({x1: 1, x3: 0}) for poly in [R, *partials]]
    assert sp.groebner(infinity_x1, x2, order="lex").polys[0].as_expr() == 1
    assert partials[0].subs({x1: 0, x2: 1, x3: 0}) == 1


def divisor_classes() -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    # H^2=1, H.E=0, E^2=-1 on X=Bl_P(P2).
    intersection = sp.diag(1, -1)
    H = sp.Matrix([1, 0])
    E = sp.Matrix([0, 1])
    L = 2 * H - E
    R_prime = 3 * H - 2 * E

    def dot(left: sp.Matrix, right: sp.Matrix) -> int:
        return int((left.T * intersection * right)[0])

    assert dot(L, L) == 3
    assert dot(R_prime, L) == 4
    assert dot(R_prime, R_prime) == 5
    C = L
    gram = sp.Matrix([
        [dot(R_prime, R_prime), dot(R_prime, C)],
        [dot(C, R_prime), dot(C, C)],
    ])
    assert gram == sp.Matrix([[5, 4], [4, 3]])
    assert gram.det() == -1
    # The two displayed classes are a Z-basis of H_2(X), not merely a
    # rational spanning set.
    assert abs(int(sp.Matrix.hstack(R_prime, C).det())) == 1
    return L, R_prime, gram


def euler_control(L: sp.Matrix, R_prime: sp.Matrix) -> int:
    intersection = sp.diag(1, -1)
    four_points = int((R_prime.T * intersection * L)[0])
    assert four_points == 4
    # R' is the smooth strict transform of the nodal cubic, and C is a
    # generic smooth conic.  The four transverse intersections are an explicit
    # genericity assumption, not proved by this arithmetic script.
    chi_X = 3 + 1  # P2 plus one blowup
    chi_R_prime = 2  # normalization of a cubic with one ordinary node
    chi_C = 2
    chi_union = chi_R_prime + chi_C - four_points
    chi_S = chi_X - chi_union
    assert chi_S == 4
    return chi_S


def branch_quartic_control() -> sp.Expr:
    """Parameterize R and verify its quartic branch image exactly."""
    t = sp.symbols("t")
    # A line v=t*u through the node has one residual intersection with R.
    residual_u = -2 * (1 - t + t**2) / (t * (1 + t))
    residual_v = sp.factor(t * residual_u)
    residual_x1 = sp.factor(1 + residual_u)
    residual_x2 = sp.factor(1 + residual_v)
    residual_values = {x1: residual_x1, x2: residual_x2, x3: 1}
    residual_Q = [sp.factor(q.subs(residual_values)) for q in Q]
    assert sp.factor(residual_Q[0] / residual_Q[2]) == (t - 1)**2 / t**2
    assert sp.factor(residual_Q[1] / residual_Q[2]) == (t - 1)**2

    # Clear the common projective scalar in the three target coordinates.
    parameterization = [(t - 1)**2, t**2 * (t - 1)**2, t**2]
    Y1, Y2, Y3 = sp.symbols("Y1 Y2 Y3")
    branch = sp.expand(
        (Y1 * Y3 + Y2 * Y3 - Y1 * Y2)**2
        - 4 * Y1 * Y2 * Y3**2
    )
    assert sp.Poly(branch, Y1, Y2, Y3).total_degree() == 4
    assert sp.factor(branch.subs(dict(zip((Y1, Y2, Y3), parameterization)))) == 0

    # Away from a finite exceptional set, t is recovered from the image, so
    # the parametrization is birational onto this quartic.
    a = (t - 1)**2 / t**2
    b = (t - 1)**2
    recovered_t = sp.factor((b + a - a * b) / (2 * a))
    assert recovered_t == t

    alpha, beta, gamma = sp.symbols("alpha beta gamma")
    pullback_line = sp.expand(
        alpha * parameterization[0]
        + beta * parameterization[1]
        + gamma * parameterization[2]
    )
    assert sp.Poly(pullback_line, t).degree() == 4
    witness = pullback_line.subs({alpha: 1, beta: 2, gamma: 3})
    assert sp.gcd(witness, sp.diff(witness, t)) == 1
    return branch


if __name__ == "__main__":
    jacobian, determinant, tangent = base_point_and_node()
    global_singularity_control()
    L, R_prime, gram = divisor_classes()
    chi_S = euler_control(L, R_prime)
    branch = branch_quartic_control()
    print("PASS: projective base locus is only P; P is simple; "
          "det(J) = -36 R; R has an ordinary node at P.")
    print(f"Blowup classes: L^2={int((L.T * sp.diag(1, -1) * L)[0])}, "
          f"R'.L={int((R_prime.T * sp.diag(1, -1) * L)[0])}, "
          f"R'^2={int((R_prime.T * sp.diag(1, -1) * R_prime)[0])}.")
    print(f"Gram matrix {gram.tolist()}, determinant {gram.det()}, "
          f"classes span H2(X) integrally; chi(S)={chi_S} under four-point "
          "transversality.")
    print("Branch control: the ramification parametrization has quartic "
          "image and a generic target line pulls back to degree four with "
          "a square-free witness.")
    print("Imported, not proved here: smooth affine simply-connected Kulikov "
          "surface and geometric-degree-three unramified/etale morphism; "
          "no Chau/Euler-restricted plane counterexample is claimed.")
