# Real points in fibres of the Wronski map Gr(2, d+1) -> P^(2d-2) (control for real_count.py):
# 2-planes <y, yt> (y monic of degree d-1, yt of degree <= d with zero x^(d-1) coefficient) with y yt' - y' yt = T,
# for random real T of degree 2d-2 whose zeros are all non-real; prints the number of planes and of real planes.
# usage: python3 wronski_real.py d seed ntrials [galois]   (galois: also the Galois group of the first fibre, via
#   Frobenius cycle types of the eliminant of a_0, with the criteria of galois.py)
import sys, random
from sage.all import QQ, PolynomialRing, CC
d = int(sys.argv[1]); random.seed(int(sys.argv[2]))
n = d - 1
names = ['a%d' % i for i in range(n)] + ['b%d' % i for i in range(d + 1) if i != d - 1]
S = PolynomialRing(QQ, names); G = S.gens()
A = G[:n]; B = list(G[n:])
Rx = PolynomialRing(S, 'x'); x = Rx.gen()
for trial in range(int(sys.argv[3])):
    T = Rx(1)
    for k in range(d - 1):
        a = QQ(random.randint(-9, 9)) / 3; b = QQ(random.randint(1, 9)) / 3
        T *= (x - a) ** 2 + b ** 2
    y = x ** n + sum(A[i] * x ** i for i in range(n))
    bl = B[:d - 1] + [0] + B[d - 1:]
    yt = sum(bl[i] * x ** i for i in range(d + 1))
    E = y * yt.derivative() - y.derivative() * yt - T * QQ(1)
    I = S.ideal(E.list())
    V = I.variety(CC)
    nreal = sum(1 for p in V if all(abs(p[g].imag()) < 1e-10 for g in G))
    print('d=%d seed %s trial %d: %d planes (ideal dim %d), %d real' % (d, sys.argv[2], trial, len(V), I.dimension(), nreal), flush=True)

# Galois group of one fibre (first trial of the given seed): eliminant of a_0 and Frobenius cycle types
if len(sys.argv) > 4:
    from collections import Counter
    from sage.all import GF, Primes, is_prime
    random.seed(int(sys.argv[2]))
    T = Rx(1)
    for k in range(d - 1):
        a = QQ(random.randint(-9, 9)) / 3; b = QQ(random.randint(1, 9)) / 3
        T *= (x - a) ** 2 + b ** 2
    y = x ** n + sum(A[i] * x ** i for i in range(n))
    bl = B[:d - 1] + [0] + B[d - 1:]
    yt = sum(bl[i] * x ** i for i in range(d + 1))
    I = S.ideal((y * yt.derivative() - y.derivative() * yt - T).list())
    E = I.elimination_ideal([g for g in G if g != A[0]]).gens()[0]
    P1 = PolynomialRing(QQ, 'X'); f = P1(E.univariate_polynomial())
    m = f.degree(); types = Counter()
    for p in Primes():
        if len(types) and sum(types.values()) >= 300: break
        if p < 5 or f.discriminant() % p == 0 or f.leading_coefficient() % p == 0 or any(c.denominator() % p == 0 for c in f.list()): continue
        types[tuple(sorted((g.degree() for g, e in PolynomialRing(GF(p), 'X')(f).factor()), reverse=True))] += 1
    J = [t for t in types if any(is_prime(q) and 2 * q > m and q <= m - 3 and t.count(q) == 1 and all(c % q for c in t if c != q) for q in t)]
    O = [t for t in types if sum(1 for c in t if c % 2 == 0) % 2 == 1]
    print('Galois test of the fibre, d=%d: eliminant of a_0 of degree %d, irreducible %s; m-cycle %s; Jordan type %s; odd type %s' % (
        d, m, f.is_irreducible(), (m,) in types, J[:1], O[:1]))
