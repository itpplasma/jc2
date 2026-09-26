from pathlib import Path
out = Path('research/coord-20260924/strategy-execution/T04')
G = load(str(out/'group.sobj'))
bm = load(str(out/'braids.sobj'))
iso = G.simplification_isomorphism()
H = iso.codomain()
assert [iso(g).Tietze() for g in G.gens()] == [(i,) for i in range(1,8)]
orbits = PermutationGroup([b.permutation() for b in bm]).orbits()
parts = [set(o) for o in orbits]
assert {frozenset(o) for o in parts} == {frozenset([1,6,7]), frozenset([2,3,4,5])}
A = {1,6,7}
B = {2,3,4,5}

def inverse(w):
    return [-z for z in reversed(w)]

def cyclic_versions(w):
    ans = []
    for z in (w, inverse(w)):
        ans.extend(z[i:]+z[:i] for i in range(len(z)))
    return ans

rels = [list(r.Tietze()) for r in H.relations()]
cross = {(min(i,j),max(i,j)) for i in A for j in B}
literal = set()
for i,j in cross:
    target = [i,j,-i,-j]
    if any(target in cyclic_versions(r) for r in rels):
        literal.add((i,j))
assert literal == cross

def free_reduce(w):
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return out

def split_by_components(w):
    w = list(w)
    # Cross commutators permit moving every A letter before every B letter.
    for _ in range(len(w)*len(w)+1):
        changed = False
        for k in range(len(w)-1):
            if abs(w[k]) in B and abs(w[k+1]) in A:
                w[k],w[k+1] = w[k+1],w[k]
                changed = True
        if not changed:
            break
    else:
        raise RuntimeError('component sorting failed')
    w = free_reduce(w)
    cut = next((k for k,a in enumerate(w) if abs(a) in B), len(w))
    return w[:cut], w[cut:]

print('strand orbits:', [sorted(o) for o in parts])
print('literal cross commutators:', len(literal), sorted(literal))
print('relator count:', len(rels))
for i,r in enumerate(rels,1):
    a,b = split_by_components(r)
    if a and b:
        print('mixed relator',i,'reduces to A=',a,' B=',b)
