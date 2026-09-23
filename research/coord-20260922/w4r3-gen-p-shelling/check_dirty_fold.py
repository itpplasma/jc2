"""Independent Stallings fold + permutation certificate for the w4r2 n=4 dirty class.
Words are copied from w4r2 oracle4_A_x0a_node.log (numerical path tracking, EVIDENCE);
this script only re-decides the exact group-theoretic step with fresh code."""
import itertools
def fold(words, n):
    # graph: vertex 0 base; edges dict (v,label)->w with label +-i
    E = {}; nv = [1]; parent = list(range(1000))
    def find(v):
        while parent[v] != v: parent[v] = parent[parent[v]]; v = parent[v]
        return v
    edges = []
    for w in words:
        v = 0
        for k, a in enumerate(w):
            u = 0 if k == len(w)-1 else nv[0]
            if u != 0: nv[0] += 1
            edges.append((v, a, u)); v = u
    changed = True
    while changed:
        changed = False; seen = {}
        for (v, a, u) in edges:
            v2, u2 = find(v), find(u)
            for key, tgt in (((v2, a), u2), ((u2, -a), v2)):
                if key in seen and find(seen[key]) != tgt:
                    parent[find(seen[key])] = tgt; changed = True
                seen.setdefault(key, tgt)
    V = sorted({find(v) for (v, a, u) in edges} | {find(0)})
    idx = {v: i for i, v in enumerate(V)}
    trans = {}
    for (v, a, u) in edges:
        trans[(idx[find(v)], a)] = idx[find(u)]; trans[(idx[find(u)], -a)] = idx[find(v)]
    return len(V), trans
def act(trans, w, v):
    for a in w: v = trans[(v, a)]
    return v
cases = {
 'dirty j0=2 (t3)': [[2], [-2,4,2,3,-2,-4,2], [3,4,-3], [-2,1,2]],
 'clean j0=2 (t3)': [[2], [-2,4,2,3,-2,-4,2], [4], [-2,1,2]],
 'dirty j0=4 (t2)': [[4], [-4,3,4], [2,3,2,-3,-2], [-4,-4,2,4,1,-4,-2,4,4]],
 'clean j0=4 (t2)': [[4], [-4,3,4], [2], [-4,-4,2,4,1,-4,-2,4,4]],
}
for name, W in cases.items():
    nv, tr = fold(W, 4)
    complete = all((v, s*i) in tr for v in range(nv) for i in range(1,5) for s in (1,-1))
    msg = f"{name}: folded vertices {nv}, complete covering {complete}"
    if complete and nv > 1:
        # certificate: permutations of generators; H fixes 0, <x1..x4> transitive
        fixes = all(act(tr, w, 0) == 0 for w in W)
        orb = {0}; fr = [0]
        while fr:
            v = fr.pop()
            for i in range(1,5):
                for s in (1,-1):
                    u = tr[(v, s*i)]
                    if u not in orb: orb.add(u); fr.append(u)
        msg += f"; H fixes base {fixes}; F4 orbit size {len(orb)} => index {len(orb)}, H != F4"
    print(msg)
