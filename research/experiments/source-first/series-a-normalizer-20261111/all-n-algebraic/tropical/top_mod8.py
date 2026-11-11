# Check: at lam = 0, u_k(b, 0) = 4 [r^2 beta^3 (r beta)']_k mod 8 for 2n+2 <= k <= 4n+2 (as polynomials in b),
# i.e. U = 1 + g + 4 (1+g)(r beta)(r beta)' mod 8 in the coefficients that are conditions.
import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'higher-n'))
from common import conditions_beta
from sage.all import QQ, ZZ, PolynomialRing
for n in range(1, 6):
    R, w, u, conds = conditions_beta(n, QQ, homog=False, lamval=0)
    b = R.gens(); T = PolynomialRing(R, 'r'); r = T.gen()
    beta = sum(b[i - 1] * r**i for i in range(1, n + 1))
    E = r**2 * beta**3 * (r * beta).derivative()
    ok = True; minv = []
    for k in range(2 * n + 2, 4 * n + 3):
        diff = u[k] - 4 * E[k]
        vals = [QQ(c).valuation(2) for c in diff.coefficients()] if diff != 0 else [99]
        minv.append(min([QQ(c).valuation(2) for c in u[k].coefficients()]) if u[k] != 0 else 99)
        if min(vals) < 3: ok = False
    print('n=%d: u_k(b,0) == 4[r^2 beta^3 (r beta)\']_k mod 8 for all condition indices: %s; min 2-adic valuation of coefficients of u_k(b,0): %s' % (n, ok, minv))
