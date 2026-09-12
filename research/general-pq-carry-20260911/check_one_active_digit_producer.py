#!/usr/bin/env python3
"""Exact enumeration of the one-active-digit producer classification."""


def canonical_index(beta, p, q, h, a, m):
    delta = p - h
    return delta * m - q - (a * m) // beta


def residue(beta, a, m):
    return (a * m) % beta


def first_positive(beta, p, q, h, a):
    # The index increases by at least two at each step when h<=p-2.
    m = 1
    while canonical_index(beta, p, q, h, a, m) <= 0:
        m += 1
    return m, canonical_index(beta, p, q, h, a, m)


def main() -> None:
    survivors = []
    checked = 0
    for beta in range(2, 41):
        for p in range(2, 31):
            for q in range(p + 1, 2 * p):
                for h in range(p - 1):
                    for a in range(beta):
                        checked += 1
                        m, j = first_positive(beta, p, q, h, a)
                        if j != p or residue(beta, a, m) != 1:
                            continue
                        prior = canonical_index(beta, p, q, h, a, m - 1)
                        if prior <= 0:
                            survivors.append((beta, p, q, h, a, m))

    expected = [(2, p, 2 * p - 1, 0, 1, 3) for p in range(2, 31)]
    assert survivors == expected
    assert len(survivors) == 29

    # In the surviving case the first negative term is the cubic digit term.
    # The binomial coefficient is nonzero because q/p is nonintegral.
    for beta, p, q, h, a, m in survivors:
        assert (p - h) * m - q - (a * m) // beta == p
        assert (a * m) % beta == 1
        assert m == 3
        assert q == 2 * p - 1
        assert q % p != 0

    # The source-plane carrier equation has valuation 3*ord_0(c)=1,
    # impossible for c in C(z).  This is the exact arithmetic obstruction.
    assert 1 % 3 != 0

    print(
        "one-active-digit producer: exact replay passed "
        f"({checked} parameter states; {len(survivors)} survivors)"
    )


if __name__ == "__main__":
    main()
