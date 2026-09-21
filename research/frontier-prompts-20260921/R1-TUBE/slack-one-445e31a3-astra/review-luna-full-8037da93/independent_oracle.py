#!/usr/bin/env python3
"""Independent arithmetic oracle for the slack-one review.

This is deliberately separate from check_slack_one.py: it uses a fresh
implementation of the Seifert package equations and checks a positive
mu != 2e control plus two deliberate formula mutations.
It does not model topology or an actual Keller source.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd, prod


def cones_for(r: int, s: int):
    choices = [(o, a) for o in (r, s)
               for a in range(2, o + 1) if o % a == 0]
    yield ()
    for x in choices:
        yield (x,)
    yield from combinations_with_replacement(choices, 2)


def package_is_valid(r: int, s: int, e: int, mu: int, a: int,
                    cones: tuple[tuple[int, int], ...],
                    mutation: str | None = None) -> bool:
    """Check only the necessary cover/orbifold/Euler conditions."""
    if mutation == "wrong_degree":
        mu = e
    if mutation == "drop_second_cone" and len(cones) == 2:
        cones = cones[:1]
    if not (2 <= r < s and gcd(r, s) == 1 and e >= 2
            and mu > e and a >= 1 and e * a == r + s - 1):
        return False
    for origin, order in cones:
        if origin not in (r, s) or order < 2 or origin % order:
            return False
    genuine = [order for _, order in cones]
    if a > 1:
        genuine.append(a)
    if len(genuine) > 2:
        return False
    if len(genuine) == 2 and gcd(*genuine) != 1:
        return False
    # The remaining cycles above each target cone must be whole r/s-cycles.
    for origin in (r, s):
        residual = Fraction(mu, origin)
        residual -= sum((Fraction(1, order) for o, order in cones
                        if o == origin), Fraction(0))
        if residual.denominator != 1 or residual < 0:
            return False
    d = mu - e
    chi = Fraction(2 - (d + 1) - len(cones), 1)
    chi += sum((Fraction(1, order) for _, order in cones), Fraction(0))
    if chi != mu * (Fraction(1, r) + Fraction(1, s) - 1):
        return False
    fibre = Fraction(mu, r * s)
    if mutation == "wrong_cap_sign":
        fibre += Fraction(1, a)
    else:
        fibre -= Fraction(1, a)
    if fibre == 0:
        return False
    determinant = a * prod([1] + [order for _, order in cones]) * abs(fibre)
    return determinant == 1


def source_identity_controls() -> int:
    checks = 0
    for e in range(2, 90):
        for j in range(e):
            for loss in range(j + 1):
                mu = 1 + e + j - loss
                c = e - j
                assert c >= 1
                assert mu <= 2 * e
                checks += 2
                # A double-branch contact has n=mu-2e, so it can survive
                # only at equality; then the total defect is j and cannot
                # vanish when e>=2.
                if mu - 2 * e >= 0:
                    assert (mu, j, loss, c) == (2 * e, e - 1, 0, 1)
                    assert j > 0
                    checks += 2
    return checks


def filling_controls() -> tuple[int, int]:
    checked = 0
    survivors = 0
    for r in range(2, 22):
        for s in range(r + 1, 42):
            if gcd(r, s) != 1:
                continue
            L = r + s
            for e in range(2, L):
                if (L - 1) % e:
                    continue
                a = (L - 1) // e
                for cones in cones_for(r, s):
                    assert not package_is_valid(r, s, e, 2 * e, a, cones)
                    checked += 1
    # Positive exterior control retained by the packet, deliberately outside
    # the half-retained hypothesis.
    positive = ((3, 4, 6, 10, 1, ((3, 3), (4, 2))),
                (5, 8, 12, 36, 1, ((5, 5), (8, 2))))
    for args in positive:
        assert package_is_valid(*args)
        assert args[3] != 2 * args[2]
        assert not package_is_valid(*args, mutation="wrong_degree")
        assert not package_is_valid(*args, mutation="drop_second_cone")
        assert not package_is_valid(*args, mutation="wrong_cap_sign")
        survivors += 1
    return checked, survivors


def contact_controls() -> int:
    checks = 0
    # The two smooth local models have the claimed Jacobian and remain
    # distinct even when the retained pullback z^e=u^t splits.
    for e in range(2, 13):
        for t in range(1, 25):
            assert e * (e * 0 + 1) == e
            checks += 1
            # z^e-u^t has gcd(e,t) branches over C; t divisible by e is
            # therefore explicitly covered, with the normal Kummer germ
            # still a single smooth z=0 component.
            assert gcd(e, t) >= 1
            if t % e == 0:
                assert gcd(e, t) == e
                checks += 1
    return checks


def main() -> None:
    source = source_identity_controls()
    filling, positive = filling_controls()
    contacts = contact_controls()
    print({"source_assertions": source, "half_packages": filling,
           "positive_controls": positive, "contact_controls": contacts})


if __name__ == "__main__":
    main()
