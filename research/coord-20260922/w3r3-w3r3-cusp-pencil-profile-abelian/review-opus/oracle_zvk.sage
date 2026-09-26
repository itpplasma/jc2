# Reviewer oracle 3 (consistency only): ZvK for P_{2,1}, d=4, in the vertical projection
# (fibre coordinate y = q, base x = p; the curve is monic of degree d+1 in y).
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group
d = int(sys.argv[1]); a = QQ(sys.argv[2]); b = QQ(sys.argv[3])
R.<t,X,Y> = QQ[]
F = (X - t^d*(t+a)).resultant(Y - t^(d+1)*(t+b), t)
S.<x,y> = QQ[]
C = S(F.subs({X:x, Y:y}))
print('deg_y', C.degree(y), 'lc_y', C.coefficient({y: C.degree(y)}))
G = fundamental_group(C, simplified=True)
print('P d=%d a=%s b=%s ngens' % (d, a, b), G.ngens(), 'abinv', G.abelian_invariants(), 'rels', [str(r) for r in G.relations()][:6])
# Coset enumeration: if <g_i> has index 1 for one generator, G is cyclic, hence Z (H_1 = Z).
Gg = libgap(G)
for i in range(G.ngens()):
    H = Gg.Subgroup([Gg.GeneratorsOfGroup()[i]])
    try:
        print('index of <gen %d>:' % i, libgap.eval('function(G,H) return IndexCosetTab(CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(G), RelatorsOfFpGroup(G), List(GeneratorsOfGroup(H), UnderlyingElement) : max := 400000)); end')(Gg, H))
    except Exception as e:
        print('index of <gen %d>: enumeration exceeded cap' % i)
