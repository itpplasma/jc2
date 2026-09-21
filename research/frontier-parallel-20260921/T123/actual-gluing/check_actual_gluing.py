#!/usr/bin/env python3
"""Exact finite controls; no claim to certify a Keller source or the topology imports."""
from __future__ import annotations
import hashlib
import itertools as it
import json
import random
import sys
from fractions import Fraction as F
from math import gcd, prod
from pathlib import Path
from gluing_core import (cap_meridian, canonical_corner, continuant, determinant,
                         filling_matrix, seifert_test, transport, two_cone_with_cap_types)

counts: dict[str, int] = {}

def bump(key: str, n: int = 1) -> None:
    counts[key] = counts.get(key, 0) + n


def rejected(fn) -> None:
    try:
        fn()
    except (ValueError, TypeError):
        bump("invalid_inputs_rejected")
    else:
        raise AssertionError("A deliberate invalid input was accepted")


def direct_nonfibre_value(cp, sp):
    pairs = cp + [(abs(a), t if a > 0 else -t) for a, t in sp]
    return prod(a for a, _ in pairs) * sum((F(t, a) for a, t in pairs), F(0))


rng = random.Random(20260921)
for A in range(2, 9):
    for B in range(2, 9):
        for b1 in range(1, A):
            for b2 in range(1, B):
                if gcd(A, b1) != 1 or gcd(B, b2) != 1:
                    continue
                cp = [(A, b1), (B, b2)]
                for u in range(-4, 5):
                    sp = [(1, u), (-1, 0)]
                    v = seifert_test(0, cp, sp, actual_caps_certified=True)
                    d = A * B * u + B * b1 + A * b2
                    assert v.determinant == d
                    assert abs(determinant(filling_matrix(cp, sp))) == abs(d)
                    assert (v.result == "S3_GIVEN_MARKED_INPUTS") == (abs(d) == 1)
                    for k1, k2 in [(-2, 1), (3, -1), (1, 1)]:
                        changed_cp = [(A, b1 - A * k1), (B, b2 - B * k2)]
                        changed_sp = [(1, u + k1 + k2), (-1, 0)]
                        changed = seifert_test(0, changed_cp, changed_sp, actual_caps_certified=True)
                        assert changed.determinant == d and changed.result == v.result
                        bump("section_changes")
                    sign = seifert_test(0, [(A, -b1), (B, -b2)],
                                        [(a, -t) for a, t in sp], actual_caps_certified=True)
                    assert sign.determinant == -d and sign.result == v.result
                    bump("two_cone_determinant_cases")

for _ in range(4000):
    g, s, b = rng.randrange(2), rng.randrange(4), rng.randrange(1, 4)
    cp, sp = [], []
    for j in range(s):
        a = rng.randrange(2, 9)
        t = rng.choice([x for x in range(-8, 9) if gcd(a, x) == 1])
        cp.append((a, t))
    options = [(a, t) for a in range(-5, 6) for t in range(-5, 6) if gcd(a, t) == 1]
    sp = [rng.choice(options) for j in range(b)]
    v = seifert_test(g, cp, sp, actual_caps_certified=True)
    if all(a for a, _ in sp):
        d = direct_nonfibre_value(cp, sp)
        assert d.denominator == 1
        assert abs(determinant(filling_matrix(cp, sp))) == abs(d)
        expected = g == 0 and s + sum(abs(a) > 1 for a, _ in sp) <= 2 and abs(d) == 1
        assert (v.result == "S3_GIVEN_MARKED_INPUTS") == expected
        bump("general_nonfibre_presentations")
    else:
        expected = g == 0 and s == 0 and sum(a == 0 for a, _ in sp) == 1 and all(abs(a) <= 1 for a, _ in sp)
        assert (v.result == "S3_GIVEN_MARKED_INPUTS") == expected
        bump("general_fibre_presentations")
    assert not v.source_certified
    assert seifert_test(g, cp, sp, actual_caps_certified=False).result == "UNKNOWN"

matrices = []
for m, n in it.product(range(-3, 4), repeat=2):
    u = ((1, n), (m, 1 + m * n))
    matrices.extend([u, (u[1], u[0])])
for length in range(5):
    for tail in it.product(range(2, 5), repeat=length):
        alpha = continuant(tail)
        beta = continuant(tail[1:]) if tail else 0
        if tail:
            cf = F(tail[-1])
            for z in reversed(tail[:-1]):
                cf = z - 1 / cf
            assert cf == F(alpha, beta)
        for b0 in range(-2, 7):
            slope = cap_meridian(b0, tail)
            image = [b0 * alpha - beta] + [continuant(tail[i:]) for i in range(length + 1)]
            if not tail:
                image = [b0, 1]
            rows = [[0] * (length + 2) for _ in range(length + 1)]
            rows[0][0], rows[0][1] = 1, -b0
            if tail:
                rows[0][2] = 1
            for j, z in enumerate(tail, 1):
                rows[j][j], rows[j][j + 1] = 1, -z
                if j < length:
                    rows[j][j + 2] = 1
            assert all(sum(x * y for x, y in zip(row, image)) == 0 for row in rows)
            minors = [(-1) ** j * determinant([row[:j] + row[j + 1:] for row in rows])
                      for j in range(length + 2)]
            assert minors == image or minors == [-x for x in image]
            assert slope[0] * image[0] + slope[1] * image[1] == 0
            bump("linear_plumbing_integral_presentations")
            for u in matrices:
                out = transport(u, slope)
                changed_u = ((u[0][0] + u[0][1], u[0][1]),
                             (u[1][0] + u[1][1], u[1][1]))
                assert transport(changed_u, cap_meridian(b0 + 1, tail)) == out
                bump("unimodular_collar_and_section_cases")

