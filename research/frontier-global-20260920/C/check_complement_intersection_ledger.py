#!/usr/bin/env python3
"""Exact linear-algebra oracle for C/09-complement-intersection-ledger.md.

The direct oracle computes a basis of V^perp and ranks the restricted form
there.  A second route computes the intersection map as a pullback along an
arbitrary surjection onto V^perp; extra kernel dimensions model H_2(W) classes
that vanish in H_2(X).  This is rational linear algebra, not a verifier of the
source-labelled C cover or of any Euler-characteristic adapter.
"""

from random import Random

import sympy as sp


def column_basis(S: sp.Matrix) -> sp.Matrix:
    """Return an exact basis matrix for the column span of S."""
    S = sp.Matrix(S)
    if S.cols == 0:
        return sp.zeros(S.rows, 0)
    cols = S.columnspace()
    return sp.Matrix.hstack(*cols) if cols else sp.zeros(S.rows, 0)


def orthogonal_basis(Q: sp.Matrix, S: sp.Matrix) -> tuple[sp.Matrix, sp.Matrix]:
    """Return basis matrices B for V and P for V^perp."""
    Q, S = sp.Matrix(Q), sp.Matrix(S)
    if Q.rows != Q.cols or S.rows != Q.rows:
        raise ValueError("incompatible form/subspace dimensions")
    if Q != Q.T or Q.det() == 0:
        raise ValueError("Q must be symmetric and nonsingular")
    B = column_basis(S)
    null = (B.T * Q).nullspace()
    P = sp.Matrix.hstack(*null) if null else sp.zeros(Q.rows, 0)
    assert B.T * Q * P == sp.zeros(B.cols, P.cols)
    return B, P


def direct_restriction_rank(Q: sp.Matrix, S: sp.Matrix) -> int:
    """Rank of Q restricted to V^perp, by an exact nullspace basis."""
    _, P = orthogonal_basis(Q, S)
    return int((P.T * Q * P).rank())


def pullback_rank(Q: sp.Matrix, S: sp.Matrix, extra_kernel: int = 2) -> int:
    """Rank after pulling Q|Vperp back along a chosen surjection.

    The map with matrix [P 0] is onto V^perp and has an arbitrary-sized
    additional kernel.  This mirrors b:H_2(W)->im(b)=V^perp in the proof.
    """
    if extra_kernel < 0:
        raise ValueError("extra_kernel must be nonnegative")
    _, P = orthogonal_basis(Q, S)
    H = P.row_join(sp.zeros(Q.rows, extra_kernel))
    return int((H.T * Q * H).rank())


def ledger_rank(Q: sp.Matrix, S: sp.Matrix) -> int:
    """The displayed RHS, with V^perp and V intersect V^perp computed exactly."""
    Q, S = sp.Matrix(Q), sp.Matrix(S)
    B, P = orthogonal_basis(Q, S)
    intersection_dim = B.cols + P.cols - B.row_join(P).rank()
    return Q.rows - B.cols - intersection_dim


def check_one(Q, S, *, extra_kernel=3) -> int:
    Q, S = sp.Matrix(Q), sp.Matrix(S)
    B, P = orthogonal_basis(Q, S)
    restricted = direct_restriction_rank(Q, S)
    pulled = pullback_rank(Q, S, extra_kernel=extra_kernel)
    rhs = ledger_rank(Q, S)

    # Independent dimension checks, including the degenerate restriction.
    intersection_dim = B.cols + P.cols - B.row_join(P).rank()
    gram_intersection_dim = B.cols - (B.T * Q * B).rank()
    assert intersection_dim == gram_intersection_dim
    assert restricted == pulled == rhs
    assert rhs == Q.rows - B.cols - intersection_dim
    return rhs


def random_full_rank(rng: Random, rows: int, cols: int) -> sp.Matrix:
    if cols == 0:
        return sp.zeros(rows, 0)
    while True:
        candidate = sp.Matrix([
            [rng.randint(-3, 3) for _ in range(cols)]
            for _ in range(rows)
        ])
        if candidate.rank() == cols:
            return candidate


