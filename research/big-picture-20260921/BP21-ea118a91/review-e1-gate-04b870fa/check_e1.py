#!/usr/bin/env python3
"""Independent finite controls for BP21-01's missing-degree-one gate.

This is an oracle for the permutation and ledger arithmetic only.  It does
not certify the Keller source, the complement topology, or any universal
claim.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import permutations


def identity(n: int) -> tuple[int, ...]:
    return tuple(range(n))


def support(p: tuple[int, ...]) -> set[int]:
    return {i for i, image in enumerate(p) if image != i}


def compose(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(p[q[i]] for i in range(len(p)))


def inverse_perm(p: tuple[int, ...]) -> tuple[int, ...]:
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def generated(gens: tuple[tuple[int, ...], ...]) -> set[tuple[int, ...]]:
    one = identity(len(gens[0]))
    seen = {one}
    pending = [one]
    while pending:
        g = pending.pop()
        for h in gens:
            gh = compose(g, h)
            if gh not in seen:
                seen.add(gh)
                pending.append(gh)
    return seen


def orbit_count(gens: tuple[tuple[int, ...], ...]) -> int:
    n = len(gens[0])
    components = [{i} for i in range(n)]
    for g in gens:
        for i, j in enumerate(g):
            left = next(c for c in components if i in c)
            right = next(c for c in components if j in c)
            if left is not right:
                left |= right
                components.remove(right)
    return len(components)


checks = 0


def require(condition: bool, label: str) -> None:
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1


# A finite permutation cannot have a singleton support.  Exhaustion is only
# a control; the proof used in the review is the injectivity argument.
for n in range(1, 7):
    for p in permutations(range(n)):
        require(len(support(p)) != 1, "no-single-moved-point")
        if len(support(p)) <= 1:
            require(p == identity(n), "support-at-most-one-is-identity")

# The actual gate: if d=mu-1, support <= mu-d=1 forces the meridian image to
# be identity.  Test several possible cover degrees independently of the
# six-sheet parametrization label.
for mu in range(2, 9):
    d, e = mu - 1, 1
    require(e == mu - d, "e-definition")
    for p in permutations(range(mu)):
        if len(support(p)) <= e:
            require(p == identity(mu), "e-one-meridian-identity")

# If every component has e_i<=1, every component meridian is identity.  The
# generated image is then trivial, so it is not transitive for mu>1.
for mu in range(2, 7):
    perms = tuple(identity(mu) for _ in range(3))
    require(len(generated(perms)) == 1, "all-reducible-meridians-killed")
    require(orbit_count(perms) == mu, "trivial-image-not-transitive")

# One killed component does not kill a reducible complement: another
# component may carry a transitive image.  This is a control, not an actual
# plane-source construction.
three_cycle = (1, 2, 0)
require(orbit_count((identity(3), three_cycle)) == 1,
        "one-reducible-component-can-carry-action")

# Disconnectedness is essential: identity monodromy on two sheets is the
# disconnected union of two one-sheet orbits, not a contradiction.
require(orbit_count((identity(2),)) == 2,
        "identity-action-can-be-disconnected")

# Normal generation is deliberately not replaced by ordinary generation.
# A transposition fixes one sheet in its ordinary subgroup, while its normal
# conjugates in S_3 generate the transitive full symmetric group.
transposition = (1, 0, 2)
s3 = tuple(permutations(range(3)))
conjugates = tuple(compose(g, compose(transposition, inverse_perm(g)))
                   for g in s3)
require(len(generated((transposition,))) == 2,
        "ordinary-subgroup-is-not-normal-closure")
require(len(generated(conjugates)) == 6,
        "normal-conjugates-generate-S3")
require(2 in set(range(3)) - support(transposition),
        "ordinary-transposition-has-fixed-sheet")

# Six-sheet-family arithmetic controls, using the exact rational formula.
def p(s: Fraction) -> Fraction:
    return s**4 - s**6


def q(s: Fraction, delta: Fraction) -> Fraction:
    q0 = (s**9 - Fraction(3, 2) * s**7 + Fraction(3, 8) * s**5
          + Fraction(19, 64) * s**3 - Fraction(3, 32) * s)
    return q0 + delta * (s**3 - 2 * s)


delta = Fraction(31, 1728)
require(q(Fraction(1), delta) == Fraction(13, 216),
        "rational-q-plus-one")
require(q(Fraction(-1), delta) == Fraction(-13, 216),
        "rational-q-minus-one")
# At u=s^2=2/3, p=s^4(1-s^2)=4/27 and the factored q_31 has
# (3u-2)^2, so the two nonimmersive parameters meet at (4/27,0).
u = Fraction(2, 3)
require(u**2 * (1 - u) == Fraction(4, 27),
        "rational-y-star-x")
require((3 * u - 2)**2 == 0,
        "rational-y-star-q-factor")

# Under the reviewed conclusion Delta_z=0 for z != y*, the source ledger
# gives n_y*=1-e.  e>0 and n_y*>=0 leave exactly e=1,n_y*=0.
for mu in range(2, 25):
    for e in range(1, mu + 1):
        n = 1 - e
        delta_y = mu - 2 * e - n
        require(e + delta_y == mu - 1, "ledger-reconstruction")
        if e == 1:
            require(n == 0, "ledger-e-one-residual")
        else:
            require(n < 0, "ledger-e-at-least-two-impossible")

print({"status": "PASS_FINITE_CONTROLS_ONLY", "checks": checks})
