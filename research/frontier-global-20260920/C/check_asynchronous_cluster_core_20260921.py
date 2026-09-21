#!/usr/bin/env python3
"""Exact controls for the separated asynchronous collapse-core theorem.

No geometric isotopy or source realization is inferred from these checks.
Run: python C/check_asynchronous_cluster_core_20260921.py
"""

from fractions import Fraction
from math import comb, gcd


def shifted_monomial_power(exponent, shift, power):
    return {exponent * k: comb(power, k) * (-shift) ** (power - k)
            for k in range(power + 1)}


def subtract(f, g):
    return {k: f.get(k, 0) - g.get(k, 0) for k in f.keys() | g.keys()
            if f.get(k, 0) != g.get(k, 0)}


def poly_eval(f, x):
    return sum(c * x ** k for k, c in f.items())


def geometry_controls():
    count = 0
    for r in range(2, 6):
        for s in range(r + 1, 10):
            if gcd(r, s) != 1:
                continue
            radius, root_bound = 2 ** s + 1, 2
            translation = 2 * radius + 1
            assert root_bound ** r > 3  # R+max|a_i|, R=2, a_i=0,1
            assert root_bound ** s < radius
            assert translation > 2 * radius
            restricted = subtract(shifted_monomial_power(s, translation, r),
                                  shifted_monomial_power(r, 1, s))
            assert max(restricted) == r * (s - 1)
            assert restricted[r * (s - 1)] == s
            for t in (-2, -1, 0, 1, 2):
                oracle = (t ** s - translation) ** r - (t ** r - 1) ** s
                assert poly_eval(restricted, t) == oracle
            count += 1

    overlap = subtract({3: 1}, shifted_monomial_power(1, 1, 3))
    assert overlap == {2: 3, 1: -3, 0: 1}
    a, b, c = overlap[2], overlap[1], overlap[0]
    assert b * b - 4 * a * c == -3  # two distinct conjugate x-roots
    assert Fraction(c, a) == Fraction(1, 3)  # |x|^2=1/3
    assert poly_eval(overlap, 0) != 0  # y^2=x^3 has two nonzero roots
    assert poly_eval(overlap, Fraction(1, 2)) == Fraction(1, 4)
    # Thus 6y(1-2x) never vanishes: the four mutual points are transverse.
    assert not (0 > 1 + 1)  # equal centers cannot support disjoint disks
    assert 1000 > 2 * (2 ** 7 + 1)  # displayed (4,7) example
    print(f"PASS: {count} exact separated intersecting-template controls")
    print("PASS: polynomial overlap control has four transverse intersections")


def reduce_word(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def inverse_word(word):
    return tuple(-letter for letter in reversed(word))


def substitute(word, automorphism):
    result = ()
    for letter in word:
        image = automorphism[abs(letter) - 1]
        result += image if letter > 0 else inverse_word(image)
    return reduce_word(result)


IDENTITY = tuple((i,) for i in range(1, 5))


def compose(left, right):
    return tuple(substitute(word, left) for word in right)


def artin(j, sign):
    images = list(IDENTITY)
    if sign > 0:
        images[j - 1], images[j] = (j, j + 1, -j), (j,)
    else:
        images[j - 1], images[j] = (j + 1,), (-(j + 1), j, j + 1)
    return tuple(images)


def braid_automorphism(word):
    result = IDENTITY
    for letter in word:
        result = compose(result, artin(abs(letter), 1 if letter > 0 else -1))
    return result


def multiply(p, q):
    return tuple(p[q[i]] for i in range(3))


def inverse(p):
    return tuple(p.index(i) for i in range(3))


def evaluate(word, images):
    result = (0, 1, 2)
    for letter in word:
        image = images[abs(letter) - 1]
        result = multiply(result, image if letter > 0 else inverse(image))
    return result


def hurwitz(images, word):
    # Independent tuple action, without free words or substitution.
    images = list(images)
    for letter in word:
        i = abs(letter) - 1
        a, b = images[i], images[i + 1]
        if letter > 0:
            images[i:i + 2] = [multiply(multiply(a, b), inverse(a)), a]
        else:
            images[i:i + 2] = [b, multiply(multiply(inverse(b), a), b)]
    return tuple(images)


def generated(generators):
    group, queue = {(0, 1, 2)}, [(0, 1, 2)]
    while queue:
        p = queue.pop()
        for q in generators:
            pq = multiply(p, q)
            if pq not in group:
                group.add(pq)
                queue.append(pq)
    return group


def braid_control():
    for j in (1, 2, 3):
        assert compose(artin(j, 1), artin(j, -1)) == IDENTITY
        assert compose(artin(j, -1), artin(j, 1)) == IDENTITY
    for j in (1, 2):
        assert braid_automorphism((j, j + 1, j)) == braid_automorphism((j + 1, j, j + 1))
    assert braid_automorphism((1, 3)) == braid_automorphism((3, 1))

    word = (2, -3, -3, -2)
    theta = braid_automorphism(word)
    theta_inverse = braid_automorphism(inverse_word(word))
    assert compose(theta, theta_inverse) == IDENTITY
    for i, image in enumerate(theta, 1):
        abelian = tuple(sum(1 if x == j else -1 if x == -j else 0 for x in image)
                        for j in range(1, 5))
        assert abelian == tuple(int(j == i) for j in range(1, 5))

    a, b, c = (1, 0, 2), (0, 2, 1), (2, 1, 0)
    images = (a, a, b, c)
    evaluated = tuple(evaluate(w, images) for w in theta)
    assert evaluated == hurwitz(images, word) == (a, b, a, a)
    monodromies = (artin(1, 1), compose(compose(theta, artin(3, 1)), theta_inverse))
    for monodromy in monodromies:
        assert tuple(evaluate(w, images) for w in monodromy) == images
    global_image = generated(images)
    local_image = generated(images[:2] + evaluated[2:])
    assert len(global_image) == 6 and len(local_image) == 2
    assert {g[0] for g in global_image} == {0, 1, 2}
    assert {g[2] for g in local_image} == {2}
    # Wrong-frame mutation: deleting theta destroys the second relation.
    assert tuple(evaluate(w, images) for w in artin(3, 1)) != images
    print("PASS: exact pure-braid control; global image S3, joint local image C2")
    print("PASS: free-word/tuple oracles agree; wrong-frame mutation rejected")


if __name__ == "__main__":
    geometry_controls()
    braid_control()
