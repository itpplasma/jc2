from pathlib import Path
out=Path('research/coord-20260924/mixed-trigonal-union')
G=load(str(out/'G-cones.sobj')); iso=G.simplification_isomorphism(); H=iso.codomain()
assert [iso(g).Tietze() for g in G.gens()]==[(i,) for i in range(1,7)]
bm=load(str(out/'bm-cones.sobj'))
orbits=PermutationGroup([b.permutation() for b in bm]).orbits()
assert {frozenset(z) for z in orbits}=={frozenset([1,2,6]),frozenset([3,4,5])}
rels=[list(r.Tietze()) for r in H.relations()]
def inverse(w): return [-a for a in reversed(w)]
def cyclic_versions(w):
    return [z[i:]+z[:i] for z in (w,inverse(w)) for i in range(len(z))]
cross={tuple(sorted([i,j])) for i in orbits[0] for j in orbits[1]}
known=set()
for i,j in cross:
    if any([i,j,-i,-j] in cyclic_versions(r) for r in rels): known.add((i,j))
print('global strand partitions',orbits)
print('literal cross commutators',sorted(known))
assert cross-known=={(1,5)}
def reduce_commuting(word,allow):
    w=list(word); moves=[]
    while True:
        found=False
        for i,a in enumerate(w):
            for j in range(i+1,len(w)):
                if w[j]==-a and all(tuple(sorted([abs(a),abs(c)])) in allow for c in w[i+1:j]):
                    moves.append((i,j,w[i:j+1])); w=w[:i]+w[i+1:j]+w[j+1:]
                    found=True;break
            if found:break
        if not found:return w,moves
# This word is a conjugate of the missing cross commutator [x4^-1,x0].
target=[4,-5,1,5,-1,-4]
cert=[]
for n,r in enumerate(rels):
    remainder,moves=reduce_commuting(r+inverse(target),known)
    if not remainder: cert.append((n,r,moves))
assert cert
print('missing commutator follows from relator',cert[0][0],cert[0][1])
print('checked commuting-cancellation steps',len(cert[0][2]))
assert reduce_commuting([1,5,-1,-5],known)[0] # mutant: eight alone do not give ninth
print('all nine mixed generators commute in the FULL affine group')
print('hence component meridian normal closures commute; no noncommuting global action exists')
(out/'global-certificate.txt').write_text(repr({'orbits':orbits,'known':sorted(known),'target':target,'certificate':cert[0]})+'\n')
