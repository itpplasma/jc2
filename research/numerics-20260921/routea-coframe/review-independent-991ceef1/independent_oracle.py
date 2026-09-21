#!/usr/bin/env python3
"""Clean-room audit of the Route-A collar/coframe exact packet.

This file deliberately does not import either packet script.  It uses a
Laurent-dictionary substitution and coefficient-vector Poisson brackets, so
the specification-to-code path is independent of the reviewed implementation
at the two points most likely to hide an error: collar constraints and bracket
rank computation.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"


def add_term(dst: dict[tuple[int, int], sp.Rational], key, value):
    if value:
        dst[key] = sp.Rational(dst.get(key, 0) + value)
        if dst[key] == 0:
            del dst[key]


def power_of_g(g: dict[int, sp.Rational], n: int) -> dict[int, sp.Rational]:
    out = {0: sp.Rational(1)}
    for _ in range(n):
        nxt = {}
        for e0, c0 in out.items():
            for e1, c1 in g.items():
                nxt[e0 + e1] = nxt.get(e0 + e1, 0) + c0 * c1
        out = {e: sp.Rational(c) for e, c in nxt.items() if c}
    return out


def substituted_monomial(i: int, j: int, a: int,
                         g: dict[int, sp.Rational]) -> dict[tuple[int, int], sp.Rational]:
    """Return x^i y^j after x=t^-1, y=g+t^(a+1)z.

    Keys are (t exponent, z exponent); no symbolic expansion or term parser is
    used here.
    """
    out = {}
    for q in range(j + 1):
        scalar = sp.binomial(j, q)
        for eg, cg in power_of_g(g, j - q).items():
            et = -i + (a + 1) * q + eg
            add_term(out, (et, q), scalar * cg)
    return out


def substituted_poly(poly: dict[tuple[int, int], sp.Rational], a: int,
                     g: dict[int, sp.Rational]) -> dict[tuple[int, int], sp.Rational]:
    out = {}
    for (i, j), c in poly.items():
        for key, v in substituted_monomial(i, j, a, g).items():
            add_term(out, key, c * v)
    return out


def monomial_list(degree: int):
    return [(i, j) for j in range(degree + 1) for i in range(degree + 1 - j)]


def collar_constraint_matrix(mons, a: int, g):
    expansions = [substituted_monomial(i, j, a, g) for i, j in mons]
    keys = sorted({key for e in expansions for key in e if key[0] < 0})
    matrix = sp.Matrix([[e.get(key, 0) for e in expansions] for key in keys])
    return matrix, keys


def source_basis(degree: int, a: int, g):
    mons = monomial_list(degree)
    matrix, keys = collar_constraint_matrix(mons, a, g)
    return mons, matrix, keys, matrix.nullspace()


def bracket_vector(left, right, mons, out_mons):
    """Coefficient vector of {left,right}, with {x,y}=1."""
    out = {}
    for p, cp in zip(mons, left):
        i, j = p
        if not cp:
            continue
        for q, cq in zip(mons, right):
            k, ell = q
            if not cq:
                continue
            if i and ell:
                add_term(out, (i - 1 + k, j + ell - 1), cp * cq * i * ell)
            if j and k:
                add_term(out, (i + k - 1, j - 1 + ell), -cp * cq * j * k)
    index = {m: n for n, m in enumerate(out_mons)}
    return sp.Matrix([out.get(m, 0) for m in out_mons])


def bracket_matrix(basis_vectors, mons, degree: int, zero_constant=False):
    out_mons = monomial_list(max(0, 2 * degree - 2))
    columns = []
    for left, right in combinations(basis_vectors, 2):
        col = bracket_vector(left, right, mons, out_mons)
        if zero_constant:
            col[out_mons.index((0, 0)), 0] = 0
        columns.append(col)
    if columns:
        matrix = sp.Matrix.hstack(*columns)
    else:
        matrix = sp.zeros(len(out_mons), 0)
    return matrix, out_mons


def exact_case(a: int, m: int, degree: int, tail=None, mutation="none"):
    g = {m: sp.Rational(1)}
    if tail:
        g.update({int(e): sp.Rational(c) for e, c in tail.items() if c})
    mons, constraints, keys, nullspace = source_basis(degree, a, g)
    basis = nullspace
    if mutation == "drop_integrality":
        basis = [sp.eye(len(mons)).col(i) for i in range(len(mons))]
    matrix, out_mons = bracket_matrix(basis, mons, degree,
                                      zero_constant=mutation == "zero_constant")
    one = sp.zeros(len(out_mons), 1)
    one[out_mons.index((0, 0)), 0] = 1
    rank = matrix.rank()
    augmented = matrix.row_join(one).rank()
    return {
        "a": a,
        "m": m,
        "degree": degree,
        "integral_dim": len(nullspace),
        "constraint_rows": len(keys),
        "bracket_count": matrix.cols,
        "bracket_rank": rank,
        "augmented_rank": augmented,
        "constant_in_span": rank == augmented,
        "out_dim": len(out_mons),
    }


def source_substitution_test(poly, a, g):
    expansion = substituted_poly(poly, a, g)
    return min((et for et, _ in expansion), default=10**9)


def identity_and_integrality_checks(max_a: int):
    x, y, mm, cc = sp.symbols("x y m c")

    def pb(f, h):
        return sp.expand(sp.diff(f, x) * sp.diff(h, y) - sp.diff(f, y) * sp.diff(h, x))

    h = x ** (mm + 1) * y - cc * x
    k = x ** mm * y
    identity = sp.factor(pb(y, h) - (mm + 1) / (mm - 1) * pb(x * y, k) - cc)
    symbolic_identity = sp.simplify(identity) == 0

    arbitrary_integrality = True
    samples = 0
    for a in range(2, max_a + 1):
        for m in range(2, a + 1):
            # Nonzero leading coefficient and arbitrary signed rational tail.
            g = {m: sp.Rational(7, 5)}
            for e in range(m + 1, a + 1):
                g[e] = sp.Rational((e + 2) * (-1 if e % 2 else 1), e + 3)
            c = g[m]
            y_poly = {(0, 1): 1}
            h_poly = {(m + 1, 1): 1, (1, 0): -c}
            xy_poly = {(1, 1): 1}
            k_poly = {(m, 1): 1}
            orders = {
                "y": source_substitution_test(y_poly, a, g),
                "H": source_substitution_test(h_poly, a, g),
                "xy": source_substitution_test(xy_poly, a, g),
                "K": source_substitution_test(k_poly, a, g),
            }
            if min(orders.values()) < 0:
                arbitrary_integrality = False
            samples += 1

    # Deliberate coefficient and cancellation mutations, independent of the
    # packet oracle's chosen c=m+1 and tail.
    wrong_coefficient_detected = True
    drop_cancellation_detected = True
    bad_h_integrality_detected = True
    for m in range(2, min(max_a, 10) + 1):
        c = sp.Rational(7, 5)
        h_good = x ** (m + 1) * y - c * x
        h_bad = x ** (m + 1) * y
        k = x ** m * y
        good = sp.simplify((pb(y, h_good) - (m + 1) / (m - 1) * pb(x * y, k)) / c)
        wrong = sp.simplify((pb(y, h_good) - ((m + 1) / (m - 1) - 1) * pb(x * y, k)) / c)
        dropped = sp.simplify((pb(y, h_bad) - (m + 1) / (m - 1) * pb(x * y, k)) / c)
        wrong_coefficient_detected &= good == 1 and wrong != 1
        drop_cancellation_detected &= good == 1 and dropped != 1
        # With the independently expanded collar whose first term is c*t^m,
        # H_bad has the uncancelled c*t^-1 term.
        bad_h_order = source_substitution_test({(m + 1, 1): 1}, m, {m: c})
        bad_h_integrality_detected &= bad_h_order < 0

    return {
        "symbolic_identity": symbolic_identity,
        "arbitrary_tail_integrality": arbitrary_integrality,
        "integrality_samples": samples,
        "mutation_wrong_coefficient_detected": wrong_coefficient_detected,
        "mutation_drop_cancellation_detected": drop_cancellation_detected,
        "mutation_drop_H_integrality_detected": bad_h_integrality_detected,
    }


def certificate_checks(packet_cases):
    """Check the packet's stored left-null certificates using our brackets."""
    checked = 0
    passed = 0
    failures = []
    for row in packet_cases:
        if row["constant_in_span"]:
            continue
        checked += 1
        a = row["a"]
        degree = row["degree"]
        coeffs = row["g_coeffs"]
        g = {i + 2: sp.Rational(c) for i, c in enumerate(coeffs) if c}
        mons, _, _, nullspace = source_basis(degree, a, g)
        matrix, out_mons = bracket_matrix(nullspace, mons, degree)
        ell = sp.zeros(len(out_mons), 1)
        for mon, value in row["witness"].items():
            ij = ast.literal_eval(mon)
            ell[out_mons.index(tuple(ij)), 0] = sp.Rational(value)
        annihilates = all(v == 0 for v in (ell.T * matrix).tolist()[0])
        detects_one = (ell[out_mons.index((0, 0)), 0] != 0)
        if annihilates and detects_one:
            passed += 1
        else:
            failures.append({"a": a, "degree": degree, "g_coeffs": coeffs,
                             "annihilates": annihilates, "detects_one": detects_one})
    return {"checked": checked, "passed": passed, "failures": failures}


