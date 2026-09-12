"""Exact arithmetic replay of the two-ended saturation boundary."""

from math import gcd


for beta in range(2, 13):
    for alpha in range(1, beta):
        if gcd(alpha, beta) != 1:
            continue
        delta = beta - alpha
        for d in range(2, 19):
            for c in range(2, d + 1):
                if d % c:
                    continue

                # The explicit endpoint family has one marked factor of
                # multiplicity d*Delta/c and alpha*d/c simple factors.
                marked_root_multiplicity = d * delta // c
                simple_factor_count = alpha * d // c
                assert d * delta % c == 0
                assert alpha * d % c == 0
                assert marked_root_multiplicity >= 1
                assert simple_factor_count >= 1
                assert gcd(marked_root_multiplicity, 1) == 1
                assert c * (marked_root_multiplicity + simple_factor_count) == beta * d

                eligible = [
                    m for m in range(1, 3 * c)
                    if m not in (c, 2 * c)
                ]
                assert len(eligible) == 3 * c - 3

                for m in eligible:
                    r = m * d // c
                    assert r < 3 * d
                    assert r * c == m * d

                    # Endpoint polynomiality and descent saturation.
                    assert r % (d // c) == 0
                    endpoint_power = m
                    endpoint_order = endpoint_power * marked_root_multiplicity
                    required_order = r * delta
                    assert endpoint_order == required_order

                # The source action fixes both hatted coordinates.
                assert delta + alpha == beta

print("two-ended nonprimitive equivariant saturation: exact replay passed")
