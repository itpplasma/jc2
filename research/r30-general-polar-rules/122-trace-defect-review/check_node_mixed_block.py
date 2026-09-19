"""Bounded exact checks for the two-variable node residue calculation.

This is deliberately a finite Laurent-polynomial oracle.  It checks the
coefficient mechanism used in the proof, not the geometric source-to-node
bridge or the existence of a trace with a prescribed pole bound.
"""

from fractions import Fraction


Monomial = tuple[int, int]
Series = dict[Monomial, Fraction]


def clean(f: Series) -> Series:
    return {e: c for e, c in f.items() if c}


def add(f: Series, g: Series) -> Series:
    out = dict(f)
    for e, c in g.items():
        out[e] = out.get(e, Fraction(0)) + c
    return clean(out)


def scale(c: Fraction, f: Series) -> Series:
    return clean({e: c * a for e, a in f.items()})


def mul(f: Series, g: Series) -> Series:
    out: Series = {}
    for (i, j), a in f.items():
        for (k, ell), b in g.items():
            e = (i + k, j + ell)
            out[e] = out.get(e, Fraction(0)) + a * b
    return clean(out)


def truncate_nonnegative(f: Series, degree: int) -> Series:
    return {e: c for e, c in f.items() if min(e) >= 0 and sum(e) < degree}


def inverse_unit(j: Series, degree: int) -> Series:
    """Return (1+(j-1))^-1 through total degree < degree."""
    one = {(0, 0): Fraction(1)}
    q = add(j, scale(Fraction(-1), one))
    out = dict(one)
    power = dict(one)
    for r in range(1, degree):
        power = truncate_nonnegative(mul(power, q), degree)
        out = add(out, scale(Fraction((-1) ** r), power))
    return truncate_nonnegative(out, degree)


def coefficient(f: Series, e: Monomial) -> Fraction:
    return f.get(e, Fraction(0))


def deriv_u(f: Series) -> Series:
    return clean({(i - 1, j): i * c for (i, j), c in f.items() if i})


def deriv_v(f: Series) -> Series:
    return clean({(i, j - 1): j * c for (i, j), c in f.items() if j})


def assert_node_projector() -> None:
    # A nontrivial unit target Jacobian.  The inverse is only needed through
    # the finite jet degree K, exactly as in the packet's proof.
    j = {
        (0, 0): Fraction(1),
        (1, 0): Fraction(1),
        (0, 1): Fraction(2),
        (1, 1): Fraction(1),
    }
    M, N = 3, 2
    K = M + N + 1
    inv_j = inverse_unit(j, K)

    # A bounded Laurent trace tau = u^-M v^-N * t.  The positive tail is
    # enough to exercise the total-order error estimate.
    t = {
        (0, 0): Fraction(2),
        (1, 0): Fraction(3),
        (0, 1): Fraction(-1),
        (2, 1): Fraction(1),
    }
    tau = {(i - M, j0 - N): c for (i, j0), c in t.items()}

    for a in range(1, M + 1):
        for b in range(1, N + 1):
            target = {(a - 1, b - 1): Fraction(1)}
            # h is the polynomial K-jet of u^(a-1)v^(b-1)/J.
            h = truncate_nonnegative(mul(target, inv_j), K)
            residue = coefficient(mul(mul(h, tau), j), (-1, -1))
            expected = coefficient(tau, (-a, -b))
            assert residue == expected, (a, b, residue, expected)

    # A separate-branch pole has no mixed residue against any regular target
    # multiplier or regular unit.
    for tau_one_branch in (
        {(i, 0): Fraction(i + 1) for i in range(-M, 0)},
        {(0, j0): Fraction(j0 + 2) for j0 in range(-N, 0)},
    ):
        for a in range(1, M + 1):
            for b in range(1, N + 1):
                target = {(a - 1, b - 1): Fraction(1)}
                h = truncate_nonnegative(mul(target, inv_j), K)
                assert coefficient(mul(mul(h, tau_one_branch), j), (-1, -1)) == 0

    # Exact Laurent two-forms have zero (-1,-1) coefficient.  This checks
    # d(A du + B dv) = (partial_u B - partial_v A) du dv directly.
    A = {(-2, 1): Fraction(5), (0, -3): Fraction(7), (1, 1): Fraction(-2)}
    B = {(-1, 2): Fraction(3), (2, -2): Fraction(4), (1, 0): Fraction(6)}
    exact_two_form = add(deriv_u(B), scale(Fraction(-1), deriv_v(A)))
    assert coefficient(exact_two_form, (-1, -1)) == 0


def assert_t0_top_class() -> None:
    # In A[1/(UV)]/(A[1/U]+A[1/V]), the finite negative-negative block has
    # one class not hit by either derivative: U^-1 V^-1.
    for bound in range(1, 7):
        mixed = {(i, j) for i in range(-bound, 0) for j in range(-bound, 0)}
        derivative_image = {(i - 1, j) for i, j in mixed}
        derivative_image |= {(i, j - 1) for i, j in mixed}
        assert mixed - derivative_image == {(-1, -1)}


if __name__ == "__main__":
    assert_node_projector()
    assert_t0_top_class()
    print("PASS: bounded node projector, exact-residue, and T0 checks")
