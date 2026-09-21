#!/usr/bin/env python3
"""Residual profiles of the immersed two-component two-node cycle after
Lemma 2 (capacity + CHAU07-LINECOMP) and Theorem S (W5/W6b).

Profile: (a^(1), a^(2)) = Kummer indices of the missing primes over C_1, C_2
(immersed: residue degree one, C/299), e_i = sum a^(i), e_1 + e_2 = mu - 1.
Filters (all at reviewed/author scope as stated in 02-result.md):
  PUR  purity: not all indices one (W5 Corollary P argument / C/299).
  S    Theorem S: X_1^E holds if 1 notin Sigma(a^(2)); X_2^E if 1 notin
       Sigma(a^(1)).  Credit bound holds if either holds.
  CAP  Lemma 2: an immersed component with 2 e_i > mu has no multibranch
       point, is smooth, hence isomorphic to A1, excluded by CHAU07-LINECOMP.
       So e_i <= mu/2 for both components.
  G    generic-line count (Proposition 4, evidence): with C_i a line in some
       coordinates the parallel family gives sum_{j != i} N'_j (e_j - m_j)
       >= mu - 1; used only as an independent re-exclusion of the W5 mu=5
       profiles (there the other component has e_j = m_j).
Also prints, for each surviving profile, n_z at intrinsic nodes and the
signed-sum witnesses of a possible X-failure.  Evidence only.
"""
import itertools, sys

def partitions(n):
    if n == 0:
        yield (); return
    def rec(n, m):
        if n == 0:
            yield (); return
        for k in range(min(n, m), 0, -1):
            for rest in rec(n - k, k):
                yield (k,) + rest
    yield from rec(n, n)

def signed_sums(a):
    return {sum(s * x for s, x in zip(signs, a)) for signs in itertools.product((-1, 0, 1), repeat=len(a))}

def main(mumax=12):
    total_after_S = 0
    for mu in range(3, mumax + 1):
        rows = []
        for e1 in range(1, mu - 1):
            e2 = mu - 1 - e1
            for a1 in partitions(e1):
                for a2 in partitions(e2):
                    allones = all(x == 1 for x in a1 + a2)
                    s_closes = (1 not in signed_sums(a2)) or (1 not in signed_sums(a1))
                    cap_ok = 2 * e1 <= mu and 2 * e2 <= mu
                    rows.append((a1, a2, allones, s_closes, cap_ok))
        surv_S = [r for r in rows if not r[2] and not r[3]]
        surv_cap = [r for r in surv_S if r[4]]
        total_after_S += len(surv_S)
        print(f'mu={mu}: profiles {len(rows)}, after purity+S {len(surv_S)}, '
              f'after capacity/LINECOMP {len(surv_cap)}')
        for a1, a2, _, _, _ in surv_cap:
            e1, e2 = sum(a1), sum(a2)
            m1, m2 = len(a1), len(a2)
            print(f'   residual {a1},{a2}: e=({e1},{e2}) n_z(C1)={mu-2*e1} n_z(C2)={mu-2*e2} '
                  f'e-m=({e1-m1},{e2-m2})')
        exc = [r for r in surv_S if not r[4]]
        g_direct = sum(1 for a1, a2, _, _, _ in exc
                       if (sum(a2) - len(a2) if 2 * sum(a1) > mu else sum(a1) - len(a1)) == 0)
        print(f'   excluded by CAP/LINECOMP: {len(exc)} profiles (heavy component smooth => line); '
              f'of these {g_direct} are also excluded by the parallel-line count G (other e=m)')
    return 0

if __name__ == '__main__':
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 10))