def compare_packet(packet_cases, scanned):
    expected = {}
    for row in packet_cases:
        key = (row["a"], row["degree"], tuple(row["g_coeffs"]))
        expected.setdefault(key, row)
    comparisons = 0
    failures = []
    for row in scanned:
        a = row["a"]
        degree = row["degree"]
        # The packet encodes pure profiles with trailing zero coefficients
        # omitted, e.g. (a,m)=(6,3) is [0,1], not [0,1,0,0,0].
        coeffs = tuple([0] * (row["m"] - 2) + [1])
        key = (a, degree, coeffs)
        target = expected.get(key)
        if target is None:
            failures.append({"key": key, "reason": "missing packet row"})
            continue
        comparisons += 1
        fields = ("integral_dim", "bracket_count", "bracket_rank",
                  "augmented_rank", "constant_in_span")
        for field in fields:
            if row[field] != target[field]:
                failures.append({"key": key, "field": field,
                                 "independent": row[field], "packet": target[field]})
    return {"comparisons": comparisons, "failures": failures}


def compare_packet_profiles(packet_cases, records):
    """Compare every packet row, retaining its exact (possibly dense) profile."""
    expected = {}
    for row in packet_cases:
        key = (row["a"], row["degree"], tuple(row["g_coeffs"]))
        expected.setdefault(key, row)
    comparisons = 0
    failures = []
    fields = ("integral_dim", "bracket_count", "bracket_rank",
              "augmented_rank", "constant_in_span")
    for record in records:
        row = record["row"]
        key = (row["a"], row["degree"], tuple(record["profile"]))
        target = expected.get(key)
        if target is None:
            failures.append({"key": key, "reason": "missing packet row"})
            continue
        comparisons += 1
        for field in fields:
            if row[field] != target[field]:
                failures.append({"key": key, "field": field,
                                 "independent": row[field], "packet": target[field]})
    return {"comparisons": comparisons, "failures": failures}


