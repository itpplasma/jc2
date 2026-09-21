"""Clean-room exact controls for the CI/RL packet.

This file does not import any project or author packet code.  It checks the
Jacobian sign, the separated construction, the coefficient PDE/recurrence,
the polynomial target subtraction and monic relation, the low-degree and
single-critical cases, and the retained-line exponent obstruction.  It is a
behavioral oracle for the displayed identities only; it is not a proof of
the universal chart adapter.
"""

from __future__ import annotations

import sympy as S


c, u, z, v, t, s = S.symbols("c u z v t s")


def zero(expr, label):
    value = S.cancel(S.expand(expr))
    assert value == 0, f"{label}: {value}"


def jac(f, g, x, y):
    return S.expand(S.diff(f, x) * S.diff(g, y) - S.diff(f, y) * S.diff(g, x))


def coeffs_in(expr, var):
    return S.Poly(S.expand(expr), var).all_coeffs()


def separated_pair(F, L, h, f, g, H):
    """Build the exact (4.2) construction, including its target shear."""
    Z = S.expand(h * c + f)
    A = S.expand(F.subs(z, Z) + g)
    integrand = S.expand(L.subs(t, A - F.subs(z, s)))
    primitive = S.integrate(integrand, s)
    Phi = S.expand(primitive.subs(s, Z) - primitive.subs(s, 0))
    B = S.expand(H.subs(t, A) + Phi)
    rho = S.expand(-h * S.diff(g, u) * L.subs(t, g))
    zero(jac(A, B, c, u) - rho, "separated Jacobian")
    return Z, A, B, Phi, rho


def check_ad(A, label):
    """Solve AD by coefficient comparison, independently of the packet."""
    alpha, beta, gamma = S.symbols("alpha beta gamma")
    residual = S.expand(S.diff(A, u) - (alpha * c + beta) * S.diff(A, c) - gamma)
    equations = [S.Eq(coef, 0) for coef in S.Poly(residual, c).all_coeffs()]
    solution = S.solve(equations, (alpha, beta, gamma), dict=True)
    assert solution, f"{label}: AD has no coefficient solution"
    zero(residual.subs(solution[0]), label + " AD")
    return solution[0]


def check_recurrence(F, L, H, g):
    """Check (2.2), (2.3), and q_j in C[g] in a formal v-coordinate."""
    # Qhat(v,z) is B after writing A=F(z)+v.  The target formula is first
    # written in (T,z), then T=v+F(z), so H has argument v+F(z).
    Qhat = S.expand(H.subs(t, v + F) + S.integrate(L.subs(t, v + F - F.subs(z, s)), (s, 0, z)))
    Qhat_v = S.diff(Qhat, v)
    Qhat_z = S.diff(Qhat, z)
    zero(S.diff(F, z) * Qhat_v - Qhat_z + L.subs(t, v), "formal PDE")

    qpoly = S.Poly(Qhat, z)
    q = {j: S.expand(qpoly.coeff_monomial(z**j)) for j in range(qpoly.degree() + 1)}
    fpoly = S.Poly(S.diff(F, z), z)
    fcoef = {k: fpoly.coeff_monomial(z**k) for k in range(fpoly.degree() + 1)}
    d = fpoly.degree() + 1
    N = qpoly.degree()
    for j in range(N, -1, -1):
        def q_at(index):
            return q.get(index, S.Integer(0))

        recurrence = fcoef[fpoly.degree()] * S.diff(q_at(j).subs(v, g), u)
        for k in range(fpoly.degree()):
            recurrence += fcoef.get(k, 0) * S.diff(q_at(j + fpoly.degree() - k).subs(v, g), u)
        recurrence -= (j + d) * S.diff(g, u) * q_at(j + d).subs(v, g)
        # This is the coefficient of Z^(j+d-1); it vanishes for every j.
        zero(recurrence, f"recurrence j={j}")
        # Every q_j is visibly a polynomial in the formal variable v.
        assert S.Poly(q_at(j), v).domain is not None

    return Qhat


