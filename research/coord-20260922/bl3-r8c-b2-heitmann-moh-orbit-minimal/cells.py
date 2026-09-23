# Own oracle: in-chart (2G,3G) cells from raw predicates, before/after the per-pair Moh bound.
# Predicates (bl2 review s.1-2, s.4): d even, g=d/2>=4, 16<=G<=2d+1 (Heitmann T2.23 + transfer),
# G not 1, 4 or prime (ABH94-T36). New filter: max(deg)=3G>100 (Moh, per pair via Lemma R).
import sys
def prime(n): return n>1 and all(n%p for p in range(2,int(n**.5)+1))
def cells(d, moh):
    return [G for G in range(1,2*d+2) if G>=16 and G!=4 and not prime(G) and (not moh or 3*G>100)]
# brute check of the Moh filter by direct degree enumeration rather than closed form
def moh_brute(G): return all(not(dp==2*G and dq==3*G) for dp in range(0,101) for dq in range(0,101)) 
rows=[]
for d in range(8,41,2):
    a=cells(d,False); b=cells(d,True); c=[G for G in a if moh_brute(G)]
    assert b==c, (d,b,c)
    rows.append((d,a,b))
    print(f"d={d:2d} noMoh={a}  withMoh={b}")
first=[r for r in rows if r[2]][0]
print("first surviving d with Moh:", first[0], "G in", first[2], "cells", [(2*G,3*G) for G in first[2]])
removed=sorted({G for r in rows for G in r[1] if G not in r[2]}); print("G removed by Moh:", removed)
