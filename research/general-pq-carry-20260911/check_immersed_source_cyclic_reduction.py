#!/usr/bin/env python3
"""Exact bounded controls for the independently proved cyclic reduction.

These are identity/hypothesis controls, not a search for Keller pairs or a
proof of the universal theorem. Only SymPy and the Python standard library
are needed. Predictions are recorded before execution in the companion
independent review and in the controller conversation.
"""

from math import gcd

import sympy as sp


r, w, u, h, x, y, X, z, a, c, lam = sp.symbols("r w u h x y X z a c lam")


def jac(first, second, var1, var2):
    return sp.expand(
        sp.diff(first, var1) * sp.diff(second, var2)
        - sp.diff(first, var2) * sp.diff(second, var1)
    )


def zero(expr):
    return sp.cancel(sp.expand(expr)) == 0


def cyclotomic_reduce(expr, order):
    return sp.rem(sp.Poly(sp.expand(expr), z), sp.Poly(sp.cyclotomic_poly(order, z), z)).as_expr()


def weighted_degree(expr, var1, wt1, var2, wt2):
    terms = sp.Poly(sp.expand(expr), var1, var2).terms()
    return max(wt1 * ij[0] + wt2 * ij[1] for ij, coeff in terms if coeff != 0)


def chart_chain_rule():
    for beta in range(3, 11):
        source_B = 2 + 3 / w + 5 / w ** (beta - 1)
        xx = w ** beta * (r - source_B)
        yy = 1 / w
        assert zero(jac(xx, yy, r, w) + w ** (beta - 2))
        # A genuine original-plane automorphism, generally not chart regular.
        P = x + y ** 2
        Q = y + P ** 3
        F = P.subs({x: xx, y: yy}, simultaneous=True)
        G = Q.subs({x: xx, y: yy}, simultaneous=True)
        assert zero(jac(P, Q, x, y) - 1)
        assert zero(jac(F, G, r, w) + w ** (beta - 2))
    print("PASS: exact chart Jacobian sign/exponent, beta=3..10")


def ramified_chart_controls():
    for beta in range(3, 10):
        d = beta - 1
        eta = 5 + 2 * w ** d + 3 * w ** (2 * d) + w + w ** (2 * d + 1)
        uu = r + eta
        FF = u ** 2 + h
        GG = FF ** 2 + u
        F = sp.expand(FF.subs({u: uu, h: w ** d}, simultaneous=True))
        G = sp.expand(GG.subs({u: uu, h: w ** d}, simultaneous=True))
        recovered_eta = sp.Poly(F, r).coeff_monomial(r) / 2
        assert zero(recovered_eta - eta)
        assert zero(jac(FF, GG, u, h) + 1)
        assert zero(jac(F, G, r, w) + d * w ** (d - 1))
        f, g = F.subs(w, 0), G.subs(w, 0)
        assert sp.degree(sp.gcd(sp.diff(f, r), sp.diff(g, r)), r) == 0
        Fdep = sp.expand(F.subs(r, u - recovered_eta))
        Gdep = sp.expand(G.subs(r, u - recovered_eta))
        assert zero(Fdep - FF.subs(h, w ** d))
        assert zero(Gdep - GG.subs(h, w ** d))
        for comp in (Fdep, Gdep):
            assert all(j % d == 0 for (i, j), coeff in sp.Poly(comp, u, w).terms())
        eta_inv = 5 + 2 * w ** d + 3 * w ** (2 * d)
        eta_noninv = sp.expand(eta - eta_inv)
        final_F = sp.expand(F.subs(r, u - eta_noninv))
        final_G = sp.expand(G.subs(r, u - eta_noninv))
        for comp in (final_F, final_G):
            assert all(j % d == 0 for (i, j), coeff in sp.Poly(comp, u, w).terms())
        # Arbitrarily high eta is possible without original-plane descent.
        assert sp.degree(eta_noninv, w) > beta

        # Degree-one F needs no separate genericity assumption.
        Fone = uu
        Gone = uu ** 2 + uu + w ** d
        assert zero(jac(Fone, Gone, r, w) - d * w ** (d - 1))
        assert sp.diff(Fone.subs(w, 0), r) == 1
        assert zero(Fone.subs(r, u - eta) - u)
        assert zero(Gone.subs(r, u - eta) - (u ** 2 + u + w ** d))
    # Translating both components need not literally depress both.
    F = r ** 2 + w ** 2
    G = r ** 2 + r + w ** 2
    assert zero(jac(F, G, r, w) + 2 * w)
    assert sp.Poly(F, r).coeff_monomial(r) == 0
    assert sp.Poly(G, r).coeff_monomial(r) == 1
    assert sp.gcd(2 * r, 2 * r + 1) == 1
    print("PASS: all-row cyclic chart controls, zero/lower/high invariant rows, p=1")


