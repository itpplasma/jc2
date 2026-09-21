# orbit.py NAME DEPTH -- BFS over the Hurwitz orbit (moves +-1..r-1) of the Sage factorization of NAME,
# up to DEPTH moves; for each distinct factorization (Artin-representation key) records whether the
# chain configuration generates F_n for some / every base sheet.
import sys, time; sys.path.insert(0, '.')
import chain, freegrp as F
name, depth = sys.argv[1], int(sys.argv[2])
d = chain.load(name); n = d["n"]
B0 = chain.Basis(n, d["words"], chain.bad_pieces(d))
r = len(B0.words)
t0 = time.time()
seen = {B0.key(): 0}
frontier = [B0]
stats = {}
def classify(B):
    idx = [chain.chain_config(n, B.bad, j0)["index"] for j0 in range(1, n + 1)]
    return idx
allres = [(0, classify(B0))]
for depth_i in range(1, depth + 1):
    new = []
    for B in frontier:
        for pos in range(r - 1):
            for sign in (+1, -1):
                C = B.move(pos, sign)
                k = C.key()
                if k in seen:
                    continue
                seen[k] = depth_i
                new.append(C)
                allres.append((depth_i, classify(C)))
    frontier = new
    ncl = sum(1 for (dd, idx) in allres if dd == depth_i and all(i == 1 for i in idx))
    nsome = sum(1 for (dd, idx) in allres if dd == depth_i and any(i == 1 for i in idx))
    print(f"{name}: depth {depth_i}: new factorizations {len(new)}, clean for all j0: {ncl}, clean for some j0: {nsome}, dirty for all j0: {len(new)-nsome}  [{time.time()-t0:.1f}s]", flush=True)
tot = len(allres)
print(f"{name}: total distinct factorizations within {depth} moves: {tot}; clean(all j0) {sum(1 for (_,i) in allres if all(x==1 for x in i))}; clean(some j0) {sum(1 for (_,i) in allres if any(x==1 for x in i))}; dirty(all j0) {sum(1 for (_,i) in allres if not any(x==1 for x in i))}")
# mixed cases: clean for some but not all j0
mixed = [(dd, i) for (dd, i) in allres if any(x==1 for x in i) and not all(x==1 for x in i)]
print(f"{name}: mixed (depends on j0): {len(mixed)}; examples: {mixed[:5]}")
