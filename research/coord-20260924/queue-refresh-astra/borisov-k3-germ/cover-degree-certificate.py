#!/usr/bin/env python3
"""Exact finite lower bounds for the residual unramified cover degree.

The mathematical reduction to (multiplicity, D-contact) atoms and the
quartic-jet lower bound is proved in n8-n10-supplement.md. This checks the
resulting finite integer classification in two recurrence forms over the
same atom set; the partition-wise table is the hand-checkable certificate.
"""
from functools import lru_cache

MU_BETA = (16, 18, 20, 22, 24, 28, 30)


def branch_degree_lower(m, q):
    """ceil(min(3q+m, q+7m, 16m)/4), from the listed jet valuations."""
    return (min(3 * q + m, q + 7 * m, 16 * m) + 3) // 4


def atom_list(M, Q, scalar_orbits):
    atoms = []
    for size in (1, 2, 4):
        for m in range(1, M // size + 1):
            if scalar_orbits and size in (1, 2) and m % 2 == 0:
                continue
            for q in range(m + 1, Q // size + 1):
                if scalar_orbits and size == 1 and q % 4 != m % 4:
                    continue
                if scalar_orbits and size == 2 and q % 2 == 0:
                    continue
                atoms.append((size * m, size * q,
                              size * branch_degree_lower(m, q),
                              (size, m, q)))
    return atoms


def recursive_minimum(M, Q, scalar_orbits):
    atoms = atom_list(M, Q, scalar_orbits)

    @lru_cache(None)
    def solve(mleft, qleft):
        if mleft == 0:
            return (0, ()) if qleft == 0 else None
        best = None
        for dm, dq, cost, label in atoms:
            if dm > mleft or dq > qleft:
                continue
            tail = solve(mleft - dm, qleft - dq)
            if tail is None:
                continue
            candidate = (cost + tail[0], (label,) + tail[1])
            if best is None or candidate[0] < best[0]:
                best = candidate
        return best

    return solve(M, Q)


def iterative_minimum(M, Q, scalar_orbits):
    """Unbounded-knapsack recurrence over the same finite atom set."""
    inf = 10**9
    cost = [[inf] * (Q + 1) for _ in range(M + 1)]
    cost[0][0] = 0
    for dm, dq, dc, _ in atom_list(M, Q, scalar_orbits):
        for m in range(dm, M + 1):
            for q in range(dq, Q + 1):
                old = cost[m - dm][q - dq]
                if old + dc < cost[m][q]:
                    cost[m][q] = old + dc
    return None if cost[M][Q] == inf else cost[M][Q]


def run_case(label, M, Q, scalar_orbits):
    rec = recursive_minimum(M, Q, scalar_orbits)
    it = iterative_minimum(M, Q, scalar_orbits)
    assert rec is not None and rec[0] == it, (label, M, Q, rec, it)
    return (label, Q, rec[0], rec[1])


def main():
    print("mu_beta Q_off K_off+4 Q_aligned K_aligned")
    for mu in MU_BETA:
        q_off = 4 * mu - 7
        q_aligned = 4 * mu - 3
        off = run_case("off", 5, q_off, True)
        aligned = run_case("aligned", 9, q_aligned, False)
        assert off[2] == 12
        assert aligned[2] == 13
        print(mu, q_off, off[2] + 4, q_aligned, aligned[2])
        print("  off witness:", off[3])
        print("  aligned witness:", aligned[3])


if __name__ == "__main__":
    main()
