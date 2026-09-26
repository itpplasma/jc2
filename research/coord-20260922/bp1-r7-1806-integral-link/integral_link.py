#!/usr/bin/env python3
"""Exact integral chain calculation for the R7 orbit-1806 link profile."""
from __future__ import annotations

from itertools import combinations, permutations
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

N = 7
ID = tuple(range(N))
CANON_A = (1, 2, 0, 4, 3, 5, 6)  # (0 1 2)(3 4), fixed 5,6
TARGET_A = (0, 2, 3, 1, 4, 6, 5)
TARGET_B = (1, 0, 4, 3, 5, 2, 6)


def compose(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    """Apply p first, then q, as in the frozen census consumer."""
    return tuple(q[p[i]] for i in range(N))


def inverse(p: tuple[int, ...]) -> tuple[int, ...]:
    q = [0] * N
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def power(p: tuple[int, ...], e: int) -> tuple[int, ...]:
    out = ID
    for _ in range(e):
        out = compose(out, p)
    return out


def cycles(p: tuple[int, ...]) -> list[list[int]]:
    unseen = set(range(N))
    out = []
    while unseen:
        s = min(unseen)
        block, x = [], s
        while x in unseen:
            unseen.remove(x)
            block.append(x)
            x = p[x]
        out.append(block)
    return out


def support(p: tuple[int, ...]) -> set[int]:
    return {i for i in range(N) if p[i] != i}


def order(p: tuple[int, ...]) -> int:
    x = ID
    for e in range(1, 100):
        x = compose(x, p)
        if x == ID:
            return e
    raise ValueError("unexpected permutation order")


def compatible_b() -> list[tuple[int, ...]]:
    """Enumerate every b for canonical a with type [3,2,1,1]."""
    out = set()
    for supp in combinations(range(N), 5):
        for tri in combinations(supp, 3):
            pair = tuple(x for x in supp if x not in tri)
            for tri_tail in permutations(tri[1:]):
                for pair_tail in permutations(pair[1:]):
                    b = list(range(N))
                    cyc3 = (tri[0],) + tri_tail
                    cyc2 = (pair[0],) + pair_tail
                    for x, y in zip(cyc3, cyc3[1:] + cyc3[:1]):
                        b[x] = y
                    for x, y in zip(cyc2, cyc2[1:] + cyc2[:1]):
                        b[x] = y
                    b = tuple(b)
                    if len(support(CANON_A) | support(b)) != N:
                        continue
                    c = compose(CANON_A, b)
                    if order(c) != 7:
                        continue
                    if compose(power(c, 3), CANON_A) != compose(b, power(c, 3)):
                        continue
                    out.add(b)
    return sorted(out)


def relabel_target() -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Conjugate the frozen 1806 witness to CANON_A's labels."""
    f = (5, 0, 1, 2, 6, 3, 4)  # old label -> canonical label
    fi = inverse(f)
    return tuple(f[TARGET_A[fi[i]]] for i in range(N)), tuple(
        f[TARGET_B[fi[i]]] for i in range(N)
    )


def relator_word(n: int) -> list[tuple[int, int]]:
    # (ab)^k a ((ba)^k b)^-1, with a=0 and b=1.
    positive = [(i % 2, 1) for i in range(n)]
    other = [((i + 1) % 2, 1) for i in range(n)]
    return positive + [(g, -1) for g, _ in reversed(other)]


def chain_matrix(a: tuple[int, ...], b: tuple[int, ...], n: int) -> Matrix:
    perms = (a, b)
    invs = tuple(inverse(p) for p in perms)
    cols: list[list[int]] = []
    for start in range(N):
        col = [0] * (2 * N)
        cur = start
        for g, sign in relator_word(n):
            if sign > 0:
                col[N * g + cur] += 1
                cur = perms[g][cur]
            else:
                cur = invs[g][cur]
                col[N * g + cur] -= 1
        if cur != start:
            raise ValueError("lifted relator did not close")
        cols.append(col)
    for block in cycles(a):
        col = [0] * (2 * N)
        cur = block[0]
        for _ in block:
            col[cur] += 1
            cur = a[cur]
        if cur != block[0]:
            raise ValueError("meridian filling did not close")
        cols.append(col)
    return Matrix(cols).T


def boundary_matrix(a: tuple[int, ...], b: tuple[int, ...]) -> Matrix:
    d1 = Matrix.zeros(N, 2 * N)
    for g, p in enumerate((a, b)):
        for i in range(N):
            d1[i, N * g + i] -= 1
            d1[p[i], N * g + i] += 1
    return d1


def smith_diagonal(m: Matrix) -> list[int]:
    s = smith_normal_form(m, domain=ZZ)
    return [abs(int(s[i, i])) for i in range(min(s.shape))]


def main() -> None:
    pairs = compatible_b()
    if len(pairs) != 36:
        raise AssertionError(f"compatible pair count changed: {len(pairs)}")
    if relabel_target() != (CANON_A, relabel_target()[1]):
        raise AssertionError("target relabeling failed to canonicalize a")
    target_b = relabel_target()[1]
    if target_b not in pairs:
        raise AssertionError("frozen orbit-1806 witness is outside the enumeration")

    expected = [1] * 8 + [0] * 3
    target_matrix = chain_matrix(TARGET_A, TARGET_B, 7)
    d1 = boundary_matrix(TARGET_A, TARGET_B)
    if target_matrix.shape != (14, 11) or d1.rank() != 6:
        raise AssertionError("unexpected chain-complex dimensions")
    if d1 * target_matrix != Matrix.zeros(7, 11):
        raise AssertionError("a lifted relator/filling column is not a cycle")
    target_smith = smith_diagonal(target_matrix)
    if target_smith != expected:
        raise AssertionError(f"target n=7 Smith form changed: {target_smith}")

    for b in pairs:
        c = compose(CANON_A, b)
        residues = [k for k in range(7)
                    if compose(power(c, k), CANON_A) == compose(b, power(c, k))]
        if residues != [3]:
            raise AssertionError(f"unexpected relation residues for {b}: {residues}")
        d7 = chain_matrix(CANON_A, b, 7)
        if smith_diagonal(d7) != expected:
            raise AssertionError(f"nontrivial integral H1 at n=7 for {b}")
        # Exact checks corroborate the proved seven-block cancellation.
        for n in (21, 35, 49):
            if chain_matrix(CANON_A, b, n) != d7:
                raise AssertionError(f"chain recurrence failed at n={n}, b={b}")

    # For the target representative, record its all-exponent identity.
    if chain_matrix(TARGET_A, TARGET_B, 21) != target_matrix:
        raise AssertionError("target recurrence check failed")
    print("PASS: orbit-1806 representative; D_(7+14m)=D_7 by seven-block cancellation")
    print("PASS: target D_7 is 14x11 with Smith diagonal 1^8,0^3; H1=0")
    print("PASS: all 36 canonical pairs have unique residue k=3 and this n=7 Smith form")
    print("PASS: canonical pairs also satisfy D_21=D_35=D_49=D_7")


if __name__ == "__main__":
    main()
