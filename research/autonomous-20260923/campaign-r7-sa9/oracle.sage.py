#!/usr/bin/env sage -python
"""Independent exact integer-chain oracle for the local 6a link theorem.

This path uses Sage's SymmetricGroup, PermutationGroup, and ZZ-module kernel.
It constructs lifts by applying Sage permutations letter-by-letter, rather
than importing the tuple-permutation routines in check.py.
"""
from itertools import combinations, permutations
from math import gcd
from sage.all import PermutationGroup, SymmetricGroup, ZZ, matrix, vector

N = 6
S = SymmetricGroup(N)


def from_cycle(c):
    return S([tuple(x + 1 for x in c)])


def images(p):
    return tuple(int(p(i + 1)) - 1 for i in range(N))


def support(p):
    z = images(p)
    return {i for i in range(N) if z[i] != i}


def all_4cycles():
    ans = []
    for s in combinations(range(N), 4):
        for tail in permutations(s[1:]):
            ans.append(from_cycle((s[0],) + tail))
    return ans


def act(word, i, a, b):
    x = i + 1
    for letter in word:
        x = int((a if letter == "a" else b)(x))
    return x - 1


def cycles(p):
    z = images(p)
    seen = set()
    out = []
    for i in range(N):
        if i in seen:
            continue
        c = []
        x = i
        while x not in seen:
            seen.add(x)
            c.append(x)
            x = z[x]
        out.append(c)
    return out


def path(word, start, a, b):
    x = start
    chain = [0] * (2 * N)
    for letter in word:
        chain[x + (N if letter == "b" else 0)] += 1
        x = act(letter, x, a, b)
    return vector(ZZ, chain), x


def chain_difference(u, v, start, a, b):
    cu, eu = path(u, start, a, b)
    cv, ev = path(v, start, a, b)
    assert eu == ev
    return cu - cv


def filled_basis(a, b):
    fills = []
    for offset, p in ((0, a), (N, b)):
        for c in cycles(p):
            fills.append(tuple(offset + x for x in c))
    basis = tuple(sorted(e for c in fills for e in c[1:]))
    coords = {}
    zero = vector(ZZ, [0] * len(basis))
    for c in fills:
        if len(c) == 1:
            coords[c[0]] = zero
            continue
        for e in c[1:]:
            u = [0] * len(basis)
            u[basis.index(e)] = 1
            coords[e] = vector(ZZ, u)
        u = [0] * len(basis)
        for e in c[1:]:
            u[basis.index(e)] = -1
        coords[c[0]] = vector(ZZ, u)
    return fills, basis, coords


def reduce_chain(chain, coords, basis):
    out = vector(ZZ, [0] * len(basis))
    for e, value in enumerate(chain):
        if value:
            out += value * coords[e]
    return out


def boundary_matrix(a, b, basis):
    D = matrix(ZZ, N, len(basis), 0)
    for j, e in enumerate(basis):
        if e < N:
            source = e
            target = int(a(source + 1)) - 1
        else:
            source = e - N
            target = int(b(source + 1)) - 1
        D[target, j] += 1
        D[source, j] -= 1
    return D


def profile_pairs(a, n, wanted_group_order):
    k = (n - 1) // 2
    out = []
    for b in all_4cycles():
        if len(support(a) | support(b)) != 6:
            continue
        if any(act("ab" * k + "a", i, a, b) !=
               act("ba" * k + "b", i, a, b) for i in range(N)):
            continue
        H = PermutationGroup([a, b])
        if H.order() == wanted_group_order and len(H.orbits()) == 1:
            out.append(b)
    return out


def local_h1_order(a, b, n):
    k = (n - 1) // 2
    fills, basis, coords = filled_basis(a, b)
    D = boundary_matrix(a, b, basis)
    K = D.right_kernel()
    assert K.basis_matrix().nrows() == 1
    c = K.basis_matrix().row(0)
    # A cycle-cover graph is connected, so its integral kernel is primitive.
    assert gcd(*[ZZ(x) for x in c]) == 1
    rel_coefficients = []
    for i in range(N):
        rel = chain_difference("ab" * k + "a", "ba" * k + "b", i, a, b)
        z = reduce_chain(rel, coords, basis)
        assert D * z == vector(ZZ, [0] * N)
        j = next(j for j, x in enumerate(c) if x)
        assert z[j] % c[j] == 0
        t = z[j] // c[j]
        assert z == t * c
        rel_coefficients.append(t)
    return ZZ(gcd(*rel_coefficients)), (fills, basis, D, c, rel_coefficients)


def main():
    a = from_cycle((0, 1, 2, 3))
    b6a = from_cycle((1, 4, 3, 5))
    a_tuple = images(a)
    b_tuple = images(b6a)

    reps = profile_pairs(a, 3, 24)
    assert len(reps) == 4
    centralizer = S.centralizer(a)
    conjugates = {h.inverse() * b6a * h for h in centralizer}
    assert len(centralizer) == 8
    assert set(reps) == conjugates
    assert PermutationGroup([a, b6a]).order() == 24
    assert len(PermutationGroup([a, b6a]).orbits()) == 1

    fills, basis, coords = filled_basis(a, b6a)
    D = boundary_matrix(a, b6a, basis)
    c = vector(ZZ, [1, 1, 0, 1, 0, 1])
    assert basis == (1, 2, 3, 9, 10, 11)
    assert D == matrix(ZZ, [
        [0, 0, 1, 0, 0, 0],
        [-1, 0, 0, 0, 0, 1],
        [1, -1, 0, 0, 0, 0],
        [0, 1, -1, -1, 1, 0],
        [0, 0, 0, 0, -1, 0],
        [0, 0, 0, 1, 0, -1],
    ])
    assert D.rank() == 5 and c in D.right_kernel()
    assert D.right_kernel().basis_matrix().nrows() == 1

    W, V = [], []
    for i in range(N):
        W.append(reduce_chain(chain_difference("aba", "bab", i, a, b6a),
                              coords, basis))
        V.append(reduce_chain(chain_difference("ababab", "bababa", i, a, b6a),
                              coords, basis))
    zeros = vector(ZZ, [0] * 6)
    assert W == [zeros, c, zeros, -c, zeros, zeros]
    assert V == [zeros, 2*c, zeros, -2*c, zeros, zeros]

    for q in range(8):
        n = 6*q + 3
        order, packet = local_h1_order(a, b6a, n)
        assert order == n // 3
        fills, basis, D, c_sage, coefficients = packet
        # The lifted cell formula is exact for arbitrary q; these re-traces
        # independently check it at eight values.
        k = (n - 1) // 2
        assert k == 3*q + 1
        assert coefficients == [0, 2*q + 1, 0, -(2*q + 1), 0, 0]

    # Deliberately mutate to the neighboring 6b profile. It must not reuse
    # the 6a result: at n=5 its link H1 has order 3.
    b6b = from_cycle((2, 4, 5, 3))
    reps6b = profile_pairs(a, 5, 120)
    assert len(reps6b) == 8
    h1_6b, _ = local_h1_order(a, b6b, 5)
    assert h1_6b == 3

    print("PASS: Sage enumerates four 6a representatives in one centralizer orbit")
    print("PASS: Sage ZZ boundary kernel is primitive rank one, generated by c")
    print("PASS: exact 6a H1 orders at n=3,9,...,45 are 1,3,...,15")
    print("PASS: mutated 6b profile at n=5 has H1 order 3, not the 6a formula")
    print("REPRESENTATIVE IMAGES:", a_tuple, b_tuple)


if __name__ == "__main__":
    main()
