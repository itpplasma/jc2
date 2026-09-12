#!/usr/bin/env python3
"""Exact moving-D diagnostic; not an original-plane Keller certificate."""
import sympy as sp

P, Q = 3, 5
T = sp.symbols("t")
D1, D0 = sp.symbols("d1 d0")
U1, U0, V1, V0 = sp.symbols("u1 u0 v1 v0")
A1, A2, A4, A5, AM1, AM2 = sp.symbols("a1 a2 a4 a5 am1 am2")
D = T**2 + D1*T + D0
C1, C0 = U1*T + U0, V1*T + V0
A = sp.expand(D**3 + C1*D + C0)


def generalized_binomial(r: int, n: int) -> sp.Expr:
    value = sp.Integer(1)
    for i in range(n):
        value *= (sp.Rational(r, P) - i) / sp.Integer(i + 1)
    return sp.factor(value)


def digit_multinomial(i: int, j: int) -> sp.Expr:
    return sp.factorial(i+j) / (sp.factorial(i)*sp.factorial(j))


def compile_raw_blocks(low: int, high: int):
    """Compile all raw D-blocks in the requested finite interval."""
    constants = {-2: AM2, -1: AM1, 1: A1, 2: A2, 4: A4, 5: A5}
    blocks = {k: sp.Integer(0) for k in range(low, high+1)}
    for r, coefficient in constants.items():
        for i in range(high+Q+1):
            for j in range(high+Q+1):
                k = 2*i + 3*j - r
                if low <= k <= high:
                    blocks[k] += (coefficient * generalized_binomial(r, i+j)
                                  * digit_multinomial(i, j) * C1**i * C0**j)
    return {k: sp.expand(value) for k, value in blocks.items()}


def canonicalize(raw, high: int):
    """Carry negative-power blocks; keep the COMPLETE polynomial part."""
    work = {k: sp.expand(value) for k, value in raw.items()}
    canonical = {}
    for k in range(high, 0, -1):
        quotient, remainder = sp.div(work[k], D, T, domain="EX")
        canonical[k] = sp.expand(remainder)
        # The k=1 quotient also belongs to the polynomial part.
        work[k-1] = sp.expand(work[k-1] + quotient)
    polynomial_part = sum(value*D**(-k) for k, value in work.items() if k <= 0)
    return canonical, sp.expand(polynomial_part)


def coefficient_pair(expression: sp.Expr) -> sp.Matrix:
    poly = sp.Poly(sp.expand(expression), T)
    assert poly.degree() < 2
    return sp.Matrix([poly.coeff_monomial(T), poly.coeff_monomial(1)])


def directional(expr, vector, variables):
    """Apply a constant directional derivative before specializing the state."""
    return sum(vector[i] * sp.diff(expr, variables[i])
               for i in range(len(variables)))


