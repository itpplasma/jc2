# Search for a homomorphism phi: G -> B_6 sending the 5 Tietze generators of the (5,6) E6 dual group to positive band generators
# a_ij (half twists), with f1 = sigma_1 by conjugation symmetry. Relators are checked exactly (Garside normal form).
from itertools import product
B = BraidGroup(6); s = B.gens()
def band(i, j):  # half twist exchanging strands i<j (1-based), passing in front
    w = B.one()
    for k in range(j-1, i, -1): w = w * s[k-1]
    return w * s[i-1] * w^-1
pairs = [(i, j) for i in range(1, 7) for j in range(i+1, 7)]; A = {pq: band(*pq) for pq in pairs}
rels = [ [(5,-1),(1,-1),(5,1),(1,1)], [(4,-1),(1,1),(4,1),(1,-1)], [(3,-1),(1,1),(3,1),(1,1),(3,-1),(1,-1)],
  [(2,-1),(3,1),(1,1),(3,-1),(2,1),(1,-1),(3,-1),(1,1)], [(4,-1),(5,1),(2,1),(5,-1),(4,1),(5,1),(2,-1),(5,-1)],
  [(5,-1),(3,-1),(2,-1),(1,1),(2,1),(3,1),(5,1),(1,1),(2,-1),(1,-1)],
  [(5,1),(4,-1),(3,-1),(2,1),(3,1),(4,1),(5,-1),(4,-1),(3,-1),(2,-1),(3,1),(4,1)],
  [(4,-1),(3,-1),(2,1),(3,1),(4,1),(3,-1),(2,1),(3,1),(4,-1),(3,-1),(2,-1),(3,1)],
  [(3,-1),(1,1),(2,1),(3,1),(5,1),(3,-1),(2,-1),(1,-1),(3,1),(5,-1),(3,-1),(2,-1),(3,1),(5,1)] ]
def ev(rel, img): 
    w = B.one()
    for g, e in rel: w = w * img[g]^e
    return w.is_one()
f1 = (1,2); braid_with_1 = [pq for pq in pairs if len(set(pq) & {1,2}) == 1]; commute_1 = [pq for pq in pairs if not (set(pq) & {1,2})]
found = []
for f3 in braid_with_1:
    img = {1: A[f1], 3: A[f3]}
    if not ev(rels[2], img): continue
    for f4 in commute_1:
        for f5 in commute_1:
            if f4 == f5: continue
            img.update({4: A[f4], 5: A[f5]})
            for f2 in pairs:
                img[2] = A[f2]
                if all(ev(r, img) for r in rels):
                    found.append((f1, f2, f3, f4, f5)); print("FOUND images f1..f5 =", f1, f2, f3, f4, f5, flush=True)
print("total found:", len(found))
