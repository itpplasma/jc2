"""Reviewer check: divisibility data at the deepest level i = j of the vertical-first-edge rows.

For a complete chain (A0,A0'),...,(Aj,Aj'),A_{j+1} (GGHV17a Thm 2.20) and 0 <= h < k <= i <= j,
GGHV17a Remark 2.24 (from GGV17 Thm 7.6(5),(8) applied to (P_i,Q_i) in L^(l_i)) gives
q_k | d_h^(i), and (2.9) gives d_h^(i) | D_h^(i).  Here h = 0 (direction (1,0)), so
l_{1,0}(P_i) = l_{1,0}(P) by Thm 2.20(4), and d_0^(i) = 6 forces l_{1,0}(P) = R^{6m} with R in L
whenever the x-exponent of R is integral.
"""
from fractions import Fraction as F
from math import gcd
from functools import reduce


def direction(A, B):                     # primitive (rho,sigma), rho>0, with v(A) = v(B)
    dx, dy = F(A[0]) - F(B[0]), F(A[1]) - F(B[1])
    rho, sig = dy, -dx
    L = reduce(lambda a, b: a * b // gcd(a, b), [rho.denominator, sig.denominator])
    rho, sig = int(rho * L), int(sig * L)
    g = gcd(rho, abs(sig))
    rho, sig = rho // g, sig // g
    return (rho, sig) if rho > 0 else (-rho, -sig)


def v(d, A):
    return d[0] * F(A[0]) + d[1] * F(A[1])


def q_of(d, A):                          # en(F) = (p/q) A with v(F) = rho+sigma  (GGHV17a (2.13))
    return (F(d[0] + d[1]) / v(d, A)).denominator


def run(name, corners, lvals, m):
    # corners: A0, A1, ..., A_{j+1} as printed; A0' = A1 (vertical first edge, type II.a)
    j = len(corners) - 2
    dirs = [(1, 0)] + [direction(corners[i], corners[i + 1]) for i in range(1, j + 1)]
    qs = [q_of(dirs[h], corners[h]) for h in range(j + 1)]
    print('%s: j=%d, directions %s, q=%s, l=%s' % (name, j, dirs, qs, lvals))
    a0, b0 = corners[0]
    a0p, b0p = corners[1]
    b1 = corners[1][1]
    for i in range(1, j + 1):
        li = lvals[i]
        D = reduce(gcd, [b0 - b0p, b0, b1, a0 * li, a0p * li])      # (2.9), h = 0, l0 = 1, gap = 1
        need = reduce(lambda a, b: a * b // gcd(a, b), qs[1:i + 1])  # lcm of q_k, 0 < k <= i
        ds = [d for d in range(1, D + 1) if D % d == 0 and d % need == 0]
        print('   i=%d: D_0^(i)=%d, lcm(q_1..q_i)=%d -> d_0^(i) in %s' % (i, D, need, ds))
    return dirs, qs


run('L3 (12,36)->(12,30)->(16/3,10)->(11/6,3)', [(12, 36), (12, 30), (F(16, 3), 10), (F(11, 6), 3)], [1, 1, 3, 6], 3)
run('L2 (8,40)->(8,28)->(11/4,7)', [(8, 40), (8, 28), (F(11, 4), 7)], [1, 1, 4], 3)
run('L2 (9,36)->(9,24)->(11/3,8)', [(9, 36), (9, 24), (F(11, 3), 8)], [1, 1, 3], 2)
run('L2 (12,36)->(12,33)->(11/3,8)', [(12, 36), (12, 33), (F(11, 3), 8)], [1, 1, 3], 2)

# L3 consequence: d_0^(2) = 6 means l10(P) = R^18 (m = 3) with R = x^(36/18) g(y) = x^2 g(y) in L, so d_0^(1) = 6.
m, d = 3, 6
en, st = (3 * 12, 3 * 36), (3 * 12, 3 * 30)
R_en, R_st = (F(en[0], m * d), F(en[1], m * d)), (F(st[0], m * d), F(st[1], m * d))
print('L3, d=6: en R =', R_en, 'st R =', R_st, '-> deg r =', R_en[1] - R_st[1])
shift = (F(st[0], m), F(m * d * 1, m))             # simple root: lowest y-power of l10 becomes m*d*1
print('   shift by the simple root: st_{1,0}/m =', shift, '= 6*(2,1): excluded by GGV16 Prop. 3.29')

# (8,40), r a perfect cube: shifted standard pair has st_{1,0}/m = (8,12); its starting corner A
# satisfies v11(A) <= 20, so GGV17 Thm 7.11 forces A = (4,12), impossible below (8,12).
print('(8,40) cube case: v11(8,12) =', 8 + 12, '<= 20 -> GGV17 Thm 7.11 applies; (9,36) quartic case: v11(9,12) =', 9 + 12)
