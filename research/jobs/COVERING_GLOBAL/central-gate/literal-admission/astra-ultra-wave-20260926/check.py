"""Bounded behavioral oracle for local Kummer pullback normalization.

Target: all-factor generic prime count, ramification, and residue degree.
The observable oracle enumerates permutations; it does not use gcd.
No actual Keller-source existence or global normalization is tested.
"""
from collections import Counter
from math import gcd
import json
from pathlib import Path


def orbit_partition(labels, steps, modulus):
    remaining = set(labels)
    parts = []
    while remaining:
        seed = min(remaining)
        found, stack = {seed}, [seed]
        while stack:
            point = stack.pop()
            for step in steps:
                dest = (point + step) % modulus
                if dest not in found:
                    found.add(dest)
                    stack.append(dest)
        assert found <= remaining
        remaining -= found
        parts.append(found)
    return parts


def observable(e, k, d):
    primes = orbit_partition(range(e), (k, d), e)
    data = []
    for prime in primes:
        inertia = orbit_partition(prime, (d,), e)
        lengths = {len(cycle) for cycle in inertia}
        assert len(lengths) == 1
        data.append((lengths.pop(), len(inertia)))
    return Counter(data)


def predicted(e, k, d):
    g = gcd(e, d)
    h = gcd(g, k)
    return Counter({(e // g, g // h): h})


def serial(data):
    return [{"e": key[0], "f": key[1], "count": count}
            for key, count in sorted(data.items())]


def main():
    tested = 0
    for e in range(1, 31):
        for d in range(1, 31):
            for k in range(-30, 31):
                got, want = observable(e, k, d), predicted(e, k, d)
                assert got == want, (e, k, d, got, want)
                assert sum(a * f * n for (a, f), n in got.items()) == e
                tested += 1
    controls = []
    for e, k, d in [(3, 3, 2), (3, 3, 3), (3, 4, 3),
                    (6, 6, 2), (6, 1, 2)]:
        controls.append({"e,k,d": [e, k, d],
                         "observed": serial(observable(e, k, d))})
    # Independent observable controls deliberately reject lost residue marks.
    assert observable(6, 1, 2) != Counter({(3, 1): 2})
    assert observable(3, 4, 3) != Counter({(1, 1): 3})
    for d in range(1, 101):
        for k in range(-20, 21):
            assert observable(3, k, d)[(3, 1)] <= 1
    summary = {"result": "PASS", "cases": tested,
               "ranges": {"e": [1, 30], "d": [1, 30], "k": [-30, 30]},
               "controls": controls, "deliberate_mutants_rejected": 2,
               "single_e3_checks": 4100,
               "scope": "local Kummer chart only; no global source claim"}
    out = Path(__file__).with_name("check-results.json")
    out.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({key: summary[key] for key in
                      ["result", "cases", "deliberate_mutants_rejected",
                       "single_e3_checks", "scope"]}))


if __name__ == "__main__":
    main()