def mutation_rank_checks():
    drop = exact_case(4, 4, 2, mutation="drop_integrality")
    zero = exact_case(4, 2, 4, mutation="zero_constant")
    return {
        "drop_integrality_D2_spans_one": drop["constant_in_span"],
        "zero_constant_D4_rejects_one": not zero["constant_in_span"],
        "drop_integrality_rank": drop["bracket_rank"],
        "drop_integrality_augmented_rank": drop["augmented_rank"],
        "zero_constant_rank": zero["bracket_rank"],
        "zero_constant_augmented_rank": zero["augmented_rank"],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-a", type=int, default=6)
    ap.add_argument("--max-degree", type=int, default=8)
    ap.add_argument("--output", type=Path)
    args = ap.parse_args()

    packet = json.loads((RESULTS / "exact-search.json").read_text())
    scanned = []
    threshold_rows = []
    # Pure first-order profiles, including the unrecorded D=8 endpoint for
    # (a,m)=(6,6).  The packet's D<=7 rows are compared field-for-field.
    for a in range(2, args.max_a + 1):
        for m in range(2, a + 1):
            max_d = min(args.max_degree, m + 2)
            for degree in range(2, max_d + 1):
                row = exact_case(a, m, degree)
                scanned.append(row)
            observed = [r for r in scanned if r["a"] == a and r["m"] == m]
            threshold = next((r["degree"] for r in observed if r["constant_in_span"]), None)
            threshold_rows.append({"a": a, "m": m, "threshold": threshold,
                                   "expected": m + 2,
                                   "below_all_reject": all(not r["constant_in_span"]
                                                           for r in observed if r["degree"] <= m + 1)})

    # Full clean-room replay of the packet's 120 rows (pure profiles plus the
    # dense signed profile), retaining the packet's abbreviated pure-profile
    # encoding in the comparison key.
    packet_replay = []
    for a in range(2, min(args.max_a, 6) + 1):
        for m in range(2, a + 1):
            profile = [0] * (m - 2) + [1]
            for degree in range(2, min(args.max_degree, 7) + 1):
                packet_replay.append({
                    "profile": profile,
                    "row": exact_case(a, m, degree),
                })
        dense_profile = [(-1) ** j * (j + 1) for j in range(a - 1)]
        dense_tail = {e + 2: sp.Rational(c) for e, c in enumerate(dense_profile)}
        for degree in range(2, min(args.max_degree, 7) + 1):
            packet_replay.append({
                "profile": dense_profile,
                "row": exact_case(a, 2, degree, tail=dense_tail),
            })

    # A dense signed tail (the packet's second profile) is independently
    # checked at a few degrees; its first nonzero order is m=2.
    dense_rows = []
    for a in range(2, min(args.max_a, 6) + 1):
        tail = {e: sp.Rational((-1) ** (e - 2) * (e - 1)) for e in range(2, a + 1)}
        for degree in range(2, min(args.max_degree, 4) + 1):
            dense_rows.append(exact_case(a, 2, degree, tail=tail))

    result = {
        "schema": 1,
        "python": __import__("sys").version,
        "sympy": sp.__version__,
        "identity_integrality": identity_and_integrality_checks(max(args.max_a, 16)),
        "threshold_rows": threshold_rows,
        "all_thresholds_sharp": all(r["threshold"] == r["expected"] and r["below_all_reject"]
                                    for r in threshold_rows),
        "dense_rows": dense_rows,
        "packet_rank_comparison": compare_packet(packet["cases"],
                                                  [r for r in scanned if r["degree"] <= 7]),
        "packet_full_rank_replay": compare_packet_profiles(packet["cases"], packet_replay),
        "packet_certificate_check": certificate_checks(packet["cases"]),
        "mutation_rank_checks": mutation_rank_checks(),
        "packet_result_sha256": {
            p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(RESULTS.glob("*.json"))
        },
    }
    text = json.dumps(result, indent=2, sort_keys=True, default=str) + "\n"
    if args.output:
        args.output.write_text(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
