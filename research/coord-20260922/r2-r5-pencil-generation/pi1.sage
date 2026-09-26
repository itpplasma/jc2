from sage.schemes.curves.zariski_vankampen import fundamental_group
import sys
R.<x,y> = QQ[]
T.<tt,X,Y> = QQ[]
def fpoly(p,q):
    f = (p-X).resultant(q-Y, tt)
    return R(f.subs({X:x,Y:y}))
name = sys.argv[1]; chg = int(sys.argv[2])
q = {'B4': tt^4-2*tt^2, 'VT': 3*tt^4-17/3*tt^3+3*tt^2-tt}[name]
f = fpoly(tt^3-3*tt, q)
for c in [5, -7/3]:
    print('genus of f=c:', Curve(f-c).genus())
if chg:
    f = f.subs({x: x+2*y, y: y-3*x})   # random invertible linear change (det 7)
G = fundamental_group(f, projective=False)
G = G.simplified()
print(name, 'chg', chg, 'ngens', G.ngens(), 'nrels', len(G.relations()))
print('abelian invariants', G.abelian_invariants())
Gg = G.gap()
print('LowIndex counts idx<=5:', [len(libgap.LowIndexSubgroupsFpGroup(Gg, k)) for k in [1..5]])
print('rels', [str(r) for r in G.relations()][:6])
