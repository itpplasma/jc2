"""Cross-check of the z->0 germ against Theorem QS (docs/ramification-controls-...).

If the z->0 end were dicritical, the (z,t)-chart germ at (0,0) is a smooth
uniformising cover of the germ of X, with deck group mu_beta acting by
(z,t) -> (zeta z, zeta^alpha t), free off the origin.  So the local
uniformising group order is n = beta, the boundary curve E' = {z=0} gives
u = z, v = t, hence q = alpha, and the divisorial index is e = beta-alpha
(from ord(dx^dy) = beta-alpha-1).

QS1 demands  1 < n < e,  gcd(n,e) = 1,  q = -e (mod n).
This script shows the last two hold identically and the first FAILS for every
admissible (alpha,beta).
"""
from math import gcd
import sys
bad_bound = 0; tested = 0; char_ok = True; coprime_ok = True
for alpha in range(1, 12):
    for beta in range(alpha+1, 25):
        if gcd(alpha, beta) != 1: continue
        tested += 1
        n, e, q = beta, beta-alpha, alpha
        if gcd(n, e) != 1: coprime_ok = False
        if (q + e) % n != 0: char_ok = False
        if not (1 < n < e): bad_bound += 1
print("admissible (alpha,beta) tested:", tested)
print("gcd(n,e)=1 holds everywhere        :", coprime_ok)
print("q = -e mod n holds everywhere      :", char_ok)
print("QS bound 1<n<e FAILS on            :", bad_bound, "of", tested)
sys.exit(0 if (coprime_ok and char_ok and bad_bound == tested) else 1)
