# Timing probe: G_D and the arrangement at ee=5 after a linear shear (x,y)->(x+c*y,y) (topology unchanged).
import sys, time
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
w1 = QQ(sys.argv[1]); w2 = QQ(sys.argv[2]); c = QQ(sys.argv[3])
R.<x,y> = QQ[]; S.<t,X,Y> = QQ[]
FC = y^2 - x^3
FD = R(S(t^4 + w1 - X).resultant(S(2*t^6 + t^5 + w2 - Y), t).subs(X=x, Y=y))
sh = lambda F: F.subs(x=x + c*y)
t0 = time.time()
G, dic = fundamental_group_arrangement([sh(FC), sh(FD)], projective=False)
print('time %.1f ngens %d nrels %d' % (time.time()-t0, len(G.gens()), len(G.relations())))
print('meridians C:', dic[0], ' D:', dic[1]); print('relations:', G.relations())
save((G, dic), 'g5_%s_%s_%s' % (sys.argv[1].replace('/','o'), sys.argv[2].replace('/','o'), sys.argv[3].replace('/','o')))
