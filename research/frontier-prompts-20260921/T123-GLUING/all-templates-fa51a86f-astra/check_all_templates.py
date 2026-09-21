#!/usr/bin/env python3
"""Exact arithmetic checks for proof.md; no geometric or independent review claim.

There is no cutoff on mu, cap count, ramification, or retained degrees.
The only finite loops are over divisors with a proved bound, seven branch
normal forms, and binary cone indicators. See proof.md for exhaustion.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from math import gcd, isqrt
from pathlib import Path
import platform

BRANCHES = (
    ("A2", 2, 3, 1), ("A4", 2, 5, 2), ("A6", 2, 7, 3),
    ("E6", 3, 4, 3), ("A8", 2, 9, 4), ("E8", 3, 5, 4),
    ("A10", 2, 11, 5),
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def divisors(n: int) -> list[int]:
    if n <= 0:
        raise ValueError("Divisor exhaustion requires a positive nonzero integer")
    small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return sorted(set(small + [n // d for d in small]))


def degree(a: int, b: int, e: int, h: int) -> Fraction:
    if min(a, b, e, h) <= 0 or gcd(a, b) != 1:
        raise ValueError("Invalid local-degree input")
    return Fraction(e * h * a * b, h * (a + b) - 1)


def qstr(x: Fraction | int) -> str:
    return str(Fraction(x))


def run() -> dict:
    table = []
    expected = {"A2": [], "A4": [1], "A6": [], "E6": [1],
                "A8": [], "E8": [2], "A10": []}
    for name, a, b, delta in BRANCHES:
        rhs = abs(a * b * (10 - a - b))
        require(rhs > 0, "Resonance would invalidate finite divisor exhaustion")
        hs = [(d + 1) // (a + b) for d in divisors(rhs)
              if (d + 1) % (a + b) == 0 and (d + 1) // (a + b) >= 1]
        require(hs == expected[name], f"Tail divisor table: {name}")
        table.append({"name": name, "a": a, "b": b, "delta": delta,
                      "absolute_divisor_constant": rhs, "possible_H": hs})

    # Empty tails: e*a_cap=9 and actual singular-branch e=1 exclusion.
    es = [e for e in divisors(9) if e >= 2]
    require(es == [3, 9], "Empty-tail ramification cases")
    empty_local = []
    for e in es:
        allowed = [name for name, a, b, _ in BRANCHES
                   if degree(a, b, e, 1).denominator == 1]
        require(allowed == ["A4", "E6"], "Smooth-germ divisibility filter")
        require(degree(2, 5, e, 1) - e == Fraction(2 * e, 3), "A4 defect")
        require(degree(3, 4, e, 1) - e == e, "E6 defect")
        empty_local.append({"e": e, "allowed": allowed})

    # Bounds u<=floor(5/2), v<=floor(5/3) come from the proved delta budget.
    profiles = [(u, v, 3 + 2 * u + 3 * v)
                for u in range(5 // 2 + 1) for v in range(5 // 3 + 1)
                if 0 < 2 * u + 3 * v <= 5]
    require(set(profiles) == {(1, 0, 5), (2, 0, 7), (0, 1, 6), (1, 1, 8)},
            "Complete intrinsic profile list")

    # Solve the linear equation for c9 EXACTLY. Do not scan cap counts.
    empty_attempts = []
    survivors = []
    for u, v, t in profiles:
        coefficient = 30 * t - 168
        require(coefficient != 0, "Need a separate proof for zero coefficient")
        for z in (0, 1):
            for A in range(2 - z):
                for B in (0, 1):
                    c9 = Fraction(32 - (10 * t - 42) * z - 14 * A - 18 * B,
                                  coefficient)
                    valid = c9.denominator == 1 and c9 >= 0 and c9 + z >= 1
                    item = {"u": u, "v": v, "t": t, "z": z, "A": A, "B": B,
                            "c9": qstr(c9), "admissible": valid}
                    empty_attempts.append(item)
                    if valid:
                        survivors.append(item)
    require(not survivors, "An empty-tail record survived")

    # Nonempty tails: only H=2/E8; e*a_cap=19 and e>=2.
    require([e for e in divisors(19) if e >= 2] == [19], "E8 prime factorization")
    require(degree(3, 5, 19, 2) == 38, "Quotient E8 local degree")
    require(degree(2, 3, 19, 1) == Fraction(57, 2), "No additional A2")
    require(all(degree(3, 5, e, 1).denominator != 1 for e in es),
            "No empty prime can meet the E8 branch")
    tail_rows = []
    for A in (0, 1):
        for B in (0, 1):
            c = Fraction(32 - 14 * A - 18 * B, 2)
            if c.denominator != 1 or c < 1:
                continue
            c = int(c)
            mu = 1 + 38 * c
            M = 19 * c
            delta = M
            d = mu - M
            require(mu - M - delta == 1, "Source Euler equality")
            require(mu >= 2 * M, "Half-degree")
            require((mu + 2 * A) % 3 == 0 and (mu + 6 * B) % 7 == 0,
                    "Inherited cone cycle integrality")
            cycle_x, cycle_y, cycle_m = (mu + 2 * A) // 3, (mu + 6 * B) // 7, d + c
            require(cycle_x + cycle_y + cycle_m - mu == 2, "Planar action ledger")
            Efill = Fraction(mu, 21) - 2 * c
            Qcap = 3 ** A * 7 ** B
            det = Qcap * abs(Efill)
            require(det.denominator == 1 and det != 1, "Signed filling exclusion")
            tail_rows.append({"A": A, "B": B, "c": c, "mu": mu, "M": M,
                              "retained_d": d, "Delta": delta,
                              "cycle_counts": [cycle_x, cycle_y, cycle_m],
                              "Efill": qstr(Efill), "Qcap": Qcap,
                              "H1_order": int(det)})
    require([row["H1_order"] for row in tail_rows] == [3, 9, 5],
            "All three determinants (loop order A then B)")

    # A local false positive for the weakened integer-degree mechanism.
    # Positive coprime source weights follow from e*w=(H(a+b)-1)*h.
    a, b, H, e = 3, 5, 2, 19
    C = H * (a + b) - 1
    g = gcd(C, e)
    w, h = C // g, e // g
    target_weights = [a * H * h, b * H * h]
    require((w, h) == (15, 19), "False-positive primitive weights")
    require(10 * H - 1 == e and degree(a, b, e, H) == 38,
            "Weakened local degree/canonical record must actually pass")
    require(all(D % w for D in target_weights), "Pure-axis finiteness exclusion")

    # The symbolic fixed-cusp factorization in check_germs.py has two branches.
    k_control = 2
    fixed_cusp_degree = degree(2, 3, 4 * k_control, 1)
    fixed_cusp_retained = fixed_cusp_degree - 4 * k_control
    retained_degree_per_branch = fixed_cusp_retained / 2
    require(retained_degree_per_branch == k_control, "Fixed-cusp k=2 calibration")

    # Mutation controls each deliberately erase ONE load-bearing hypothesis.
    mutations = {
        "erase_filling_determinant": len(tail_rows) == 3,
        "equate_LD_integrality_with_weighted_finiteness": (
            degree(a, b, e, H).denominator == 1 and all(D % w for D in target_weights)),
        "omit_quotient_order_on_genuine_degree4_germ": degree(2, 3, 3, 1) != 4,
        "normalization_degree_one_on_all_retained_branches": (
            retained_degree_per_branch != 1 and fixed_cusp_retained > 2),
    }
    # The final mutation is certified symbolically for arbitrary k in check_germs.py;
    # its smallest nontrivial instance has two retained degree-2 branches.
    require(fixed_cusp_retained > 2, "Fixed-cusp defect exceeds the cusp Milnor number at k=2")
    require(all(mutations.values()), "A negative/mutation control did not distinguish hypotheses")

    return {
        "status": "PASS_EXACT_ARITHMETIC_ONLY",
        "universal_source_theorem": "OPEN; source contracts not certified by this program",
        "python": platform.python_version(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "method": "finite divisor exhaustion plus exact solution of unbounded linear cap equation",
        "tail_divisor_table": table, "empty_local": empty_local,
        "profiles": profiles, "empty_attempts": empty_attempts,
        "empty_survivors": survivors, "nonempty_pre_determinant_records": tail_rows,
        "weighted_false_positive": {"H": H, "e": e, "n": 38, "source_weights": [w, h],
                                     "target_weights": target_weights, "finite": False},
        "mutation_controls": mutations,
        "not_checked": ["actual source-to-pair map", "actual meridian transport",
                        "independent proof review", "finite action realization of numerical records",
                        "Lean", "other normalization degrees", "quotient Euler transfer"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write deterministic JSON receipt")
    args = parser.parse_args()
    result = run()
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
