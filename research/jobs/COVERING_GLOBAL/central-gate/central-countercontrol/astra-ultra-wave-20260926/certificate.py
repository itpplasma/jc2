#!/usr/bin/env python3
"""Bounded exact behavioral checks; the universal proof is in result.md."""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json


def cycles(p):
    unseen = set(range(len(p)))
    answer = []
    while unseen:
        a = min(unseen)
        cycle = []
        while a in unseen:
            unseen.remove(a)
            cycle.append(a)
            a = p[a]
        answer.append(cycle)
    return answer


def lifted_endpoint(e, k, a, u_winding, eta_winding):
    # Continuous root lift: w(s)=exp(2*pi*i*phase(s)).
    # At every s, k*u_winding*s+e*phase(s)=a+eta_winding*s.
    start = Q(a, e)
    speed = Q(eta_winding - k * u_winding, e)
    assert k * u_winding + e * speed == eta_winding
    endpoint = (start + speed) % 1
    label = endpoint * e
    assert label.denominator == 1
    return int(label)


def mul(p, q, cutoff):
    ans = {}
    for (u1, w1), c1 in p.items():
        for (u2, w2), c2 in q.items():
            if w1 + w2 < cutoff:
                key = u1 + u2, w1 + w2
                ans[key] = ans.get(key, 0) + c1 * c2
    return {key: val for key, val in ans.items() if val}


def power(p, e, cutoff):
    out = {(0, 0): 1}
    for _ in range(e):
        out = mul(out, p, cutoff)
    return out


def marked_compatible(e, k, kp, image, cutoff):
    lhs = mul({(k, 0): 1}, power(image, e, cutoff), cutoff)
    rhs = {(kp, e): 1} if e < cutoff else {}
    return lhs == rhs


def matmul(a, b):
    n = len(a)
    return [[sum(a[i][h] * b[h][j] for h in range(n))
             for j in range(n)] for i in range(n)]


def determinant(a):
    a = [list(row) for row in a]
    out = Q(1)
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return Q(0)
        if i != j:
            a[i], a[j] = a[j], a[i]
            out = -out
        pivot = a[i][i]
        out *= pivot
        for j in range(i + 1, len(a)):
            factor = a[j][i] / pivot
            for h in range(i, len(a)):
                a[j][h] -= factor * a[i][h]
    return out


def trace_discriminant(e, alpha):
    # Build multiplication by w from its action on every basis vector.
    comp = [[Q(0) for _ in range(e)] for _ in range(e)]
    for j in range(e):
        comp[(j + 1) % e][j] = alpha if j + 1 == e else Q(1)
    mat = [[Q(i == j) for j in range(e)] for i in range(e)]
    traces = []
    for _ in range(2 * e - 1):
        traces.append(sum(mat[i][i] for i in range(e)))
        mat = matmul(mat, comp)
    return determinant([[traces[i + j] for j in range(e)] for i in range(e)])


def main():
    counts = {"root_lift_cases": 0, "substitution_cases": 0,
              "trace_pairing_cases": 0}
    for e in range(1, 13):
        for k in range(-12, 13):
            h = [lifted_endpoint(e, k, a, -1, 0) for a in range(e)]
            meridian = [lifted_endpoint(e, k, a, 0, 1) for a in range(e)]
            observed = cycles(h)
            d = gcd(e, k)
            assert len(observed) == d
            assert {len(c) for c in observed} == {e // d}
            assert len(cycles(meridian)) == 1
            # Every eta=1 binomial factor has exactly these root labels.
            factors = [{a for a in range(e) if a % d == j} for j in range(d)]
            assert {frozenset(c) for c in observed} == {frozenset(f) for f in factors}
            assert set().union(*factors) == set(range(e))
            m, n = e // d, k // d
            assert gcd(m, n) == 1
            places = [(j, "zero", m, -n) for j in range(d)]
            places += [(j, "infinity", -m, n) for j in range(d)]
            assert len(places) == 2 * d
            counts["root_lift_cases"] += 1

    for e in range(1, 11):
        for k in range(-5, 6):
            for n in range(-3, 4):
                image = {(n, 1): 1}
                for N in (1, 2, 3):
                    cutoff = e * N
                    assert marked_compatible(e, k, k + e * n, image, cutoff)
                    if e > 1:
                        # Deliberately wrong residue cannot be repaired by this unit.
                        assert marked_compatible(e, k, k + e * n + 1, image, cutoff) == (N == 1)
                    counts["substitution_cases"] += 1
            if e > 1:
                nonlinear = {(0, 1): 1, (0, 2): 1}
                assert marked_compatible(e, k, k, nonlinear, e)
                assert not marked_compatible(e, k, k, nonlinear, e + 1 + 1)
                # At normal order e+1, unit-scaled maps distinguish k mod e.
                assert not marked_compatible(e, k, k + 1, {(0, 1): 1}, e + 1)

    for e in range(1, 9):
        for k in range(-5, 6):
            alpha = Q(3) * Q(2) ** (-k)
            observed = trace_discriminant(e, alpha)
            expected = (-1) ** ((e - 1) * (e - 2) // 2) * e ** e * alpha ** (e - 1)
            assert observed == expected
            counts["trace_pairing_cases"] += 1

    controls = []
    for e, k in ((3, 0), (3, 1), (3, 3), (1, 1), (6, -2)):
        h = [lifted_endpoint(e, k, a, -1, 0) for a in range(e)]
        cs = cycles(h)
        controls.append({"e": e, "k": k, "h": h, "cycles": cs,
                         "orbit_length": len(cs[0]), "all_nearby_ends": 2 * len(cs),
                         "central_missing_primes": 1, "central_retained_primes": 0})
    mutation_failures = {
        "central_connected_implies_h_trivial": controls[1]["h"] != list(range(3)),
        "orbit_count_is_historical_o": len(controls[1]["cycles"]) != controls[1]["orbit_length"],
        "all_unmarked_thickenings_determine_h": controls[0]["h"] != controls[1]["h"],
        "N1_detects_wrong_residue": marked_compatible(3, 0, 1, {(0, 1): 1}, 3),
        "N2_also_forgets_eta_marking": not marked_compatible(3, 0, 1, {(0, 1): 1}, 6),
        "positive_u_and_negative_u_have_same_labelled_action":
            lifted_endpoint(3, 1, 0, 1, 0) != lifted_endpoint(3, 1, 0, -1, 0),
    }
    assert all(mutation_failures.values())
    result = {"status": "PASS", "coefficient_arithmetic": "exact integers and rationals",
              "counts": counts, "controls": controls, "mutants_rejected": mutation_failures,
              "nonclaim": "No finite bound or actual Keller-source realization is certified."}
    target = Path(__file__).with_name("certificate-results.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "counts": counts,
                      "mutants_rejected": len(mutation_failures)}, sort_keys=True))


if __name__ == "__main__":
    main()
