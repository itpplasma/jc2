#!/usr/bin/env python3
"""Exact certificate for the SC-3 tubular-period consequence.

The topology-to-period step is stated in the accompanying note.  This checker
replays the exact normalized residues, verifies that the four end parameters
are simple and uncancelled, and records the nonzero symbolic tube-period
coefficient.  It does not attempt to formalize analytic de Rham comparison.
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
RESIDUE_NOTE_REL = (
    "research/r30-general-polar-rules/frontier-survivor-gluing-20260919/"
    "09-sc3-target-residue-audit/09-sc3-target-residue-audit.md"
)
RESIDUE_NOTE_SHA256 = "60aa5b1ddd5339b2e646dff1f9596e5dff95133965701b97e130f942545d1df7"


def _zero(expr: sp.Expr, label: str) -> None:
    if sp.expand(expr) != 0:
        raise AssertionError(f"{label}: expected zero, got {sp.factor(expr)}")


def _main() -> dict[str, object]:
    repo = Path(__file__).resolve().parents[4]
    packet = repo / PACKET_REL
    residue_note = repo / RESIDUE_NOTE_REL
    packet_hash = hashlib.sha256(packet.read_bytes()).hexdigest()
    residue_note_hash = hashlib.sha256(residue_note.read_bytes()).hexdigest()
    if packet_hash != PACKET_SHA256:
        raise RuntimeError(
            f"frozen packet hash mismatch: expected {PACKET_SHA256}, got {packet_hash}"
        )
    if residue_note_hash != RESIDUE_NOTE_SHA256:
        raise RuntimeError(
            "frozen residue-note hash mismatch: "
            f"expected {RESIDUE_NOTE_SHA256}, got {residue_note_hash}"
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
    _zero(sp.together(delta.subs({U: U_t, V: V_t})), "Delta normalization")

    if sp.gcd(sp.Poly(E, t), sp.Poly(sp.diff(E, t), t)).degree() != 0:
        raise AssertionError("E is not squarefree")
    if sp.gcd(sp.Poly(E, t), sp.Poly(t * (t - 1), t)).degree() != 0:
        raise AssertionError("an E-root cancels an affine singular parameter")

    delta_v = sp.diff(delta, V)
    numerators = [
        18 * U * (U + 2 * V - 1),
        9 * (U**2 + 6 * U * V - U + 2 * V**2 - V),
        18 * V * (U + 2 * V - 1),
    ]
    residues = []
    tube_coefficients = []
    for index, numerator in enumerate(numerators):
        residue = sp.factor(
            sp.cancel(
                (numerator.subs({U: U_t, V: V_t})
                 / delta_v.subs({U: U_t, V: V_t}))
                * sp.diff(U_t, t)
            )
        )
        expected = sp.factor(-9 * t**index / E)
        _zero(sp.together(residue - expected), f"rho_{index + 1}")
        if sp.gcd(sp.Poly(t**index, t), sp.Poly(E, t)).degree() != 0:
            raise AssertionError(f"rho_{index + 1} can vanish at an E-root")
        residues.append(str(residue))
        # The oriented tube-period identity is
        # int_T omega = (2*pi*i)^2 * Res_alpha(rho).
        tube_coefficients.append(str(sp.factor(-9 * t**index / sp.diff(E, t))))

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
        if sp.limit(transformed, z, 0).is_finite is not True:
            raise AssertionError(f"rho_{index + 1} has an infinity pole")

    code_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    return {
        "schema": "jc2.sc3.target-tube-period.v1",
        "status": "PASS_EXACT_TUBE_PERIOD_CERTIFICATE",
        "packet": PACKET_REL,
        "packet_sha256": packet_hash,
        "residue_note": RESIDUE_NOTE_REL,
        "residue_note_sha256": residue_note_hash,
        "code_sha256": code_hash,
        "normalization": {
            "E": str(E),
            "U": str(U_t),
            "V": str(V_t),
            "end_count": 4,
            "end_condition": "simple roots alpha of E; gcd(E,t^j)=1 for j=0,1,2",
        },
        "normalized_residues": residues,
        "tube_period_coefficients": tube_coefficients,
        "interpretation": {
            "period": "For a small smooth loop around any E-root alpha and its target-complement normal tube, the period is (2*pi*i)^2 times -9*alpha^(i-1)/E'(alpha), hence nonzero.",
            "conclusion": "Each displayed trace two-form is nonzero in the analytic/de Rham cohomology of the displayed affine target complement at this instance scope, provided the standard local tube-residue identity is applied.",
        },
        "nonclaims": [
            "No formal residue-map theorem for arbitrary singular target divisors.",
            "No source-uniform trace-survival or source-labelled cycle transfer.",
            "No second source-fiber chart theorem over 4U+2V-1=0.",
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
        default=Path(__file__).with_name("sc3-target-tube-period.json"),
    )
    args = parser.parse_args()
    receipt = _main()
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
