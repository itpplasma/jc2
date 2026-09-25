"""Exact finite-layer check for aligned square profiles at (d,h,k)=(3,2,3)."""
import sympy as sp

s, z, u = sp.symbols("s z u")
C, kap = sp.symbols("C kappa", nonzero=True)
d, h, k = 3, 2, 3
p, q = d * h, d * k
w = d * (h * k - h - k) + 2
nu = -sp.Rational(2, 3) * kap

for e in (2, 3):
    A0, B0, G0 = s ** (e * p), s ** (e * q), s ** (e * w)
    A1, B1 = p * A0 / s**2, q * B0 / s**2
    A2, B2 = sp.binomial(p, 2) * A0 / s**4, sp.binomial(q, 2) * B0 / s**4
    if e == 2:
        Z = -nu / (2 * s**3) + C / s**2
    else:
        Z = -nu / (4 * s**5) + C / s**3
    G1 = sp.expand(G0 * (Z + w / s**2))
    if e == 2:
        G2 = sp.Rational(4, 3) * kap * s**5
    else:
        G2 = 10 * s**11 + 4 * C * s**10 + sp.Rational(2, 3) * kap * s**8

    A = A0 + A1 * z + A2 * z**2
    B = B0 + B1 * z + B2 * z**2
    G = G0 + G1 * z + G2 * z**2

    # Independent coefficient extraction from the full power and Jacobian identities.
    power = sp.expand(B**h - A**k)
    jac = sp.expand(sp.diff(A, s) * (w * G - z * sp.diff(G, z))
                     - (p * A - z * sp.diff(A, z)) * sp.diff(G, s)
                     - h * kap * z * B ** (h - 1))
    assert all(sp.simplify(power.coeff(z, m)) == 0 for m in range(3))
    assert all(sp.simplify(jac.coeff(z, m)) == 0 for m in range(3))
    old_j2 = (w * sp.diff(A0, s) * G2 - p * A0 * sp.diff(G2, s)
              + (w - 1) * sp.diff(A1, s) * G1 - (p - 1) * A1 * sp.diff(G1, s)
              + (w - 2) * sp.diff(A2, s) * G0 - (p - 2) * A2 * sp.diff(G0, s)
              - h * (h - 1) * kap * B0 ** (h - 2) * B1)
    assert sp.simplify(old_j2) != 0

    # Check literal top membership rows j=p,p-1,p-2 and q,q-1,q-2.
    for n, coeffs in ((p, [A0, A1, A2]), (q, [B0, B1, B2])):
        for j in (n, n - 1, n - 2):
            row = 0
            for ell in range(j, n + 1):
                idx = n - ell
                row += (-1) ** (ell - j) * sp.binomial(ell, j) * u ** (2 * ell + j) * coeffs[idx].subs(s, 1 / u)
            sp.Poly(sp.expand(row), u, domain="EX")

    print(f"PASS e={e}: exact R_0..R_2, J_0..J_2, top three P/Q membership rows; old J2 weights fail")
print("LIMIT: no higher rows, low/high endpoints, or complete arrays are checked")
