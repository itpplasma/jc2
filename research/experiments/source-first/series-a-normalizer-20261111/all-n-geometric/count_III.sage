# Count solutions of (III) of exact degree d over a prime field (vector space dimension of the saturated ideal).
import sys, time
d = int(sys.argv[1]); p = int(sys.argv[2])
F = GF(p)
names = ['u%d'%i for i in range(1,d+1)] + ['k%d'%i for i in range(1,d+1)]
S = PolynomialRing(F, names, order='degrevlex'); g = S.gens_dict()
T.<r> = PolynomialRing(S)
U = 1 + sum(g['u%d'%i]*r^i for i in range(1,d+1))
K = 1 + sum(g['k%d'%i]*r^i for i in range(1,d+1))
e = 3*(K^2-K-r) - 2*U*(r*U-r).derivative()
I = S.ideal(e.coefficients())
t0=time.time()
tot = I.vector_space_dimension()
# exact degree: add inverse of u_d
S2 = PolynomialRing(F, names+['z'], order='degrevlex')
I2 = S2.ideal([S2(str(f)) for f in e.coefficients()] + [S2('z')*S2('u%d'%d) - 1])
ex = I2.vector_space_dimension()
# solutions with h(0)=0 (u1 = k1) and exact degree
I3 = I2 + S2.ideal([S2('u1')-S2('k1')])
print('d=%d p=%d total=%d exact-degree=%d with h(0)=0: %s  (%.1fs)'%(d,p,tot,ex, I3.vector_space_dimension() if I3.dimension()==0 else ('dim %d'%I3.dimension()), time.time()-t0))
