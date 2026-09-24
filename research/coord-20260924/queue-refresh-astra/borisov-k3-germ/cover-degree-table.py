#!/usr/bin/env python3
"""Partition-by-partition exact contact minima for the residual cover bound."""
from functools import lru_cache

MUS = (16, 18, 20, 22, 24, 28, 30)


def cost(m, q):
    return (min(3 * q + m, q + 7 * m, 16 * m) + 3) // 4


def integer_partitions(n, ceiling=None):
    if n == 0:
        yield ()
        return
    top = min(n, n if ceiling is None else ceiling)
    for first in range(top, 0, -1):
        for tail in integer_partitions(n - first, first):
            yield (first,) + tail


def allocation_min(parts, Q, weighted=False):
    """Exact DP over each fixed multiplicity pattern and contact total."""
    @lru_cache(None)
    def solve(i, left):
        if i == len(parts):
            return (0, ()) if left == 0 else None
        s, m, residue, modulus = parts[i]
        best = None
        qmax = left // s
        for q in range(m + 1, qmax + 1):
            if modulus and q % modulus != residue:
                continue
            tail = solve(i + 1, left - s * q)
            if tail is None:
                continue
            candidate = (s * cost(m, q) + tail[0], (q,) + tail[1])
            if best is None or candidate[0] < best[0]:
                best = candidate
        return best

    return solve(0, Q)


def off_patterns():
    # These are all multisets of (orbit-size, branch-multiplicity) atoms
    # whose weighted multiplicity is 5, with the scalar-action constraints.
    atoms = ((1, 1), (1, 3), (1, 5), (2, 1), (4, 1))
    patterns = []

    def extend(start, left, chosen):
        if left == 0:
            patterns.append(tuple(chosen))
            return
        for i in range(start, len(atoms)):
            s, m = atoms[i]
            if s * m <= left:
                extend(i, left - s * m, chosen + [(s, m)])

    extend(0, 5, [])
    return patterns


def row_for(pattern, Q, off=False):
    parts = []
    for s, m in pattern:
        # size 1: q == m mod 4; size 2: q odd; size 4: unrestricted.
        if off and s == 1:
            parts.append((s, m, m % 4, 4))
        elif off and s == 2:
            parts.append((s, m, 1, 2))
        else:
            parts.append((s, m, 0, 0))
    return allocation_min(tuple(parts), Q)


def main():
    mus = MUS
    print("OFF-DIRECTIONAL D-TANGENT PART: M=5, Q=4*mu_beta-7")
    print("pattern | " + " ".join(str(mu) for mu in mus))
    off = off_patterns()
    assert len(off) == 7
    global_off = []
    for pattern in off:
        vals = [row_for(pattern, 4 * mu - 7, off=True) for mu in mus]
        assert all(v is not None for v in vals)
        global_off.append([v[0] for v in vals])
        print(" + ".join(f"{s}x{m}" for s, m in pattern), "|",
              " ".join(str(v[0]) for v in vals))
    print("minimum |", " ".join(str(min(row[j] for row in global_off))
                                for j in range(len(mus))))

    print("ALIGNED D-TANGENT PART: M=9, Q=4*mu_beta-3")
    partitions = tuple(integer_partitions(9))
    assert len(partitions) == 30
    print("partition | " + " ".join(str(mu) for mu in mus))
    global_aligned = []
    for partition in partitions:
        pattern = tuple((1, m) for m in partition)
        vals = [row_for(pattern, 4 * mu - 3) for mu in mus]
        assert all(v is not None for v in vals)
        global_aligned.append([v[0] for v in vals])
        print("+".join(map(str, partition)), "|",
              " ".join(str(v[0]) for v in vals))
    print("minimum |", " ".join(str(min(row[j] for row in global_aligned))
                                for j in range(len(mus))))


if __name__ == "__main__":
    main()
