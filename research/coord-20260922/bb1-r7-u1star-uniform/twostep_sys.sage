# Two-step class g = x - B(y' - A(x)), deg A = 3, deg B = m.  Root pattern on L:
# psi(u) = u + A(B(u)) = (u - al) * S(u)^2, S monic deg N = (3m-1)/2.
# Normalization (affine symmetries in x and u): A = x^3 + a1 x + a0, B monic, no u^(m-1) term.
import sys
m = int(sys.argv[1]); p = int(sys.argv[2]) if len(sys.argv) > 2 else 0
N = (3*m - 1)//2
K = QQ if p == 0 else GF(p)
names = ['a1','a0'] + ['b%d' % i for i in range(m-1)] + ['al'] + ['s%d' % i for i in range(N)]
R = PolynomialRing(K, names, order='degrevlex'); v = R.gens()
a1, a0 = v[0], v[1]; bs = v[2:m+1]; al = v[m+1]; ss = v[m+2:]
Ru.<u> = PolynomialRing(R)
B = u^m + sum(bs[i]*u^i for i in range(m-1))
A = lambda X: X^3 + a1*X + a0
S = u^N + sum(ss[i]*u^i for i in range(N))
F = u + A(B) - (u - al)*S^2
eqs = F.coefficients()
I = R.ideal(eqs)
t0 = walltime()
G = I.groebner_basis(algorithm='singular:std' if p else 'singular:std')
print("m", m, "p", p, "N", N, "unknowns", len(v), "eqs", len(eqs))
print("GB size", len(G), "is unit:", G == [1] or list(G) == [R(1)], "time %.1f" % walltime(t0))
if list(G) != [R(1)]:
    print("dim", I.dimension())
    if I.dimension() == 0:
        print("vdim", I.vector_space_dimension())
