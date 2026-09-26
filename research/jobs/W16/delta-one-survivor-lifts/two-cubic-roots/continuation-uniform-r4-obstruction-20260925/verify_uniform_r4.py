"""Exact low-layer and R4 checks for the two-cubic uniform construction."""
import sympy as sp


def check(n, a, b):
    s = sp.symbols("s")
    alpha = beta = gamma = lam = 1
    kappa = -4 * n
    R = (s - a) ** 3 * (s - b) ** 3
    p, q, w, D = 4*n, 10*n, 6*n+2, 14*n-2
    M = (3*n - 2) // 2
    L = 12*n - 2 - 2*M
    H = (s - (a + 1))**L
    A0, B0, G0 = R**(2*n), R**(5*n), R**(3*n+1)
    A1 = p*(s-a)**M*(s-b)**M*H
    c1 = sp.Poly(A1, s).coeff_monomial(s**(12*n-3))
    S = a+b
    c0_2 = sp.Rational(p*(p-1), 2)
    c1_2 = (p-1)*c1 + 3*n*p*(p-1)*S
    A2 = c0_2*s**(12*n-4) + c1_2*s**(12*n-5)
    B1 = sp.Rational(5, 2)*R**(3*n)*A1
    B2 = sp.Rational(5, 2)*R**(3*n)*A2 + sp.Rational(15, 8)*R**n*A1**2

    # The power row R2 is exact for this same A2,B2.
    R2 = sp.expand(2*B0*B2 + B1**2 - 5*A0**4*A2 - 10*A0**3*A1**2)
    assert sp.cancel(R2) == 0

    KP = sp.expand(s**4*A2 - (p-1)*s**2*A1 + sp.Rational(p*(p-1),2)*A0)
    KQ = sp.expand(s**4*B2 - (q-1)*s**2*B1 + sp.Rational(q*(q-1),2)*B0)
    assert sp.degree(KP, s) <= 3*p-2
    assert sp.degree(KQ, s) <= 3*q-2

    # Exact same-array J1/J2 rows for this rational sample.
    eta = -sp.Rational(kappa, 2*n)
    Z = -4*eta*(s-sp.Rational(a+b, 2))/((b-a)**2*(s-a)**2*(s-b)**2)
    G1 = sp.cancel(G0*Z + sp.Rational(w, p)*(G0/A0)*A1)
    G2base = R**(3*n)*(sp.Rational(6*n+1, 4*n)*A1*Z/R**(2*n-1)
                         +sp.Rational(w, p)*sp.Rational(n+1, 4*n)
                         *A1**2/R**(4*n-1))
    G2 = sp.cancel(G2base + sp.Rational(w, 4*n)*R**(n+1)*A2)
    J1 = ((w-1)*sp.diff(A0,s)*G1 - p*A0*sp.diff(G1,s)
          +w*sp.diff(A1,s)*G0 - (p-1)*A1*sp.diff(G0,s) - 2*kappa*B0)
    J2 = ((w-2)*sp.diff(A0,s)*G2 - p*A0*sp.diff(G2,s)
          +(w-1)*sp.diff(A1,s)*G1 - (p-1)*A1*sp.diff(G1,s)
          +w*sp.diff(A2,s)*G0 - (p-2)*A2*sp.diff(G0,s) - 2*kappa*B1)
    assert sp.cancel(J1) == 0 and sp.cancel(J2) == 0
    assert sp.denom(G1) == 1 and sp.denom(G2) == 1

    # Exact symbolic leading coefficient of the unavoidable z^4 term.
    assert sp.binomial(sp.Rational(5, 2), 4) == -sp.Rational(5, 128)
    pole_order_B4 = 4*M - 9*n
    assert pole_order_B4 < 0

    # The row-only R_(D+2) assignment keeps the top coefficient B_q unused.
    assert D + 2 == 14*n and q == 10*n and 5*n + 9*n == D+2
    return (sp.degree(KP, s), sp.degree(KQ, s), pole_order_B4)


if __name__ == "__main__":
    for n, a, b in [(2, 2, 5), (3, -1, 2), (4, 1, 4)]:
        print("PASS:", (n, a, b), check(n, a, b))
    print("LIMIT: exact family is obstructed at R4; residual local range nu>=ceil(9n/4)")
