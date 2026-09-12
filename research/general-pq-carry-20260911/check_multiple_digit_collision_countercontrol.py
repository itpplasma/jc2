#!/usr/bin/env python3
"""Exact replay of a multiple-digit raw-block collision control."""

import sympy as sp


t = sp.symbols("t")
p, q, beta = 4, 7, 2
D = t**2 + 1
C = {0: t, 1: t, 2: t}
columns = {
    -3: sp.Rational(-127879016319, 60608413696),
    -2: sp.Rational(-57808229653, 30304206848),
    -1: sp.Rational(-33224629969, 30304206848),
    1: sp.Rational(-8554702717, 1894012928),
    2: sp.Rational(-2079496307, 1894012928),
    3: sp.Rational(31919859, 29593952),
    5: sp.Rational(-211954263, 14796976),
    6: sp.Integer(1),
    7: sp.Integer(1),
}


def compile_raw(max_block: int):
    raw = {k: sp.Integer(0) for k in range(-q, max_block + 1)}
    for r, coefficient in columns.items():
        for i0 in range(max_block + 2):
            for i1 in range(max_block + 2):
                for i2 in range(max_block + 2):
                    total = i0 + i1 + i2
                    block = 4 * i0 + 3 * i1 + 2 * i2 - r
                    if -q <= block <= max_block:
                        generalized = sp.prod(
                            sp.Rational(r, p) - j for j in range(total)
                        ) / sp.factorial(total)
                        multinomial = sp.factorial(total) / (
                            sp.factorial(i0) * sp.factorial(i1) * sp.factorial(i2)
                        )
                        raw[block] += (
                            coefficient
                            * generalized
                            * multinomial
                            * C[0] ** i0
                            * C[1] ** i1
                            * C[2] ** i2
                        )
    return {k: sp.expand(value) for k, value in raw.items()}


def canonical_remainders(max_block: int):
    work = compile_raw(max_block)
    canonical = {}
    for block in range(max_block, 0, -1):
        quotient, remainder = sp.div(work[block], D, t, domain="QQ")
        canonical[block] = sp.expand(remainder)
        work[block - 1] = sp.expand(work[block - 1] + quotient)
    return canonical


def p3_canonical_remainders(max_block: int):
    """Independent p=3 all-active calibration with the same carry convention."""
    p3, q3 = 3, 5
    D3 = t**2 + 1
    C0 = C1 = t
    columns3 = {
        -2: -sp.Rational(5, 243),
        -1: sp.Rational(5, 9),
        1: sp.Integer(0),
        2: sp.Rational(5, 27),
        4: sp.Integer(0),
        5: sp.Integer(1),
    }
    raw = {k: sp.Integer(0) for k in range(-q3, max_block + 1)}
    for r, coefficient in columns3.items():
        for i in range(max_block + q3 + 3):
            for j in range(max_block + q3 + 3):
                block = 2 * i + 3 * j - r
                if -q3 <= block <= max_block:
                    total = i + j
                    generalized = sp.prod(
                        sp.Rational(r, p3) - ell for ell in range(total)
                    ) / sp.factorial(total)
                    multinomial = sp.factorial(total) / (
                        sp.factorial(i) * sp.factorial(j)
                    )
                    raw[block] += (
                        coefficient
                        * generalized
                        * multinomial
                        * C1**i
                        * C0**j
                    )
    work = {k: sp.expand(value) for k, value in raw.items()}
    canonical = {}
    for block in range(max_block, 0, -1):
        quotient, remainder = sp.div(work[block], D3, t, domain="QQ")
        canonical[block] = sp.expand(remainder)
        work[block - 1] = sp.expand(work[block - 1] + quotient)
    return canonical


def p3_source_basis(max_block: int, kappa_0=1, kappa_1=1):
    """Mode-wise canonical rows for a scalar source-compatible p=3 state."""
    p3, q3 = 3, 5
    t_source = t
    z_source = sp.symbols("z")
    D3 = t_source**2 + 1
    C0 = kappa_0 * z_source * t_source
    C1 = kappa_1 * z_source * t_source
    coefficient_symbols = [
        value for value in (kappa_0, kappa_1) if isinstance(value, sp.Symbol)
    ]
    division_domain = sp.QQ.frac_field(z_source, *coefficient_symbols)
    modes = (-2, -1, 1, 2, 4, 5)
    basis = {}
    for r in modes:
        raw = {k: sp.Integer(0) for k in range(-q3, max_block + 1)}
        for i in range(max_block + q3 + 3):
            for j in range(max_block + q3 + 3):
                block = 2 * i + 3 * j - r
                if -q3 <= block <= max_block:
                    total = i + j
                    generalized = sp.prod(
                        sp.Rational(r, p3) - ell for ell in range(total)
                    ) / sp.factorial(total)
                    multinomial = sp.factorial(total) / (
                        sp.factorial(i) * sp.factorial(j)
                    )
                    raw[block] += (
                        generalized
                        * multinomial
                        * C1**i
                        * C0**j
                    )
        work = {k: sp.expand(value) for k, value in raw.items()}
        canonical = {}
        for block in range(max_block, 0, -1):
            quotient, remainder = sp.div(
                work[block], D3, t_source, domain=division_domain
            )
            canonical[block] = sp.expand(remainder)
            work[block - 1] = sp.expand(work[block - 1] + quotient)
        basis[r] = canonical
    return basis


