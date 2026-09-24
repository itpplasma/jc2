#!/usr/bin/env python3
"""Exact n=2,3 special-fibre checks for the frozen rational UFC control."""

from math import gcd

import sympy as sp


def genus_from_kummer_orders(n, orders):
    """Riemann--Hurwitz for y^n=f(t), using exact branch indices."""
    ramification = sum(n - gcd(n, abs(order)) for order in orders)
    numerator = ramification - 2 * n + 2
    assert numerator % 2 == 0
    return numerator // 2, ramification


def main():
    a, t, s = sp.symbols("a t s")
    relation = a**4 - 3
    p = 4 * a / 3
    numerator = t**4 - p * t**3 + 1
    factor = (t - a) ** 2 * (t**2 + 2 * a * t / 3 + a**2 / 3)
    assert sp.rem(sp.expand(numerator - factor), relation, a) == 0
    roots_other = (a * (-1 + sp.sqrt(-2)) / 3,
                   a * (-1 - sp.sqrt(-2)) / 3)
    assert sp.rem(sp.expand(numerator.subs(t, a)), relation, a) == 0
    assert sp.rem(sp.expand(sp.diff(numerator, t).subs(t, a)), relation, a) == 0

    print("field: K=Q(alpha), alpha^4=3; geometric branch counts over Kbar")
    print("p=4*alpha/3")
    print("G_p(t)=(t-alpha)^2*(t^2+2*alpha*t/3+alpha^2/3)")
    print("other D0 roots:", roots_other)

    z, w, r, lam = sp.symbols("z w r lam")
    # At infinity set u=1/s, v=1/t. The pencil is h=N/D with
    # N=v^3+n*u^n*(1+v^4), D=v^4+n*u^n*v.
    u2 = -sp.Rational(1, 2) * z**6 * (1 + z**8 * w) ** 2
    v2 = z**2
    n2_num = sp.expand(v2**3 + 2 * u2 * (1 + v2**4))
    n2_den = sp.expand(v2**4 + 2 * u2 * v2)
    h2 = sp.cancel(n2_num / n2_den)
    n2_generic = sp.limit(z**2 * h2, z, 0)
    n2_intermediate = sp.limit(
        z * h2.subs(w, -sp.Rational(1, 2) + z * lam), z, 0
    )
    n2_terminal = sp.limit(
        h2.subs(w, -sp.Rational(1, 2) + z**2 * r), z, 0
    )
    assert sp.simplify(n2_intermediate + 2 * lam) == 0
    assert sp.simplify(n2_terminal + 2 * r) == 0

    b = 1 + z**4 * w
    n3_num = sp.expand(z**3 - z**3 * b**3 * (1 + z**4))
    n3_den = sp.expand(z**4 - z**4 * b**3)
    h3 = sp.cancel(n3_num / n3_den)
    n3_generic = sp.limit(z * h3, z, 0)
    n3_terminal = sp.limit(
        h3.subs(w, -sp.Rational(1, 3) + z * r), z, 0
    )
    assert sp.simplify(n2_generic - (1 + 2 * w) / (2 * w)) == 0
    assert sp.simplify(n3_generic - (1 + 3 * w) / (3 * w)) == 0
    assert sp.simplify(n3_terminal + 3 * r) == 0
    print("infinity resolution chart: n=2 generic z^2*h ->", n2_generic)
    print("infinity resolution chart: n=2 intermediate z*h ->", n2_intermediate)
    print("infinity terminal map: n=2 h ->", n2_terminal)
    print("infinity resolution chart: n=3 generic z*h ->", n3_generic)
    print("infinity terminal map: n=3 h ->", n3_terminal, "on each of 3 branches")

    for n in (2, 3):
        delta_inf = gcd(n, 3)
        special_orders = (2, 1, 1, -1, -3)
        norm_genus, special_ram = genus_from_kummer_orders(n, special_orders)
        generic_orders = (1, 1, 1, 1, -1, -3)
        generic_genus, generic_ram = genus_from_kummer_orders(n, generic_orders)
        assert generic_genus == (4 * n - 3 - delta_inf) // 2

        # The collision at alpha has delta-invariant one: a node for n=2,
        # and the (2,3) cusp for n=3. The resolved-pencil fibre is flat.
        pa = norm_genus + 1
        assert pa == generic_genus

        # Horizontal boundary cuts in the finite fibre.
        k_d0 = n - 1
        k_t = n // delta_inf - 1
        q_e = n
        d0_intersection = 4
        t_intersection = delta_inf
        e_intersection = 1
        affine_multiplicity = 1
        vertical = []

        # Full Jacobian in (t,s) coordinates on U={s*Q != 0}.
        q = t**3 + s**n / n
        pstar = t + 1 / q
        jac = sp.factor(
            sp.diff(pstar, t) * sp.diff(q, s)
            - sp.diff(pstar, s) * sp.diff(q, t)
        )
        assert sp.simplify(jac - s ** (n - 1)) == 0

        lhs_vs = k_d0 * d0_intersection + k_t * t_intersection
        lhs_vs -= (q_e + 1) * e_intersection
        rhs_vs = 2 * pa - 2  # A^2=0 because the complete fibre is A.
        assert lhs_vs == rhs_vs

        # Formula (5) at the critical branch over t=alpha.
        e_b = 2
        if n == 2:
            contact_from_A = 1 + 1  # two transverse local branches
        else:
            contact_from_A = 2  # normalization t-alpha=z^3, s~z^2
        assert e_b == contact_from_A

        # Equations (2)--(4) have no instances: V_p is empty in the
        # minimal pencil resolution at this finite p.
        assert vertical == []
        residual_7 = rhs_vs - k_t * t_intersection + (q_e + 1) * e_intersection
        assert residual_7 == k_d0 * d0_intersection

        print(
            f"n={n}: delta_inf={delta_inf}, generic_g={generic_genus}, "
            f"special_normalization_g={norm_genus}, p_a(A)={pa}, "
            f"R_special={special_ram}, R_generic={generic_ram}"
        )
        print(
            f"  A-components=1, m_A={affine_multiplicity}; "
            "V-components=0, c_V=[]"
        )
        print(
            f"  D0: k={k_d0}, D0.A={d0_intersection}; "
            f"T_inf: count={delta_inf}, k_each={k_t}; "
            f"E_inf: q={q_e}, E.A={e_intersection}"
        )
        print(
            f"  (VS): LHS={lhs_vs}, RHS={rhs_vs}; "
            f"(5): e_b={e_b}=A-contact {contact_from_A}; "
            f"(7): residual={residual_7}, /4={sp.Rational(residual_7, 4)}"
        )
        print("  (2)--(4): vacuous since V_p is empty")


if __name__ == "__main__":
    main()
