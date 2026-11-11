# Exact checks over QQ (n = 1..6) of the facts the method rests on:
#  1. u_k(b, lam) is weighted homogeneous of weight 2k for wt(b_i) = 2i+1, wt(lam) = 2  (k = 1..4n+2).
#  2. The denominators of u_k, k <= 4n+2, only contain primes <= 8n+3.
#  3. With U~ = sum_{k <= 2n+1} u_k r^k (lam = 1) the defect of the eliminated equation,
#     U~ (U~ - 1 - 2 r U~' - 6 r beta^2) - 3 r (1 - beta^2 - r beta^4), has degree <= 4n+2, no terms of degree
#     <= 2n+1, and its coefficient of r^(2n+2) is (4n+3) u_(2n+2)  (first step of: defect in the ideal of the u_k).
import sys
from sage.all import QQ, PolynomialRing, lcm, prime_factors
from common import conditions_beta
for n in range(1, 7):
    R, w, u, gens = conditions_beta(n, QQ, homog=True)
    ok1 = all(set(sum(e[i] * w[i] for i in range(n + 1)) for e in u[k].dict()) == {2 * k} for k in range(1, 4 * n + 3))
    den = lcm([u[k].denominator() for k in range(1, 4 * n + 3)])
    ok2 = max(prime_factors(den)) <= 8 * n + 3
    Ra, wa, ua, ga = conditions_beta(n, QQ, homog=False)
    T = PolynomialRing(Ra, 'r'); r = T.gen()
    be = sum(Ra.gens()[i - 1] * r**i for i in range(1, n + 1))
    U = sum(ua[k] * r**k for k in range(0, 2 * n + 2))
    D = U * (U - 1 - 2 * r * U.derivative() - 6 * r * be**2) - 3 * r * (1 - be**2 - r * be**4)
    ok3 = D.degree() <= 4 * n + 2 and all(D[j] == 0 for j in range(0, 2 * n + 2)) and D[2 * n + 2] == (4 * n + 3) * ua[2 * n + 2]
    print('n=%d: u_k weighted homogeneous of weight 2k (k=1..%d): %s; primes in denominators <= 8n+3: %s (largest %d); defect of the truncated series as stated: %s'
          % (n, 4 * n + 2, ok1, ok2, max(prime_factors(den)), ok3))
    sys.stdout.flush()