def main() -> None:
    raw = compile_raw_blocks(-Q, 5)
    canonical, polynomial_part = canonicalize(raw, 5)
    witness = {
        D1: 0, D0: 0, U1: 0, U0: 1, V1: 1, V0: -1,
        A1: sp.Rational(17,9), A2: 1, A4: 1, A5: 1,
        AM1: -sp.Rational(19,81), AM2: sp.Rational(46,81),
    }
    assert sp.expand(canonical[1].subs(witness)) == 0
    assert sp.expand(canonical[2].subs(witness)) == 0
    assert sp.expand(canonical[3].subs(witness)) == -sp.Rational(5,81)*T
    variables = [U1, U0, V1, V0, D1, D0]
    rows = sp.Matrix.vstack(*(coefficient_pair(canonical[k]) for k in (1,2,3)))
    jac = rows.jacobian(variables).subs(witness)
    zero_jac = jac[:4, :]
    assert zero_jac[:, :4].rank() == 4
    assert zero_jac[:, 4:].rank() == 2
    assert zero_jac.rank() == 4
    depressed_variables = [U1, U0, V1, V0, D0]
    depressed_rows = rows[:5, :]
    depressed_jacobian = depressed_rows.jacobian(depressed_variables).subs(witness)
    assert depressed_jacobian.det() == sp.Rational(28154, 1594323)
    h1 = sp.Matrix([0, 0, 0, sp.Rational(1,2), 1, 0])
    h2 = sp.Matrix([-sp.Rational(4107,2363), sp.Rational(2775,4726),
                    -sp.Rational(1875,9452), -sp.Rational(555,2363), 0, 1])
    assert zero_jac*h1 == sp.zeros(4,1)
    assert zero_jac*h2 == sp.zeros(4,1)
    assert h1[4] != 0  # h1 changes the forbidden t-coefficient of D.
    scalar_change = jac[4:, :]*h2
    assert scalar_change == sp.Matrix([sp.Rational(14077,85068), 0])
    a0 = sp.expand(A.subs(witness))
    b0 = sp.expand(polynomial_part.subs(witness))
    da = sp.expand(sum(sp.diff(A,v).subs(witness)*h for v,h in zip(variables,h2)))
    db = sp.expand(sum(sp.diff(polynomial_part,v).subs(witness)*h
                       for v,h in zip(variables,h2)))
    bracket = sp.expand(da*sp.diff(b0,T) - sp.diff(a0,T)*db)
    # The former degree-seven result dropped positive D-powers and k=1 carry.
    assert sp.Poly(b0,T).degree() == 2*Q
    assert bracket == sp.Rational(14077,14178) == 2*P*scalar_change[0]
    # Independent Laurent projection, without the D-adic compiler.
    z = sp.symbols("z")
    a_unit = sp.expand(z**6*a0.subs(T,1/z))
    da_unit = sp.expand(z**6*da.subs(T,1/z))
    series, delta_series = sp.Integer(0), sp.Integer(0)
    for r, coeff in {-2:AM2,-1:AM1,1:A1,2:A2,4:A4,5:A5}.items():
        power = sp.Rational(r,P)
        prefactor = witness[coeff]*z**(-2*r)
        series += prefactor*a_unit**power
        delta_series += prefactor*power*a_unit**(power-1)*da_unit
    independent_b = sp.series(series,z,0,1).removeO().subs(z,1/T)
    independent_db = sp.series(delta_series,z,0,1).removeO().subs(z,1/T)
    assert sp.expand(independent_b-b0) == 0
    assert sp.expand(independent_db-db) == 0

    # A source-compatible beta=2, alpha=1 Laurent coefficient u_2(sigma)
    # can only have sigma-exponents -2, 0, and 2.  Compute the corresponding
    # annihilator directly from the depressed carrier equations, to third
    # order, rather than importing a precomputed derivative value.
    carrier_equations = [rows[i] for i in range(5)]
    carrier_jacobian = depressed_jacobian
    first_state = carrier_jacobian.LUsolve(sp.Matrix([0, 0, 0, 0, 1]))
    second_source = sp.Matrix([
        directional(directional(eq, first_state, depressed_variables),
                    first_state, depressed_variables).subs(witness)
        for eq in carrier_equations
    ])
    second_state = carrier_jacobian.LUsolve(-second_source / 2)
    third_source = sp.Matrix([
        (
            directional(directional(eq, first_state, depressed_variables),
                        second_state, depressed_variables)
            + directional(
                directional(directional(eq, first_state, depressed_variables),
                            first_state, depressed_variables),
                first_state, depressed_variables
            ) / 6
        ).subs(witness)
        for eq in carrier_equations
    ])
    third_state = carrier_jacobian.LUsolve(-third_source)
    u2 = sp.Poly(A.subs(D1, 0), T).coeff_monomial(T**4)
    h = sp.symbols("h")
    u2_series = (
        u2.subs(witness)
        + directional(u2, first_state, depressed_variables).subs(witness) * h
        + directional(directional(u2, first_state, depressed_variables),
                      first_state, depressed_variables).subs(witness) * h**2 / 2
        + directional(u2, second_state, depressed_variables).subs(witness) * h**2
        + (
            (
                directional(u2, third_state, depressed_variables)
                + directional(
                    directional(u2, first_state, depressed_variables),
                    second_state, depressed_variables
                )
                + directional(
                    directional(directional(u2, first_state, depressed_variables),
                                first_state, depressed_variables),
                    first_state, depressed_variables
                ) / 6
            ).subs(witness) * h**3
        )
    )
    sigma0 = -sp.Rational(5, 81)
    euler = lambda expression: sp.expand((sigma0 + h) * sp.diff(expression, h))
    support_annihilator = sp.expand(
        (euler(euler(euler(u2_series))) - 4 * euler(u2_series)).subs(h, 0)
    )
    assert support_annihilator == sp.Rational(
        122237656902332364182960,
        44774997671276071986717,
    )
    print("moving-D diagnostic: exact replay passed")
    print("zero-tail / fixed-D / moving-D ranks:", 4, 4, 2)
    print("depressed augmented determinant:", depressed_jacobian.det())
    print("scalar change along h2:", list(scalar_change))
    print("complete first bracket:", bracket)
    print("independent Laurent projection: base and tangent agree")
    print("finite-support annihilator:", support_annihilator)


if __name__ == "__main__":
    main()
