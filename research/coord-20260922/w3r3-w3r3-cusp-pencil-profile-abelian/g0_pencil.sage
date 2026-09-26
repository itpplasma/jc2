# Oracle: G0 = pi_1(C^2_{lam,x} minus (E u Gamma~)) = pi_1(C^2 minus (Gamma u {x=0}))  via Sage ZvK,
# and G = pi_1(C^2 minus Gamma) via ZvK on the implicit equation of Gamma (independent route).
import sys, time
from sage.schemes.curves.zariski_vankampen import fundamental_group
d = int(sys.argv[1]); a = QQ(sys.argv[2]); b = QQ(sys.argv[3]); which = sys.argv[4]
R.<t,L,X,Y> = QQ[]
if which == 'G0':
    F = (X - t^d*(t+a)).resultant(t^2+(b-L)*t - L*a, t)
    PR.<l,x> = QQ[]
    F = PR(F.subs({L:l, X:x}))
    F = F.factor(); print('factors', [(f.degree(x), f.degree(l), e) for f,e in F])
    C = x*prod(f for f,e in F)
    G = fundamental_group(C.polynomial(x).change_ring(PR.base_ring()['l']).base_change if False else C, simplified=True)
else:
    F = (X - t^d*(t+a)).resultant(Y - t^(d+1)*(t+b), t)
    PR.<x,y> = QQ[]
    C = PR(F.subs({X:x, Y:y}))
    C = C.subs({x: x + QQ(1)/3*y})   # generic linear shift
    G = fundamental_group(C, simplified=True)
print(which, 'd=',d,'a=',a,'b=',b,'ngens', G.ngens(), 'abinv', G.abelian_invariants())
print('rels', [str(r) for r in G.relations()][:12])