def random_form(rng: Random, n: int) -> sp.Matrix:
    if n == 0:
        return sp.zeros(0, 0)
    while True:
        A = random_full_rank(rng, n, n)
        signs = [1 if rng.randrange(2) else -1 for _ in range(n)]
        Q = A.T * sp.diag(*signs) * A
        if Q.det() != 0:
            return Q


def explicit_controls() -> None:
    # S^4 / zero-form calibration: no global H_2 remains.
    assert check_one(sp.zeros(0, 0), sp.zeros(0, 0)) == 0

    # The essential degenerate/isotropic control: V = V^perp in a hyperbolic
    # plane.  Dropping the radical term would incorrectly return one.
    hyperbolic = sp.Matrix([[0, 1], [1, 0]])
    isotropic_line = sp.Matrix([[1], [0]])
    actual = check_one(hyperbolic, isotropic_line)
    assert actual == 0
    assert actual != 2 - 1  # the deliberately wrong "n - dim V" mutation

    # A nondegenerate line has a one-dimensional nonzero complement form.
    diagonal = sp.diag(1, -1)
    assert check_one(diagonal, sp.Matrix([[1], [0]])) == 1

    # A maximal isotropic plane in a four-dimensional split form remains
    # degenerate and has zero restricted rank.
    split4 = sp.diag(hyperbolic, hyperbolic)
    maximal_isotropic = sp.Matrix([
        [1, 0], [0, 0], [0, 1], [0, 0],
    ])
    assert check_one(split4, maximal_isotropic) == 0

    # A rational, non-integral form exercises exact fractions as well.
    rational_Q = sp.Matrix([[1, sp.Rational(1, 2)],
                            [sp.Rational(1, 2), 0]])
    assert check_one(rational_Q, isotropic_line) == 1

    # The represented subspace may be given with redundant generators; the
    # oracle first extracts its exact column space.
    redundant = sp.Matrix([[1, 2, 3], [0, 0, 0]])
    assert check_one(diagonal, redundant) == 1


def topological_calibrations() -> None:
    empty = sp.zeros(1, 0)

    # CP^2 and a +1 projective line: the complement is B^4.
    assert check_one(sp.Matrix([[1]]), sp.Matrix([[1]])) == 0

    # S^2 x S^2 and a square-zero factor: V is isotropic and the complement
    # is D^2 x S^2, whose intersection form has rank zero.
    H = sp.Matrix([[0, 1], [1, 0]])
    assert check_one(H, sp.Matrix([[1], [0]])) == 0

    # A ball calibration gives a punctured closed 4-manifold, so V=0 and the
    # full global form survives.  The label records the topology, not extra
    # input to the matrix oracle.
    assert check_one(sp.Matrix([[1]]), empty) == 1

    # Connected sum with S^1 x S^3 leaves the Q-intersection form unchanged;
    # these two controls have H_1(X;Q) != 0 and still obey the same identity.
    assert check_one(sp.Matrix([[1]]), empty) == 1
    assert check_one(sp.Matrix([[1]]), sp.Matrix([[1]])) == 0


def random_replay() -> int:
    cases = 0
    for seed in range(96):
        rng = Random(seed)
        n = 1 + seed % 8
        Q = random_form(rng, n)
        for k in range(n + 1):
            S = random_full_rank(rng, n, k)
            check_one(Q, S, extra_kernel=seed % 5)
            cases += 1
    return cases


if __name__ == "__main__":
    explicit_controls()
    topological_calibrations()
    cases = random_replay()
    print("PASS: exact complement rank identity, isotropic and nondegenerate "
          "subspaces, rational-form control, and topological calibrations.")
    print(f"Oracle replayed {cases} deterministic arbitrary-form/subspace cases;")
    print(f"SymPy {sp.__version__}; coefficients are exact Q.")
    print("Scope: rational linear algebra only; no Euler/C3 adapter, source "
          "cover claim, positivity theorem, or integral torsion conclusion.")
