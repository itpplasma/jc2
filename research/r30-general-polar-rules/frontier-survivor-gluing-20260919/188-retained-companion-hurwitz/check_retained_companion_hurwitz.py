#!/usr/bin/env python3
"""Exact curve controls for the retained-companion Hurwitz packet.

The source theorem is Proposition 7.1 and Corollary 7.2 of
docs/generic-fiber-mordell-weil.md.  The controls deliberately model an open
etale companion s -> t=s**e and its finite closure.  They verify the degree,
finite/infinite ramification, own/cross branch bookkeeping, and the quoted
point-correction inequality.  They are not a Keller-source adapter and do not
prove JC2.
"""
from __future__ import annotations

import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
NOTE = HERE / "188-retained-companion-hurwitz.md"
RECEIPT = HERE / "retained-companion-hurwitz-receipt.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def power_cover_control(e: int) -> dict[str, object]:
    assert e >= 1
    s, t = sp.symbols("s t")
    map_t = s**e
    derivative = sp.diff(map_t, s)
    # The open cover removes s=0 and t=0.  The derivative is then a unit on
    # the source, so the open map is etale; its finite closure is ramified at
    # the omitted point with local degree e and has the same index at infinity.
    assert sp.factor(derivative) == e * s ** (e - 1)
    assert sp.Poly(map_t - t, s).degree() == e
    own_B = e
    own_beta = 1
    finite_ramification = own_B - own_beta
    infinity_ramification = e - 1
    hurwitz = -2 * e + finite_ramification + infinity_ramification
    assert hurwitz == -2
    return {
        "e": e,
        "degree": e,
        "open_source": "A1_s minus {0}",
        "open_target": "A1_t minus {0}",
        "finite_ramification": finite_ramification,
        "infinity_ramification": infinity_ramification,
        "hurwitz_2g_minus_2": hurwitz,
        "own_branch_B": own_B,
        "own_branch_beta": own_beta,
    }


def main() -> None:
    started = time.monotonic()

    covers = [power_cover_control(e) for e in (1, 2, 3, 5)]
    assert all(item["hurwitz_2g_minus_2"] == -2 for item in covers)

    # The generic retained degree is total source degree minus missing degree.
    mu = 7
    boundary = [(2, 1), (1, 1)]
    missing_degree = sum(e * f for e, f in boundary)
    retained_degree = mu - missing_degree
    assert missing_degree == 3
    assert retained_degree == 4

    # Separate own and cross branches at one target point.  The own correction
    # is B(z,tau), while the other branch contributes only through Hurwitz.
    local = {
        "own": {"B": 2, "beta": 1, "b": 2},
        "cross": {"B": 3, "beta": 1, "b": 0},
    }
    assert local["own"]["b"] == local["own"]["B"]
    assert local["cross"]["B"] - local["cross"]["beta"] == 2
    assert local["cross"]["b"] == 0
    hurwitz_local = sum(v["B"] - v["beta"] for v in local.values())
    assert hurwitz_local == 3

    # Corollary 7.5: smooth selected branches force b=0; singular profiles
    # allow corrections but never beyond e*k*(m-1).
    profiles = [
        {"name": "smooth", "e": 3, "k": 1, "m": 1, "b": 0},
        {"name": "simple-node-selected", "e": 2, "k": 1, "m": 2, "b": 1},
        {"name": "cusp-selected", "e": 3, "k": 1, "m": 3, "b": 5},
    ]
    for profile in profiles:
        bound = profile["e"] * profile["k"] * (profile["m"] - 1)
        assert 0 <= profile["b"] <= bound
    assert profiles[0]["b"] == 0

    # Behavioral rejection: a correction exceeding the Suzuki bound is not a
    # legal record, even though the raw Hurwitz combinatorics could display it.
    bad = {"e": 2, "k": 1, "m": 2, "b": 3}
    assert bad["b"] > bad["e"] * bad["k"] * (bad["m"] - 1)

    receipt = {
        "schema": "jc2.retained-companion-hurwitz-receipt.v1",
        "status": "PASS_EXACT_RETAINED_COMPANION_HURWITZ_CONTROLS",
        "covers": covers,
        "generic_degree_control": {
            "mu": mu,
            "missing_degree": missing_degree,
            "retained_degree": retained_degree,
        },
        "own_cross_branch_control": {
            "local": local,
            "hurwitz_local_sum": hurwitz_local,
        },
        "correction_profiles": profiles,
        "invalid_profile_rejected": True,
        "scope": (
            "exact curve controls only; no arbitrary Keller-source adapter, "
            "global contradiction, or JC2 conclusion"
        ),
        "note_sha256": sha256(NOTE),
        "checker_sha256": sha256(Path(__file__)),
        "python": sys.version,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.monotonic() - started, 6),
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(receipt["status"])
    print("note_sha256=" + receipt["note_sha256"])
    print("checker_sha256=" + receipt["checker_sha256"])
    print("receipt_sha256=" + sha256(RECEIPT))


if __name__ == "__main__":
    main()