def p4_source_basis(max_block: int):
    """Mode-wise canonical rows for the source-compatible p=4 collision."""
    p4, q4 = 4, 7
    t_source = t
    z_source = sp.symbols("z")
    D4 = t_source**2 + 1
    C0 = C1 = C2 = z_source * t_source
    modes = (-3, -2, -1, 1, 2, 3, 5, 6, 7)
    basis = {}
    for r in modes:
        raw = {k: sp.Integer(0) for k in range(-q4, max_block + 1)}
        for i0 in range(max_block + q4 + 3):
            for i1 in range(max_block + q4 + 3):
                for i2 in range(max_block + q4 + 3):
                    block = 4 * i0 + 3 * i1 + 2 * i2 - r
                    if -q4 <= block <= max_block:
                        total = i0 + i1 + i2
                        generalized = sp.prod(
                            sp.Rational(r, p4) - ell
                            for ell in range(total)
                        ) / sp.factorial(total)
                        multinomial = sp.factorial(total) / (
                            sp.factorial(i0)
                            * sp.factorial(i1)
                            * sp.factorial(i2)
                        )
                        raw[block] += (
                            generalized
                            * multinomial
                            * C0**i0
                            * C1**i1
                            * C2**i2
                        )
        work = {k: sp.expand(value) for k, value in raw.items()}
        canonical = {}
        for block in range(max_block, 0, -1):
            quotient, remainder = sp.div(
                work[block], D4, t_source, domain="QQ[z]"
            )
            canonical[block] = sp.expand(remainder)
            work[block - 1] = sp.expand(work[block - 1] + quotient)
        basis[r] = canonical
    return basis


