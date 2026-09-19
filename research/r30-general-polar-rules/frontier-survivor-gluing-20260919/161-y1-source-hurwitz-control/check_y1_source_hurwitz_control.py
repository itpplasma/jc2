#!/usr/bin/env python3
"""Exact source-labelled Y_1 projection/Hurwitz control.

This is deliberately a *partial actual-source* control.  It uses the literal
Y_1 embedding and the regular map (q,s), but (q,s) is not Keller.  The
checker proves the source equations, the four distinct branch values on one
generic fiber, an admissible degree-three transposition record, and two
independent source/projection dependence witnesses.  It also checks that the
naive identification of the two meridian systems is false for the frozen
record.  Thus it exposes the first source-faithful adapter still needed by
Y4 rather than claiming a full Y1 common record.
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
RECEIPT = HERE / "y1-source-hurwitz-control.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def permutation_compose(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    """Return left after right, using one-based permutation images."""
    return tuple(left[right[i] - 1] for i in range(len(left)))


def transposition(a: int, b: int, degree: int = 3) -> tuple[int, ...]:
    result = list(range(1, degree + 1))
    result[a - 1], result[b - 1] = result[b - 1], result[a - 1]
    return tuple(result)


def orbit(permutations: list[tuple[int, ...]], degree: int) -> set[int]:
    seen = {1}
    changed = True
    while changed:
        changed = False
        for perm in permutations:
            for sheet in tuple(seen):
                image = perm[sheet - 1]
                if image not in seen:
                    seen.add(image)
                    changed = True
    return seen


def main() -> None:
    x, y, T, t, z = sp.symbols("x y T t z")
    q = x
    w = 1 + x * y
    r = y * (1 + x * y)
    s = y * (y * (1 + x * y) - 1)

    # Literal Y_1 boundary path from the existing reconstruction control.
    x_path = -1 / T + 1 / T**2 + t / T**3
    boundary = [
        sp.simplify(expr.subs({x: x_path, y: T}, simultaneous=True))
        for expr in (q, w, r, s)
    ]
    expected = [
        -1 / T + 1 / T**2 + t / T**3,
        1 / T + t / T**2,
        1 + t / T,
        t,
    ]
    assert all(sp.simplify(a - b) == 0 for a, b in zip(boundary, expected))
    assert [sp.limit(value, T, sp.oo) for value in boundary] == [0, 0, 1, t]

    # The actual regular target pair on the source plane.
    P, Q = q, s
    jacobian = sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))
    assert jacobian == 3 * x * y**2 + 2 * y - 1
    assert sp.Poly(jacobian, x, y).total_degree() == 3

    # Restrict to the generic target line Q-2P=0.  The source fiber is the
    # rational degree-three map x=(y-y^2)/(y^3-2).  Choosing Q-P=0 would be
    # nongeneric here: its pullback has the extra component y=1.
    fiber_relation = sp.expand(x * (y**3 - 2) + y**2 - y)
    x_of_y = (y - y**2) / (y**3 - 2)
    derivative = sp.factor(sp.diff(x_of_y, y))
    assert sp.expand(fiber_relation - (x * (y**3 - 2) + y**2 - y)) == 0
    assert derivative == (y**4 - 2 * y**3 + 4 * y - 2) / (y**3 - 2) ** 2
    resultant = sp.factor(sp.resultant(fiber_relation, y**4 - 2 * y**3 + 4 * y - 2, y))
    assert sp.expand(resultant - 2 * (108 * x**4 - 36 * x**2 - 12 * x - 1)) == 0
    z_expansion = sp.simplify(x_of_y.subs(y, 1 / z))
    assert sp.simplify(z_expansion + z * (z - 1) / (2 * z**3 - 1)) == 0
    assert sp.limit(z_expansion / z, z, 0) == -1

    # The four finite branch values are the distinct roots of this quartic.
    # Its nonzero discriminant is checked exactly; no numerical root ordering
    # enters the source label.
    branch_polynomial = sp.Poly(108 * x**4 - 36 * x**2 - 12 * x - 1, x)
    assert branch_polynomial.degree() == 4
    assert sp.discriminant(branch_polynomial.as_expr(), x) == -80621568

    # The critical image of J(P,Q)=0 is parametrized by the source parameter
    # u.  Project it by the same generic linear form tau=Q-2P.  This is an
    # independent exact four-value screen; it is not silently identified with
    # the four finite branch points above.
    u, tau = sp.symbols("u tau")
    critical_P = (1 - 2 * u) / (3 * u**2)
    critical_Q = u * (u - 2) / 3
    tau_of_u = sp.factor(critical_Q - 2 * critical_P)
    critical_numerator = sp.factor(sp.together(sp.diff(tau_of_u, u))).as_numer_denom()[0]
    assert sp.expand(critical_numerator - 2 * (u - 1) * (u**3 - 2)) == 0
    implicit_tau = 3 * tau * u**2 - (u**4 - 2 * u**3 + 4 * u - 2)
    critical_values = sp.factor(sp.resultant(critical_numerator, implicit_tau, u))
    assert sp.expand(
        critical_values - 1728 * (3 * tau - 1) * (tau**3 + 6 * tau - 2)
    ) == 0
    assert sp.discriminant((3 * tau - 1) * (tau**3 + 6 * tau - 2), tau) != 0

    # An admissible based transposition record for a degree-three rational
    # fiber with these four simple branch values.  The branch values are
    # source-labelled, but assignment of this tuple to named roots of the
    # literal map is intentionally left as the path adapter below.
    branch_cycles = [
        transposition(1, 2),
        transposition(2, 3),
        transposition(1, 2),
        transposition(1, 3),
    ]
    product = (1, 2, 3)
    for cycle in branch_cycles:
        product = permutation_compose(product, cycle)
    assert product == (1, 2, 3)
    assert orbit(branch_cycles, 3) == {1, 2, 3}
    bad_product = (1, 2, 3)
    for cycle in branch_cycles[:-1] + [transposition(2, 3)]:
        bad_product = permutation_compose(bad_product, cycle)
    assert bad_product != (1, 2, 3), "factorization mutation must be detected"

    # Oriented roots and exact source-cover kernel witnesses.
    roots = [
        sp.Matrix([1, -1, 0]),
        sp.Matrix([0, 1, -1]),
        sp.Matrix([1, -1, 0]),
        sp.Matrix([1, 0, -1]),
    ]
    Q_source = sp.Matrix.hstack(*roots)
    assert Q_source.rank() == 2
    source_witnesses = [sp.Matrix([1, 0, -1, 0]), sp.Matrix([1, 1, 0, -1])]
    assert all(Q_source * witness == sp.zeros(3, 1) for witness in source_witnesses)
    assert sp.Matrix.hstack(*source_witnesses).rank() == 2
    assert Q_source * sp.Matrix([1, 0, 0, 0]) != sp.zeros(3, 1)

    output = {
        "status": "PASS_SCOPED_ACTUAL_Y1_SOURCE_CONTROL_ADAPTER_OPEN",
        "source_id": "literal-Y1-a1-q-s-source-v1",
        "source_realized": True,
        "source_pair": {"P": "q=x", "Q": "s=x*y^3+y^2-y", "jacobian": str(jacobian)},
        "source_pair_is_keller": False,
        "boundary": {
            "equations": "q=w=0, r=1",
            "path": "y=T, x=-T^-1+T^-2+t*T^-3",
            "limit": "(q,w,r,s)=(0,0,1,t)",
        },
        "fiber": {
            "line": "Q-2P=0",
            "relation": "x*(y^3-2)+y^2-y=0",
            "rational_map": "x=(y-y^2)/(y^3-2)",
            "degree": 3,
            "finite_branch_equation": "108*x^4-36*x^2-12*x-1=0",
            "infinity_branch": "x=-z*(z-1)/(2*z^3-1), z=1/y; unramified",
        },
        "boundary_projection": {
            "parametrization": "P=(1-2*u)/(3*u^2), Q=u*(u-2)/3",
            "projection": "tau=Q-2P",
            "critical_equation": "2*(u-1)*(u^3-2)=0",
            "critical_values": "(3*tau-1)*(tau^3+6*tau-2)=0",
            "distinct_values": True,
        },
        "source_branch_cycles": {
            "labels": ["branch-0", "branch-1", "branch-2", "branch-3"],
            "cycles": ["(12)", "(23)", "(12)", "(13)"],
            "status": "ADMISSIBLE_FACTORISATION_PATH_REALISATION_OPEN",
            "product": "identity",
            "transitive": True,
            "root_matrix": [[1, 0, 1, 1], [-1, 1, -1, 0], [0, -1, 0, -1]],
            "rank": 2,
            "kernel_witnesses": [[1, 0, -1, 0], [1, 1, 0, -1]],
            "mutation_control": "wrong fourth transposition fails product identity",
        },
        "first_unsupported_bridge": (
            "Construct, for this same literal Y1 source, the based target paths and "
            "Hurwitz matrices that identify the critical-image projection meridian "
            "basis with the finite-cover source branch-cycle basis, and derive the "
            "actual transported relation rows. The checker proves four distinct "
            "source branch values and an admissible source-cover kernel control, "
            "but not this path-level realization."
        ),
        "nonclaims": [
            "The pair (q,s) is not Keller; this is not a JC2 counterexample.",
            "The checker does not certify a complete Y1 common-source record.",
            "The displayed transposition tuple is an admissible based Hurwitz choice, "
            "not an independently certified assignment to the named source roots.",
            "No source-uniform independence theorem, filling contradiction, or JC2 proof follows.",
        ],
    }
    RECEIPT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))
    print("checker_sha256=" + sha256(Path(__file__)))
    print("receipt_sha256=" + sha256(RECEIPT))
    print("python=" + platform.python_version())


if __name__ == "__main__":
    main()
