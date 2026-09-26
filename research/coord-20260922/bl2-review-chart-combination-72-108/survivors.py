# Independent oracle (bl2 reviewer): brute-force the in-chart survivor table from the raw
# constraints, not from the closed forms G<=2d+1 or n=3d/2.
# Inputs encoded as predicates on integers:
#  TD(iv): (deg_u P, deg_u Q) = h*(2,3) for a positive integer h  -> d=2h, n=3h.
#  T/transfer: deg P <= 2 + 4*d ; Lemma S: deg P = r*G, deg Q = s*G, r=d/g, s=n/g, g=gcd(d,n).
#  HEIT90-T223: G >= 16. ABH94-T36 (neither degree divides the other): G not 1, prime, 4.
#  GGHV literal per pair: max(rG,sG) < 125 impossible unless {rG,sG}={72,108}.
#  GGHV conditional salvage (reviewer reading, see review.md s.3): an (m,n)-reduction with
#   G' <= G, same ratio, and Thm 2.1 on the reduction => G >= 36 whenever 3G < 125 ... encoded as
#   'exists G' in [16,G] with G' composite-not-excluded and (3G'>=125 or G'=36)'.
from math import gcd
def isprime(x):
    return x > 1 and all(x % p for p in range(2, int(x**0.5) + 1))
def abh_ok(G): return not (G == 1 or G == 4 or isprime(G))
def rows(dmax=40):
    out = []
    for d in range(2, dmax + 1):
        cand = []
        for n in range(1, 3 * dmax):           # search n freely, then impose TD(iv)
            if 2 * n != 3 * d:                  # TD(iv): d:n = 2:3 exactly
                continue
            g = gcd(d, n); r, s = d // g, n // g
            for degP in range(1, 2 + 4 * d + 1):   # transfer bound
                if degP % r: continue
                G = degP // r
                if G < 16 or not abh_ok(G): continue
                cand.append((n, g, r, s, G, r * G, s * G))
        out.append((d, cand))
    return out
def gghv_literal(c):
    n, g, r, s, G, P, Q = c
    return max(P, Q) >= 125 or {P, Q} == {72, 108}
def gghv_salvage(c):
    n, g, r, s, G, P, Q = c
    for Gp in range(16, G + 1):
        if max(r * Gp, s * Gp) >= 125 or {r * Gp, s * Gp} == {72, 108}:
            return True
    return False
for label, filt in [("NO-GGHV (HEIT+ABH+T+TD only)", lambda c: True),
                    ("GGHV literal per pair (claim under review)", gghv_literal),
                    ("GGHV conditional salvage (reduction G'<=G)", gghv_salvage)]:
    print("==", label)
    first = None
    for d, cand in rows():
        keep = [c for c in cand if filt(c)]
        if keep:
            if first is None: first = d
            if d <= 24 or d in (30, 36, 40):
                print(f"d={d:2d} g={keep[0][1]:2d} (r,s)=({keep[0][2]},{keep[0][3]}) G in {[c[4] for c in keep]}")
    print("first surviving d:", first)
# sanity: odd d and d<8 produce nothing; d=8 detail
for d, cand in rows(16):
    if d % 2 or d < 8: assert not cand, (d, cand)
print("check odd d / d<8 empty: OK")
print("d=8 raw:", rows(8)[-1][1])
