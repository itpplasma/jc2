#!/usr/bin/env python3
"""Exact scope check for the q=3 minimal-source H1/H2 bridge.

The front-end theorem is consumed only as a frozen hypothesis: a genuine
globally degree-sum-minimal counterexample has already been put in its literal
source chart, and its parameters are identified with (alpha,beta,p)=(2,3,2).
This script checks the resulting monomial/rectangle arithmetic and the exact
chart-adapter mismatch with packet 13.  It does not search for a Keller pair.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
from pathlib import Path


BASE_COMMIT = "0ca03b08843e412bdc70a41ecd61c859d347e06f"
FRONT_END_REL = (
    "research/general-pq-carry-20260911/"
    "unrestricted-minimal-source-front-end.md"
)
PACKET13_REL = "research/r24-common-prefix/13-q3-smallest-source-polar-budget.md"
FRONT_END_SHA256 = "900daedb078161b766e7014f38c28cc8196322b81c947abf4a6e624c20d21637"
PACKET13_SHA256 = "1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4"


def _support_box(support: set[tuple[int, int]], xmax: int, ymax: int) -> bool:
    return all(0 <= i <= xmax and 0 <= j <= ymax for i, j in support)


def _packet13_face(u: int, v: int, xmax: int, ymax: int, weight: int) -> set[tuple[int, int]]:
    return {
        (i, j)
        for i in range(xmax + 1)
        for j in range(ymax + 1)
        if i - 2 * j == weight
    }


def _main() -> dict[str, object]:
    repo = Path(__file__).resolve().parents[3]
    front_end = repo / FRONT_END_REL
    packet13 = repo / PACKET13_REL
    front_end_sha = hashlib.sha256(front_end.read_bytes()).hexdigest()
    packet13_sha = hashlib.sha256(packet13.read_bytes()).hexdigest()
    if front_end_sha != FRONT_END_SHA256:
        raise RuntimeError(f"front-end hash mismatch: {front_end_sha}")
    if packet13_sha != PACKET13_SHA256:
        raise RuntimeError(f"packet-13 hash mismatch: {packet13_sha}")

    # Front-end parameters are deliberately renamed here to avoid confusing
    # its mate exponent s with the packet's passport label q=3.
    alpha, beta, p_source = 2, 3, 2
    H = (alpha, beta)
    p_top = (p_source * alpha, p_source * beta)
    P_rect = (p_source * alpha, p_source * beta)
    if p_top != (4, 6) or not _support_box({p_top}, *P_rect):
        raise AssertionError("front-end P corner arithmetic failed")

    # The front-end states q_source>p_source and p_source does not divide
    # q_source.  For p_source=2 this is exactly odd actual Q scale.
    sample_scales = [3, 5, 7, 9]
    q_scale_checks = {}
    for s_source in sample_scales:
        if not (s_source > p_source and math.gcd(p_source, s_source) == 1):
            raise AssertionError("sample actual Q scale is not an allowed front-end scale")
        q_corner = (s_source * alpha, s_source * beta)
        q_rect = (s_source * alpha, s_source * beta)
        if not _support_box({q_corner}, *q_rect):
            raise AssertionError("actual Q rectangle arithmetic failed")
        q_scale_checks[str(s_source)] = {
            "corner": list(q_corner),
            "rectangle": list(q_rect),
            "odd": bool(s_source % 2),
            "gcd_with_p": math.gcd(p_source, s_source),
        }

    # Packet 13 uses the separate primitive toric chart
    # x=T Z, y=T^(-2) Z^(-1), so its P-face weight is i-2j=-8.
    packet_u, packet_v, packet_r = 2, 3, 2
    packet_delta = 2 * packet_v - packet_u
    packet_face = _packet13_face(packet_u, packet_v, 4, 6, -8)
    expected_packet_face = {(0, 4), (2, 5), (4, 6)}
    if packet_face != expected_packet_face:
        raise AssertionError(f"unexpected packet-13 face: {packet_face}")

    # The independently audited minimal-source front end has its own
    # Delta_front=beta-alpha and signed strip j-i <= p_source*Delta_front.
    # These are not the packet-13 toric Delta and weight.  The two lower face
    # terms are exact witnesses against silently identifying the charts.
    front_delta = beta - alpha
    front_strip_bound = p_source * front_delta
    packet_face_strip_values = {
        f"{i},{j}": j - i for i, j in sorted(packet_face)
    }
    strip_violations = sorted(
        [list(mon) for mon in packet_face if mon[1] - mon[0] > front_strip_bound]
    )
    if front_delta != 1 or packet_delta != 4 or strip_violations != [[0, 4], [2, 5]]:
        raise AssertionError("front-end/packet-13 chart mismatch certificate failed")

    checker_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    return {
        "schema": "jc2.q3-minimal-source-bridge.v1",
        "status": "PASS_SCOPED_H1_H2_WITH_ADAPTER_GAP",
        "base_commit": BASE_COMMIT,
        "inputs": {
            "front_end": FRONT_END_REL,
            "front_end_sha256": front_end_sha,
            "packet13": PACKET13_REL,
            "packet13_sha256": packet13_sha,
        },
        "derived_lemma": {
            "hypotheses": [
                "genuine globally ordinary-degree-sum-minimal nonautomorphic Keller source",
                "the audited minimal-source front end applies",
                "front-end parameters match alpha=2, beta=3, p_source=2",
            ],
            "P_top_exponent": list(p_top),
            "P_rectangle": list(P_rect),
            "P_corner_coefficient": 1,
            "Q_actual_rectangle": "[0,2*s_source] x [0,3*s_source]",
            "Q_actual_corner": "beta_Q != 0 at (2*s_source,3*s_source)",
            "odd_actual_scale_reason": "p_source=2 and p_source does not divide s_source",
            "conclusion": "H1 and H2 at the matched minimal-source chart",
        },
        "checks": {
            "H": list(H),
            "sample_actual_scales": q_scale_checks,
            "packet13_face_support": [list(mon) for mon in sorted(packet_face)],
            "packet13_toric_delta": packet_delta,
            "front_end_delta": front_delta,
            "front_end_signed_strip_bound": front_strip_bound,
            "packet13_face_j_minus_i": packet_face_strip_values,
            "exact_chart_adapter_violations": strip_violations,
        },
        "first_open_bridge": (
            "The q=3 passport label and packet-13 toric chart have not been shown "
            "to be the same matched minimal-source chart; importing the front-end "
            "signed strip would incorrectly exclude packet-face terms (0,4) and (2,5)."
        ),
        "surviving_suffix": (
            "If the matched minimal-source parameters are supplied, H1/H2 follow. "
            "Packet-13 H3 data (leading-face inequalities in its toric chart, finite "
            "nonzero root, lambda, constant prefix, submersion and 24-unit budget) "
            "remain separate hypotheses."
        ),
        "nonclaims": [
            "No universal q=3 passport-to-front-end parameter identification.",
            "No derivation of packet-13 H3 or its prefix/residual hypotheses.",
            "No fixed-partition closure, Keller counterexample, or JC2 conclusion.",
        ],
        "code_sha256": checker_hash,
        "environment": {"python": platform.python_version()},
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--json-out",
        type=Path,
        default=Path(__file__).with_name("q3-minimal-source-bridge.json"),
    )
    args = parser.parse_args()
    receipt = _main()
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