def main() -> None:
    canonical = canonical_remainders(7)
    assert [canonical[j] for j in range(1, 5)] == [0, 0, 0, t]

    # The stated cutoff is stable if the compiler is extended beyond the
    # four root blocks; this checks that no omitted higher raw block changes
    # the displayed canonical rows.
    extended = canonical_remainders(10)
    assert [extended[j] for j in range(1, 5)] == [0, 0, 0, t]

    assert [4 * i0 + 3 * i1 + 2 * i2 for i0, i1, i2 in (
        (0, 0, 3), (0, 2, 0), (1, 0, 1)
    )] == [6, 6, 6]
    assert len(columns) == 9
    assert all(value != 0 for value in C.values())

    p3_small = p3_canonical_remainders(8)
    p3_extended = p3_canonical_remainders(20)
    expected_p3 = [sp.Integer(0), sp.Integer(0), -sp.Rational(136, 2187) * t]
    assert [p3_small[j] for j in range(1, 4)] == expected_p3
    assert [p3_extended[j] for j in range(1, 4)] == expected_p3
    p3_A = sp.expand((t**2 + 1)**3 + t * (t**2 + 1) + t)
    assert sp.discriminant(p3_A, t) == -32911

    source_basis = p3_source_basis(12)
    source_extended = p3_source_basis(20)
    source_modes = (-2, -1, 1, 2, 4, 5)
    z_source = sp.symbols("z")
    source_rows = (
        (1, (0, 0)),
        (1, (0, 2)),
        (1, (0, 4)),
        (1, (1, 1)),
        (1, (1, 3)),
        (2, (0, 0)),
    )
    source_matrix = sp.Matrix([
        [
            sp.Poly(source_basis[r][block], t, z_source)
            .coeff_monomial(t**t_degree * z_source**z_degree)
            for r in source_modes
        ]
        for block, (t_degree, z_degree) in source_rows
    ])
    source_matrix_extended = sp.Matrix([
        [
            sp.Poly(source_extended[r][block], t, z_source)
            .coeff_monomial(t**t_degree * z_source**z_degree)
            for r in source_modes
        ]
        for block, (t_degree, z_degree) in source_rows
    ])
    assert source_matrix.det() == sp.Rational(20, 531441)
    assert source_matrix_extended == source_matrix

    # The entire scalar source-compatible digit family is closed, not just
    # the slice C0=C1=w.  Use complementary minors so the zero strata are
    # retained: the first minor is nonzero when kappa_1 != 0, the second when
    # kappa_0 != 0.
    kappa_0, kappa_1 = sp.symbols("kappa_0 kappa_1")
    scalar_basis = p3_source_basis(12, kappa_0, kappa_1)
    scalar_extended = p3_source_basis(20, kappa_0, kappa_1)

    def coefficient_matrix(basis, rows):
        return sp.Matrix([
            [
                sp.Poly(basis[r][block], t, z_source)
                .coeff_monomial(t**t_degree * z_source**z_degree)
                for r in source_modes
            ]
            for block, (t_degree, z_degree) in rows
        ])

    kappa_1_rows = (
        (1, (0, 0)),
        (1, (0, 2)),
        (1, (0, 4)),
        (1, (1, 1)),
        (1, (1, 3)),
        (2, (0, 0)),
    )
    kappa_0_rows = (
        (1, (0, 0)),
        (1, (0, 2)),
        (1, (1, 1)),
        (2, (0, 0)),
        (2, (0, 2)),
        (2, (1, 1)),
    )
    for rows, expected in (
        (kappa_1_rows, 20 * kappa_1**10 / 531441),
        (kappa_0_rows, 20 * kappa_0**6 / 729),
    ):
        matrix = coefficient_matrix(scalar_basis, rows)
        extended_matrix = coefficient_matrix(scalar_extended, rows)
        assert sp.factor(matrix.det() - expected) == 0
        assert extended_matrix == matrix

    # At the all-zero digit stratum only the two negative modes are seen by
    # R1,R2; in particular the normalized top mode remains unconstrained.
    zero_rows = (
        (1, (0, 0)),
        (1, (0, 2)),
        (1, (0, 4)),
        (1, (1, 1)),
        (1, (1, 3)),
        (2, (0, 0)),
        (2, (0, 2)),
        (2, (0, 4)),
        (2, (1, 1)),
        (2, (1, 3)),
    )
    zero_matrix = coefficient_matrix(
        p3_source_basis(12, 0, 0), zero_rows
    )
    assert zero_matrix.rank() == 2
    assert all(zero_matrix[:, index] == sp.zeros(len(zero_rows), 1)
               for index in (2, 3, 4, 5))

    # The source-compatible p=4 version of the nine-column collision is also
    # eliminated by the first three canonical blocks.
    p4_basis = p4_source_basis(12)
    p4_extended = p4_source_basis(16)
    p4_modes = (-3, -2, -1, 1, 2, 3, 5, 6, 7)
    p4_rows = (
        (1, (0, 0)),
        (1, (1, 1)),
        (1, (0, 2)),
        (1, (1, 3)),
        (1, (0, 4)),
        (1, (1, 5)),
        (2, (0, 0)),
        (2, (1, 1)),
        (3, (0, 0)),
    )
    p4_matrix = sp.Matrix([
        [
            sp.Poly(p4_basis[r][block], t, z_source)
            .coeff_monomial(t**t_degree * z_source**z_degree)
            for r in p4_modes
        ]
        for block, (t_degree, z_degree) in p4_rows
    ])
    p4_extended_matrix = sp.Matrix([
        [
            sp.Poly(p4_extended[r][block], t, z_source)
            .coeff_monomial(t**t_degree * z_source**z_degree)
            for r in p4_modes
        ]
        for block, (t_degree, z_degree) in p4_rows
    ])
    assert p4_matrix.shape == (9, 9)
    assert p4_matrix.det() == -sp.Rational(2835, 34359738368)
    assert p4_extended_matrix == p4_matrix

    print("multiple-digit collision countercontrol: exact replay passed")
    print("canonical rows: R1=R2=R3=0, R4=t")
    print("collision deficit weight: 6")
    print("stable root-block cutoff: K=(3,5,6,7)")
    print("p=3 all-active calibration: R1=R2=0, R3=-136*t/2187")
    print("p=3 polynomial discriminant: -32911")
    print("p=3 source-compatible minor: det=20/531441, R1=R2 forces all modes zero")
    print("p=3 scalar source family: complementary minors force all modes when (kappa_0,kappa_1)!=(0,0)")
    print("p=3 all-zero digit stratum: R1,R2 rank=2 and top mode retained")
    print("p=4 source-compatible collision: det=-2835/34359738368, R1=R2=R3 force all modes zero")


if __name__ == "__main__":
    main()
