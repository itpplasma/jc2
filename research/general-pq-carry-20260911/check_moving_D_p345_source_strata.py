#!/usr/bin/env python3
"""Exact moving-D source-stratum rank controls for p=3,4,5.

This is finite coefficient-algebra evidence only.  It is not a Keller
certificate and does not impose either endpoint or plane-descent hypothesis.
"""

import sympy as sp


t, z = sp.symbols("t z")
QQZ = lambda expr: sp.Poly(expr, z, domain=sp.QQ)
TTZ = lambda expr: sp.Poly(expr, t, z, domain=sp.QQ)


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in compositions(total - first, length - 1):
            yield (first,) + tail


def divide_by_quadratic(poly, d):
    """Divide a QQ[t,z] polynomial by t^2+d(z), without expression swell."""
    if poly.is_zero:
        return TTZ(0), TTZ(0)
    coefficients = {}
    for (t_degree, z_degree), value in poly.as_dict().items():
        coefficients[t_degree] = (
            coefficients.get(t_degree, QQZ(0)) + QQZ(value * z**z_degree)
        )
    divisor_tail = QQZ(d)
    quotient = {}
    for t_degree in range(max(coefficients), 1, -1):
        coefficient = coefficients.get(t_degree, QQZ(0))
        if coefficient.is_zero:
            continue
        quotient[t_degree - 2] = (
            quotient.get(t_degree - 2, QQZ(0)) + coefficient
        )
        coefficients[t_degree - 2] = (
            coefficients.get(t_degree - 2, QQZ(0))
            - coefficient * divisor_tail
        )
    remainder = TTZ(0)
    for t_degree in (0, 1):
        remainder += TTZ(
            coefficients.get(t_degree, QQZ(0)).as_expr() * t**t_degree
        )
    quotient_poly = TTZ(0)
    for t_degree, coefficient in quotient.items():
        quotient_poly += TTZ(coefficient.as_expr() * t**t_degree)
    return quotient_poly, remainder


def modes_for(p):
    return tuple(range(-(p - 1), 0)) + tuple(range(1, p)) + tuple(
        range(p + 1, 2 * p)
    )


def canonical_basis(p, state, cutoff):
    """Compile all mode-wise canonical rows through the requested cutoff."""
    d_coefficients, a_coefficients, b_coefficients = state
    q = 2 * p - 1
    d = sum(value * z ** (2 * degree)
            for degree, value in enumerate(d_coefficients))
    digits = []
    for a_values, b_values in zip(a_coefficients, b_coefficients):
        a = sum(value * z ** (2 * degree)
                for degree, value in enumerate(a_values))
        b = sum(value * z ** (2 * degree)
                for degree, value in enumerate(b_values))
        digits.append(TTZ(z * t * a + b))

    basis = {}
    for mode in modes_for(p):
        raw = {k: TTZ(0) for k in range(-q, cutoff + 1)}
        for total in range(cutoff + q + 1):
            generalized = sp.prod(
                sp.Rational(mode, p) - ell for ell in range(total)
            ) / sp.factorial(total)
            if generalized == 0:
                continue
            for multiplicities in compositions(total, p - 1):
                block = sum(
                    (p - h) * multiplicities[h]
                    for h in range(p - 1)
                ) - mode
                if not -q <= block <= cutoff:
                    continue
                multinomial = sp.factorial(total)
                term = TTZ(1)
                for h, multiplicity in enumerate(multiplicities):
                    multinomial //= sp.factorial(multiplicity)
                    term *= digits[h] ** multiplicity
                raw[block] += generalized * multinomial * term

        work = raw.copy()
        canonical = {}
        for block in range(cutoff, 0, -1):
            quotient, remainder = divide_by_quadratic(work[block], d)
            canonical[block] = remainder
            work[block - 1] += quotient
        basis[mode] = canonical
    return basis


def coefficient_matrix(p, basis):
    """Return every t,z coefficient of R_1,...,R_(p-1) as a row."""
    modes = modes_for(p)
    rows = []
    for block in range(1, p):
        monomials = set()
        for mode in modes:
            monomials.update(basis[mode][block].monoms())
        for monomial in sorted(monomials):
            rows.append([
                basis[mode][block].coeff_monomial(monomial)
                for mode in modes
            ])
    return sp.Matrix(rows)


