import sys, time
from sage.schemes.curves.zariski_vankampen import fundamental_group

d = Integer(sys.argv[1])
a = QQ(sys.argv[2])
b = QQ(sys.argv[3])
shift = sys.argv[4] if len(sys.argv) > 4 else "none"  # "none" or "shift" (x -> x+c*y coord change)

R = PolynomialRing(QQ, ['t','x','y'])
t, x, y = R.gens()
f1 = (t**d*(t+a)) - x
f2 = (t**(d+1)*(t+b)) - y
Fxy = f1.resultant(f2, t)
PR = PolynomialRing(QQ, ['xx','yy'])
xx, yy = PR.gens()
Fxy2 = PR(Fxy.subs({x:xx, y:yy}))

if shift == "shift":
    c = QQ(2)
    Fxy2 = Fxy2.subs({xx: xx + c*yy})

print('degree:', Fxy2.total_degree())
t0 = time.time()
G = fundamental_group(Fxy2)
elapsed = time.time()-t0
print('ZvK time:', elapsed)
print('gens:', G.gens())
print('ngens:', G.ngens(), 'nrels:', len(G.relations()))
Gab = G.abelian_invariants()
print('abelianization invariants:', Gab)
outname = 'fg_d%d_%s.sobj' % (d, shift)
save(G, outname)
print('saved', outname)
