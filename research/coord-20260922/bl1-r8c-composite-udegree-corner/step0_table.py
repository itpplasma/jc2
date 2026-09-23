#!/usr/bin/env python3
"""Step 0 residual table for row 8c (b2), in-chart (E1 pole p1=2: deg P <= 2+4d), d<=16.
Filters (per pair, applied to the Keller pair (P,Q~), which generates C[P,Q]):
  T      : g=gcd(d,n)>=4 with r=d/g>=2, deg P=rG<=2+4d, deg Q~=sG, gcd(r,s)=1 (bb7 Theorem T, Lemma S)
  H16    : G>=16                       (HEIT90-T223, per pair)
  GGHV   : max(rG,sG)>=125 unless (72,108)   (GGHV22-125, per pair)
  ABH    : G not prime, G!=4, needs neither degree dividing the other, i.e. s>=2 (ABH94-T36, ONE reader)
  GGV-I  : ONLY if deg_f A > d (orientation I): b=deg_f A/r satisfies g<b<=G-g, gcd(g,b)>2 (GGV17-C79 via
           Prop 5.20), and [g+b>20 or (g>=4 and g+b>=16, A_0=(4,12))] (GGV Thm 7.11 + Prop 6.1(9)).
NOT used per pair: GGV 'B!=p, 2p' (bounds the global minimum only, GGV17-DEFB)."""
from math import gcd
def isprime(n):
    return n > 1 and all(n % q for q in range(2, int(n**0.5) + 1))
rows = []
for d in range(2, 17):
    for g in range(4, d + 1):
        if d % g or d // g < 2:
            continue
        r = d // g
        for G in range(16, (2 + 4 * d) // r + 1):
            degP = r * G
            s1 = "s=1: max=%d<125 GGHV" % degP
            if isprime(G):
                abh = "G prime: s>=2 killed by ABH94-T36 (1 reader)"
            else:
                abh = "ABH silent"
            # least admissible s>=2 coprime to r surviving GGHV
            s = 2
            while True:
                if gcd(r, s) == 1 and max(r, s) * G >= 125 and not (sorted((degP, s * G)) == [72, 108]):
                    break
                s += 1
            bI = [b for b in range(g + 1, G - g + 1) if gcd(g, b) > 2 and (g + b > 20 or (g >= 4 and g + b >= 16))]
            rows.append((d, g, r, G, degP, s, s * G, abh, bI))
print("d g r G degP | least s surviving GGHV (s>=2, gcd(r,s)=1) degQ~ | ABH | orientation-I b values")
for row in rows:
    d, g, r, G, degP, s, dq, abh, bI = row
    print(f"{d:2d} {g:2d} {r} {G:2d} {degP:3d} | s>={s:2d} degQ~>={dq:3d} | {abh} | I: b in {bI}")