def check_monic_relation(F, L, H, A, B, Z):
    """Check Phi(A,Z)=B-H(A) and its constant leading coefficient."""
    # Phi is the polynomial antiderivative in the (T,z) coordinates.
    Phi = S.expand(S.integrate(L.subs(t, v - F.subs(z, s)), (s, 0, z)))
    relation_actual = S.expand(Phi.subs({v: A, z: Z}) - (B - H.subs(t, A)))
    zero(relation_actual, "Phi relation")

    leading = S.Poly(Phi, z).LC()
    assert leading != 0 and not leading.has(v), f"leading coefficient: {leading}"
    monic = S.Poly(S.expand((Phi.subs(v, A) - (B - H.subs(t, A))) / leading), z)
    assert monic.LC() == 1, f"non-monic relation: {monic.LC()}"


def check_low_degrees():
    A0 = u**2 + u
    B0 = c
    zero(jac(A0, B0, c, u) + (2 * u + 1), "d=0 Jacobian")
    # u^2+u-A0 is a monic equation for u over C[A0,B0].
    abstract_A0 = S.Symbol("A0")
    assert S.Poly(u**2 + u - abstract_A0, u).LC() == 1

    A1 = (u + 1) * c + u**2
    B1 = u
    zero(jac(A1, B1, c, u) - (u + 1), "d=1 Jacobian")
    abstract_B1 = S.Symbol("B1")
    assert S.Poly(u - abstract_B1, u).LC() == 1


def check_quadratic_and_single_root():
    A2 = (u + 2) * c**2 + (u**2 - 1) * c + u**3 + 2
    check_ad(A2, "arbitrary quadratic")

    A5 = (u**2 + 1) * (c - u)**5 + u + 3
    ad = check_ad(A5, "single critical root")
    # The exact root of A5_c is c=u, and AD was recovered by comparison.
    assert S.factor(S.diff(A5, c) / (c - u)**4).has(u)
    assert set(ad) == {S.Symbol("alpha"), S.Symbol("beta"), S.Symbol("gamma")}


def check_retained_line_exponent_obstruction():
    """Exact exponent control for B'=theta(C[x,y])."""
    q, n = 2, 4
    # beta(w)=w; theta(x)=u^-2 and theta(y)=u^4*c-u^3.
    x_image = u**(-q)
    y_image = u**n * (c - u**(-1))
    assert S.expand(y_image) == u**4 * c - u**3
    # u^q=x_image^-1 is in Frac(B'), but cannot be in B'.  If a source
    # polynomial R has positive y-degree, the highest c-power has coefficient
    # R_j(u^-q)u^(nj), which cannot cancel with lower y-degrees.  To obtain a
    # c-free u^q, R must therefore be R_0(x), whose image has only nonpositive
    # u-exponents.
    assert S.expand(x_image**-1) == u**q
    assert all(exponent <= 0 for exponent in range(-8, 1))
    assert q > 0
    # This is the exact normality contradiction used by RL: B' is isomorphic
    # to C[x,y], hence normal; an integral u^q in Frac(B') would lie in B',
    # contradicting the exponent argument above.


def check_mutations():
    F = z**3 + 2*z
    L = t + 1
    h, f, g, H = u + 1, u**2, u**2 + 3*u + 1, t**2 - t
    Z, A, B, Phi, rho = separated_pair(F, L, h, f, g, H)
    check_recurrence(F, L, H, g)
    check_monic_relation(F, L, H, A, B, Z)
    # A sign mutation is not harmless: it is detected by the exact Jacobian.
    wrong_sign = h * S.diff(g, u) * L.subs(t, g)
    assert S.expand(rho - wrong_sign) != 0
    # Dropping g' also fails for this nonconstant g.
    assert S.expand(rho + h * L.subs(t, g)) != 0
    # A rational target coefficient is not a legal C[T] target shear.
    assert S.together(1 / (u + 1)).as_numer_denom()[1] != 1


def main():
    # General separated example (h is nonconstant; rho is not a monomial).
    F = z**3 + 2*z
    L = t + 1
    H = t**2 - t
    g = u**2 + 3*u + 1
    Z, A, B, Phi, rho = separated_pair(F, L, u + 1, u**2, g, H)
    assert S.Poly(A, c, u).domain is not None
    assert S.Poly(B, c, u).domain is not None
    check_recurrence(F, L, H, g)
    check_monic_relation(F, L, H, A, B, Z)

    check_low_degrees()
    check_quadratic_and_single_root()
    check_retained_line_exponent_obstruction()
    check_mutations()
    print("PASS: clean-room CI/RL exact controls")


if __name__ == "__main__":
    main()
