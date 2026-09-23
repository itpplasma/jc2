# mu=9 side result: the U=6 S_5 cusp (ord(ab)=5, n=5+10m) always has 3 | |H_1|
# (or infinite H_1).  D_n mod 3 depends on m mod 3; rank_F3 < U+1 = 7 at m=0,1,2.
from alln import fox, rank_mod
from pairs_py import cyc, supp, fourcycles, cusp_residues
from links_py import restrict
a = cyc((0, 1, 2, 3)); ok = tot = 0
for b in fourcycles():
    S = sorted(supp(a) | supp(b))
    if len(S) != 6: continue
    o, res = cusp_residues(a, b)
    if o != 5 or not res: continue
    tot += 1; pa, pb = restrict(a, S), restrict(b, S)
    Ds = [fox(pa, pb, n) for n in (5, 15, 25, 35)]
    aff = (Ds[2]-Ds[1]) == (Ds[1]-Ds[0]) and (Ds[3]-Ds[2]) == (Ds[1]-Ds[0])
    r3 = [rank_mod(D, 3) for D in Ds[:3]]
    if aff and all(r < 7 for r in r3): ok += 1
    else: print("FAIL", b, aff, r3)
print(f"U=6 S_5 cusp pairs: {tot}; affine in m and rank_F3<7 at m=0,1,2: {ok}")