def state_for(p, layer):
    """One exact rational point in each retained source-digit stratum.

    The moving approximate root is d(x)=1+2x+3x^2.  The digit layer is the
    maximum x-degree allowed in this bounded probe; lower layers are obtained
    by deleting the leading coefficients, not by saturation.
    """
    d = (1, 2, 3)
    a, b = [], []
    for h in range(p - 1):
        if layer == "quadratic":
            a.append((h + 1, 2 * h + 3, 5 + h))
            b.append((2 * h + 1, h + 2, 3 + h))
        elif layer == "linear":
            a.append((h + 1, 2 * h + 3))
            b.append((2 * h + 1, h + 2))
        elif layer == "constant":
            a.append((h + 1,))
            b.append((0,))
        elif layer == "zero":
            a.append((0,))
            b.append((0,))
        else:
            raise ValueError(layer)
    return d, a, b


def p3_top_layer_identity():
    """Check the moving-D p=3 top-layer coefficient symbolically."""
    p, q, cutoff = 3, 5, 7
    d0, d1 = sp.symbols("d0 d1")
    a00, a01, a10, a11 = sp.symbols("a00 a01 a10 a11")
    mode_coefficients = sp.symbols("m0:6")
    D = t**2 + d0 + d1 * z**2
    digits = (
        z * t * (a00 + a01 * z**2),
        z * t * (a10 + a11 * z**2),
    )
    modes = modes_for(p)
    combined = 0
    for mode, mode_coefficient in zip(modes, mode_coefficients):
        raw = {k: sp.Integer(0) for k in range(-q, cutoff + 1)}
        for total in range(cutoff + q + 1):
            generalized = sp.prod(
                sp.Rational(mode, p) - ell for ell in range(total)
            ) / sp.factorial(total)
            if generalized == 0:
                continue
            for i, j in compositions(total, 2):
                block = 3 * i + 2 * j - mode
                if -q <= block <= cutoff:
                    raw[block] += (
                        generalized
                        * sp.factorial(total)
                        / (sp.factorial(i) * sp.factorial(j))
                        * digits[0] ** i
                        * digits[1] ** j
                    )
        work = {k: sp.expand(value) for k, value in raw.items()}
        canonical = {}
        for block in range(cutoff, 0, -1):
            quotient, remainder = sp.div(work[block], D, t, domain="EX")
            canonical[block] = sp.expand(remainder)
            work[block - 1] += quotient
        combined += mode_coefficient * canonical[1]
    top = sp.Poly(sp.expand(combined.subs(mode_coefficients[-1], 1)), t, z)
    actual = sp.factor(top.coeff_monomial(z**12))
    return actual == sp.Rational(5, 243) * a11**4


def main():
    assert p3_top_layer_identity()
    print("p=3 moving-D top layer: [z^12]R1 = 5*a11^4/243")
    print("p=3,4,5 moving-D source strata: exact rational rank replay")
    for p in (3, 4, 5):
        cutoff = 2 * p + 3
        for layer in ("quadratic", "linear", "constant", "zero"):
            basis = canonical_basis(p, state_for(p, layer), cutoff)
            matrix = coefficient_matrix(p, basis)
            extended = canonical_basis(p, state_for(p, layer), cutoff + 2)
            extended_matrix = coefficient_matrix(p, extended)
            rank = matrix.rank()
            extended_rank = extended_matrix.rank()
            expected = len(modes_for(p)) if layer != "zero" else p - 1
            assert rank == expected
            assert extended_rank == expected
            print(
                f"p={p} layer={layer}: shape={matrix.shape}, "
                f"rank={rank}; extended_shape={extended_matrix.shape}, "
                f"extended_rank={extended_rank}"
            )
    print("all-zero strata retained: rank=p-1 negative modes only")
    print("cutoff rank stability: K=2p+3 versus K+2")
    print("moving-D p=3,4,5 source-stratum replay: exact checks passed")


if __name__ == "__main__":
    main()
