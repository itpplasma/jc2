#!/usr/bin/env python3
"""Independent reviewer oracle (different code path from check_multiprime.py).
(R) raw-parameter census: start from source data (r,s coprime, hM, e_j | r+s-1,
    inherited orders A), solve the base-orbifold Euler equation for mu, keep
    integral mu >= sum e_j, and impose |H1(S3)| = Pi*|E_fill| = 1 with
    E_fill = mu/(rs) - sum 1/a_j.  No use of the closed form (4.4').
    Report every survivor's number of regular caps (a_j = 1).
(T) exact torus-curve linking: fibres of (z1,z2)->(e^{iPth}z1, e^{-iQth}z2)
    on nested tori; lk(alpha on inner torus, beta outer) = q_alpha * p_beta.
    Framing of a cap core K from lambda = a m - h and the pushed-off fibre h'.
    Compare with (H.3), then the annulus sphere square and Chern pairing.
(C) brute force of the hM=3 two-exceptional divisibility for a,b <= 400."""
import itertools, sys
from fractions import Fraction as F
from math import gcd
bad = []
# ---- (R) ----
surv = {}; nsurv = 0; minreg = 99
for r in range(2, 16):
    for s in range(r + 1, 30):
        if gcd(r, s) != 1: continue
        L0 = r + s; divs = [e for e in range(1, L0) if (L0 - 1) % e == 0]
        for hM in range(3, 6):
            for es in itertools.combinations_with_replacement(divs, hM):
                a = [(L0 - 1) // e for e in es]
                k = sum(1 for x in a if x > 1)
                for t in range(0, 3):
                    for A in itertools.combinations_with_replacement(range(2, 12), t):
                        rhs = 2 - hM - t + sum(F(1, x) for x in A) + sum(es)
                        mu = F(r * s) * rhs / L0          # from Euler + d = mu - sum e
                        if mu.denominator != 1 or mu < sum(es): continue
                        E = mu / (r * s) - sum(F(1, x) for x in a)
                        Pi = 1
                        for x in list(A) + a: Pi *= x
                        if Pi * abs(E) != 1: continue
                        nsurv += 1
                        if t + k > 2: bad.append(("S3 >2 exc fibres survived", r, s, es, A)); continue
                        nreg = hM - k; minreg = min(minreg, nreg)
                        if E != F(-1, Pi): bad.append(("sign", r, s, es, A))
                        surv[nreg] = surv.get(nreg, 0) + 1
print(f"(R) raw survivors of Euler+|H1|=1 with <=2 exc fibres: {nsurv}; by #regular caps {surv}; min {minreg}")
if nsurv and minreg < 2: bad.append("survivor with <2 regular caps")
# ---- (T) ----
def lk(c1, c2):
    # c = (p, q, radius): curve winding p in arg z1, q in arg z2 on torus |z1|=radius
    (p1, q1, x1), (p2, q2, x2) = c1, c2
    inner, outer = (c1, c2) if x1 < x2 else (c2, c1)
    return inner[1] * outer[0]
def model(P, Q, caps):
    """caps: list of 'P','Q' (axis) or radius in (0,1) (regular). Returns Q-matrix."""
    def curve(c):
        if c == 'P': return (1, 0, 1.0)      # z2=0 axis, flow e^{iP th}: mult P, oriented by +z1
        if c == 'Q': return (0, -1, 0.0)     # z1=0 axis, mult Q, oriented by the flow
        return (P, -Q, c)
    def mult(c): return P if c == 'P' else Q if c == 'Q' else 1
    Pi = P * Q; n = len(caps); M = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j: M[i][j] = F(lk(curve(caps[i]), curve(caps[j])))
        ai = mult(caps[i])
        # pushed-off regular fibre h' on dN(K_i): lk(K_i,h') = lk with a regular fibre
        lkh = F(lk(curve(caps[i]), (P, -Q, 0.5 if caps[i] in ('P', 'Q') else caps[i] + 1e-3)))
        if caps[i] == 'P': lkh = F(lk(curve('P'), (P, -Q, 0.5)))
        # lambda = a m - h,  m = (lambda + h')/a,  lk(K,lambda)=1
        M[i][i] = (1 + lkh) / ai
    return M, Pi, [mult(c) for c in caps]
ntest = 0
for P in range(1, 8):
    for Q in range(1, 8):
        if gcd(P, Q) != 1: continue
        for nreg in range(0, 5):
            for ax in [[], ['P'], ['Q'], ['P', 'Q']]:
                caps = ax + [0.2 + 0.15 * i for i in range(nreg)]
                caps = [c for c in caps if not (c == 'P' and P == 1) and not (c == 'Q' and Q == 1)]
                if len(caps) < 2: continue
                M, Pi, a = model(P, Q, caps); n = len(caps)
                for i in range(n):
                    for j in range(n):
                        want = F(-Pi, a[i] * a[j]) if i != j else F(1, a[i]) * (1 - F(Pi, a[i]))
                        if M[i][j] != want: bad.append(("H.3", P, Q, caps, i, j, M[i][j], want))
                reg = [i for i in range(n) if a[i] == 1]
                if len(reg) >= 2:
                    i, j = reg[:2]; S2 = M[i][i] + M[j][j] - 2 * M[i][j]
                    if S2 != 2: bad.append(("S2", P, Q, caps, S2))
                ntest += 1
print(f"(T) exact nested-torus linking: {ntest} fibre configurations match (H.3); annulus S^2=2")
# ---- (C) ----
sol = [(x, y) for x in range(2, 401) for y in range(2, 401)
       if (2 * x * y + x + y - 1) % x == 0 and (2 * x * y + x + y - 1) % y == 0]
print(f"(C) a,b in [2,400] with a,b | 2ab+a+b-1: {len(sol)}")
if sol: bad.append("C")
print("FAILURES:", bad[:5] if bad else "none"); sys.exit(1 if bad else 0)
