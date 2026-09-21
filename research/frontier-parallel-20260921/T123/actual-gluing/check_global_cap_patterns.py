#!/usr/bin/env python3
"""Exact finite checks of T123 global cap patterns; no source realization claim."""
from __future__ import annotations
import hashlib
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path
import random
import sys


def cycles(p: tuple[int, ...]) -> list[tuple[int, ...]]:
    if sorted(p) != list(range(len(p))):
        raise ValueError("not a permutation")
    seen: set[int] = set()
    result = []
    for i in range(len(p)):
        if i in seen:
            continue
        orbit = []
        j = i
        while j not in seen:
            seen.add(j)
            orbit.append(j)
            j = p[j]
        result.append(tuple(orbit))
    return result


def compose(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    if len(a) != len(b):
        raise ValueError("incompatible degrees")
    return tuple(a[b[i]] for i in range(len(a)))


def transitive(*perms: tuple[int, ...]) -> bool:
    if not perms or not perms[0] or any(len(p) != len(perms[0]) for p in perms):
        raise ValueError("nonempty common sheet set required")
    for p in perms:
        cycles(p)
    seen = {0}
    todo = [0]
    while todo:
        i = todo.pop()
        for p in perms:
            if p[i] not in seen:
                seen.add(p[i])
                todo.append(p[i])
    return len(seen) == len(perms[0])


def bareiss(a: list[list[int]]) -> int:
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("square matrix required")
    if n == 0:
        return 1
    m = [row[:] for row in a]
    prev = 1
    sign = 1
    for k in range(n - 1):
        if m[k][k] == 0:
            j = next((i for i in range(k + 1, n) if m[i][k]), None)
            if j is None:
                return 0
            m[k], m[j] = m[j], m[k]
            sign *= -1
        pivot = m[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = pivot * m[i][j] - m[i][k] * m[k][j]
                if num % prev:
                    raise ArithmeticError("Bareiss division not exact")
                m[i][j] = num // prev
            m[i][k] = 0
        prev = pivot
    return sign * m[-1][-1]


def presentation(cones: tuple[tuple[int, int], ...],
                 slopes: tuple[tuple[int, int], ...], e: int) -> list[list[int]]:
    """A*q+beta*h=0; sum m-sum q-e*h=0; slope a*m-alpha*h=0."""
    if not slopes:
        raise ValueError("nonempty boundary required")
    if any(a < 2 or math.gcd(a, b) != 1 for a, b in cones):
        raise ValueError("primitive genuine cone pairs required")
    if any(a < 1 or math.gcd(a, b) != 1 for a, b in slopes):
        raise ValueError("primitive nonfibre slopes required")
    t = len(cones)
    n = t + len(slopes) + 1
    out = []
    for i, (a, beta) in enumerate(cones):
        row = [0] * n
        row[i], row[-1] = a, beta
        out.append(row)
    for j, (a, alpha) in enumerate(slopes):
        row = [0] * n
        row[t + j], row[-1] = a, -alpha
        out.append(row)
    out.append([-1] * t + [1] * len(slopes) + [-e])
    return out


def relative_euler(cones: tuple[tuple[int, int], ...], e: int) -> F:
    return F(e) - sum((F(beta, a) for a, beta in cones), F(0))


def direct_pattern_numerator(old: tuple[int, ...], new: tuple[int, ...], v: int) -> int:
    if v < 0 or v + len(new) == 0 or len(old) + len(new) > 2:
        raise ValueError("not a nonproper six-pattern candidate")
    if any(a < 2 for a in old + new):
        raise ValueError("genuine cone orders are at least two")
    q = math.prod(old + new)
    return (q * (2 - len(old) - len(new) - 2 * v)
            + sum(q // a for a in old) - sum(q // a for a in new))


def row_equation(L: int, old: tuple[int, ...], new: tuple[int, ...], v: int) -> bool:
    if L < 5 or any(a >= L for a in old):
        raise ValueError("coprime target bound required")
    t, u = len(old), len(new)
    if (t, u) == (0, 0):
        return v >= 1 and L == 2 * v - 2
    if (t, u) == (1, 0):
        return v >= 1 and L == (2 * v - 1) * old[0] - 1
    if (t, u) == (2, 0):
        A, B = old
        return v >= 1 and L == 2 * v * A * B - A - B
    if (t, u) == (0, 1):
        a, = new
        return (a == L + 1 if v == 0 else L == (2 * v - 1) * a + 1)
    if (t, u) == (1, 1):
        A, a = old[0], new[0]
        return (a == A + L if v == 0 else L == (2 * v * A - 1) * a + A)
    if (t, u) == (0, 2):
        a, b = new
        return L == 2 * v * a * b + a + b
    raise ValueError("wrong number of cone types")


def continuant(weights: tuple[int, ...]) -> int:
    a, b = 1, 0
    for w in reversed(weights):
        a, b = w * a - b, a
    return a


def negative_cf(alpha: int, beta: int) -> tuple[int, ...]:
    if not (alpha > beta > 0 and math.gcd(alpha, beta) == 1):
        raise ValueError("coprime alpha>beta>0 required")
    result = []
    while beta:
        q = (alpha + beta - 1) // beta
        result.append(q)
        alpha, beta = beta, q * beta - alpha
    if any(w < 2 for w in result):
        raise ArithmeticError("nonminimal negative continued fraction")
    return tuple(result)


def cap_parameters(L: int, a: int, k: int) -> tuple[int, int, int, tuple[int, ...]]:
    if L < 5 or a < 1 or k < 0 or math.gcd(L, a) != 1:
        raise ValueError("coprime positive cap parameters required")
    e0 = (-pow(a, -1, L)) % L
    e = e0 + L * k
    alpha = (e * a + 1) // L
    beta = a % alpha if alpha > 1 else 0
    weights = negative_cf(alpha, beta) if alpha > 1 else ()
    return e, alpha, beta, weights


def weighted_tree_cover(k: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """A connected (3,4) exterior cover, built from a weighted bipartite tree."""
    if not isinstance(k, int) or k < 0:
        raise ValueError("nonnegative integral graft count required")
    edges = {(0, 0): 2, (0, 1): 1, (1, 0): 1,
             (1, 2): 2, (2, 1): 3, (3, 0): 1}
    parent, nb, nw = 0, 4, 3
    for _ in range(k):
        del edges[(3, parent)]
        b1, b2, b3, b4 = range(nb, nb + 4)
        w1, w2, w3 = range(nw, nw + 3)
        edges.update({(b1, parent): 1, (b1, w1): 2, (b2, w1): 2,
                      (b2, w2): 1, (b3, w2): 2, (3, w2): 1,
                      (b3, w3): 1, (b4, w3): 3})
        nb += 4
        nw += 3
        parent = w2
    black: dict[int, list[int]] = {}
    white: dict[int, list[int]] = {}
    pos = 0
    for (b, w), weight in sorted(edges.items()):
        labels = list(range(pos, pos + weight))
        pos += weight
        black.setdefault(b, []).extend(labels)
        white.setdefault(w, []).extend(reversed(labels))
    x, y = list(range(pos)), list(range(pos))
    for vertices, perm in ((black, x), (white, y)):
        for cycle in vertices.values():
            for i, j in zip(cycle, cycle[1:] + cycle[:1]):
                perm[i] = j
    return tuple(x), tuple(y)


def main() -> None:
    counts: dict[str, int] = {}
    total = accepted = 0
    for L in range(5, 19):
        for t in range(3):
            for u in range(3 - t):
                for old in itertools.combinations_with_replacement(range(2, L), t):
                    for new in itertools.combinations_with_replacement(range(2, 2 * L + 4), u):
                        for v in range(L + 3):
                            if u + v == 0:
                                continue
                            num = direct_pattern_numerator(old, new, v)
                            ok = abs(num) == L
                            assert ok == row_equation(L, old, new, v)
                            if ok:
                                accepted += 1
                                assert u + v <= (L + 2) // 2
                                assert all(a < 2 * L for a in new)
                            total += 1
    counts['six_row_comparisons'] = total
    counts['accepted_order_count_patterns_before_residue_tests'] = accepted

    tail_n = 0
    for L in range(5, 50):
        for a in range(1, 2 * L):
            if math.gcd(a, L) != 1:
                continue
            e0, alpha0, _, _ = cap_parameters(L, a, 0)
            for k in range(13):
                e, alpha, beta, weights = cap_parameters(L, a, k)
                assert e * a == alpha * L - 1
                assert (beta * e + 1) % alpha == 0
                assert math.gcd(alpha, e) == math.gcd(alpha, a) == 1
                assert continuant(weights) == alpha
                assert (continuant(weights[1:]) if weights else 0) == beta
                assert len(weights) <= beta <= a
                if a == 1:
                    assert weights == (() if k == 0 else (k + 1,))
                elif k >= 1:
                    assert weights == (k + 1,) + negative_cf(a, a - alpha0)
                for b0 in (1, 2, 5):
                    c = b0 * alpha - beta
                    l = (a + c) // alpha
                    assert alpha * l == a + c
                    assert e * l - L == (c * e - 1) // alpha
                    assert (c * e - 1) % alpha == 0
                tail_n += 1
    counts['tail_and_canonical_templates'] = tail_n

    rng = random.Random(902671)
    matrix_n = 0
    for _ in range(2200):
        t, b = rng.randrange(4), rng.randrange(1, 7)
        cones = []
        for _ in range(t):
            A = rng.randrange(2, 12)
            beta = rng.choice([z for z in range(-15, 16) if math.gcd(z, A) == 1])
            cones.append((A, beta))
        slopes = []
        for _ in range(b):
            a = rng.randrange(1, 11)
            alpha = rng.choice([z for z in range(-15, 16) if math.gcd(z, a) == 1])
            slopes.append((a, alpha))
        cones, slopes = tuple(cones), tuple(slopes)
        e = rng.randrange(-5, 6)
        tau = relative_euler(cones, e)
        E = tau - sum((F(alpha, a) for a, alpha in slopes), F(0))
        Q = math.prod(A for A, _ in cones) * math.prod(a for a, _ in slopes)
        assert abs(bareiss(presentation(cones, slopes, e))) == abs(Q * E)
        # A boundary section change m'_0=m_0+s*h changes BOTH tau and alpha.
        s = rng.randrange(-4, 5)
        changed = ((slopes[0][0], slopes[0][1] + slopes[0][0] * s),) + slopes[1:]
        assert abs(bareiss(presentation(cones, changed, e + s))) == abs(Q * E)
        matrix_n += 1
    counts['integral_filling_and_section_checks'] = matrix_n

    x, y = weighted_tree_cover(0)
    m = compose(x, y)
    assert transitive(x, y)
    assert sorted(map(len, cycles(x))) == [1, 3, 3, 3]
    assert sorted(map(len, cycles(y))) == [2, 4, 4]
    assert sorted(map(len, cycles(m))) == [1, 1, 1, 1, 6]
    assert all(3 % len(c) == 0 for c in cycles(x))
    assert all(4 % len(c) == 0 for c in cycles(y))
    assert 2 - 5 - ((1 - F(1, 3)) + (1 - F(1, 2))) == 10 * (F(1, 3) + F(1, 4) - 1)
    cones = ((3, -1), (2, 1))
    slopes = ((1, 1),) + ((1, 0),) * 4
    assert relative_euler(cones, 1) == F(10, 12)
    assert abs(bareiss(presentation(cones, slopes, 1))) == 1
    wrong_sign = ((1, -1),) + slopes[1:]
    assert abs(bareiss(presentation(cones, wrong_sign, 1))) == 11

    # Actual exterior covers in every graft degree, NOT global plane covers.
    for k in range(81):
        mu, e, alpha, d = 10 + 12 * k, 6 + 7 * k, 1 + k, 4 + 5 * k
        xk, yk = weighted_tree_cover(k)
        mk = compose(xk, yk)
        assert len(xk) == mu and transitive(xk, yk)
        assert sorted(map(len, cycles(xk))) == [1] + [3] * (3 + 4 * k)
        assert sorted(map(len, cycles(yk))) == [2] + [4] * (2 + 3 * k)
        assert sorted(map(len, cycles(mk))) == [1] * d + [e]
        # One fixed point for x forces every commuting deck map to fix it.
        assert sum(xk[i] == i for i in range(mu)) == 1
        assert len(cycles(xk)) + len(cycles(yk)) + len(cycles(mk)) - mu == 2
        assert relative_euler(cones, k + 1) == F(mu, 12)
        # Eliminate the retained section relations before this small determinant.
        assert abs(bareiss(presentation(cones, ((1, alpha),), k + 1))) == 1
        assert e + d == mu and e == 7 * alpha - 1
        assert mu % 3 == 1 and mu % 4 == 2
        assert 2 - (d + 1) - (2 - F(1, 3) - F(1, 2)) == mu * (F(1, 3) + F(1, 4) - 1)
        assert 6 * (F(mu, 12) - alpha) == -1
        assert mu - e - (d - 1) == 1  # numerical source Euler only
    counts['constructed_exterior_family_members'] = 81

    # Determinant +/-1 alone is deliberately NOT sphere certification with 3 cones.
    triangle = ((2, 1), (3, 1), (5, 1))
    det_triangle = abs(bareiss(presentation(triangle, ((1, 0),), 1)))
    assert det_triangle == 1 and len(triangle) > 2
    mutations = 2  # wrong slope sign and determinant-only sphere test above
    invalids = [lambda: cycles((0, 0)), lambda: compose((0,), (0, 1)),
                lambda: transitive(), lambda: bareiss([[1, 2]]),
                lambda: negative_cf(4, 2), lambda: negative_cf(1, 0),
                lambda: cap_parameters(7, 7, 0), lambda: cap_parameters(7, 1, -1),
                lambda: direct_pattern_numerator((), (), 0),
                lambda: direct_pattern_numerator((2, 3, 5), (), 1),
                lambda: row_equation(7, (7,), (), 1),
                lambda: presentation(((4, 2),), ((1, 0),), 0),
                lambda: weighted_tree_cover(-1), lambda: weighted_tree_cover(0.5)]
    for f in invalids:
        try:
            f()
        except (ValueError, ArithmeticError):
            mutations += 1
        else:
            raise AssertionError('invalid input accepted')

    output = {
        'status': 'EXACT_FINITE_CONTROLS_ONLY',
        'python': sys.version.split()[0],
        'counts': counts,
        'negative_controls': mutations,
        'degree_10_exterior': {
            'x': x, 'y': y, 'meridian_cycles': cycles(m),
            'existing_cones': cones, 'relative_integer': 1,
            'missing': {'e': 6, 'alpha': 1, 'a': 1},
            'retained_fixed_sheets': 4, 'filled_homology_order': 1,
            'new_cones': 0, 'abstract_Seifert_S3_test': True,
            'global_plane_cover_constructed': False, 'T1_certified': False,
            'actual_Keller_source_certified': False},
        'unbounded_family': {'mu': '10+12*k', 'e': '6+7*k',
                             'alpha': '1+k', 'd': '4+5*k',
                             'exterior_cover_realization': 'EXPLICIT_WEIGHTED_TREE_GRAFT',
                             'all_k_proof': '08-semilinear-tails-and-exterior-survivors.md',
                             'retained_only_group': 'trefoil group',
                             'global_source_realization': 'NOT_ASSERTED'},
        'geometric_proofs_verified_by_code': False,
        'independent_mathematical_review': 'NOT_RUN',
        'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
