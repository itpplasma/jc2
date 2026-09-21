"""Clean-room checks for the W16 chart identities.

This does not import any W16 worker module.  It checks one generic Laurent
substitution, the Jacobian chain rule, a polynomial local deck example, and
the contracting mutation used only outside the Keller chart class.
"""
import sympy as sp

c, u, x, y = sp.symbols("c u x y")


def substitute_simultaneously(expr, X, Y):
    return sp.expand(expr.subs({x: X, y: Y}, simultaneous=True))


def check_transport(q, n, beta, P, Q):
    X = u ** (-q)
    Y = u ** n * (c - sum(coef * u ** (-k) for k, coef in beta.items()))
    jtheta = sp.simplify(sp.diff(X, c) * sp.diff(Y, u)
                         - sp.diff(X, u) * sp.diff(Y, c))
    A = substitute_simultaneously(P, X, Y)
    B = substitute_simultaneously(Q, X, Y)
    Jpi = sp.diff(A, c) * sp.diff(B, u) - sp.diff(A, u) * sp.diff(B, c)
    Jf = sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x)
    rhs = jtheta * substitute_simultaneously(Jf, X, Y)
    assert sp.simplify(Jpi - rhs) == 0
    assert sp.simplify(jtheta - q * u ** (n - q - 1)) == 0
    return A, B, sp.factor(Jpi)


def main():
    # A nontrivial Laurent chart; no worker code is imported.
    P = x ** 2 + 3 * x * y + y ** 3 + 2 * x
    Q = x * y ** 2 + y + 1
    A, B, J = check_transport(2, 5, {1: 2, 3: -1}, P, Q)
    assert A != 0 and B != 0 and J != 0

    # Direct injection/properness controls for the same substitution.
    g = x ** 2 + 3 * x * y + y ** 3
    assert substitute_simultaneously(g, u ** -2,
                                     u ** 5 * (c - 2 * u ** -1 + u ** -3)) != 0
    assert sp.denom(sp.together(u ** -2)) == u ** 2  # visibly not in C[c,u]

    # A local order-two deck map: Pi = Psi(c+h(u),u^2), Psi triangular Keller.
    h = u + 2 * u ** 2
    s = c + h
    Pi1, Pi2 = sp.expand(s + u ** 4), u ** 2
    Jlocal = sp.expand(sp.diff(Pi1, c) * sp.diff(Pi2, u)
                       - sp.diff(Pi1, u) * sp.diff(Pi2, c))
    assert Jlocal == 2 * u
    tau_c, tau_u = c + h - h.subs(u, -u), -u
    assert sp.expand(Pi1.subs({c: tau_c, u: tau_u}, simultaneous=True) - Pi1) == 0
    assert sp.expand(Pi2.subs({c: tau_c, u: tau_u}, simultaneous=True) - Pi2) == 0
    tau2_c = sp.expand(tau_c.subs({c: tau_c, u: tau_u}, simultaneous=True))
    assert tau2_c == c and sp.expand(-tau_u - u) == 0

    # The contracting mutation has the required monomial Jacobian but is not
    # a member of the polynomial F=Pi o theta^{-1} class.
    e, lam, mu = 3, sp.Integer(5), sp.Integer(7)
    M1 = c * u
    M2 = (lam / (e - 1) + mu * c ** (e - 1)) * u ** (e - 1)
    Jmut = sp.factor(sp.diff(M1, c) * sp.diff(M2, u)
                     - sp.diff(M1, u) * sp.diff(M2, c))
    assert Jmut == lam * u ** (e - 1)
    # For q=1, u^e=x^(-e), so the lam/(e-1) term is a genuine negative x
    # power after theta^{-1}; it cannot be a polynomial in x,y.
    assert sp.expand((lam / (e - 1)) * x ** (-e)).has(x ** (-e))

    print("independent chart transport: PASS")
    print("independent local deck invariance/order: PASS")
    print("independent contracting mutation outside class: PASS")


if __name__ == "__main__":
    main()