def source_action_and_initial_symbol():
    count = 0
    for beta in range(3, 10):
        d = beta - 1
        B = 2 + 3 * y + 5 * y ** (beta - 1)
        for k in range(1, 2 * beta + 3):
            if k % d == 0:
                continue
            eta = sum((j + 1) * w ** j for j in range(1, k + 1) if j % d)
            eta_y = eta.subs(w, 1 / y)
            eta_zy = eta.subs(w, z / y)
            # Exact source map induced by (r,w)->(r+eta(w)-eta(zw),zw).
            xprime = z ** beta * (
                x + y ** (-beta) * (B - B.subs(y, y / z) + eta_y - eta_zy)
            )
            yprime = y / z
            M = beta + k
            Xprime = sp.expand(yprime ** M * xprime.subs(x, X / y ** M))
            ak = k + 1
            T = z ** (-k) * (X + ak) - ak
            remainder = sp.cancel(Xprime - T)
            remainder_poly = sp.Poly(remainder, y)
            assert remainder_poly.coeff_monomial(1) == 0
            assert all(ij[0] >= 1 for ij, coeff in remainder_poly.terms() if coeff != 0)
            # The source map is symplectic exactly when z^(beta-1)=1.
            assert zero(jac(xprime, yprime, x, y) - z ** d)
            count += 1
    print(f"PASS: exact B-dependent affine initial action and lower terms, {count} cases")


def composite_orbits_and_eigencharacters():
    cases = ((2, 1), (4, 2), (6, 2), (6, 3), (6, 4), (8, 2),
             (8, 4), (9, 3), (10, 4), (12, 4), (12, 6), (12, 8))
    for d, k in cases:
        order = d // gcd(d, k)
        assert order >= 2
        orbit = [2 * (z ** ((-k * j) % d) - 1) for j in range(order)]
        assert orbit[0] == 0
        for i in range(order):
            for j in range(i):
                assert cyclotomic_reduce(orbit[i] - orbit[j], d) != 0
        assert (-k * order) % d == 0
        # A repeated-root eigenvector, with a possible extra fixed-point root.
        mult, fixed_mult = 2, 1
        H = ((X + 2) ** order - 2 ** order) ** mult * (X + 2) ** fixed_mult
        T = lam * (X + 2) - 2
        difference = sp.Poly(sp.expand(H.subs(X, T) - lam ** fixed_mult * H), lam)
        assert sp.rem(difference, sp.Poly(lam ** order - 1, lam)).is_zero
        for j in range(mult):
            assert sp.diff(H, X, j).subs(X, 0) == 0
        assert sp.diff(H, X, mult).subs(X, 0) != 0
        assert sp.degree(H, X) == order * mult + fixed_mult
    # If the leading eta coefficient is zero, no nontrivial zero-orbit exists.
    assert [sp.expand(a * (lam ** j - 1)).subs(a, 0) for j in range(6)] == [0] * 6
    print("PASS: composite-order orbit lengths, eigencharacters, repeated multiplicities, zero stratum")


def cubic_sharp_descent_control():
    R = x * y ** 3 - c * y
    P = sp.expand(R ** 2 + 2 * a * x)
    F = sp.expand(P.subs({x: w ** 2 * (c + r * w), y: 1 / w}, simultaneous=True))
    assert zero(F - (r ** 2 + 2 * a * r * w ** 3 + 2 * a * c * w ** 2))
    eta = sp.Poly(F, r).coeff_monomial(r) / 2
    assert eta == a * w ** 3
    Fdep = sp.expand(F.subs(r, u - eta))
    F0 = u ** 2 - a ** 2 * h ** 3 + 2 * a * c * h
    assert zero(Fdep - F0.subs(h, w ** 2))
    assert zero(F0.subs({u: R + a / y ** 3, h: y ** -2}, simultaneous=True) - P)
    initial = sp.Poly(sp.expand(y ** 6 * P.subs(x, X / y ** 6)), y).coeff_monomial(1)
    assert zero(initial - X * (X + 2 * a))
    assert zero(initial.subs(X, -X - 2 * a) - initial)
    assert weighted_degree(F, r, 3, w, 1) == 6
    assert sp.Poly(P, x, y).total_degree() == 8
    assert sp.Poly(F0, u, h).total_degree() == 3
    print("PASS: original-polynomial cubic k=beta equality, exact two-root orbit and descent")


