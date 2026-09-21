#!/usr/bin/env python3
"""Exact bounded arithmetic controls for proof.md; no source/cover verifier.

Only integers and fractions over Q are used. Laurent exponents may be
negative. The root-character test does not numerically approximate roots of
unity. There is no saturation, localization, or geometric existence claim.
"""

from fractions import Fraction
from math import gcd
import json
import platform


def root_character_writhe(strands, exponents):
    """Count winding from each literal root ratio; reject unresolved pairs."""
    total = 0
    for k in range(1, strands):
        separating = [b for b in exponents if (k * b) % strands]
        if not separating:
            raise ValueError("the Laurent parametrization is not primitive")
        total += max(separating)
    return total


def cyclic_orbits(size, step):
    unseen = set(range(size))
    lengths = []
    while unseen:
        start = min(unseen)
        orbit = []
        i = start
        while i not in orbit:
            orbit.append(i)
            unseen.remove(i)
            i = (i + step) % size
        assert i == start
        lengths.append(len(orbit))
    return lengths


def image_of_pair(e, c, mm_coefficient, cap_coefficient):
    # Columns are the images (e,0) and (-c,-1) in (m_1,ell_1).
    return (e * mm_coefficient - c * cap_coefficient, -cap_coefficient)


def check_row(m, r, s, beta, e):
    n1, n2 = m * r, m * s
    a = m * s * (r - 1) + beta
    c = m * (r - 1) * (s - 1) + (m - 1) * (a - 1)
    w_p = root_character_writhe(n1, [n2, beta])
    w_q = root_character_writhe(n2, [n1, beta + n1 - n2])
    assert w_p - n1 + 1 == c == w_q - n2 + 1
    h_eta_linking = w_q + n1  # Includes the diagonal parallel contribution.
    assert n1 + n2 - 1 - h_eta_linking == -c
    B = m * a - c
    lengths = cyclic_orbits(e, B)
    assert len(set(lengths)) == 1
    N = lengths[0]
    assert N == e // gcd(e, B)
    assert (N * B) % e == 0
    A = N * B // e
    assert gcd(A, N) == 1
    assert image_of_pair(e, c, A, -N) == (N * m * a, N)
    # Direct lattice minimality, independent of the gcd formula.
    assert all((j * B) % e for j in range(1, N))
    assert r * s * m - a == m * s - beta > 0
    return c, B, N, A


def main():
    count = 0
    signs = {-1: 0, 0: 0, 1: 0}
    for m in range(2, 6):
        for r in range(2, 6):
            for s in range(r + 1, 9):
                if gcd(r, s) != 1:
                    continue
                for beta in range(1 - m * s * (r - 1), m * s):
                    if gcd(m, beta) != 1:
                        continue
                    for e in range(2, 18):
                        _, B, _, _ = check_row(m, r, s, beta, e)
                        signs[(B > 0) - (B < 0)] += 1
                        count += 1

    controls = {}
    controls["actual_deepest_target_fibre_case"] = check_row(2, 2, 3, -3, 7)
    assert controls["actual_deepest_target_fibre_case"] == (6, 0, 1, 0)
    controls["degree_ten_nontrivial_fibre_degree"] = check_row(2, 2, 5, -1, 3)
    assert controls["degree_ten_nontrivial_fibre_degree"] == (16, 2, 3, 2)
    controls["generic_four_six"] = check_row(2, 2, 3, 5, 6)
    assert controls["generic_four_six"] == (14, 8, 3, 4)
    controls["signed_negative_B_laurent_control"] = check_row(2, 2, 3, -5, 3)
    assert controls["signed_negative_B_laurent_control"] == (4, -2, 3, -2)

    # Actual p=t^4+t: p^(3/2)=t^6*(1+t^-3)^(3/2).
    # q=t^6+3/2*t^3 leaves constant -3/8 and first odd exponent -3,
    # with coefficient 1/16. Changing from t to p^(1/4) preserves that
    # first non-even exponent and its nonzero leading coefficient.
    b = Fraction(1)
    binomial = [b]
    for k in range(1, 4):
        b *= (Fraction(3, 2) - k + 1) / k
        binomial.append(b)
    assert binomial == [1, Fraction(3, 2), Fraction(3, 8), Fraction(-1, 16)]

    rejected = []
    try:
        root_character_writhe(8, [12, -2])
    except ValueError:
        rejected.append("two-pair formula on an unresolved gcd-two end")
    else:
        raise AssertionError("nonprimitive negative control was accepted")
    # Mutation: reverse only the meridian coefficient of gamma.
    if image_of_pair(7, -6, 0, -1) != (6, 1):
        rejected.append("one-sided sign reversal of the actual cap image")
    else:
        raise AssertionError("sign mutation was accepted")
    # Mutation: omit the diagonal n1 contribution to the target parallel.
    w_q = root_character_writhe(6, [4, -5])
    assert w_q == 11
    if 4 + 6 - 1 - w_q != -6:
        rejected.append("dropping the diagonal target parallel contribution")
    else:
        raise AssertionError("diagonal mutation was accepted")
    # Mutation: import N=1 despite a nontrivial cable-fibre permutation.
    if cyclic_orbits(3, 2) != [1, 1, 1]:
        rejected.append("coprime global-fibre conclusion on a cable block")
    else:
        raise AssertionError("fibre-degree mutation was accepted")

    print(json.dumps({
        "status": "PASS: bounded arithmetic and mutation controls only",
        "python": platform.python_version(),
        "coefficient_field": "Q; integral Laurent exponents",
        "rows": count,
        "B_sign_rows": signs,
        "named_controls_c_B_N_A": controls,
        "rejected_controls": rejected,
        "non_claims": ["no finite-cover realization", "no source theorem verification",
                       "no universal source-degree cutoff", "no independent review"]
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
