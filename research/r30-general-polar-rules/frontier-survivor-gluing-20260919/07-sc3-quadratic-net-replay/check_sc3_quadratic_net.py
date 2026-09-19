#!/usr/bin/env python3
"""Bounded exact SC-3 replay for the quadratic net in packet 07.

This is an instance checker, not a source-uniform geometry proof.  Every
calculation below is over QQ using exact SymPy polynomial arithmetic.  The
packet hash is checked before the receipt is emitted so that the replay does
not silently drift to a different author file.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
from pathlib import Path

import sympy as sp


BASE_COMMIT = "1da8f5b17a4dd81c3031acb327cca77dda90c5c3"
PACKET_REL = (
    "research/r30-general-polar-rules/frontier-survivor-gluing-20260919/"
    "07-strong-global-control-and-second-cohomology.md"
)
PACKET_SHA256 = "7ac16acacb2a98831010cf538235114917b8ce691ceb99368d1e7ce7d8946415"


def _text(expr: sp.Expr) -> str:
    """Stable compact form for exact expressions in the JSON receipt."""

    return str(sp.factor(expr))


def _assert_zero(expr: sp.Expr, label: str) -> None:
    if sp.expand(expr) != 0:
        raise AssertionError(f"{label}: expected zero, got {sp.factor(expr)}")


def _assert_equal(actual: sp.Expr, expected: sp.Expr, label: str) -> None:
    _assert_zero(actual - expected, label)


def _t_order(expr: sp.Expr, t: sp.Symbol, z: sp.Symbol) -> int:
    poly = sp.Poly(sp.expand(expr), t, z, domain=sp.QQ)
    if poly.is_zero:
        raise AssertionError("t-order is undefined for the zero polynomial")
    return min(mon[0] for mon, _coeff in poly.terms())


def _homogenize(expr: sp.Expr, affine: tuple[sp.Symbol, sp.Symbol], z: sp.Symbol,
                degree: int) -> sp.Expr:
    x, y = affine
    poly = sp.Poly(expr, x, y, domain=sp.QQ)
    return sp.expand(
        sum(
            coeff * x**mon[0] * y**mon[1] * z ** (degree - sum(mon))
            for mon, coeff in poly.terms()
        )
    )


def _primitive_positive(expr: sp.Expr, variables: tuple[sp.Symbol, ...]) -> tuple[int, sp.Expr]:
    content, primitive = sp.Poly(expr, *variables, domain=sp.ZZ).primitive()
    if primitive.LC() < 0:
        primitive = -primitive
    return int(content), primitive.as_expr()


def _main() -> dict[str, object]:
    repo = Path(__file__).resolve().parents[4]
    packet = repo / PACKET_REL
    packet_sha = hashlib.sha256(packet.read_bytes()).hexdigest()
    if packet_sha != PACKET_SHA256:
        raise RuntimeError(
            "frozen packet hash mismatch: "
            f"expected {PACKET_SHA256}, got {packet_sha}"
        )

    X1, X2, X3 = sp.symbols("X1 X2 X3")
    x, y = sp.symbols("x y")
    A, B = sp.symbols("A B")
    t, z = sp.symbols("t z")

    Q1 = 3 * X1**2 - X1 * X2 - X1 * X3 - X2 * X3
    Q2 = 3 * X2**2 - X1 * X2 - X1 * X3 - X2 * X3
    Q3 = 3 * X3**2 - X1 * X2 - X1 * X3 - X2 * X3
    q = sp.expand(Q1 + 2 * Q2 + 3 * Q3)
    h = [
        (X1 - X3) ** 2,
        (X1 - X3) * (X2 - X3),
        (X2 - X3) ** 2,
    ]
    q_matrix = sp.Matrix([[3, -3, -3], [-3, 6, -3], [-3, -3, 9]])
    _assert_equal(
        (sp.Matrix([X1, X2, X3]).T * q_matrix * sp.Matrix([X1, X2, X3]))[0],
        q,
        "symmetric matrix for q",
    )
    q_matrix_det = q_matrix.det()
    if q_matrix_det == 0:
        raise AssertionError("selected conic is singular")

    # The selected q, Q1, Q2 are a basis of the net.  The determinant is
    # computed with rows in the (Q1,Q2,Q3) basis.
    basis_det = sp.det(sp.Matrix([[1, 2, 3], [1, 0, 0], [0, 1, 0]]))
    if basis_det == 0:
        raise AssertionError("selected net basis is singular")

    # Derive the ramification cubic from the affine Jacobian, rather than
    # inserting a precomputed cubic as an assumption.
    chart3 = {X3: 1, X1: x, X2: y}
    q_aff = sp.expand(q.subs(chart3))
    U_aff = sp.cancel(Q1.subs(chart3) / q_aff)
    V_aff = sp.cancel(Q2.subs(chart3) / q_aff)
    J_aff = sp.cancel(
        sp.diff(U_aff, x) * sp.diff(V_aff, y)
        - sp.diff(U_aff, y) * sp.diff(V_aff, x)
    )
    jacobian_cubic = sp.cancel(J_aff * q_aff**3)
    jac_content, r_aff = _primitive_positive(jacobian_cubic, (x, y))
    r_hom = _homogenize(r_aff, (x, y), X3, 3).subs({x: X1, y: X2})
    r_hom = sp.expand(r_hom)
    lam = sp.cancel(jacobian_cubic / r_aff)
    if jac_content != 54 or lam != -54:
        raise AssertionError("unexpected primitive Jacobian normalization")
    _assert_equal(r_hom.subs(X3, 1), r_aff.subs({x: X1, y: X2}), "homogenization")

    # Verify the homogeneous identity in all three standard affine charts;
    # the signs are the coefficients of Omega in the indicated coordinates.
    chart_identity = {}
    for name, fixed, coords, omega_sign in (
        ("X3=1", X3, (X1, X2), 1),
        ("X2=1", X2, (X1, X3), -1),
        ("X1=1", X1, (X2, X3), 1),
    ):
        a, b = coords
        sub = {fixed: 1}
        q_chart = sp.expand(q.subs(sub))
        U_chart = sp.cancel(Q1.subs(sub) / q_chart)
        V_chart = sp.cancel(Q2.subs(sub) / q_chart)
        J_chart = sp.cancel(
            sp.diff(U_chart, a) * sp.diff(V_chart, b)
            - sp.diff(U_chart, b) * sp.diff(V_chart, a)
        )
        residual = sp.cancel(
            J_chart * q_chart**3 - lam * omega_sign * r_hom.subs(sub)
        )
        _assert_zero(residual, f"homogeneous Jacobian identity in {name}")
        chart_identity[name] = {
            "omega_coefficient": omega_sign,
            "residual": _text(residual),
        }

    # Node and local transversality in X3=1, centered at p=(1,1).
    r_aff_xy = sp.expand(r_aff.subs({x: x, y: y}))
    r_center = sp.expand(r_aff_xy.subs({x: A + 1, y: B + 1}))
    q_center = sp.expand(q_aff.subs({x: A + 1, y: B + 1}))
    r_grad_at_p = [sp.diff(r_aff_xy, v).subs({x: 1, y: 1}) for v in (x, y)]
    q_grad_at_p = [sp.diff(q_aff, v).subs({x: 1, y: 1}) for v in (x, y)]
    if r_aff_xy.subs({x: 1, y: 1}) != 0 or any(r_grad_at_p):
        raise AssertionError("p is not a singular point of R")
    if q_aff.subs({x: 1, y: 1}) != 0 or all(v == 0 for v in q_grad_at_p):
        raise AssertionError("q is not a smooth conic through p")

    hessian = sp.hessian(r_aff_xy, (x, y)).subs({x: 1, y: 1})
    tangent_cone = sp.Poly(
        sp.expand(r_center.subs({A: t * A, B: t * B})), t, domain=sp.QQ[A, B]
    ).coeff_monomial(t**2)
    tangent_cone = sp.expand(tangent_cone)
    tangent_discriminant = sp.discriminant(tangent_cone, B)
    if hessian.det() != 12 or tangent_cone != 2 * A**2 - 2 * A * B + 2 * B**2:
        raise AssertionError("ordinary-node Hessian/tangent-cone certificate failed")
    if tangent_discriminant == 0:
        raise AssertionError("node tangent cone is not reduced")
    q_linear = sp.Poly(
        sp.expand(q_center.subs({A: t * A, B: t * B})), t, domain=sp.QQ[A, B]
    ).coeff_monomial(t)
    q_tangent = sp.cancel(q_linear / (-6))
    tangent_gcd = sp.gcd(
        sp.Poly(tangent_cone, A, B, domain=sp.QQ),
        sp.Poly(q_tangent, A, B, domain=sp.QQ),
    ).as_expr()
    if q_linear != -6 * A or tangent_gcd != 1:
        raise AssertionError("q tangent is not transverse to both node branches")

    # Exact residual intersection certificate after removing the p factor.
    resultant_B = sp.factor(sp.resultant(r_center, q_center, B))
    resultant_A = sp.factor(sp.resultant(r_center, q_center, A))
    F = 5 * A**4 - 8 * A**3 + 24 * A**2 + 32 * A + 16
    G = 5 * B**4 + 8 * B**3 + 12 * B**2 + 8 * B + 8
    _assert_equal(resultant_B, 9 * A**2 * F, "centered resultant in B")
    _assert_equal(resultant_A, 18 * B**2 * G, "centered resultant in A")
    gcd_F_Fprime = sp.gcd(sp.Poly(F, A), sp.Poly(sp.diff(F, A), A)).as_expr()
    gcd_G_Gprime = sp.gcd(sp.Poly(G, B), sp.Poly(sp.diff(G, B), B)).as_expr()
    if gcd_F_Fprime != 1 or gcd_G_Gprime != 1:
        raise AssertionError("residual quartic is not squarefree")
    if F.subs(A, 0) == 0 or G.subs(B, 0) == 0:
        raise AssertionError("residual factor still contains the node coordinate")
    if sp.gcd(sp.Poly(r_center, A, B), sp.Poly(q_center, A, B)).as_expr() != 1:
        raise AssertionError("R and C have a common affine component")

    # There is no residual intersection at the line X3=0.
    r_infinity = sp.expand(r_hom.subs(X3, 0))
    q_infinity = sp.expand(q.subs(X3, 0))
    infinity_gcd = sp.gcd(
        sp.Poly(r_infinity, X1, X2), sp.Poly(q_infinity, X1, X2)
    ).as_expr()
    infinity_resultant = sp.factor(sp.resultant(r_infinity, q_infinity, X2))
    if infinity_gcd != 1 or infinity_resultant != 45 * X1**6:
        raise AssertionError("line-at-infinity intersection certificate failed")

    # The linear subresultant gives the unique residual B-coordinate.  Its
    # substitutions and the Jacobian GCD certify simple intersections.
    subresultants_B = sp.subresultants(r_center, q_center, B)
    linear_subresultant = sp.expand(subresultants_B[-2])
    expected_linear = -12 * A**2 * B + 3 * A**3 - 12 * A**2 - 12 * A
    _assert_equal(linear_subresultant, expected_linear, "linear subresultant")
    B_of_A = (A**2 - 4 * A - 4) / (4 * A)
    _assert_equal(
        q_center.subs(B, B_of_A), 3 * F / (8 * A**2), "q on residual subresultant"
    )
    _assert_equal(
        r_center.subs(B, B_of_A), (A + 2) * F / (16 * A**2),
        "r on residual subresultant",
    )
    local_jacobian = sp.expand(
        sp.diff(r_center, A) * sp.diff(q_center, B)
        - sp.diff(r_center, B) * sp.diff(q_center, A)
    )
    local_jacobian_sub = sp.factor(local_jacobian.subs(B, B_of_A))
    local_jacobian_num, local_jacobian_den = sp.together(local_jacobian_sub).as_numer_denom()
    jacobian_residual_gcd = sp.gcd(
        sp.Poly(F, A), sp.Poly(local_jacobian_num, A)
    ).as_expr()
    if jacobian_residual_gcd != 1:
        raise AssertionError("residual intersection Jacobian has a common factor")

    # Blow-up order tables in the two charts A=t, B=t*z and A=t*z, B=t.
    h_centered = [A**2, A * B, B**2]
    blowup = {}
    for name, substitution, omega_factor in (
        ("A=t,B=t*z", {A: t, B: t * z}, t),
        ("A=t*z,B=t", {A: t * z, B: t}, -t),
    ):
        r_pull = sp.expand(r_center.subs(substitution))
        q_pull = sp.expand(q_center.subs(substitution))
        r_order = _t_order(r_pull, t, z)
        q_order = _t_order(q_pull, t, z)
        if (r_order, q_order) != (2, 1):
            raise AssertionError(f"unexpected strict-transform orders in {name}")
        r_strict = sp.cancel(r_pull / t**2)
        q_strict = sp.cancel(q_pull / t)
        rows = []
        for index, h_center in enumerate(h_centered, start=1):
            h_pull = sp.expand(h_center.subs(substitution))
            beta_num = sp.expand(h_pull * omega_factor)
            beta_den = sp.expand(r_pull * q_pull)
            b_num = sp.expand(h_pull * q_pull**2)
            b_den = sp.expand(r_pull**2)
            beta_num_order = _t_order(beta_num, t, z)
            beta_den_order = _t_order(beta_den, t, z)
            b_num_order = _t_order(b_num, t, z)
            b_den_order = _t_order(b_den, t, z)
            if (beta_num_order, beta_den_order, b_num_order, b_den_order) != (
                3,
                3,
                4,
                4,
            ):
                raise AssertionError(f"unexpected beta/b order in {name}, h{index}")
            _assert_equal(
                sp.cancel(beta_den / t**3), r_strict * q_strict,
                f"beta residual denominator {name}, h{index}",
            )
            _assert_equal(
                sp.cancel(b_den / t**4), r_strict**2,
                f"b residual denominator {name}, h{index}",
            )
            rows.append(
                {
                    "h": index,
                    "h_order": _t_order(h_pull, t, z),
                    "beta_numerator_order": beta_num_order,
                    "beta_denominator_order": beta_den_order,
                    "b_numerator_order": b_num_order,
                    "b_denominator_order": b_den_order,
                }
            )
        blowup[name] = {
            "r_strict_order": r_order,
            "q_strict_order": q_order,
            "omega_pullback_factor": _text(omega_factor),
            "residual_poles": "only strict transforms of R and C",
            "beta_regular_on_XK": True,
            "b_regular_on_XK": True,
            "rows": rows,
        }

    # The supplied b_i relation is checked symbolically at the rational
    # coefficient level; Omega is the common projective two-form factor.
    b_omega_relations = []
    for h_i in h:
        b_i = sp.cancel(h_i * q**2 / r_hom**2)
        beta_i_coeff = sp.cancel(h_i / (r_hom * q))
        relation = sp.cancel(b_i * lam * r_hom / q**3 - lam * beta_i_coeff)
        _assert_zero(relation, "b_i omega = lambda beta_i")
        b_omega_relations.append(_text(relation))

    script_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    return {
        "schema": "jc2.sc3.quadratic-net-replay.v1",
        "status": "PASS_EXACT_SC3_REPLAY",
        "base_commit": BASE_COMMIT,
        "packet": PACKET_REL,
        "packet_sha256": packet_sha,
        "code_sha256": script_hash,
        "scope": {
            "q": "Q1 + 2*Q2 + 3*Q3",
            "q1": "Q1",
            "q2": "Q2",
            "basis_change_determinant": str(basis_det),
            "lambda": str(lam),
            "r_affine_X3_1": _text(r_aff),
            "r_homogeneous": _text(r_hom),
            "h": [_text(item) for item in h],
        },
        "checks": {
            "q_conic": {
                "q_at_p": _text(q.subs({X1: 1, X2: 1, X3: 1})),
                "symmetric_matrix_determinant": str(q_matrix_det),
                "gradient_q_affine_at_p": [str(v) for v in q_grad_at_p],
            },
            "ordinary_node_and_transversality": {
                "r_at_p": "0",
                "gradient_r_affine_at_p": [str(v) for v in r_grad_at_p],
                "hessian_at_p": [[str(v) for v in row] for row in hessian.tolist()],
                "hessian_determinant": str(hessian.det()),
                "tangent_cone": _text(tangent_cone),
                "tangent_cone_discriminant_in_B": _text(tangent_discriminant),
                "q_linear_part": _text(q_linear),
                "tangent_cone_gcd_q_tangent": _text(tangent_gcd),
            },
            "homogeneous_jacobian_identity": chart_identity,
            "intersections": {
                "resultant_in_B": _text(resultant_B),
                "resultant_in_A": _text(resultant_A),
                "residual_F": _text(F),
                "residual_G": _text(G),
                "gcd_F_Fprime": _text(gcd_F_Fprime),
                "gcd_G_Gprime": _text(gcd_G_Gprime),
                "linear_subresultant_in_B": _text(linear_subresultant),
                "B_of_A": _text(B_of_A),
                "q_on_residual_subresultant": _text(q_center.subs(B, B_of_A)),
                "r_on_residual_subresultant": _text(r_center.subs(B, B_of_A)),
                "local_jacobian_on_residual_subresultant": _text(local_jacobian_sub),
                "local_jacobian_numerator": _text(local_jacobian_num),
                "gcd_F_local_jacobian_numerator": _text(jacobian_residual_gcd),
                "infinity_r": _text(r_infinity),
                "infinity_q": _text(q_infinity),
                "infinity_gcd": _text(infinity_gcd),
                "infinity_resultant_in_X2": _text(infinity_resultant),
                "residual_intersection_count": 4,
                "simple_residual_intersections": True,
            },
            "blowup_orders_and_regularities": blowup,
            "b_omega_equals_lambda_beta": b_omega_relations,
        },
        "exact_scope": [
            "one explicit rational conic q in the displayed quadratic net",
            "the displayed homogeneous Jacobian identity for q1=Q1 and q2=Q2",
            "the two standard centered blowup charts at p",
            "the four residual R-tilde/C-tilde intersections for this q",
        ],
        "nonclaims": [
            "No trace of b_i was computed and no trace nonvanishing is claimed.",
            "No claim that the source X_K is A2 or polynomially parametrized was made.",
            "No source-uniform statement for every generic conic was certified by this instance replay.",
            "No de Rham basis or historical source reconstruction was inferred from the CAS output.",
        ],
        "environment": {
            "python": platform.python_version(),
            "sympy": sp.__version__,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--json-out",
        type=Path,
        default=Path(__file__).with_name("sc3-quadratic-net-replay.json"),
    )
    args = parser.parse_args()
    receipt = _main()
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
