"""Brute-force MN_k(A) of GGHV (arXiv:1708.07936v1) Def. 3.3 for the unique
v11(A0)=16 chain F1: final corner A1=(a|l,b)=(7|4,3). Oracle 1: direct
enumeration of (m+n)bk - n(bl-a) = k (eq. before (3.17)), plus swaps (3.18).
Oracle 2: printed F1 formula (m,n)=(2j+3,3j+4). Oracle 3: GGHV22 p.3 table
rows with A0=(4,12): (3,4),(5,7)."""
from math import gcd, floor
a, l, b = 7, 4, 3
N = 400
ks = [k for k in range(1, 100) if k < l - a / b
      and gcd(b, (b * l - a) // gcd(k, b * l - a)) == 1]
sols = set()
for k in ks:
    for m in range(2, N):
        for n in range(2, N):
            if gcd(m, n) == 1 and (m + n) * b * k - n * (b * l - a) == k:
                sols.add((m, n))
swapped = sols | {(n, m) for (m, n) in sols}
printed = {(2 * j + 3, 3 * j + 4) for j in range(N)}
printed = {p for p in printed if max(p) < N}
print("I(A) =", ks)
print("oracle1==oracle2:", sols == printed)
print("smallest:", sorted(sols)[:4])
print("any min(m,n)==2 incl swaps:", any(min(p) == 2 for p in swapped))
print("gghv22 rows (3,4),(5,7) present:", {(3, 4), (5, 7)} <= sols)
for (m, n) in [(2, 3), (2, 5), (2, 7), (2, 9)]:
    print((16 * m, 16 * n), "admissible at v11(A0)=16:", (m, n) in swapped)
small = sorted((16 * m, 16 * n) for (m, n) in sols if 16 * max(m, n) < 125)
print("gcd-16 degree pairs with max<125:", small)