local_models = []
for p in range(2, 8):
    for q in range(p + 1, 11):
        if gcd(p, q) != 1:
            continue
        for length in range(4):
            for tail in it.product(range(2, 5), repeat=length):
                for e in range(1, 61):
                    for b0 in range(-2, 5):
                        c = canonical_corner(p, q, e, b0, tail)
                        if c is None:
                            continue
                        assert e * c["a"] == c["alpha"] * (p + q) - 1
                        if c["a"] == 1:
                            assert length <= 1
                            assert e == c["alpha"] * (p + q) - 1
                            bump("regular_corner_tail_cases")
                        if e < p + q - 1:
                            assert c["a"] > 1
                        # Basis (d,h0) to (h0,h), with h=l*h0-d.
                        u = ((c["winding"], 1), (-1, 0))
                        assert transport(u, cap_meridian(b0, tail)) == (c["a"], -c["alpha"])
                        c2 = canonical_corner(p, q, e, b0 + 1, tail)
                        assert c2 and c2["a"] == c["a"] and c2["winding"] == c["winding"] + 1
                        bump("canonical_corner_ledgers")
                        if len(local_models) < 250:
                            local_models.append((p, q, e, c["k"]))

# Sparse Laurent differentiation is independent of the monomial Jacobian formula.
def diff(poly, variable):
    out = {}
    for powers, coefficient in poly.items():
        k = powers[variable]
        if k:
            v = list(powers)
            v[variable] -= 1
            out[tuple(v)] = k * coefficient
    return out


def multiply(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            key = (i + k, j + l)
            out[key] = out.get(key, 0) + x * y
    return {k: v for k, v in out.items() if v}


for p, q, e, k in local_models:
    P = {(-p, 0): 1, (1 - p, 0): 2, (3 - p, 0): -1, (k - p, e): 1}
    Q = {(-q, 0): 1}
    cross = multiply(diff(P, 1), diff(Q, 0))
    jac = {k: -v for k, v in cross.items()}
    assert not multiply(diff(P, 0), diff(Q, 1))
    assert jac == {(k - p - q - 1, e - 1): q * e}
    bump("literal_laurent_jacobians")

# A nontrivial finite quotient certifies that det=1 alone is unsafe.
def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def order(p):
    v, n = tuple(range(len(p))), 0
    while True:
        v, n = compose(p, v), n + 1
        if v == tuple(range(len(p))):
            return n
        assert n <= 120


x, y = (1, 0, 3, 2, 4), (2, 1, 4, 3, 0)
assert (order(x), order(y), order(compose(x, y))) == (2, 3, 5)
cp, sp = [(2, -1), (3, 1)], [(5, 1)]
assert abs(determinant(filling_matrix(cp, sp))) == 1
assert seifert_test(0, cp, sp, actual_caps_certified=True).result == "NOT_S3"
assert seifert_test(0, cp, [(1, 0)], actual_caps_certified=True).result == "S3_GIVEN_MARKED_INPUTS"
assert seifert_test(0, cp, [(1, 1)], actual_caps_certified=True).result == "NOT_S3"
assert two_cone_with_cap_types(cp, [("nonsolid", None)]).result == "NOT_S3"
assert two_cone_with_cap_types(cp, [("unknown", None)]).result == "UNKNOWN"
rejected(lambda: seifert_test(0, cp, [(2, 2)], actual_caps_certified=True))
rejected(lambda: seifert_test(-1, cp, [(1, 0)], actual_caps_certified=True))
rejected(lambda: seifert_test(0, cp, [(1, 0)], actual_caps_certified="false"))
rejected(lambda: seifert_test(0, [(4, 2)], [(1, 0)], actual_caps_certified=True))
rejected(lambda: seifert_test(0, cp, [], actual_caps_certified=True))
rejected(lambda: cap_meridian(1, [1]))
rejected(lambda: cap_meridian(True, []))
rejected(lambda: transport(((2, 0), (0, 1)), (1, 0)))
rejected(lambda: transport(((1, 0), (0, 1)), (0, 0)))
rejected(lambda: canonical_corner(2, 3, 0, 1, []))

root = Path(__file__).resolve().parent
print(json.dumps({
    "status": "PASS_EXACT_CONTROLS_ONLY", "counts": counts,
    "source_geometry_certified": False, "universal_JC2_proved": False,
    "independent_mathematical_review": "NOT_PERFORMED",
    "perfect_quotient_control": {"orders": [2, 3, 5], "homology_determinant_abs": 1,
                                 "sphere_verdict": "NOT_S3"},
    "unknown_cap_case": "UNKNOWN", "python": sys.version.split()[0],
    "sha256": {name: hashlib.sha256((root / name).read_bytes()).hexdigest()
               for name in ["gluing_core.py", "check_actual_gluing.py"]}
}, indent=2, sort_keys=True))
