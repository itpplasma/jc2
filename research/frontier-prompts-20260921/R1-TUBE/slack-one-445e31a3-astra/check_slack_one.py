#!/usr/bin/env python3
"""Exact controls for 01-source-extension.md and 02-filling-obstruction.md.

Run: python check_slack_one.py --output checks.json
Finite checks are not an exhaustion of Keller sources or a geometric review.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations_with_replacement
import json
from math import gcd, prod
from pathlib import Path
import platform
import subprocess
import sys
import sympy as sp

COUNT = 0
MUTATIONS = (
    "one-branch-at-contact", "discard-missing-one-cycles", "cusp-is-smooth",
    "wrong-cap-sign", "drop-transfer-degree", "drop-second-cone",
    "forbid-all-exterior-fillings", "replace-mu-by-e", "wrong-kummer-index",
)


def require(ok: bool, message: str) -> None:
    global COUNT
    COUNT += 1
    if not ok:
        raise AssertionError(message)


def source_checks(mutation: str | None) -> dict:
    trials = survivors = 0
    for e in range(2, 36):
        for J in range(e):
            for L in range(J + 1):
                mu = 1 + e + J - L
                c = e - J
                if mutation == "discard-missing-one-cycles":
                    c = 1
                require(c == e - J and c >= 1, "missing cycle census")
                require(mu <= 2 * e, "I=1 upper bound")
                b = 1 if mutation == "one-branch-at-contact" else 2
                n_double = mu - b * e
                if n_double >= 0:
                    survivors += 1
                    require((mu, J, L, c) == (2 * e, e - 1, 0, 1),
                            "two-smooth-branch equality")
                    require(mu - e - (J - L) == 1, "sole cusp source point")
                defect = 0 if mutation == "cusp-is-smooth" else J - L
                require(mu - 2 * e - defect < 0, "cusp cannot share a double point")
                require(mu - 3 * e < 0, "triple smooth point excluded")
                trials += 1
    # No multibranch point: the node inequality is unavailable.
    require(1 + 3 + 1 != 2 * 3, "no-node equality is not assumed")
    # An I=2 scalar record survives, so this argument does not force I<=1.
    e, J, I, L, mu = 2, 1, 2, 0, 5
    require(mu - 1 == e + I * J - L, "I=2 scalar control")
    require(mu - 2 * e == 1, "I=2 nonnegative double count")
    d = mu - e
    require(2 * (mu - e - J) == d + 1, "I=2 two-cusp Euler control")
    return {"scalar_records": trials, "equality_records": survivors,
            "I2_is_not_excluded": True}


def sphere_package(r: int, s: int, e: int, mu: int, a: int,
                   cones: tuple[tuple[int, int], ...], mutation: str | None = None) -> bool:
    """Necessary and scalar sufficient abstract Seifert data; not a source.

    Each (origin, order) retains the target cone responsible for the lift.
    """
    if mutation == "forbid-all-exterior-fillings":
        return False
    if mutation == "replace-mu-by-e":
        mu = e
    if not (2 <= r < s and gcd(r, s) == 1 and e >= 1 and mu > e and a >= 1):
        return False
    if e * a != r + s - 1:
        return False
    actual_cones = cones[:-1] if mutation == "drop-second-cone" and len(cones) == 2 else cones
    for origin, order in actual_cones:
        if origin not in (r, s) or order < 2 or origin % order:
            return False
    genuine = [order for _, order in actual_cones] + ([a] if a > 1 else [])
    if len(genuine) > 2 or (len(genuine) == 2 and gcd(*genuine) != 1):
        return False
    for origin in (r, s):
        full = Q(mu, origin) - sum((Q(1, order) for o, order in actual_cones if o == origin), Q(0))
        if full.denominator != 1 or full < 0:
            return False
    d = mu - e
    chi = 2 - (d + 1) - len(actual_cones) + sum((Q(1, o) for _, o in actual_cones), Q(0))
    if chi != mu * (Q(1, r) + Q(1, s) - 1):
        return False
    transfer_degree = 1 if mutation == "drop-transfer-degree" else mu
    sign = 1 if mutation == "wrong-cap-sign" else -1
    coeff = Q(transfer_degree, r * s) + sign * Q(1, a)
    return a * prod(o for _, o in actual_cones) * abs(coeff) == 1


def filling_checks(mutation: str | None) -> dict:
    controls = [
        (3, 4, 6, 10, 1, ((3, 3), (4, 2))),
        (5, 8, 12, 36, 1, ((5, 5), (8, 2))),
        (3, 10, 12, 27, 1, ((10, 2), (10, 5))),
    ]
    for args in controls:
        require(sphere_package(*args, mutation), "positive exterior filling must survive")
        require(args[3] != 2 * args[2], "exterior control lies outside half-retained degree")
    # The first control has a literal torus-exterior representation (T123/08).
    x = (1, 2, 0, 4, 5, 3, 7, 8, 6, 9)
    y = (3, 0, 8, 9, 5, 4, 2, 6, 7, 1)
    def cycles(p: tuple[int, ...]) -> list[int]:
        seen, lengths = set(), []
        for start in range(len(p)):
            if start in seen:
                continue
            cur, length = start, 0
            while cur not in seen:
                seen.add(cur); length += 1; cur = p[cur]
            lengths.append(length)
        return sorted(lengths)
    require(cycles(x) == [1, 3, 3, 3], "actual positive x cycles")
    require(cycles(y) == [2, 4, 4], "actual positive y cycles")
    require(cycles(tuple(x[y[i]] for i in range(10))) == [1, 1, 1, 1, 6], "positive meridian cycles")
    orbit = {0}
    while True:
        enlarged = orbit | {x[i] for i in orbit} | {y[i] for i in orbit}
        if enlarged == orbit:
            break
        orbit = enlarged
    require(len(orbit) == 10, "positive exterior is connected")

    records = 0
    for r in range(2, 19):
        for s in range(r + 1, 46):
            if gcd(r, s) != 1:
                continue
            choices = [(origin, a) for origin in (r, s)
                       for a in range(2, origin + 1) if origin % a == 0]
            cone_lists = [()] + [(v,) for v in choices] + list(combinations_with_replacement(choices, 2))
            for e in range(2, r + s):
                if (r + s - 1) % e:
                    continue
                a = (r + s - 1) // e
                for cones in cone_lists:
                    require(not sphere_package(r, s, e, 2 * e, a, cones), "half-retained package cannot fill S3")
                    records += 1
    arithmetic = 0
    for A in range(2, 61):
        for B in range(2, 61):
            require((A - 1) * (B - 1) * (A * B - 1) != 2 * (2 * A * B - A - B - 1),
                    "different-origin equality impossible")
            if gcd(A, B) == 1 and A * B - A - B >= 2:
                R, S = A * B, A * B - A - B
                require(S * (R - 1) != 2 * (R + S - 1), "same-origin equality impossible")
            arithmetic += 1
    return {"finite_half_degree_packages": records, "cone_integer_pairs": arithmetic,
            "positive_exterior_controls": len(controls), "one_literal_permutation_control": True}


def kummer_checks(mutation: str | None) -> dict:
    u, z = sp.symbols("u z")
    instances = 0
    for e in range(2, 9):
        for t in range(1, 13):
            expected = (e - 1 if mutation == "wrong-kummer-index" else e) * z**(e - 1)
            for V in (z**e, u**t + z**e):
                jac = sp.det(sp.Matrix([[sp.diff(u, u), sp.diff(u, z)],
                                       [sp.diff(V, u), sp.diff(V, z)]]))
                require(sp.expand(jac - expected) == 0, "Kummer Jacobian independent of contact")
            require(sp.expand(z**e * (z**e-u**t) - (z**e)**2 + u**t*z**e) == 0,
                    "first retained pullback includes both branches")
            require(sp.expand((u**t+z**e)*z**e - (u**t+z**e)*(u**t+z**e-u**t)) == 0,
                    "second retained pullback includes both branches")
            instances += 1
        require(sp.rem(z**e-u**e, z-u, z) == 0, "retained germ is allowed to split")
    return {"contact_germ_pairs": instances, "includes_t_divisible_by_e": True}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--mutate", choices=MUTATIONS)
    parser.add_argument("--no-mutations", action="store_true")
    args = parser.parse_args()
    scalar = source_checks(args.mutate)
    fillings = filling_checks(args.mutate)
    kummer = kummer_checks(args.mutate)
    mutations = []
    if not args.no_mutations:
        for mutation in MUTATIONS:
            command = [sys.executable, str(Path(__file__).resolve()), "--mutate", mutation, "--no-mutations"]
            result = subprocess.run(command, text=True, capture_output=True, timeout=40, check=False)
            require(result.returncode != 0 and "AssertionError:" in result.stderr,
                    "mutation must fail a mathematical assertion: " + mutation)
            mutations.append({"mutation": mutation, "exit": result.returncode,
                              "error": result.stderr.strip().splitlines()[-1]})
    receipt = {"status": "PASS", "python": platform.python_version(), "sympy": sp.__version__,
               "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
               "assertions": COUNT, "source": scalar, "filling": fillings, "contact": kummer,
               "mutations_detected": mutations,
               "scope": "Finite arithmetic/algebra controls only; no topology, source exhaustion or independent review certified"}
    text = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
