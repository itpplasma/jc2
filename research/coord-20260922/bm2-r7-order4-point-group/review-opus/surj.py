# For hits x1->s, x0->t, x2->c2 t c2^-1 with nontrivial fibre part, test surjectivity onto H:
# fibre element v = x2img*(w t w^-1)^-1, orbit under base action, membership of a,b via GAP.
import itertools, subprocess, sys
sys.argv = ['x', '1']
exec(open('homsearch.py').read().split("T, S = ")[0])
T, S = ((), (4,)), ((), (3,))
rels = [parse(r) for r in RELS[0]]
cands = []
for c2 in conj:
    if not c2[0]: continue
    im = {1: T, 2: S, 3: mul(mul(c2, T), ginv(c2))}
    if all(word(r, im) == ONE for r in rels): cands.append(c2)
print("nontrivial-fibre hits with x0->t:", len(cands), cands[:3])
c2 = cands[0]; w = ((), c2[1])
x2img = mul(mul(c2, T), ginv(c2))
v = mul(x2img, ginv(mul(mul(w, T), ginv(w))))
assert v[1] == (), v
orb = set()
for L in range(0, 4):
    for g in itertools.product([3, -3, 4, -4], repeat=L):
        orb.add(act(g, v[0]))
tog = lambda f: "*".join({1:"a",-1:"a^-1",2:"b",-2:"b^-1"}[c] for c in f) or "One(F)"
gap = ("F:=FreeGroup(\"a\",\"b\");; a:=F.1;; b:=F.2;;\nU:=Subgroup(F,[" + ",".join(tog(f) for f in orb)
       + "]);;\nPrint(\"v=" + tog(v[0]) + " a in U: \", a in U, \" b in U: \", b in U, \"\\n\");\nQUIT;\n")
open("surj.g", "w").write(gap)
