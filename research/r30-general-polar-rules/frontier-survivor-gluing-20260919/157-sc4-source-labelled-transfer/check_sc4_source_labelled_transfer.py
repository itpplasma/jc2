#!/usr/bin/env python3
"""Behavioral screen for the conditional SC-4 source-labelled adapter.

The algebraic controls are replayed independently of note 149.  The adapter
flags are explicit hypotheses, not conclusions of the three maps.  The
screen's purpose is to ensure that complement transfer is not confused with a
nonzero class in the filled source plane.
"""

from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parent
NOTE = ROOT / "157-sc4-source-labelled-transfer.md"
RECEIPT = ROOT / "sc4-source-labelled-transfer.json"


def _map_controls() -> dict[str, dict[str, object]]:
    x, y, u, v = sp.symbols("x y u v")

    # Triangular Keller automorphism T=(x,y+x^2).
    t1, t2 = x, y + x**2
    jac_t = sp.expand(sp.diff(t1, x) * sp.diff(t2, y) - sp.diff(t1, y) * sp.diff(t2, x))
    if jac_t != 1:
        raise AssertionError("triangular Jacobian control failed")
    t_inverse = (u, v - u**2)
    if sp.expand(t1.subs({x: t_inverse[0], y: t_inverse[1]}) - u) != 0:
        raise AssertionError("triangular target inverse failed")
    if sp.expand(t2.subs({x: t_inverse[0], y: t_inverse[1]}) - v) != 0:
        raise AssertionError("triangular target inverse second identity failed")
    if sp.expand(t_inverse[0].subs({u: t1, v: t2}) - x) != 0:
        raise AssertionError("triangular source inverse failed")
    if sp.expand(t_inverse[1].subs({u: t1, v: t2}) - y) != 0:
        raise AssertionError("triangular source inverse second identity failed")

    # Finite-sheet control G=(x^2,y). A single target meridian exchanges
    # sheets; the closed lift has degree two.
    g1, g2 = x**2, y
    jac_g = sp.expand(sp.diff(g1, x) * sp.diff(g2, y) - sp.diff(g1, y) * sp.diff(g2, x))
    if jac_g != 2 * x:
        raise AssertionError("finite-sheet Jacobian control failed")
    if sp.expand(g1.subs(x, sp.sqrt(u)) - u) != 0 or sp.expand(g2.subs(y, v) - v) != 0:
        raise AssertionError("finite-sheet target equations failed")

    # Localized control L=(x,xy), with inverse only after inverting x.
    l1, l2 = x, x * y
    jac_l = sp.expand(sp.diff(l1, x) * sp.diff(l2, y) - sp.diff(l1, y) * sp.diff(l2, x))
    if jac_l != x:
        raise AssertionError("localized Jacobian control failed")
    l_inverse = (u, v / u)
    if sp.cancel(l1.subs({x: l_inverse[0], y: l_inverse[1]}) - u) != 0:
        raise AssertionError("localized target inverse failed")
    if sp.cancel(l2.subs({x: l_inverse[0], y: l_inverse[1]}) - v) != 0:
        raise AssertionError("localized target inverse second identity failed")
    if sp.cancel(l_inverse[0].subs({u: l1, v: l2}) - x) != 0:
        raise AssertionError("localized source inverse failed")
    if sp.cancel(l_inverse[1].subs({u: l1, v: l2}) - y) != 0:
        raise AssertionError("localized source inverse second identity failed")

    # Smooth target divisor used by the triangular and localized controls.
    divisor = u * v - 1
    if sp.gcd(sp.Poly(sp.diff(divisor, u), u, v), sp.Poly(sp.diff(divisor, v), u, v)).total_degree() != 0:
        raise AssertionError("smooth divisor control failed")

    return {
        "triangular_keller_T": {
            "map": "(x,y+x^2)",
            "jacobian": "1",
            "source_is_A2": True,
            "target_period_nonzero": True,
            "proper_over_closed_tube": True,
            "finite_etale_over_tube_complement": True,
            "complete_preimage_components": True,
            "closed_source_lifts": True,
            "lift_degrees": [1],
            "source_labelled_compactification": False,
            "pullback_extends_to_full_source": False,
            "source_nonbounding_certificate": False,
            "expected_failure": "the transferred tube bounds after filling A2; no source-at-infinity label or nonbounding certificate",
        },
        "finite_sheet_G": {
            "map": "(x^2,y)",
            "jacobian": "2*x",
            "source_is_A2": True,
            "target_period_nonzero": True,
            "proper_over_closed_tube": True,
            "finite_etale_over_tube_complement": True,
            "complete_preimage_components": True,
            "closed_source_lifts": True,
            "lift_degrees": [2],
            "single_meridian_closes": False,
            "source_labelled_compactification": False,
            "pullback_extends_to_full_source": False,
            "source_nonbounding_certificate": False,
            "expected_failure": "one target meridian exchanges sheets; only the connected degree-two lift closes, with no full-source nonbounding class",
        },
        "localized_L": {
            "map": "(x,xy)",
            "jacobian": "x",
            "source_is_A2": True,
            "target_period_nonzero": True,
            "proper_over_closed_tube": False,
            "finite_etale_over_tube_complement": True,
            "complete_preimage_components": False,
            "closed_source_lifts": False,
            "lift_degrees": [],
            "source_labelled_compactification": False,
            "pullback_extends_to_full_source": False,
            "source_nonbounding_certificate": False,
            "expected_failure": "localized inverse does not supply properness over a closed tube",
        },
        # A positive abstract contract is included to test the logical adapter
        # itself. It is not asserted to be a Keller source.
        "abstract_source_contract": {
            "map": "abstract source-labelled compactification",
            "source_is_A2": False,
            "target_period_nonzero": True,
            "proper_over_closed_tube": True,
            "finite_etale_over_tube_complement": True,
            "complete_preimage_components": True,
            "closed_source_lifts": True,
            "lift_degrees": [2, 1],
            "source_labelled_compactification": True,
            "pullback_extends_to_full_source": True,
            "source_nonbounding_certificate": True,
            "expected_failure": None,
        },
    }


