# Scale-free equation (A0) 2(K^2 - K) = U((rU)' - 1), U(0) = K(0) = 1, normalised U'(0) = 1, deg <= d:
# is U = K = 1 + r the only solution?  Test: the radical of the ideal equals the ideal of that point.
import sys, time
for d in range(2, int(sys.argv[1]) + 1):
    t0 = time.time()
    names = ['u%d' % j for j in range(2, d+1)] + ['k%d' % j for j in range(2, d+1)]
    R = PolynomialRing(QQ, names, order='degrevlex'); g = R.gens()
    S = PolynomialRing(R, 'r'); r = S.gen()
    U = 1 + r + sum(g[j-2]*r**j for j in range(2, d+1)); K = 1 + r + sum(g[d-1+j-2]*r**j for j in range(2, d+1))
    E = 2*(K**2 - K) - U*((r*U).derivative() - 1)
    I = R.ideal([E[m] for m in range(1, 2*d+1) if E[m] != 0])
    J = I.radical()
    print('d=%d: dim %d, length %d, radical = ideal of U=K=1+r: %s  (%.1fs)' % (d, I.dimension(), I.vector_space_dimension(), J == R.ideal(list(g)), time.time()-t0))
    sys.stdout.flush()
