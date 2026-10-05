#!/usr/bin/env python3
"""Exact checks for the nodal formal normal form and its localized control."""

import argparse
import json
from pathlib import Path

import sympy as sp


def verify():
    s, t, A, w, p, q = sp.symbols("s t A w p q")
    checks = []

    def check(label, predicate):
        if not predicate:
            raise AssertionError(label)
        checks.append(label)

    def zero(label, expression):
        check(label, sp.cancel(expression) == 0)

    def jac(left, right, variables=(s, t)):
        return sp.det(sp.Matrix([left, right]).jacobian(variables))

    def cut(expression, order):
        polynomial = sp.Poly(sp.expand(expression), s)
        return sp.expand(sum(coefficient*s**i for (i,), coefficient in polynomial.terms()
                             if i <= order))

    def hensel(P, Q, order):
        W = t
        for n in range(1, order + 1):
            residual = cut(W**3 - (3*P - 2)*W + 2*Q, n)
            W = sp.expand(W - residual.coeff(s, n)*s**n/2)
        return W

    h = 1 + sp.Rational(3, 2)*s
    P = t**2/h**2 - s
    Q = t**3/h**3 - t
    zero("rational_full_jacobian_one", jac(P, Q) - 1)
    zero("whole_central_P", P.subs(s, 0) - t**2)
    zero("whole_central_Q", Q.subs(s, 0) - (t**3 - t))
    check("two_distinct_node_preimages", tuple(F.subs({s: 0, t: 1}) for F in (P, Q)) ==
          tuple(F.subs({s: 0, t: -1}) for F in (P, Q)) == (1, 0))
    check("transverse_node_tangents", sp.det(sp.Matrix([[2, 2], [-2, 2]])) == 8)
    zero("genuine_P_pole_order_two", (sp.cancel(h**2*P)).subs(s, -sp.Rational(2, 3)) - t**2)
    zero("genuine_Q_pole_order_three", (sp.cancel(h**3*Q)).subs(s, -sp.Rational(2, 3)) - t**3)

    U = s + sp.Rational(3, 4)*s**2
    V = t/h
    zero("correction_jacobian_one", jac(U, V) - 1)
    zero("square_root_removed", 1 + 3*U - h**2)
    zero("corrected_P", V**2 + sp.Rational(2, 3)*(1 - h) - P)
    zero("corrected_Q", V**3 - h*V - Q)

    Gp = w**2 + sp.Rational(2, 3)*(1 - A)
    Gq = w**3 - A*w
    cubic = w**3 - (3*p - 2)*w + 2*q
    zero("full_normalizer_cubic", cubic.subs({p: Gp, q: Gq}))
    zero("normalizer_A_reconstruction", 1 + sp.Rational(3, 2)*(w**2 - Gp) - A)
    zero("normalizer_volume_factor", jac(Gp, Gq, (A, w)) - sp.Rational(2, 3)*A)
    zero("original_coordinate_volume", jac(sp.Rational(2, 3)*(A - 1), A*w, (A, w)) -
         sp.Rational(2, 3)*A)
    zero("rational_cubic_root", cubic.subs({p: P, q: Q, w: V}, simultaneous=True))

    basal = w**3 - (3*t**2 - 2)*w + 2*(t**3 - t)
    zero("entire_line_root", basal.subs(w, t))
    zero("entire_line_simple_root", sp.diff(basal, w).subs(w, t) - 2)
    zero("base_cubic_factorization", basal - (w - t)*(w*w + t*w - 2*t*t + 2))
    b = sp.Function("b")(t)
    p1, q1 = -1 + 2*t*b, -sp.Rational(3, 2)*t + (3*t*t - 1)*b
    zero("all_free_first_corrections", (3*t*t - 1)*p1 - 2*t*q1 - 1)
    zero("first_selected_root_correction", (3*t*p1 - 2*q1)/2 - b)

    order = 5
    Pr = sp.series(P, s, 0, order + 1).removeO()
    Qr = sp.series(Q, s, 0, order + 1).removeO()
    Wr = hensel(Pr, Qr, order)
    zero("rational_Hensel_matches_independent_root", Wr - sp.series(V, s, 0, order + 1).removeO())
    Ar = cut(1 + sp.Rational(3, 2)*(Wr**2 - Pr), order)
    zero("rational_Hensel_A", Ar - h)
    zero("rational_normal_form_U", cut((Ar**2 - 1)/3, order) - U)

    # All higher t-powers occur in this independent exact symplectic correction.
    Uh = s*(1 + s*t*t)**3
    Vh = t/(1 + s*t*t)**2
    zero("higher_t_correction_exact_jacobian", jac(Uh, Vh) - 1)
    Ah = cut(sum(sp.binomial(sp.Rational(1, 2), k)*(3*Uh)**k
                 for k in range(order + 1)), order)
    Vjet = sp.series(Vh, s, 0, order + 1).removeO().expand()
    Ph = cut(Vjet**2 + sp.Rational(2, 3)*(1 - Ah), order)
    Qh = cut(Vjet**3 - Ah*Vjet, order)
    Wh = hensel(Ph, Qh, order)
    zero("higher_t_Hensel_reconstructs_independent_V", Wh - Vjet)
    Aback = cut(1 + sp.Rational(3, 2)*(Wh**2 - Ph), order)
    zero("higher_t_Hensel_reconstructs_A", Aback - Ah)
    zero("higher_t_normal_form_reconstructs_U", cut((Aback**2 - 1)/3, order) - cut(Uh, order))
    zero("higher_t_completion_jacobian_to_order", cut(jac(Ph, Qh) - 1, order - 1))
    check("higher_t_terms_not_discarded", sp.degree(Ph.coeff(s, order), t) > 2 and
          sp.degree(Qh.coeff(s, order), t) > 3)

    # Polynomial data with every point of the central line etale, but not J=1 globally.
    Pn = t*t - s
    Qn = t**3 - t - sp.Rational(3, 2)*s*t + s*s
    zero("negative_control_full_jacobian", jac(Pn, Qn) - (1 + s*(sp.Rational(3, 2) - 4*t)))
    check("global_jacobian_mutation_detected", sp.cancel(jac(Pn, Qn) - 1) != 0)
    cn = sp.expand(cubic.subs({p: Pn, q: Qn}, simultaneous=True))
    disc = sp.discriminant(cn, s)
    zero("negative_control_discriminant", disc -
         (w - t)*(9*(w - t) - 8*(w*w + t*w - 2*t*t + 2)))
    check("negative_control_simple_discriminant_factor", sp.rem(disc, w - t, w) == 0 and
          sp.rem(sp.diff(disc, w), w - t, w) == -16)
    check("negative_control_primitive_quadratic", sp.Poly(cn, s).LC() == 2)
    Wn = hensel(Pn, Qn, order)
    zero("irreducible_negative_control_has_formal_root", cut(Wn**3 - (3*Pn - 2)*Wn + 2*Qn, order))

    # Actual polynomial automorphism; no nodal identification is imposed.
    Pa, Qa = s + t*t, t
    zero("polynomial_positive_jacobian", jac(Pa, Qa) - 1)
    for label, expr, expected, subst in [
        ("positive_source_s", p - q*q, s, {p: Pa, q: Qa}),
        ("positive_source_t", q, t, {p: Pa, q: Qa}),
        ("positive_target_P", Pa, p, {s: p - q*q, t: q}),
        ("positive_target_Q", Qa, q, {s: p - q*q, t: q})]:
        zero(label, expr.subs(subst, simultaneous=True) - expected)
    ca = sp.expand(cubic.subs({p: Pa, q: Qa}, simultaneous=True))
    check("positive_Keller_cubic_primitive_linear_parameter", sp.degree(ca, s) == 1 and
          sp.gcd(ca.coeff(s, 1), ca.subs(s, 0)) == 1)
    check("cuspidal_slice_mutation_has_zero_tangent", [sp.diff(F, t).subs(t, 0)
          for F in (t*t, t**3)] == [0, 0])

    return {"status": "PASS", "arithmetic": "Q; sympy " + sp.__version__,
            "checks": checks, "total_checks": len(checks), "formal_reconstruction_order": order,
            "scope": "All-order argument is in result.md; bounded checks verify exact examples and reconstruction.",
            "nonclaims": "No polynomial nodal completion is constructed or excluded; JC2 remains open."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = verify()
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "total_checks", "formal_reconstruction_order")}, indent=2))
