#!/usr/bin/env python3
"""Second exact control: local capacity and torus-cover longitudinal degree."""
from __future__ import annotations
import hashlib
import itertools
import json
import sys
from pathlib import Path
from check_higher_singularities import compose, power, inverse, fixed, orbits, separated_budget


def torus_degree_controls():
    checked = relations = unit_cases = 0
    for n in range(1, 6):
        ps = tuple(itertools.permutations(range(n)))
        identity = tuple(range(n))
        for m, ell in itertools.product(ps, repeat=2):
            if compose(m, ell) != compose(ell, m):
                continue
            if len(orbits((m, ell))) != 1:
                continue
            checked += 1
            cycles = orbits((m,))
            f = len(cycles)
            index = {x: i for i, c in enumerate(cycles) for x in c}
            induced = tuple(index[ell[min(c)]] for c in cycles)
            assert len(orbits((induced,))) == 1
            assert all(len(c) == n//f for c in cycles)
            for k in range(-6, 7):
                for a in range(n):
                    if compose(power(m, a), power(ell, k)) == identity:
                        relations += 1
                        assert k % f == 0
                        if abs(k) == 1:
                            unit_cases += 1
                            assert f == 1
    m, ell = (0, 1, 2), (1, 2, 0)
    assert power(ell, 3) == m
    assert len(orbits((m,))) == 3
    assert power(ell, 1) != m
    return {"transitive_commuting_pairs": checked, "tested_identity_relations": relations,
            "unit_winding_relations": unit_cases,
            "winding_three_residue_degree_three_control": True}


def capacity_controls():
    equations = nonnegative = 0
    for mu in range(2, 51):
        for d in range(1, mu+1):
            m = mu-d
            total_delta = d-1
            for b in range(1, 7):
                for delta_p in range(total_delta+1):
                    n_local = mu-b*m-delta_p
                    outside_delta = total_delta-delta_p
                    assert n_local == 1+outside_delta-(b-1)*m
                    equations += 1
                    if n_local >= 0:
                        nonnegative += 1
                        assert outside_delta >= (b-1)*m-1
    for mu in range(2, 51):
        for b in range(2, 8):
            n_local = b-(b-1)*mu
            if n_local >= 0:
                assert (mu, b, n_local) == (2, 2, 0)
    return {"capacity_identities_checked": equations,
            "nonnegative_local_ledgers": nonnegative,
            "immersed_multibranch_arithmetic_exception": [2, 2, 0],
            "degree_two_purity_is_mathematical_not_computational": True}


def sharp_numerical_survivor():
    # An arithmetic/local-action control, NOT a global cover or Keller source.
    mu, m, d = 5, 2, 3
    node_a, node_b = (1, 0, 2, 3, 4), (0, 1, 3, 2, 4)
    node = separated_budget((node_a, node_b), [fixed(node_a), fixed(node_b)])
    assert node == {"mu": 5, "n": 1, "delta": 0}
    # Local (3,4) knot group on four sheets plus a fixed singleton.
    u, v = (1, 2, 0, 3, 4), (1, 2, 3, 0, 4)
    identity = tuple(range(mu))
    assert power(u, 3) == power(v, 4) == identity
    meridian = compose(inverse(u), v)
    assert sorted(len(o) for o in orbits((u, v))) == [1, 4]
    assert len(fixed(meridian)) == d
    singular = separated_budget((u, v), [fixed(meridian)])
    assert singular == {"mu": 5, "n": 1, "delta": 2}
    assert mu-m-node['delta']-singular['delta'] == 1
    return {"mu": mu, "missing_degree": m, "retained_degree": d,
            "node": node, "singular_branch": singular,
            "numerical_source_Euler": 1, "global_cover_constructed": False,
            "T1_proved": False, "T3_proved": False}


def main():
    result = {"scope": "Finite algebra and local-action controls only",
              "python": sys.version.split()[0],
              "torus": torus_degree_controls(),
              "capacity": capacity_controls(),
              "numerical_survivor": sharp_numerical_survivor(),
              "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependency_sha256": hashlib.sha256(Path(__file__).with_name('check_higher_singularities.py').read_bytes()).hexdigest()}
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
