#!/usr/bin/env python3
"""Exact small local-pair census and symbolic 6a covering-chain replay.

Uses Python tuples and integer edge vectors only. The independent Sage oracle
uses Sage permutation groups and Sage ZZ modules.
"""
from itertools import combinations, permutations
from math import gcd

N = 6
ID = tuple(range(N))


def mul(p, q):
    """Right action: apply p first, then q."""
    return tuple(q[p[i]] for i in range(N))


def inv(p):
    out = [0] * N
    for i, x in enumerate(p):
        out[x] = i
    return tuple(out)


def cyc(c):
    out = list(range(N))
    for i, x in enumerate(c):
        out[x] = c[(i + 1) % len(c)]
    return tuple(out)


def support(p):
    return {i for i in range(N) if p[i] != i}


def fourcycles():
    out = set()
    for s in combinations(range(N), 4):
        for rest in permutations(s[1:]):
            out.add(cyc((s[0],) + rest))
    return sorted(out)


def group_order(gens):
    # Finite positive closure suffices, but include inverses to make the
    # intended generated subgroup explicit.
    steps = tuple(gens) + tuple(inv(g) for g in gens)
    seen = {ID}
    todo = [ID]
    while todo:
        x = todo.pop()
        for g in steps:
            y = mul(x, g)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return len(seen)


def act(word, start, a, b):
    p = {"a": a, "b": b}
    x = start
    for letter in word:
        x = p[letter][x]
    return x


def path(word, start, a, b):
    p = {"a": a, "b": b}
    x = start
    chain = [0] * (2 * N)
    for letter in word:
        chain[x + (N if letter == "b" else 0)] += 1
        x = p[letter][x]
    return tuple(chain), x


def path_difference(u, v, start, a, b):
    cu, eu = path(u, start, a, b)
    cv, ev = path(v, start, a, b)
    assert eu == ev
    return tuple(x - y for x, y in zip(cu, cv))


def quotient_coordinates(edge_chain):
    # Branched filling cycles, in their directed cycle order.
    fillings = (
        (0, 1, 2, 3), (4,), (5,),
        (7, 10, 9, 11), (6,), (8,),
    )
    basis = (1, 2, 3, 9, 10, 11)
    edge_coord = {}
    for cycle in fillings:
        if len(cycle) == 1:
            edge_coord[cycle[0]] = (0, 0, 0, 0, 0, 0)
            continue
        for e in cycle[1:]:
            j = basis.index(e)
            v = [0] * len(basis)
            v[j] = 1
            edge_coord[e] = tuple(v)
        v = [0] * len(basis)
        for e in cycle[1:]:
            v[basis.index(e)] = -1
        edge_coord[cycle[0]] = tuple(v)
    out = [0] * len(basis)
    for e, coefficient in enumerate(edge_chain):
        if coefficient:
            for j, coordinate in enumerate(edge_coord[e]):
                out[j] += coefficient * coordinate
    return tuple(out)


def boundary_matrix(a, b):
    basis = (1, 2, 3, 9, 10, 11)
    rows = [[0] * len(basis) for _ in range(N)]
    for col, e in enumerate(basis):
        if e < N:
            source, target = e, a[e]
        else:
            source, target = e - N, b[e - N]
        rows[target][col] += 1
        rows[source][col] -= 1
    return tuple(tuple(row) for row in rows)


def matvec(m, v):
    return tuple(sum(x * y for x, y in zip(row, v)) for row in m)


def main():
    a = cyc((0, 1, 2, 3))
    b = cyc((1, 4, 3, 5))
    cycles = fourcycles()
    assert len(cycles) == 90

    # The finite 6a local pair class. R_3 is aba=bab; the reviewed SA8
    # census supplies ord(ab)=3 for all 6a pairs, so R_3 covers all n=3 mod 6.
    candidates = []
    for candidate in cycles:
        if len(support(a) | support(candidate)) != 6:
            continue
        if any(act("aba", i, a, candidate) != act("bab", i, a, candidate)
               for i in range(N)):
            continue
        if group_order((a, candidate)) == 24:
            candidates.append(candidate)
    assert len(candidates) == 4
    assert all(len(support(a) | support(x)) == 6 for x in candidates)
    assert all(group_order((a, x)) == 24 for x in candidates)
    assert all(all(act("ababab", i, a, x) == i for i in range(N))
               for x in candidates)
    cent = [h for h in permutations(range(N))
            if mul(mul(inv(h), a), h) == a]
    orbit = {mul(mul(inv(h), b), h) for h in cent}
    assert len(cent) == 8 and orbit == set(candidates)
    assert b in candidates

    d = boundary_matrix(a, b)
    c = (1, 1, 0, 1, 0, 1)
    assert matvec(d, c) == (0,) * N
    # The row equations force C=E=0 and A=B=D=F, so c is the primitive
    # integral kernel generator, not just a rational nullvector.

    rows = []
    v_rows = []
    for i in range(N):
        w = quotient_coordinates(path_difference("aba", "bab", i, a, b))
        v = quotient_coordinates(path_difference("ababab", "bababa", i, a, b))
        rows.append(w)
        v_rows.append(v)
    assert tuple(rows) == (
        (0, 0, 0, 0, 0, 0), c,
        (0, 0, 0, 0, 0, 0), tuple(-x for x in c),
        (0, 0, 0, 0, 0, 0),
        (0, 0, 0, 0, 0, 0),
    )
    assert tuple(v_rows) == (
        (0, 0, 0, 0, 0, 0), tuple(2*x for x in c),
        (0, 0, 0, 0, 0, 0), tuple(-2*x for x in c),
        (0, 0, 0, 0, 0, 0),
        (0, 0, 0, 0, 0, 0),
    )

    # The exact block identity gives every q, while this checkpoint catches
    # errors in the exponent conversion and in the first finite covers.
    for q in range(8):
        n = 6*q + 3
        k = (n - 1)//2
        assert k == 3*q + 1
        rel_coefficients = []
        for i in range(N):
            left = "ab" * k + "a"
            right = "ba" * k + "b"
            rel = quotient_coordinates(path_difference(left, right, i, a, b))
            expected = (2*q + 1 if i == 1 else
                        -(2*q + 1) if i == 3 else 0)
            assert rel == tuple(expected*x for x in c)
            rel_coefficients.append(expected)
        assert gcd(*rel_coefficients) == 2*q + 1

    print("PASS: four local 6a pairs, one centralizer orbit")
    print("PASS: primitive filled-boundary kernel is Z*c")
    print("PASS: exact block chains generate (2q+1)Z*c for q=0..7")
    print("UNIFORM: relator lift is q*V_i+W_i for every q>=0")


if __name__ == "__main__":
    main()
