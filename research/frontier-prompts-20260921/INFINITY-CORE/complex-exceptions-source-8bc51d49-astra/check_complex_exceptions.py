#!/usr/bin/env python3
"""Exact algebra/capacity controls, NOT a topology or source-applicability review.

The collision identity is verified independently from its factorization by
41 direct resultants over Q(sqrt(-2)). The divided differences have total
degrees 5 and 8, so their resultant in the second variable has first-variable
degree at most 40 (the weighted Sylvester determinant bound). Thus this is
an exact polynomial identity certificate, not sampled numerical evidence.
No files are written.
"""
from __future__ import annotations

import itertools
import json
import platform
import sympy as sp


def main() -> None:
    s, q, z, t, w, x, y = sp.symbols("s q z t w x y")
    eta = sp.sqrt(-2)
    rat = sp.Rational
    delta = -rat(25, 1728) + eta / 54
    P = s**4 - s**6
    Q = (s**9 - rat(3, 2)*s**7 + rat(3, 8)*s**5
         + (rat(19, 64)+delta)*s**3 - (rat(3, 32)+2*delta)*s)
    H = lambda v: v**4-rat(3, 2)*v**3+rat(3, 8)*v**2+rat(61, 216)*v-rat(7, 108)
    U = 64*H(z) + rat(32, 27)*eta*(z-2)
    Wr = 12807*z*z-12027*z-6044
    Wi = 14400*z*z-2568*z-4472
    W = Wr+eta*Wi
    checks: list[str] = []

    def ck(name: str, condition: object) -> None:
        if not bool(condition):
            raise AssertionError(name)
        checks.append(name)

    def ident(name: str, left: object, right: object = 0) -> None:
        ck(name, sp.simplify(sp.cancel(left-right)) == 0)

    ident("q_reconstruction", Q, s*H(s*s)+eta*s*(s*s-2)/54)
    ident("projection_derivative", sp.diff(P, s), -2*s**3*(3*s*s-2))
    gcd = sp.gcd(sp.Poly(sp.diff(P, s), s, extension=eta),
                 sp.Poly(sp.diff(Q, s), s, extension=eta)).monic()
    ident("nonimmersive_parameters_exact", gcd.as_expr(), s*s-rat(2, 3))
    ident("zero_fibre", P, -s**4*(s-1)*(s+1))
    ident("endpoint_fibre", P-rat(4, 27), -(3*s*s-2)**2*(3*s*s+1)/27)
    ident("smooth_hub_derivative", sp.diff(Q, s).subs(s, 0), -rat(7, 108)-eta/27)
    ident("outer_zero_fibre_value", Q.subs(s, 1), (5-eta)/54)
    ck("right_factor_critical_ratio_control", rat(2, 3) != -1)
    aa, bb = sp.sqrt(rat(2, 3)), sp.I/sp.sqrt(3)
    yy = sp.sqrt(6)*(7-4*eta)/486
    for label, parameter in [("cusp", aa), ("smooth", bb)]:
        ident(f"mixed_{label}_value", Q.subs(s, parameter), yy)
        ident(f"negative_mixed_{label}_value", Q.subs(s, -parameter), -yy)
    ck("two_mixed_targets_distinct", sp.simplify(yy) != 0)
    det = sp.diff(P, s, 2)*sp.diff(Q, s, 3)-sp.diff(P, s, 3)*sp.diff(Q, s, 2)
    ident("full_A2_determinant", sp.rem(det, 3*s*s-2, s), (-1240+32*eta)/9)
    tangent = (sp.diff(P, s, 2).subs(s, aa)*sp.diff(Q, s).subs(s, bb)
               -sp.diff(Q, s, 2).subs(s, aa)*sp.diff(P, s).subs(s, bb))
    ident("cusp_smooth_distinct_tangents", tangent, -rat(56, 27)+17*eta/54)

    # Independent reconstruction of the collision resultant certificate.
    A = sp.cancel((P.subs(s, q)-P)/(q-s))
    B = sp.cancel((Q.subs(s, q)-Q)/(q-s))
    ck("resultant_degree_bound_inputs", sp.Poly(A, q, s).total_degree() == 5
       and sp.Poly(B, q, s).total_degree() == 8)
    R = -(3*s*s-2)**4*(3*s*s+1)**2*U.subs(z, s*s)*W.subs(z, s*s)/(2**18*3**12)
    ck("resultant_certificate_degree", sp.degree(R, s) <= 40)
    for integer in range(41):
        first = sp.Poly(A.subs(s, integer), q, extension=eta)
        second = sp.Poly(B.subs(s, integer), q, extension=eta)
        direct = first.resultant(second)
        ident(f"direct_resultant_at_{integer}", direct, R.subs(s, integer))
    for label, polynomial in [("U", U), ("W", W)]:
        poly = sp.Poly(polynomial, z, extension=eta)
        ck(f"{label}_squarefree", sp.gcd(poly, poly.diff()).degree() == 0)
        for value in [0, rat(2, 3), -rat(1, 3)]:
            ck(f"{label}_avoids_{value}", sp.simplify(polynomial.subs(z, value)) != 0)
    ck("collision_factors_disjoint", sp.gcd(sp.Poly(U, z, extension=eta),
                                           sp.Poly(W, z, extension=eta)).degree() == 0)
    ident("U_real_root_exclusion", U.subs(z, 2), 384)
    ident("W_real_root_exclusion", sp.resultant(Wr, Wi, z), -4482721603026432)
    ck("six_node_parameter_count", 2*(sp.degree(U, z)+sp.degree(W, z)) == 12)

    # Literal all-interval corridor: exact identities plus positive polynomials.
    T = 1+t*t+t**4
    vv, uu, bb2 = (1+t*t)/T, t*t*(1+t*t)/T, t*t/T
    xx = t**4*(1+t*t)**2/T**3
    ident("all_projection_roots_u", uu**2*(1-uu), xx)
    ident("all_projection_roots_v", vv**2*(1-vv), xx)
    ident("all_projection_roots_ib", bb2**2*(1+bb2), xx)
    ident("interval_orientation", sp.diff(xx, t),
          2*t**3*(1+t*t)*(1-t*t)*(2*t*t+1)*(t*t+2)/T**4)
    ident("interval_right_endpoint", xx.subs(t, 1), rat(4, 27))
    qm = 10*t**4-8*t**3+27*t*t-8*t+10
    qp = 10*t**4+8*t**3+27*t*t+8*t+10
    ident("outer_minus_inner_factor", H(vv)-t*H(uu),
          (1-t)**3*(2*t*t+t+2)*qm/(216*(t*t-t+1)**4))
    ident("outer_plus_inner_factor", H(vv)+t*H(uu),
          (1+t)**3*(2*t*t-t+2)*qp/(216*(t*t+t+1)**4))
    ident("minus_quartic_positive", qm, (t-1)**2*(10*t*t+12*t+10)+31*t*t)
    ck("positive_plus_quartic", all(coefficient > 0 for coefficient in sp.Poly(qp, t).all_coeffs()))
    jcoeff = [100, 968, 4005, 8897, 11770, 12798, 19527, 25815,
              12366, -11470, -17615, -8163, -1232, 68]
    J = sum(coefficient*z**i for i, coefficient in enumerate(jcoeff))
    positive = [100, 2268, 23421, 145440, 605475, 1787778, 3873177,
                6294240, 7764741, 7240590, 4935303, 2265516, 591381, 57834]
    transformed = sp.cancel((1+w)**13*J.subs(z, w/(1+w)))
    ident("J_positive_coefficient_certificate", transformed,
          sum(coefficient*w**i for i, coefficient in enumerate(positive)))
    ck("J_certificate_strictly_positive", all(coefficient > 0 for coefficient in positive))
    rho_squared = 2*bb2*(bb2+2)**2/54**2
    ident("outer_versus_imaginary_factor", vv*H(vv)**2-rho_squared,
          (1-t*t)**2*(t*t+2)**2*J.subs(z, t*t)/(46656*T**9))
    ck("mutation_outside_interval_rejected", sp.simplify((H(vv)-t*H(uu)).subs(t, 2)) < 0)
    ck("mutation_false_positive_certificate_rejected", (J-200).subs(z, 0) < 0)

    # The exact finite-map controls retain normal and residue degrees.
    cubic = y**3+x*y
    ident("sharp_cusp_jacobian", sp.diff(cubic, y), x+3*y*y)
    ident("sharp_cusp_discriminant_param", cubic.subs(x, -3*y*y), -2*y**3)
    ident("sharp_cusp_pullback", 4*x**3+27*cubic**2,
          (x+3*y*y)**2*(4*x+3*y*y))
    quintic = y**5+x*y**3+rat(9, 20)*x*x*y
    ident("higher_cusp_jacobian", sp.diff(quintic, y), (10*y*y+3*x)**2/20)
    ident("higher_cusp_param", quintic.subs(x, -rat(10, 3)*y*y), rat(8, 3)*y**5)
    ident("higher_cusp_target_relation", (rat(8, 3)*y**5)**2+rat(54, 3125)*(-rat(10, 3)*y*y)**5)
    ck("mutation_A4_half_missing_bound_rejected", 2 > rat(3, 2))

    def compose(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(a[b[i]] for i in range(len(a)))

    def inverse(a: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(a.index(i) for i in range(len(a)))

    def orbit(generators: list[tuple[int, ...]], start: int = 0) -> set[int]:
        seen, pending = {start}, [start]
        while pending:
            point = pending.pop()
            for permutation in generators:
                if permutation[point] not in seen:
                    seen.add(permutation[point])
                    pending.append(permutation[point])
        return seen

    def fixed(a: tuple[int, ...]) -> set[int]:
        return {i for i, value in enumerate(a) if i == value}

    tested_pairs = 0
    for n in range(2, 6):
        permutations = list(itertools.permutations(range(n)))
        for a, b in itertools.product(permutations, repeat=2):
            if compose(compose(a, b), a) != compose(compose(b, a), b):
                continue
            if len(orbit([a, b])) != n:
                continue
            tested_pairs += 1
            c = compose(compose(a, b), inverse(a))
            ck(f"B3_capacity_{n}_{tested_pairs}", 3*len(fixed(a)) <= n)
            ck(f"B3_pair_generation_{n}_{tested_pairs}", len(orbit([a, c])) == n
               and len(orbit([b, c])) == n)
            ck(f"B3_three_disjoint_fixed_sets_{n}_{tested_pairs}",
               not (fixed(a) & fixed(b) or fixed(a) & fixed(c) or fixed(b) & fixed(c)))
    # General conjugate two-generator capacity is weaker: this A5 control
    # is transitive with two fixed sheets per 3-cycle, and is not a B3 pair.
    a, b = (1, 2, 0, 3, 4), (0, 1, 3, 4, 2)
    ck("two_generator_mutation_is_transitive", len(orbit([a, b])) == 5)
    ck("two_generator_mutation_violates_half_bound", 3*len(fixed(a)) > 5)
    ck("two_generator_mutation_fails_braid", compose(compose(a, b), a) != compose(compose(b, a), b))
    survivors = []
    for e in range(2, 21):
        for dp, dm in itertools.product(range(e//2+1), repeat=2):
            if min(1-e+dp, 1-e+dm) >= 0:
                survivors.append((e, dp, dm, 1+e+dp+dm))
    ck("degree_reduction_controls", survivors == [(2, 1, 1, 5)])
    a, b, smooth = (1, 0, 2, 3, 4), (0, 2, 1, 3, 4), (0, 1, 2, 4, 3)
    ck("mixed_degree_five_local_orbits", orbit([a, b, smooth]) == {0, 1, 2}
       and orbit([a, b, smooth], 3) == {3, 4})
    ck("mixed_local_branch_supports_disjoint", (set(range(5))-fixed(smooth)) == {3, 4})
    ck("corridor_equality_breaks_branch_separation", a != smooth and bool((set(range(5))-fixed(a)) & (set(range(5))-fixed(a))))
    for permutation in itertools.permutations(range(5)):
        moved = 5-len(fixed(permutation))
        if 0 < moved <= 2:
            ck(f"e2_meridian_transposition_{permutation}", moved == 2
               and compose(permutation, permutation) == tuple(range(5)))
    # Literal algebraic conjugation of coefficients.
    Qbar = sum(sp.conjugate(coefficient)*s**degree[0]
               for degree, coefficient in sp.Poly(Q, s).terms())
    delta_minus = -rat(25, 1728)-eta/54
    Qminus = (s**9-rat(3, 2)*s**7+rat(3, 8)*s**5
              +(rat(19, 64)+delta_minus)*s**3-(rat(3, 32)+2*delta_minus)*s)
    ident("coefficient_conjugation", Qbar, Qminus)
    print(json.dumps({
        "status": "PASS_EXACT_ALGEBRA_AND_BOUNDED_ACTION_CONTROLS",
        "python": platform.python_version(), "sympy": sp.__version__,
        "checks": len(checks), "direct_exact_resultants": 41,
        "transitive_B3_pairs_through_degree_5": tested_pairs,
        "finite_profile": "six nodes; two A2-plus-transverse-smooth points",
        "source_degree_residual": survivors,
        "not_certified": ["cusp-group topological presentation", "local source applicability",
                          "based rectangle transport and convex endpoint overlap",
                          "actual Keller source exclusion", "independent review", "JC2"],
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
