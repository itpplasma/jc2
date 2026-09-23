# Independent oracle: G = pi_1(C^2 minus Gamma) by Sage ZvK on the implicit equation (generic shear),
# plus number of epimorphisms onto S_3 (nonabelian certificate) via libgap.
import sys
from sage.schemes.curves.zariski_vankampen import fundamental_group
d = int(sys.argv[1]); kind = sys.argv[2]
R.<t,X,Y> = QQ[]
if kind == 'P':   a = QQ(sys.argv[3]); b = QQ(sys.argv[4]); pt = t^d*(t+a); qt = t^(d+1)*(t+b)
elif kind == 'Q': pt = t^(d+1); qt = t^d*(t^2+1)
elif kind == 'T': pt = t^(d+1); qt = t^(d+2)          # control (i): a=b=0 torus-knot curve
F = (X - pt).resultant(Y - qt, t)
S.<x,y> = QQ[]
C = S(F.subs({X:x, Y:y})).subs({x: x + QQ(2)/7*y})
G = fundamental_group(C, simplified=True)
nq = [len(libgap(G).GQuotients(H)) for H in [libgap.SymmetricGroup(3), libgap.SymmetricGroup(4), libgap.SymmetricGroup(5)]]
print(kind, d, sys.argv[3:], 'ngens', G.ngens(), 'abinv', G.abelian_invariants(), '#epi->S3,S4,S5', nq)
print('rels', [str(r) for r in G.relations()])
