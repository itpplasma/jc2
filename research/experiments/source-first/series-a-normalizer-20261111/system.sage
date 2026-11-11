# Reduced system for series A:  find U,V,beta in C[r], beta(0)=0, with
#  (I)  U*V = 1 - beta^2 - r*beta^4
#  (II) 2 r U' - U + 3 r V + 6 r beta^2 + 1 = 0
# deg beta = n, deg U = 2n+1, deg V = 2n  (forced).   R = 2n+1.
import sys, time
n = int(sys.argv[1])
names = ['be%d'%i for i in range(1,n+1)] + ['u%d'%i for i in range(0,2*n+2)] + ['v%d'%i for i in range(0,2*n+1)]
S = PolynomialRing(QQ, names, order='degrevlex'); g = S.gens_dict()
T.<r> = PolynomialRing(S)
be = sum(g['be%d'%i]*r^i for i in range(1,n+1))
U = sum(g['u%d'%i]*r^i for i in range(0,2*n+2))
V = sum(g['v%d'%i]*r^i for i in range(0,2*n+1))
e1 = U*V - (1 - be^2 - r*be^4)
e2 = 2*r*U.derivative() - U + 3*r*V + 6*r*be^2 + 1
eqs = e1.coefficients() + e2.coefficients()
I = S.ideal(eqs)
t0=time.time()
G = I.groebner_basis('libsingular:slimgb')
print('n=%d (R=%d): unknowns=%d equations=%d  GB size=%d  inconsistent=%s  time=%.1fs'%(n,2*n+1,len(names),len(eqs),len(G),1 in I,time.time()-t0))
if not (1 in I):
    print(' dimension', I.dimension()); 
    for p in G[:30]: print('  ',p)
