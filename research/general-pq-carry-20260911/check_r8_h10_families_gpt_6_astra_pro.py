#!/usr/bin/env python3
"""R8-6 exact regressions; AUTHOR PROOF, not an A/B emptiness certificate.

Run: python check_r8_h10_families_gpt_6_astra_pro.py
SymPy only; no Groebner bases. Hard 55-second cap where SIGALRM exists.
The full 1645-column Jacobian map is NOT numerically ranked here. Its
rank formula is proved in the accompanying note using the centralizer
input. This checker audits the constructions, kernel vectors, gauge
pivots, chart signs, arithmetic, and actual marked polarization control.
"""
from __future__ import annotations
import signal
import time
import sympy as sp

START = time.perf_counter()
CHECKS = 0
x, y, u, z, delta, eps, b, beta, T = sp.symbols(
    "x y u z delta eps b beta T")


def timeout(_signum, _frame):
    raise TimeoutError("R8-6 checker exceeded 55 seconds")


if hasattr(signal, "SIGALRM"):
    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(55)


def check(condition, label):
    global CHECKS
    if not bool(condition):
        raise AssertionError(label)
    CHECKS += 1


def eq(a, c, label):
    check(sp.expand(a - c) == 0, label)


def row(h, ell):
    q = max(0, (ell + 1) // 2)
    v = max(0, 3 * ell - 3 * h)
    return q, v, 6 * h + 2 * ell - q - v


def N(h):
    return (69 * h * h - 13 * h) // 2


def choose(n, k):
    return sp.binomial(n, k) if 0 <= k <= n else sp.S.Zero


def jac(F, G, a=x, c=y):
    return sp.diff(F, a) * sp.diff(G, c) - sp.diff(F, c) * sp.diff(G, a)


def operator(f, g, variable, M, L):
    return (variable * (sp.diff(f, z) * sp.diff(g, variable)
                       - sp.diff(f, variable) * sp.diff(g, z))
            + M * f * sp.diff(g, z) - L * sp.diff(f, z) * g)


def seed(H):
    """Build an actual polynomial in A_1 from both full prescribed faces."""
    Hpoly = sp.Poly(H, z)
    Kpoly = sp.Poly((z - 1)**6 * (z - 4)**3, z)
    rows = {}
    for ell in range(-3, 7):
        q, v, D = row(1, ell)
        coefficients = {D: Kpoly.nth(ell + 3)}
        if ell >= 1:
            if D == 0:
                eq(coefficients[0], Hpoly.nth(ell), "monic overlap")
            coefficients[0] = Hpoly.nth(ell)
        rows[ell] = sp.Poly(sp.expand(
            u**q * (u - 1)**v * sum(
                a * (u - 1)**r for r, a in coefficients.items())), u)
    constant = rows[0].nth(0)
    rows[0] = sp.Poly(rows[0].as_expr() - constant, u)
    plane = []
    for ell, P in rows.items():
        for (i,), a in P.terms():
            j = 2 * i - ell
            check(i >= 0 and j >= 0, "actual plane descent")
            plane.append(a * x**i * y**j)
    S = sp.Add(*plane)
    eq(S.subs({x: 0, y: 0}), 0, "generative constant normalization")
    eq(rows[6].as_expr(), u**3 * (u - 1)**15, "entire first face")
    K = sp.expand((z - 1)**6 * (z - 4)**3) / z**3
    polar = sum(P.nth(6 + 2 * ell) * z**ell
                for ell, P in rows.items())
    eq(polar, K, "entire polar face")
    finite = sum(sp.expand(delta**(3 - 3 * ell)
                          * P.as_expr().subs(u, 1 + delta)) * z**ell
                 for ell, P in rows.items())
    infinity = sum(sp.expand(eps**(6 + 2 * ell)
                            * P.as_expr().subs(u, 1 / eps)) * z**ell
                   for ell, P in rows.items())
    fp = sp.Poly(sp.expand(finite * z**3), delta, z)
    ip = sp.Poly(sp.expand(infinity * z**3), eps, z)
    check(fp.degree(delta) <= 12, "finite polynomial/cap")
    check(ip.degree(eps) <= 15, "infinity polynomial/cap")
    eq(finite.subs(delta, 0), H, "entire finite initial form")
    eq(infinity.subs(eps, 0), K, "entire infinity initial form")
    P = sp.Poly(S, x, y)
    check(P.total_degree() == 48, "unique top total degree")
    eq(P.coeff_monomial(x**18 * y**30), 1, "shared corner coefficient")
    check(sum(1 for (i, j), _ in P.terms() if i + j == 48) == 1,
          "no other top monomial")
    return S, finite, infinity


def homogeneous_variation(i, j, h):
    return (i >= 0 and j >= 0 and 2*i-j < 6*h and 2*j-3*i < 6*h
            and 3*h-6*i+3*j > 0)


def main():
    # Row counts and transfer: independent substitution versus binomial arrays.
    for h in (1, 2, 3, 7):
        dimension = 0
        for ell in range(-3*h, 6*h + 1):
            q, v, D = row(h, ell)
            check(D >= 0, "nonnegative row dimension")
            fixed = 1 + int(ell >= h and D > 0)
            dimension += D + 1 - fixed
            # All rows, with several nonzero coefficients, including endpoints.
            a = {r: sp.Integer((-1)**r * (r + 1))
                 for r in set((0, D // 2, D))}
            P = u**q * (u - 1)**v * sum(
                value * (u - 1)**r for r, value in a.items())
            offset = 3*h - 3*ell + v
            direct_f = sp.expand(delta**(3*h-3*ell) * P.subs(u, 1+delta))
            direct_i = sp.expand(eps**(6*h+2*ell) * P.subs(u, 1/eps))
            cf = sp.Poly(direct_f, delta)
            ci = sp.Poly(direct_i, eps)
            check(cf.degree() <= 12*h and ci.degree() <= 15*h, "row caps")
            for r in range(max(cf.degree(), ci.degree()) + 1):
                eq(cf.nth(r), sum(value * choose(q, r-offset-j)
                                 for j, value in a.items()), "finite transfer")
                eq(ci.nth(r), sum(value * (-1 if (r-D+j) % 2 else 1)
                                 * choose(v+j, r-D+j)
                                 for j, value in a.items()), "infinity transfer")
        check(dimension == N(h), "free coefficient dimension")

    # Work symbolically in b and beta; no quadratic root or beta specialization.
    HA = z*(z-beta)**4*(z-b*beta)
    HB = z*(z-beta)**5
    for root in ((5+sp.sqrt(-15))/4, (5-sp.sqrt(-15))/4):
        eq(2*root**2-5*root+5, 0, "both quadratic roots")
        check(root != 0 and root != 1, "A roots distinct and nonzero")
    eq(sp.Poly(HA, z).nth(1), -b*beta**5, "A simple root at zero")
    eq(sp.Poly(HB, z).nth(1), -beta**5, "B simple root at zero")

    for name, m, n, H in (("A", 2, 7, HA), ("B", 3, 7, HB)):
        S, finite, infinity = seed(H)
        # Leading forms of actual powers, computed from the raw seed charts.
        for h in (m, n):
            eq((finite.subs(delta, 0))**h, H**h, "power finite face")
            eq((infinity.subs(eps, 0))**h,
               ((z-1)**6*(z-4)**3/z**3)**h, "power infinity face")
        q = (n-1)//m
        r = n-1
        coefficients = sp.symbols(f"a0:{m}")
        phi = T**m + sum(coefficients[j]*T**j for j in range(m))
        # Differentiate a free function, then instantiate the constructed S.
        # This proves the identity for every seed without expanding S**7.
        seed_function = sp.Function("seed")(x, y)
        F = phi.subs(T, seed_function)
        # Complete commuting polynomials, with every lower phi coefficient free.
        for j in range(r+1):
            eq(jac(F, seed_function**j), 0, "complete composite kernel identity")
        check(r-q == (3 if name == "A" else 4), "post-gauge nullity")
        check(N(n)-r-1 == 1638, "proved rank formula calibration")
        # Independent monomial-coefficient gauge oracle on an actual sparse
        # polynomial with a unique monic corner. The H5 seed above separately
        # verifies that the identical degree argument applies to its corner.
        toy_seed = x**2*y**3+x+y+1
        toy_F = sp.Poly(sp.expand(toy_seed**m+2*toy_seed+3), x, y)
        columns = [toy_F**j for j in range(q+1)]
        gauge = sp.Matrix(q+1, q+1, lambda i, j:
                          columns[j].coeff_monomial(x**(2*m*i)*y**(3*m*i)))
        eq(gauge.det(), 1, "gauge from actual monomial coefficients")
        check(homogeneous_variation(0, 1, m), "y in V_m")
        check(homogeneous_variation(1, 0, n), "x in V_n")
        check(not homogeneous_variation(1, 0, 2), "do not use x in V_2")
        defects = {}
        for a in (0, 1):
            for c in (0, 1):
                defects[a, c] = jac(seed_function**m+a*y, seed_function**n+c*x)
        eq(defects[1, 1]-defects[1, 0]-defects[0, 1]+defects[0, 0],
           -1, "marked four-pair identity for every constructed seed")
        E, I = 3*(m+n)-2, 6*(m+n)+1
        # Independent normalized operators, not the asserted chain rule.
        f = delta**(3*m+3)/z                         # F=y
        g = delta**(3*n-6)*(1+delta)*z**2             # G=x
        B = eps**(6*m-2)/z
        C = eps**(6*n+3)*z**2
        eq(operator(f, g, delta, 3*m, 3*n), -delta**E, "finite source sign")
        eq(operator(B, C, eps, 6*m, 6*n), eps**I, "infinity source sign")
        print(f"{name} ({m},{n}): windows {E}/{I}; "
              f"M columns {N(n)-q-1}, composite rank 1638, nullity {r-q}")

    # Exact divisor-stratum dimensions (the theorem, not sampling, is uniform).
    for m in range(2, 31):
        cdim = max(N(m//d) + d - 1 for d in sp.divisors(m) if d > 1)
        codim = N(m)-cdim
        check(codim >= 68*m-40, "uniform codimension lower bound")
        if m in (2, 3):
            check(codim == (96 if m == 2 else 261), "prime calibration codimension")
    mm = sp.symbols("m", integer=True, positive=True)
    eq((69*mm**2-13*mm)/2
       - (69*(mm-1)**2-13*(mm-1))/2 - (mm-1),
       68*mm-40, "symbolic codimension bound arithmetic")

    # The mixed identity is valid even for unrelated complete functions.
    f0 = sp.Function("f0")(x, y)
    g0 = sp.Function("g0")(x, y)
    eq(jac(f0+y, g0+x)-jac(f0+y, g0)-jac(f0, g0+x)+jac(f0, g0),
       -1, "arbitrary completion/near-Keller polarization identity")

    # Independent hostile controls; none is asserted to have H5 marks.
    P = x+y**3
    Q = y+P**2
    eq(jac(P, Q), 1, "triangular automorphism survives")
    C = x**2*y*(y+1)**3
    D = x*y*(y+1)
    eq(jac(C, D), C, "Abhyankar variable source")
    eq(jac(P**2, P**3), 0, "zero-source composition")
    eq(jac(x, y+x*y**2/2), 1+x*y, "shortened-window sharpness control")
    hidden = (u-1)**4*T/u**7
    eq(sp.cancel(hidden.subs({u: 1+delta, T: z/delta**3})),
       delta*z/(1+delta)**7, "rational finite hidden defect")
    eq(sp.cancel(hidden.subs({u: 1/eps, T: eps**2*z})),
       eps**5*(1-eps)**4*z, "rational infinity hidden defect")
    print(f"PASS: {CHECKS} exact checks in {time.perf_counter()-START:.3f} s")
    print("Not tested: full large-matrix rank by CAS or A/B system emptiness.")


if __name__ == "__main__":
    main()
    if hasattr(signal, "SIGALRM"):
        signal.alarm(0)