def _adapter(record: dict[str, object]) -> dict[str, object]:
    degrees = record["lift_degrees"]
    if not isinstance(degrees, list) or any(not isinstance(value, int) or value <= 0 for value in degrees):
        raise AssertionError("lift degrees must be positive integers")
    complement_transfer = all(
        bool(record[key])
        for key in (
            "proper_over_closed_tube",
            "finite_etale_over_tube_complement",
            "complete_preimage_components",
            "closed_source_lifts",
        )
    ) and bool(degrees)
    if complement_transfer:
        pushforward_degree = sum(degrees)
    else:
        pushforward_degree = None

    source_adapter = complement_transfer and all(
        bool(record[key])
        for key in (
            "source_labelled_compactification",
            "pullback_extends_to_full_source",
            "source_nonbounding_certificate",
        )
    ) and bool(record["target_period_nonzero"])

    if source_adapter and bool(record["source_is_A2"]):
        raise AssertionError("a nonbounding full-source certificate contradicts H_2(A2)=0")
    if source_adapter:
        outcome = "SOURCE_NONZERO_CLASS_CERTIFIED_FOR_NONPLANE_SOURCE"
    elif complement_transfer:
        outcome = "COMPLEMENT_TRANSFER_ONLY_NO_SOURCE_CONTRADICTION"
    else:
        outcome = "TRANSFER_NOT_CERTIFIED"
    return {
        "complement_transfer_certified": complement_transfer,
        "pushforward_degree": pushforward_degree,
        "source_adapter_certified": source_adapter,
        "outcome": outcome,
    }


def main() -> None:
    controls = _map_controls()
    results = {}
    for name, record in controls.items():
        result = _adapter(record)
        if name == "triangular_keller_T":
            assert result["outcome"] == "COMPLEMENT_TRANSFER_ONLY_NO_SOURCE_CONTRADICTION"
            assert result["pushforward_degree"] == 1
        elif name == "finite_sheet_G":
            assert result["outcome"] == "COMPLEMENT_TRANSFER_ONLY_NO_SOURCE_CONTRADICTION"
            assert result["pushforward_degree"] == 2
            assert record["single_meridian_closes"] is False
        elif name == "localized_L":
            assert result["outcome"] == "TRANSFER_NOT_CERTIFIED"
        elif name == "abstract_source_contract":
            assert result["outcome"] == "SOURCE_NONZERO_CLASS_CERTIFIED_FOR_NONPLANE_SOURCE"
            assert result["pushforward_degree"] == 3
        else:
            raise AssertionError(f"unknown control {name}")
        results[name] = {"hypotheses": record, "adapter": result}

    receipt = {
        "schema": "jc2.sc4.source-labelled-transfer.v1",
        "status": "PASS_EXACT_CONDITIONAL_SOURCE_LABELLED_ADAPTER_SCREEN",
        "note": "research/r30-general-polar-rules/frontier-survivor-gluing-20260919/157-sc4-source-labelled-transfer/157-sc4-source-labelled-transfer.md",
        "note_sha256": hashlib.sha256(NOTE.read_bytes()).hexdigest(),
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "controls": results,
        "conditional_lemma": {
            "required": [
                "properness over a closed tubular neighborhood",
                "finite etale restriction over the tube complement",
                "complete preimage component list",
                "closed source lifts with positive degrees",
                "source-labelled compactification",
                "pullback period extends to a closed source form/class",
                "nonbounding source certificate",
                "nonzero target tube period",
            ],
            "pushforward": "F_* sum_j[C_j] = (sum_j m_j)[tau]",
            "conclusion": "A nonzero extended pullback period makes the source cycle nonzero; if the source is A2 this is an inconsistent hypothesis package.",
        },
        "first_unsupported_bridge": "SC-3/SG07 do not yet construct the source-labelled compactification, closed full-source lifts, or nonbounding certificate for an arbitrary Keller source.",
        "nonclaims": [
            "The three named controls do not prove or refute SC-4; they only exercise the adapter gates.",
            "The abstract positive contract is a logical control, not a realized Keller source.",
            "No target tube is identified with the source boundary without the explicitly required source labels.",
            "No source-uniform trace survival or JC2 conclusion follows.",
        ],
        "environment": {"python": platform.python_version(), "sympy": sp.__version__},
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
