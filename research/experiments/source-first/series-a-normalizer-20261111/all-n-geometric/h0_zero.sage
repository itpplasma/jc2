# Is there a solution of (III) with h(0)=0, i.e. U'(0)=K'(0)=-3 ?  (necessary for beta(0)=0)
# Unknowns u2..ud, k2..kd; 2d-1 remaining equations (coefficients of r^2..r^2d); works over GF(p) or QQ.
import sys, time
d = int(sys.argv[1]); p = int(sys.argv[2])
F = QQ if p==0 else GF(p)
names = ['u%d'%i for i in range(2,d+1)] + ['k%d'%i for i in range(2,d+1)]
S = PolynomialRing(F, names, order='degrevlex'); g = S.gens_dict()
T.<r> = PolynomialRing(S)
U = 1 - 3*r + sum(g['u%d'%i]*r^i for i in range(2,d+1))
K = 1 - 3*r + sum(g['k%d'%i]*r^i for i in range(2,d+1))
e = 3*(K^2-K-r) - 2*U*(r*U-r).derivative()
eqs = [c for c in e.coefficients() if c != 0]
I = S.ideal(eqs)
t0=time.time()
G = I.groebner_basis('libsingular:slimgb')
print('d=%d field=%s: %d unknowns, %d equations, GB=%s, unit ideal: %s  (%.1fs)'%(d, 'QQ' if p==0 else 'GF(%d)'%p, len(names), len(eqs), [str(x) for x in G][:2], list(G)==[S(1)], time.time()-t0), flush=True)
