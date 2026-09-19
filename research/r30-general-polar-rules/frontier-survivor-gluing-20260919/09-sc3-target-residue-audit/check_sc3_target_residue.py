#!/usr/bin/env python3
"""Exact residue/normalization audit for the supplied SC-3 trace divisor.

This checker starts from the frozen SC-3 packet and trace note, reconstructs the
normalization of the target divisor Delta=0, and computes the residues of the
three trace two-forms along that divisor.  It proves only an instance-level
non-exactness statement on the normalized affine discriminant; it does not
identify the target-complement de Rham class or transfer the result to JC2.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


PACKET_REL = (
    "research/r30-general-polar-rules/frontier-survivor-gluing-20260919/"
    "07-strong-global-control-and-second-cohomology.md"
)
PACKET_SHA256 = "7ac16acacb2a98831010cf538235114917b8ce691ceb99368d1e7ce7d8946415"
TRACE_NOTE_REL = (
    "research/r30-general-polar-rules/frontier-survivor-gluing-20260919/"
    "08-sc3-trace-replay/08-sc3-field-trace-replay.md"
)
TRACE_NOTE_SHA256 = "2215fba8c80818abe7554794ba55e066731781567dded7cedccd199def21343a"


def _zero(expr: sp.Expr, label: str) -> None:
    if sp.expand(expr) != 0:
        raise AssertionError(f"{label}: expected zero, got {sp.factor(expr)}")


def _monic(expr: sp.Expr, variable: sp.Symbol) -> sp.Poly:
    return sp.Poly(expr, variable, domain=sp.QQ).monic()


def _main() -> dict[str, object]:
    repo = Path(__file__).resolve().parents[4]
    packet = repo / PACKET_REL
    trace_note = repo / TRACE_NOTE_REL
    packet_hash = hashlib.sha256(packet.read_bytes()).hexdigest()
    trace_note_hash = hashlib.sha256(trace_note.read_bytes()).hexdigest()
    if packet_hash != PACKET_SHA256:
        raise RuntimeError(
            f"frozen packet hash mismatch: expected {PACKET_SHA256}, got {packet_hash}"
        )
    if trace_note_hash != TRACE_NOTE_SHA256:
        raise RuntimeError(
            "frozen trace-note hash mismatch: "
            f"expected {TRACE_NOTE_SHA256}, got {trace_note_hash}"
        )

    U, V, t, z = sp.symbols("U V t z")
    delta = sp.expand(
        U**4
        + 8 * U**3 * V
        - 2 * U**3
        + 24 * U**2 * V**2
        - 6 * U**2 * V
        + U**2
        + 8 * U * V**3
        - 2 * U * V
        + 4 * V**4
        - 4 * V**3
        + V**2
    )
    E = sp.expand(2 * t**4 - 4 * t**3 + 6 * t**2 - 2 * t + 1)
    U_t = sp.cancel((t - 1) ** 2 / E)
    V_t = sp.cancel(t**2 * (t - 1) ** 2 / E)

    # The double-root equations give a rational parametrization of Delta=0.
    _zero(sp.together(delta.subs({U: U_t, V: V_t})), "Delta on normalization")
    if sp.gcd(sp.Poly(E, t), sp.Poly(sp.diff(E, t), t)).degree() != 0:
        raise AssertionError("E is not squarefree")
    if sp.gcd(sp.Poly(E, t), sp.Poly(t * (t - 1), t)).degree() != 0:
        raise AssertionError("E shares an affine branch parameter with t=0 or t=1")

    # The parameter is a function-field coordinate away from the displayed
    # denominator loci.  This supplies the normalization adapter used below.
    L = sp.expand(4 * U + 2 * V - 1)
    t_inverse = sp.cancel(
        (3 * U**2 - L * (U + V)) / (2 * U * (3 * U - L))
    )
    _zero(
        sp.together(t_inverse.subs({U: U_t, V: V_t}) - t),
        "normalization function-field inverse",
    )

    # No finite singular parameter is hidden beyond t=0 and t=1.  Pulling
    # back the two target partials gives the displayed common factor; the two
    # residual cubics are coprime.
    delta_u = sp.diff(delta, U)
    delta_v = sp.diff(delta, V)
    du_pull = sp.cancel(delta_u.subs({U: U_t, V: V_t}))
    dv_pull = sp.cancel(delta_v.subs({U: U_t, V: V_t}))
    du_num, du_den = du_pull.as_numer_denom()
    dv_num, dv_den = dv_pull.as_numer_denom()
    residual_u = 4 * t**3 - 3 * t**2 + 3 * t - 1
    residual_v = 2 * t**3 - 6 * t**2 + 6 * t - 5
    _zero(
        sp.expand(du_num + 12 * t**3 * (t - 1) ** 3 * residual_u),
        "Delta_U pullback numerator",
    )
    _zero(
        sp.expand(dv_num + 12 * t**3 * (t - 1) ** 3 * residual_v),
        "Delta_V pullback numerator",
    )
    if sp.factor(du_den) != sp.factor(E**3) or sp.factor(dv_den) != sp.factor(E**3):
        raise AssertionError("target derivative pullbacks have unexpected denominators")
    if sp.gcd(sp.Poly(residual_u, t), sp.Poly(residual_v, t)).degree() != 0:
        raise AssertionError("residual derivative cubics have a common finite root")

    affine_singular_points = [(sp.Integer(1), sp.Integer(0)), (sp.Integer(0), sp.Integer(0)), (sp.Integer(0), sp.Rational(1, 2))]
    for point in affine_singular_points:
        if delta.subs({U: point[0], V: point[1]}) != 0:
            raise AssertionError(f"Delta does not vanish at {point}")
        if delta_u.subs({U: point[0], V: point[1]}) != 0 or delta_v.subs({U: point[0], V: point[1]}) != 0:
            raise AssertionError(f"Delta is not singular at {point}")
    if sp.limit(U_t, t, sp.oo) != 0 or sp.limit(V_t, t, sp.oo) != sp.Rational(1, 2):
        raise AssertionError("t=infinity does not map to the claimed affine singular point")
    if (U_t.subs(t, 0), V_t.subs(t, 0)) != (1, 0):
        raise AssertionError("t=0 does not map to (1,0)")
    if (U_t.subs(t, 1), V_t.subs(t, 1)) != (0, 0):
        raise AssertionError("t=1 does not map to (0,0)")

    # Roots of E are the four points at infinity of the affine discriminant:
    # both target coordinates have a pole there, and E has simple roots.
    if sp.gcd(sp.Poly(E, t), sp.Poly((t - 1) ** 2, t)).degree() != 0:
        raise AssertionError("U numerator cancels a point of E")
    if sp.gcd(sp.Poly(E, t), sp.Poly(t**2 * (t - 1) ** 2, t)).degree() != 0:
        raise AssertionError("V numerator cancels a point of E")

    trace_numerators = [
        18 * U * (U + 2 * V - 1),
        9 * (U**2 + 6 * U * V - U + 2 * V**2 - V),
        18 * V * (U + 2 * V - 1),
    ]
    residues = []
    for index, numerator in enumerate(trace_numerators):
        # For omega=N/Delta*dU wedge dV, the residue on the smooth part of
        # Delta=0 is (N/Delta_V)dU.  Pull it to the normalization.
        residue_form = sp.factor(
            sp.cancel(
                (numerator.subs({U: U_t, V: V_t}) / delta_v.subs({U: U_t, V: V_t}))
                * sp.diff(U_t, t)
            )
        )
        expected = sp.factor(-9 * t**index / E)
        _zero(
            sp.together(residue_form - expected),
            f"normalized residue rho_{index + 1}",
        )
        if sp.gcd(sp.Poly(t**index, t), sp.Poly(E, t)).degree() != 0:
            raise AssertionError(f"rho_{index + 1} has a vanishing E-root numerator")
        residues.append(str(residue_form))

    # At t=infinity each residue form is regular; all its finite poles are the
    # simple E-roots.  A rational derivative has zero residue at every pole,
    # so these nonzero residues certify non-exactness on the normalized affine
    # discriminant.  This is intentionally weaker than target-complement H^2.
    for index in range(3):
        transformed = sp.factor(
            (-9 * t**index / E).subs(t, 1 / z) * (-z ** (-2))
        )
        expected_inf = sp.factor(
            9 * z ** (2 - index) / (2 - 4 * z + 6 * z**2 - 2 * z**3 + z**4)
        )
        _zero(
            sp.together(transformed - expected_inf),
            f"rho_{index + 1} at infinity",
        )
        infinity_limit = sp.limit(transformed, z, 0)
        if infinity_limit.is_finite is not True:
            raise AssertionError(f"rho_{index + 1} has an infinity pole")

    code_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    return {
        "schema": "jc2.sc3.target-residue-audit.v1",
        "status": "PASS_EXACT_NORMALIZED_RESIDUES_WITH_SCOPE",
        "packet": PACKET_REL,
        "packet_sha256": packet_hash,
        "trace_note": TRACE_NOTE_REL,
        "trace_note_sha256": trace_note_hash,
        "code_sha256": code_hash,
        "normalization": {
            "parameter": "t",
            "E": str(E),
            "U": str(U_t),
            "V": str(V_t),
            "function_field_inverse": str(t_inverse),
            "affine_singular_points": [
                [str(point[0]), str(point[1])] for point in affine_singular_points
            ],
            "infinity_parameter_points": "the four simple roots of E",
        },
        "residues": residues,
        "interpretation": {
            "normalized_affine_discriminant": "Each pulled-back trace residue has nonzero simple residues at the four E-roots and is regular at t=infinity, hence is not an exact rational differential on the normalized affine discriminant.",
            "target_complement": "The normalization residue data do not by themselves prove a nonzero target-complement de Rham H^2 class for the singular divisor Delta=0.",
        },
        "nonclaims": [
            "No second-chart fiberwise statement over 4U+2V-1=0.",
            "No target-complement residue-map injectivity theorem.",
            "No source-uniform transfer beyond this displayed quadratic-net instance.",
            "No polynomial Keller counterexample and no unrestricted JC2 conclusion.",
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
        default=Path(__file__).with_name("sc3-target-residue-audit.json"),
    )
    args = parser.parse_args()
    receipt = _main()
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
