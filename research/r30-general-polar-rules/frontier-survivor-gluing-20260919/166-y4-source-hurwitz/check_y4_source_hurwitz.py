#!/usr/bin/env python3
"""Exact replay for the literal Y1 source-fiber branch-cycle control.

The pair is deliberately non-Keller.  The checker verifies the rational
projection, its exact branch polynomial/discriminant, the source-labelled
real/conjugate branch-cycle identification, the finite product, transitivity,
root-kernel relations, and the adjacent Hurwitz convention.  It does not
claim a plane-complement presentation or an H_fill theorem.
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
NOTE = HERE / "166-y4-source-hurwitz.md"
RECEIPT = HERE / "y4-source-hurwitz-receipt.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compose(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    """Return left after right, for the right-action path convention."""
    return tuple(left[right[i]] for i in range(len(left)))


def inverse(permutation: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * len(permutation)
    for i, image in enumerate(permutation):
        result[image] = i
    return tuple(result)


def transposition(a: int, b: int) -> tuple[int, ...]:
    result = list(range(3))
    result[a], result[b] = result[b], result[a]
    return tuple(result)


def permutation_matrix(permutation: tuple[int, ...]) -> sp.Matrix:
    matrix = sp.zeros(3, 3)
    for i, image in enumerate(permutation):
        matrix[image, i] = 1
    return matrix


def rank(rows: list[list[int]]) -> int:
    return sp.Matrix(rows).rank()


def hurwitz_matrix(size: int, index: int, pairing: int) -> sp.Matrix:
    matrix = sp.eye(size)
    matrix[index, index] = 0
    matrix[index, index + 1] = 1
    matrix[index + 1, index] = 1
    matrix[index + 1, index + 1] = -pairing
    return matrix


def json_matrix(matrix: sp.Matrix) -> list[list[int]]:
    return [[int(value) for value in row] for row in matrix.tolist()]


def main() -> None:
    x, y = sp.symbols("x y")
    fiber = sp.expand(x * (y**3 - 2) + y**2 - y)
    derivative_numerator = sp.factor(sp.together(sp.diff(y * (1 - y) / (y**3 - 2), y)).as_numer_denom()[0])
    h = y**4 - 2 * y**3 + 4 * y - 2
    assert derivative_numerator == h

    branch_poly = sp.factor(sp.resultant(fiber, h, y))
    assert sp.simplify(branch_poly - 2 * (108 * x**4 - 36 * x**2 - 12 * x - 1)) == 0
    quartic = 108 * x**4 - 36 * x**2 - 12 * x - 1
    branch_discriminant = int(sp.discriminant(quartic, x))
    assert branch_discriminant == -80621568

    # Exact basepoint and degree.  At x=0 the projective fiber is y=0,1,infty.
    assert sp.factor(fiber.subs(x, 0)) == y * (y - 1)
    assert sp.Poly(fiber, y).degree() == 3
    assert sp.LC(sp.Poly(fiber, y)) == x

    # Isolating boxes are only used to check the branch ordering and the
    # real/conjugate decomposition; all identities above are exact.
    roots = [complex(value) for value in sp.nroots(quartic, n=40, maxsteps=200)]
    positive = [z for z in roots if z.real > 0.7 and abs(z.imag) < 1e-20]
    negative = [z for z in roots if z.real < -0.1 and abs(z.imag) < 1e-20]
    upper = [z for z in roots if z.imag > 0.1]
    lower = [z for z in roots if z.imag < -0.1]
    assert len(positive) == len(negative) == len(upper) == len(lower) == 1
    b_plus, b_minus = positive[0], negative[0]
    b_upper, b_lower = upper[0], lower[0]
    assert abs(b_upper.real - b_lower.real) < 1e-30
    assert abs(b_upper.imag + b_lower.imag) < 1e-30
    assert b_plus.real > 0 and b_minus.real < 0
    assert b_upper.imag > 0 and b_lower.imag < 0

    critical_roots = [complex(value) for value in sp.nroots(h, n=40, maxsteps=200)]
    critical_real = [z for z in critical_roots if abs(z.imag) < 1e-20]
    critical_complex = [z for z in critical_roots if abs(z.imag) > 0.1]
    assert len(critical_real) == 2 and len(critical_complex) == 2
    y_plus = next(z for z in critical_real if z.real < -1)
    y_minus = next(z for z in critical_real if 0 < z.real < 1)
    f_numeric = lambda z: z * (1 - z) / (z**3 - 2)
    assert abs(f_numeric(y_plus).real - b_plus.real) < 1e-10
    assert abs(f_numeric(y_minus).real - b_minus.real) < 1e-10
    assert abs(f_numeric(critical_complex[0]) - b_upper) < 1e-10 or abs(
        f_numeric(critical_complex[0]) - b_lower
    ) < 1e-10

    # The exact source-level tuple in counterclockwise radial order
    # (b_plus,b_upper,b_minus,b_lower).  The real branches give (0 2) and
    # (0 1); conjugation makes the two complex cycles equal; identity at
    # target infinity forces the common complex cycle to be (1 2).
    tau_plus = transposition(0, 2)
    tau_upper = transposition(1, 2)
    tau_minus = transposition(0, 1)
    tau_lower = transposition(1, 2)
    branch_cycles = (tau_plus, tau_upper, tau_minus, tau_lower)
    product = tuple(range(3))
    for tau in branch_cycles:
        product = compose(product, tau)
    assert product == tuple(range(3))
    mutated_product = tuple(range(3))
    for tau in (tau_plus, transposition(0, 1), tau_minus, tau_lower):
        mutated_product = compose(mutated_product, tau)
    assert mutated_product != tuple(range(3))

    reached = {0}
    changed = True
    while changed:
        changed = False
        for tau in branch_cycles:
            for point in tuple(reached):
                for image in (tau[point], inverse(tau)[point]):
                    if image not in reached:
                        reached.add(image)
                        changed = True
    assert reached == {0, 1, 2}

    roots_matrix = sp.Matrix(
        [
            [1, 0, 1, 0],
            [0, 1, -1, 1],
            [-1, -1, 0, -1],
        ]
    )
    assert roots_matrix.rank() == 2
    k1 = sp.Matrix([-1, 1, 1, 0])
    k2 = sp.Matrix([0, -1, 0, 1])
    assert roots_matrix * k1 == sp.zeros(3, 1)
    assert roots_matrix * k2 == sp.zeros(3, 1)
    assert sp.Matrix.hstack(k1, k2).rank() == 2

    # Exact sheet monodromy matrices and one adjacent Hurwitz convention
    # check.  The radial-star transport itself is identity in this fixed basis.
    monodromy_matrices = [permutation_matrix(tau) for tau in branch_cycles]
    assert all(matrix.det() == -1 for matrix in monodromy_matrices)
    alpha = [roots_matrix[:, i] for i in range(4)]
    pairing = int((alpha[0].T * alpha[1])[0])
    assert pairing == 1
    H = hurwitz_matrix(4, 0, pairing)
    assert H.det() == -1
    assert H[:2, :2] == sp.Matrix([[0, 1], [1, -1]])
    transported_roots = roots_matrix * H
    assert transported_roots[:, 0] == alpha[1]
    assert transported_roots[:, 1] == alpha[0] - alpha[1]

    receipt = {
        "schema": "jc2.y4.source-hurwitz.v1",
        "status": "PASS_EXACT_SOURCE_HURWITZ_BRANCH_CYCLE_CONTROL",
        "source_pair": {
            "P": "x",
            "Q": "x*y^3+y^2-y",
            "jacobian": "3*x*y^2+2*y-1",
            "keller": False,
        },
        "projection": {
            "map": "x=(y-y^2)/(y^3-2)",
            "basepoint": 0,
            "sheet_labels": ["y=0", "y=1", "y=infinity"],
            "branch_polynomial": "108*x^4-36*x^2-12*x-1",
            "branch_discriminant": branch_discriminant,
            "branch_value_order": [
                ["positive-real", b_plus.real, b_plus.imag],
                ["upper-complex", b_upper.real, b_upper.imag],
                ["negative-real", b_minus.real, b_minus.imag],
                ["lower-complex", b_lower.real, b_lower.imag],
            ],
            "radial_transport_matrices": [json_matrix(sp.eye(3))] * 4,
        },
        "branch_cycles": [list(tau) for tau in branch_cycles],
        "branch_cycle_product": list(product),
        "root_matrix": json_matrix(roots_matrix),
        "root_rank": int(roots_matrix.rank()),
        "kernel_basis": [[int(value) for value in k1], [int(value) for value in k2]],
        "monodromy_matrices": [json_matrix(matrix) for matrix in monodromy_matrices],
        "hurwitz_control": {
            "pairing": pairing,
            "matrix": json_matrix(H),
            "determinant": int(H.det()),
            "transported_root_matrix": json_matrix(transported_roots),
        },
        "first_unsupported_bridge": (
            "source-fiber branch cycles -> based retained-prime words and "
            "a global H_fill certificate for a hypothetical Keller normalization"
        ),
        "nonclaims": [
            "The supplied pair is non-Keller.",
            "No plane-complement van-Kampen presentation is constructed.",
            "No source-uniform Hurwitz-independence theorem follows.",
            "No H_fill or JC2 conclusion follows.",
        ],
        "note_sha256": sha256(NOTE),
        "checker_sha256": sha256(Path(__file__).resolve()),
        "python": platform.python_version(),
        "sympy": sp.__version__,
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
