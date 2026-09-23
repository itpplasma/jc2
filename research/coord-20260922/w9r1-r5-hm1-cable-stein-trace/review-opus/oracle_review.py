#!/usr/bin/env python3
"""Reviewer oracle (w9r1 R5 hM=1 cable). Different code path from check_cable_tau.py:
(1) raw enumeration over (x,y,c,d) on T (no closed form (3.1) assumed), E1 |xd-yc|=1, E2 rs x = mu c,
    SIGNED Euler jump e(V(a))-e(V(beta)) = -y/(d*det) calibrated on S^3_{-1}(T23)=Sigma(2,3,7) (e=-1/42),
    S^3_{+1}(T23)=-Sigma(2,3,5) (e=+1/30), and |H_1| = |e| prod(orders) on every tuple;
    cover value e_Y = -mu/(rs); RH (3.2) for e; cone orders | r or s; Lemma C with tau from Schubert genus
    + mirror sign.  (2) t<=1 same, D=1 and D>=2.  (3) genus via Alexander product degree (no Burau)."""
from fractions import Fraction as F
from math import gcd
import sympy as sp
T = sp.symbols('T')

def jump(x, y, c, d):            # signed Euler change from beta-filling to (x beta + y lam')-filling
    det = x*d - y*c
    return F(-y, d*det)

# calibration: RH trefoil exterior, h = 6 beta + lam'
eS = F(-1, 6)
assert eS + jump(-1, 1, 6, 1) == F(-1, 42) and eS + jump(1, 1, 6, 1) == F(1, 30)
for x in range(-40, 41):
    if x*1 - 6 == 0: continue
    e = eS + jump(x, 1, 6, 1)
    assert abs(e) * 6 * abs(x - 6) == abs(x), x      # |H_1(S^3_x(T23))| = |x|
print("calibration OK")

def genus_cable(A, B, g, q):     # Schubert: g(C_{g,q}(T(A,B))) , q>0
    return F(g*(A-1)*(B-1) + (g-1)*(q-1), 2)

surv2 = []; sign_seen = set(); mixed = set()
for A in range(2, 8):
  for B in range(A+1, 10):
    if gcd(A, B) != 1: continue
    for g in range(2, 7):
      for d in (1, -1):
        for c in (A*B, -A*B):
          for y in (g, -g):
            for x in range(-3*A*B*g, 3*A*B*g+1):
              det = x*d - y*c
              if abs(det) != 1: continue                  # E1
              if x == 0 or (x > 0) != (c > 0): continue    # E2 sign
              eS3 = F(-1, c*d)
              eY_top = eS3 + jump(x, y, c, d)
              cp = 1 if c*d > 0 else -1                    # chirality of K'
              for r in range(2, 60):
                for s in range(r+1, 60):
                  if gcd(r, s) != 1: continue
                  if not ((r % A == 0 or s % A == 0) and (r % B == 0 or s % B == 0)): continue
                  mu = F(r*s*x, c)
                  if mu.denominator != 1 or mu <= 0: continue
                  if eY_top != -mu/(r*s): continue          # cover Euler number (ii)
                  sign_seen.add((cp, det, d, y > 0))
                  ee = mu*(F(1, r)+F(1, s)) + 1 - F(1, A) - F(1, B)   # RH: e = mu(1/r+1/s) -1 + 2 - sum 1/A_i
                  if ee.denominator != 1 or ee < 1 or ee > mu: continue
                  q = abs(x); slope = 1 if x*y > 0 else -1   # K_cap = slope x/y cable of T(A, cp B)
                  if slope != cp: mixed.add((A, B, g, x, y, c, d)); continue
                  tau2 = 2*genus_cable(A, B, g, q) * cp       # positive cable or its mirror
                  n = x*y                                     # torus framing
                  if n + (ee-1) <= tau2:
                    surv2.append((A, B, g, x, c, d, r, s, int(ee), int(mu)))
print("t=2 cover-consistent sign classes (c',det,d,y>0):", sorted(sign_seen))
print("mixed-chirality tuples (tau not positive-braid):", len(mixed))
print("t=2 Lemma C survivors after signed Euler:", len(surv2), surv2[:3])

# load-bearing check: drop the Euler sign filter (keep only |E1|, E2) -> survivors should appear at det=-1
cnt = 0
for A, B in ((2, 3), (2, 5), (3, 4)):
    for g in (2, 3):
        c, d, y = -A*B, 1, g
        for det in (1, -1):
            x = det + y*c
            for r, s in ((A, B), (B, A)):
                if r > s: continue
                mu = F(r*s*x, c)
                if mu.denominator != 1 or mu <= 0: continue
                ee = mu*(F(1, r)+F(1, s)) + 1 - F(1, A) - F(1, B)
                if ee.denominator != 1: continue
                tau2 = -2*genus_cable(A, B, g, abs(x))
                if x*y + ee - 1 <= tau2: cnt += 1; print("  without sign lemma survives:", (A, B, g, det, x, r, s, ee, mu))
print("survivors without Euler-sign filter:", cnt)

# (2) t<=1: V_0 solid torus, K' unknot, core of P_M exceptional of order D, |c| = A (lk = cd = +-AD)
res = {1: 0, 2: 0}; ex = []
for A in range(1, 8):
  for D in range(1, 30):
    if gcd(A, D) != 1: continue
    for g in range(2, 9):
      for c in (A, -A):
        for d in (D, -D):
          for y in (g, -g):
            for x in range(-g*A*D-2, g*A*D+3):
              det = x*d - y*c
              if abs(det) != 1 or x == 0 or (x > 0) != (c > 0): continue
              eY_top = F(-1, c*d) + jump(x, y, c, d)
              for r in range(2, 40):
                for s in range(r+1, 40):
                  if gcd(r, s) != 1: continue
                  if A > 1 and not (r % A == 0 or s % A == 0): continue
                  mu = F(r*s*x, c)
                  if mu.denominator != 1 or mu <= 0 or eY_top != -mu/(r*s): continue
                  t = 1 if A > 1 else 0
                  ee = mu*(F(1, r)+F(1, s)) - 1 + t - (F(1, A) if A > 1 else 0)
                  if ee.denominator != 1 or ee < 1 or ee > mu: continue
                  sl = 1 if x*y > 0 else -1
                  tau2 = sl*(g-1)*(abs(x)-1)                  # T(g, x) torus knot
                  if x*y + ee - 1 <= tau2:
                    res[1 if D == 1 else 2] += 1
                    if len(ex) < 3 and D > 1: ex.append((A, g, D, abs(x), r, s, int(ee), int(mu)))
print("t<=1 survivors D=1:", res[1], " D>=2:", res[2], "e.g.", ex)

# (3) genus of positive cable via Alexander product degree (no Burau), vs Schubert
def talex(p, q): return sp.Poly(sp.cancel((T**(p*q)-1)*(T-1)/((T**p-1)*(T**q-1))), T)
ok = True
for (A, B, g, s) in ((2, 3, 2, 1), (2, 3, 2, -1), (3, 5, 3, -1), (2, 7, 3, 1)):
    q = A*B*g + s
    P = sp.Poly(talex(A, B).as_expr().subs(T, T**g)*talex(g, q).as_expr(), T)
    ok &= P.degree() == 2*genus_cable(A, B, g, q)
print("Alexander-degree genus check:", "OK" if ok else "FAIL")
