"""Theorem N: neither chart end carries a centre on the finite normalisation.

Inputs used (all from research/pole-local-resonance-20260910/boundary-and-ramification.md,
Section 2, and re-derived symbolically in chart_forms.py):

  (5)  A(zeta z, zeta^alpha t) = A(z,t),  B likewise, zeta^beta = 1.
       => every monomial z^r t^s of A or B has  r + alpha*s = 0 (mod beta).
  (4)  [A,B]_(z,t) = A_z B_t - A_t B_z = c*beta*z^(beta-alpha-1),  c != 0.

Dicriticality of the end z->0 is exactly: every monomial of A and of B has
r >= 0 (A,B regular at z=0).  Dicriticality of z->infinity is: every monomial
has r <= 0.

The script checks, by exhaustive enumeration of the (r,s,r',s') pairs that can
produce the monomial z^(beta-alpha-1) t^0 in A_z B_t - A_t B_z, that NO such
pair exists under either sign restriction.  Hence that coefficient is 0,
contradicting (4).

It also checks the "no restriction" case, where such pairs DO exist (so the
obstruction is genuinely the regularity, not a character parity accident).
"""
import json, sys
from math import gcd

def pairs(alpha, beta, sign, RMAX=60, SMAX=40):
    """Enumerate (r,s,r',s') with
         r + r' = beta-alpha, s + s' = 1,
       characters r+alpha*s == 0 (beta), r'+alpha*s' == 0 (beta),
       and the differentiation constraints.
       sign = +1 : all exponents >= 0 (end z->0)
       sign = -1 : all exponents <= 0 (end z->inf); substitute R=-r etc.
       sign =  0 : no restriction (r,r' range over [-RMAX,RMAX])
    """
    out = []
    E = beta - alpha
    lo, hi = (0, RMAX) if sign > 0 else ((-RMAX, 0) if sign < 0 else (-RMAX, RMAX))
    for s in range(0, 2):
        s2 = 1 - s
        for r in range(lo, hi+1):
            r2 = E - r
            if not (lo <= r2 <= hi): continue
            if (r + alpha*s) % beta: continue
            if (r2 + alpha*s2) % beta: continue
            # term A_z * B_t needs r != 0 (d/dz z^r) and s2 != 0 (d/dt t^s2)
            if r != 0 and s2 != 0:
                out.append(("A_z*B_t", r, s, r2, s2))
            # term A_t * B_z needs s != 0 and r2 != 0
            if s != 0 and r2 != 0:
                out.append(("A_t*B_z", r, s, r2, s2))
    return out

params = []
for alpha in range(1, 7):
    for beta in range(alpha+1, 12):
        if gcd(alpha, beta) != 1: continue
        params.append((alpha, beta))

res = {"blocked_z0": [], "blocked_zinf": [], "unrestricted_nonempty": [], "FAIL": []}
for (alpha, beta) in params:
    p0 = pairs(alpha, beta, +1)
    pinf = pairs(alpha, beta, -1)
    pun = pairs(alpha, beta, 0)
    if p0:   res["FAIL"].append(["z0", alpha, beta, p0[:3]])
    else:    res["blocked_z0"].append([alpha, beta])
    if pinf: res["FAIL"].append(["zinf", alpha, beta, pinf[:3]])
    else:    res["blocked_zinf"].append([alpha, beta])
    if pun:  res["unrestricted_nonempty"].append([alpha, beta, len(pun)])

print("parameter pairs (alpha,beta) tested:", len(params))
print("z->0    coefficient of z^(beta-alpha-1) t^0 forced 0 :", len(res["blocked_z0"]))
print("z->inf  coefficient of z^(beta-alpha-1) t^0 forced 0 :", len(res["blocked_zinf"]))
print("unrestricted case admits contributing pairs          :", len(res["unrestricted_nonempty"]))
print("FAILURES:", len(res["FAIL"]))
if res["FAIL"]:
    print(json.dumps(res["FAIL"][:5], indent=1))
sys.exit(0 if not res["FAIL"] and len(res["unrestricted_nonempty"]) == len(params) else 1)
