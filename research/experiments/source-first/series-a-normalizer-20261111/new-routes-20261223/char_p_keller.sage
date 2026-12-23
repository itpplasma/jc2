# Keller solutions of (III) in positive characteristic.
# (III) 3(K^2-K-r) = 2U(rU-r)',  U(0)=K(0)=1,  deg U = deg K = d,  Keller: U'(0) = K'(0) = -3.
# For each prime p and degree d: Groebner basis over GF(p) of the coefficient equations of (III)
# with u1 = k1 = -3 and t*u_d = 1 (exact degree d); prints the dimension and degree of the ideal.
# A nonempty variety means Conjecture C fails in characteristic p at degree d.
# usage: sage char_p_keller.sage dmax pmax
import sys, time
dmax = int(sys.argv[1]); pmax = int(sys.argv[2])

def keller_ideal(d, F):
    names = ['u%d' % j for j in range(2, d+1)] + ['k%d' % j for j in range(2, d+1)] + ['t']
    R = PolynomialRing(F, names, order='degrevlex')
    g = R.gens()
    us = [F(-3)] + list(g[0:d-1]); ks = [F(-3)] + list(g[d-1:2*d-2]); t = g[-1]
    S = PolynomialRing(R, 'r'); r = S.gen()
    U = 1 + sum(us[j-1]*r**j for j in range(1, d+1)); K = 1 + sum(ks[j-1]*r**j for j in range(1, d+1))
    E = 3*(K**2 - K - r) - 2*U*(r*U - r).derivative()
    eqs = [E[m] for m in range(1, 2*d+1)] + [t*us[d-1] - 1]
    return R.ideal([e for e in eqs if e != 0])

for d in range(2, dmax+1):
    hits = []
    t0 = time.time()
    for p in prime_range(5, pmax+1):
        I = keller_ideal(d, GF(p))
        if I.dimension() >= 0:
            hits.append((p, I.dimension(), I.vector_space_dimension() if I.dimension() == 0 else None))
    print('d=%d: primes 5 <= p <= %d with a Keller solution of exact degree d over GF(p)-bar (p, dim, degree): %s  (%.1fs)' % (d, pmax, hits, time.time()-t0))
    sys.stdout.flush()