def missing_immersion_hostile_control():
    # This Jac=w control is not an original-plane-descended Keller pair.
    S = w + r ** 2
    U = S ** 2 + r
    V = -S ** 5 / 5 + 2 * U * S ** 3 / 3 + S ** 2 / 2 - U ** 2 * S
    assert zero(jac(U, V, r, w) - w)
    f, g = sp.expand(U.subs(w, 0)), sp.expand(V.subs(w, 0))
    common = sp.gcd(sp.diff(f, r), sp.diff(g, r))
    assert sp.degree(common, r) == 3
    assert zero(common / sp.LC(sp.Poly(common, r)) - (r ** 3 + sp.Rational(1, 4)))
    assert sp.Poly(U, r).coeff_monomial(r ** 3) == 0
    assert sp.Poly(U, w).coeff_monomial(w) == 2 * r ** 2
    print("PASS: removing immersion admits a genuinely noninvariant depressed Jac=w pair")


def missing_original_polynomiality_control():
    # All other algebraic features survive in the Laurent source ring.
    # beta=7, d=6, k=8 gives affine initial order 3, not 6 or 2.
    R = x * y ** 7 - 2 * y
    U = R + y ** -8
    Hsource = y ** -6
    P = sp.expand(U ** 2 + Hsource)
    Q = sp.expand(P ** 2 + U)
    assert zero(jac(P, Q, x, y) - 6)
    assert sp.expand(P.subs(x, 0)).coeff(y, -16) == 1
    normalized = sp.Poly(sp.expand(y ** 16 * P.subs(x, X / y ** 15)), y)
    initial = normalized.coeff_monomial(1)
    assert zero(initial - (X + 1) ** 2)
    assert initial.subs(X, 0) == 1  # The polynomial-source zero-root inference fails.
    T = z ** 4 * (X + 1) - 1
    assert cyclotomic_reduce(initial.subs(X, T) - z ** 2 * initial, 6) == 0
    Fchart = (r + w ** 8) ** 2 + w ** 6
    Gchart = Fchart ** 2 + r + w ** 8
    assert zero(jac(Fchart, Gchart, r, w) + 6 * w ** 5)
    assert sp.gcd(2 * r, 4 * r ** 3 + 1) == 1
    assert sp.Poly(Fchart, r).coeff_monomial(r) / 2 == w ** 8
    print("PASS: Laurent Keller high-eta control fails exactly original polynomiality and the zero-root bound")


def budget_and_degree_arithmetic():
    for beta in range(3, 61):
        d = beta - 1
        assert 2 * beta < d * (beta + 1)
        for k in range(beta + 1, 4 * beta + 1):
            if k % d == 0:
                continue
            order = d // gcd(d, k)
            M = beta + k
            assert order >= 2
            assert order * (M - beta) > M
        for p in range(1, 61):
            assert (2 * beta * p) // d < (beta + 1) * p
            if beta >= 4:
                assert ((2 * beta - 1) * p) // d == 2 * p + p // d
                assert ((2 * beta - 1) * p) // d < (beta + 1) * p
        if beta >= 4:
            for k in range(1, beta + 1):
                if k % d == 0:
                    continue
                order = d // gcd(d, k)
                if (order - 1) * k <= beta:
                    assert k <= beta - 2
    assert 2 * 2 >= (2 - 1) * (2 + 1)  # beta=2 is not covered by the degree proof.
    print("PASS: forbidden pole inequalities and strict component-degree bounds; beta=2 excluded")


if __name__ == "__main__":
    chart_chain_rule()
    ramified_chart_controls()
    source_action_and_initial_symbol()
    composite_orbits_and_eigencharacters()
    cubic_sharp_descent_control()
    missing_immersion_hostile_control()
    missing_original_polynomiality_control()
    budget_and_degree_arithmetic()
    print("ALL EXACT BOUNDED CONTROLS PASS; the written proof supplies universal quantifiers")
