#!/usr/bin/env python3
"""Exact SymPy diagnostic for moving-D compensation of digit-tail jets.

This is a finite coefficient-algebra calculation.  It is not a Keller-pair
certificate and does not certify any unrestricted JC2 statement.
"""

import sympy as sp


P = 3
Q = 5
T = sp.symbols("t")
D1, D0 = sp.symbols("d1 d0")
U1, U0, V1, V0 = sp.symbols("u1 u0 v1 v0")
A1, A2, A4, A5, AM1, AM2 = sp.symbols(
    "a1 a2 a4 a5 am1 am2"
)

D = T**2 + D1 * T + D0
C1 = U1 * T + U0
C0 = V1 * T + V0
A = sp.expand(D**3 + C1 * D + C0)


def generalized_binomial(r: int, n: int) -> sp.Expr:
    value = sp.Integer(1)
    top = sp.Rational(r, P)
    for i in range(n):
        value *= (top - i) / sp.Integer(i + 1)
    return sp.factor(value)


def digit_multinomial(i: int, j: int) -> sp.Expr:
    return sp.factorial(i + j) / (sp.factorial(i) * sp.factorial(j))


def compile_raw_blocks(low: int, high: int):
    """Compile all raw D-blocks in the requested finite index interval."""
    constants = {
        -2: AM2,
        -1: AM1,
        1: A1,
        2: A2,
        4: A4,
        5: A5,
    }
    blocks = {k: sp.Integer(0) for k in range(low, high + 1)}
    # For k<=5 and r>=-2, 3*j+2*i=k+r is at most ten, so this range is
    # deliberately finite and complete.
    for r, coefficient in constants.items():
        for i in range(high + Q + 1):
            for j in range(high + Q + 1):
                k = 2 * i + 3 * j - r
                if low <= k <= high:
                    blocks[k] += (
                        coefficient
                        * generalized_binomial(r, i + j)
                        * digit_multinomial(i, j)
                        * C1**i
                        * C0**j
                    )
    return {k: sp.expand(value) for k, value in blocks.items()}


def canonicalize(raw, high: int):
    """Carry raw positive blocks downward through monic D division."""
    work = {k: sp.expand(value) for k, value in raw.items()}
    canonical = {}
    for k in range(high, 0, -1):
        quotient, remainder = sp.div(work[k], D, T, domain="EX")
        canonical[k] = sp.expand(remainder)
        work[k - 1] = sp.expand(work[k - 1] + quotient)
    return canonical, sp.expand(work[0])


def complete_polynomial_part(raw, degree_zero_part):
    """Collect every nonnegative-D term of the finite Laurent expansion."""
    return sp.expand(
        degree_zero_part
        + sum(raw[k] * D ** (-k) for k in range(-Q, 0))
    )


def coefficient_pair(expression: sp.Expr) -> sp.Matrix:
    polynomial = sp.Poly(sp.expand(expression), T)
    assert polynomial.degree() < 2
    return sp.Matrix(
        [polynomial.coeff_monomial(T), polynomial.coeff_monomial(1)]
    )


def main() -> None:
    raw = compile_raw_blocks(-Q, 5)
    canonical, degree_zero_part = canonicalize(raw, 5)
    polynomial_part = complete_polynomial_part(raw, degree_zero_part)

    witness = {
        D1: 0,
        D0: 0,
        U1: 0,
        U0: 1,
        V1: 1,
        V0: -1,
        A1: sp.Rational(17, 9),
        A2: 1,
        A4: 1,
        A5: 1,
        AM1: sp.Rational(-19, 81),
        AM2: sp.Rational(46, 81),
    }

    assert sp.expand(canonical[1].subs(witness)) == 0
    assert sp.expand(canonical[2].subs(witness)) == 0
    assert sp.expand(canonical[3].subs(witness)) == -sp.Rational(5, 81) * T

    variables = [U1, U0, V1, V0, D1, D0]
    tail_rows = sp.Matrix.vstack(
        coefficient_pair(canonical[1]),
        coefficient_pair(canonical[2]),
        coefficient_pair(canonical[3]),
    )
    tail_jacobian = tail_rows.jacobian(variables).subs(witness)
    zero_tail_jacobian = tail_jacobian[:4, :]
    assert zero_tail_jacobian[:, :4].rank() == 4
    assert zero_tail_jacobian[:, 4:].rank() == 2
    assert zero_tail_jacobian.rank() == 4

    depressed_variables = [U1, U0, V1, V0, D0]
    depressed_rows = tail_rows[:5, :]
    depressed_jacobian = depressed_rows.jacobian(depressed_variables).subs(witness)
    assert depressed_jacobian.det() == sp.Rational(28154, 1594323)

    h1 = sp.Matrix([0, 0, 0, sp.Rational(1, 2), 1, 0])
    h2 = sp.Matrix(
        [
            sp.Rational(-4107, 2363),
            sp.Rational(2775, 4726),
            sp.Rational(-1875, 9452),
            sp.Rational(-555, 2363),
            0,
            1,
        ]
    )
    assert zero_tail_jacobian * h1 == sp.zeros(4, 1)
    assert zero_tail_jacobian * h2 == sp.zeros(4, 1)
    assert h1[4] != 0  # h1 changes the forbidden t-coefficient of D.

    scalar_change_h2 = tail_jacobian[4:, :] * h2
    assert scalar_change_h2 == sp.Matrix(
        [sp.Rational(14077, 85068), 0]
    )

    # Use the complete polynomial part.  The moving-D tangent that changes the
    # scalar carrier is not automatically a Keller tangent.
    A0 = sp.expand(A.subs(witness))
    B0 = sp.expand(polynomial_part.subs(witness))
    delta_a = sum(
        sp.diff(A, variable).subs(witness) * amount
        for variable, amount in zip(variables, h2)
    )
    delta_b = sum(
        sp.diff(polynomial_part, variable).subs(witness) * amount
        for variable, amount in zip(variables, h2)
    )
    first_bracket = sp.expand(
        delta_a * sp.diff(B0, T) - sp.diff(A0, T) * delta_b
    )
    assert first_bracket == sp.Rational(14077, 14178)

    print("moving-D digit compensation: exact diagnostic replay passed")
    print("zero-tail Jacobian rank:", zero_tail_jacobian.rank())
    print("fixed-D digit rank:", zero_tail_jacobian[:, :4].rank())
    print("moving-D rank:", zero_tail_jacobian[:, 4:].rank())
    print("depressed augmented determinant:", depressed_jacobian.det())
    print("scalar change along h2:", list(scalar_change_h2))
    print("h2 full first-bracket:", first_bracket)


if __name__ == "__main__":
    main()
