#!/usr/bin/env python3
"""Exact SymPy replay of the two B2 subdiagonal hostile controls."""
import sympy as sp

X, Y, lam = sp.symbols("X Y lam")
beta = X**2 * Y**2 - X
x_ring, v_ring, w_ring = sp.symbols("x v w")
cases = [
    {
        "name": "d6_R3",
        "d": 6,
        "R": 3,
        "H": (X * Y**2) ** 3 + Y**5,
        "H_ring": (1 - v_ring) ** 3 + x_ring**5,
        "deg_J": 19,
    },
    {
        "name": "d9_R6",
        "d": 9,
        "R": 6,
        "H": beta**3 * Y**3 + Y**8,
        "H_ring": w_ring**3 * x_ring**3 + x_ring**8,
        "deg_J": 28,
    },
]

def jac(F, G):
    return sp.expand(sp.diff(F, X) * sp.diff(G, Y) -
                     sp.diff(F, Y) * sp.diff(G, X))

def verify_component_bracket(a, c, r, A, C, s):
    """Compare the B2 monomial formula with the original source Jacobian."""
    f, g = v_ring**r, v_ring**s
    first = x_ring**(a + A + 1) * w_ring**(c + C) * (
        (a - 2*c) * f * sp.diff(g, v_ring) +
        (2*C - A) * sp.diff(f, v_ring) * g
    )
    coefficient = a*C - c*A
    second = 0
    if coefficient:
        second = (coefficient * (2*v_ring - 1) *
                  x_ring**(a + A - 1) * w_ring**(c + C - 1) * f * g)
    b2_value = sp.expand(first + second).subs({
        x_ring: Y, v_ring: 1 - X*Y**2, w_ring: beta
    })
    source_f = Y**a * beta**c * (1 - X*Y**2)**r
    source_g = Y**A * beta**C * (1 - X*Y**2)**s
    assert sp.expand(b2_value - jac(source_f, source_g)) == 0

for exponents in [
    (1, 0, 0, 0, 0, 1), (0, 1, 0, 1, 0, 0),
    (3, 0, 1, 0, 1, 0), (0, 2, 0, 1, 0, 2),
    (2, 1, 1, 1, 2, 0), (1, 2, 0, 3, 0, 1),
    (0, 3, 2, 2, 1, 1), (2, 0, 0, 1, 1, 3),
]:
    verify_component_bracket(*exponents)

for case in cases:
    name, d, R, H = case["name"], case["d"], case["R"], case["H"]
    hpoly = sp.Poly(H, Y)
    assert hpoly.degree() == d
    rho = sp.factor(hpoly.coeff_monomial(Y**d))
    hsub = sp.factor(hpoly.coeff_monomial(Y ** (d - 1)))
    assert rho == X**R
    assert hsub == 1

    # The displayed B2 expression maps exactly to the source polynomial H.
    H_from_ring = sp.expand(case["H_ring"].subs({
        x_ring: Y,
        v_ring: 1 - X * Y**2,
        w_ring: beta,
    }))
    assert sp.expand(H_from_ring - H) == 0

    # Dependent zero-J pair and its nonzero subdiagonal ratios.
    P0, Q0 = H**2, H**3
    p, q = 2 * d, 3 * d
    U = sp.factor(sp.Poly(P0, Y).coeff_monomial(Y ** (p - 1)) /
                  sp.Poly(P0, Y).coeff_monomial(Y**p))
    V = sp.factor(sp.Poly(Q0, Y).coeff_monomial(Y ** (q - 1)) /
                  sp.Poly(Q0, Y).coeff_monomial(Y**q))
    assert sp.expand(jac(P0, Q0)) == 0
    assert U == 2 / X**R and V == 3 / X**R
    assert 3 * U - 2 * V == 0

    # Nonzero-kappa perturbation: top two Jacobian rows and J_0 survive,
    # but the exact Y^2 row refutes full constant Jacobian.
    P, Q = H**2 - lam * beta, H**3 + Y
    U_perturbed = sp.factor(
        sp.Poly(P, Y).coeff_monomial(Y ** (p - 1)) /
        sp.Poly(P, Y).coeff_monomial(Y**p)
    )
    V_perturbed = sp.factor(
        sp.Poly(Q, Y).coeff_monomial(Y ** (q - 1)) /
        sp.Poly(Q, Y).coeff_monomial(Y**q)
    )
    assert U_perturbed == U and V_perturbed == V
    J = sp.Poly(jac(P, Q), Y)
    assert J.degree() == case["deg_J"]
    assert J.degree() < p + q - 2
    assert sp.factor(J.coeff_monomial(1)) == lam
    assert sp.factor(J.coeff_monomial(Y**2)) == -2 * lam * X
    assert sp.factor(
        sp.expand(jac(P, Q) -
                  (2 * H * sp.diff(H, X)
                   - 3 * lam * H**2 * jac(beta, H)
                   - lam * sp.diff(beta, X)))
    ) == 0
    print(f"{name}: U={U}, V={V}; J0=lam, J2=-2*lam*X, "
          f"degY(J)={J.degree()} < p+q-2={p+q-2}; PASS")
print("8 B2 component brackets agree with direct source differentiation: PASS")
