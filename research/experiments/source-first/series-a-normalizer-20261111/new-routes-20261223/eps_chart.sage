# Keller solutions of the kappa family K^2 - K - r = kappa U (rU - r)' in the chart where the
# Keller normalization U'(0) = K'(0) = c is scaled to 1: rho = c r, eps = 1/c = 1 - 2 kappa,
#   (*)  2(Kt^2 - Kt) - 2 eps rho = (1 - eps) Ut ((rho Ut)' - 1),  Ut = 1 + rho + ..., Kt = 1 + rho + ...
# kappa = 2/3 is eps = -1/3; kappa = 1/2 is eps = 0, where (*) becomes the scale-free equation
#   (A0) 2(K^2 - K) = U ((rU)' - 1).
# Part 1: all solutions of (A0) with U'(0) = 1, deg <= d (exact Groebner basis over QQ).
# Part 2: eliminant in eps of (*) for deg <= d, its factorization, and the multiplicity of eps = 0.
import sys, time
dmax = int(sys.argv[1])
def system(d, with_eps):
    names = ['u%d' % j for j in range(2, d+1)] + ['k%d' % j for j in range(2, d+1)] + (['e'] if with_eps else [])
    R = PolynomialRing(QQ, names, order='lex' if with_eps else 'degrevlex'); g = R.gens()
    us = [R(1)] + list(g[0:d-1]); ks = [R(1)] + list(g[d-1:2*d-2])
    e = g[-1] if with_eps else R(0)
    S = PolynomialRing(R, 'r'); r = S.gen()
    U = 1 + sum(us[j-1]*r**j for j in range(1, d+1)); K = 1 + sum(ks[j-1]*r**j for j in range(1, d+1))
    E = 2*(K**2 - K) - 2*e*r - (1 - e)*U*((r*U).derivative() - 1)
    return R, R.ideal([E[m] for m in range(1, 2*d+1) if E[m] != 0])
for d in range(2, dmax+1):
    t0 = time.time()
    R, I = system(d, False)
    print('d=%d (A0), U\'(0)=1, deg<=d: dim %d, degree %s, radical points %s  (%.1fs)' % (d, I.dimension(), I.vector_space_dimension() if I.dimension()==0 else '-', I.radical().variety() if I.dimension()==0 else '-', time.time()-t0))
    sys.stdout.flush()
for d in range(2, dmax+1):
    t0 = time.time()
    R, I = system(d, True)
    if I.dimension() != 0:
        print('d=%d (*): dimension %d' % (d, I.dimension())); continue
    e = R('e'); el = I.elimination_ideal([v for v in R.gens() if v != e]).gens()[0]
    f = PolynomialRing(QQ, 'eps')(el.univariate_polynomial())
    fac = f.factor()
    print('d=%d (*): vector-space degree %d; eliminant in eps of degree %d; multiplicity of eps=0: %d; factors (degree^mult): %s  (%.1fs)' % (
        d, I.vector_space_dimension(), f.degree(), f.valuation(), [(q.degree(), m) for q, m in fac], time.time()-t0))
    roots = sorted(f.roots(CC, multiplicities=False), key=lambda z: z.real())
    print('   eps roots: %s' % ', '.join('%.5f%+.5fi' % (z.real(), z.imag()) for z in roots))
    print('   max |eps - 1/2| = %.5f, min Re eps = %.5f, eps = -1/3 a root: %s' % (max(abs(z - 0.5) for z in roots), min(z.real() for z in roots), f(-1/3) == 0))
    sys.stdout.flush()
