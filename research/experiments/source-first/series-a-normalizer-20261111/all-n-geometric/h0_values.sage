# Values of h(0) = u1-k1 over all exact-degree-d solutions of (III) (numerically, from the elimination polynomial).
import sys, time
d = int(sys.argv[1])
names = ['u%d'%i for i in range(1,d+1)] + ['k%d'%i for i in range(1,d+1)]
S = PolynomialRing(QQ, names+['z','t'], order='degrevlex'); g = S.gens_dict()
T.<r> = PolynomialRing(S)
U = 1 + sum(g['u%d'%i]*r^i for i in range(1,d+1))
K = 1 + sum(g['k%d'%i]*r^i for i in range(1,d+1))
e = 3*(K^2-K-r) - 2*U*(r*U-r).derivative()
I = S.ideal(e.coefficients() + [g['z']*g['u%d'%d]-1, g['t']-(g['u1']-g['k1'])])
t0=time.time()
el = I.elimination_ideal([g[n] for n in names+['z']])
R1.<t> = PolynomialRing(QQ)
f = R1(str(el.gens()[0]))
print('d=%d deg=%d time=%.1f'%(d, f.degree(), time.time()-t0))
print(' factorization degrees:', [(q.degree(),m) for q,m in f.factor()])
print(' f(0) =', f(0), ' factored:', factor(f(0).numerator()), '/', factor(f(0).denominator()))
print(' lead =', factor(f.leading_coefficient().numerator()))
for z,m in sorted(f.roots(ComplexField(60)), key=lambda x:(x[0].real(),x[0].imag())):
    print('  ', ComplexField(40)(z), m)
