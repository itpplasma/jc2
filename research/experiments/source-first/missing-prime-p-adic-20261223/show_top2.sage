# Explicit top components and constraints for the types with a short top-local contradiction.
import sys
sys.path.insert(0, '.')
from wsys import solve_normal_form
Zq = PolynomialRing(QQ, 'Z'); Z = Zq.gen()
cases = [('T2b', 3, 3, 1, (Z-1)**3*Z, -(Z-1), 15, 4, GF(3), 6),
         ('T2b', 3, 3, 1, (Z-1)**3*Z, -(Z-1), 15, 4, QQ, 6),
         ('U81b', 4, 8, 1, (Z-1)**8*Z, -(Z-1), 44, 5, GF(2), 4),
         ('U81b', 4, 8, 1, (Z-1)**8*Z, -(Z-1), 44, 5, QQ, 4)]
for (name, e, M, N, FM, GN, mP, mQ, K, Kst) in cases:
    res = solve_normal_form(e, K, M, N, FM, GN, mP, mQ, 400, 400, nsteps=Kst)
    print('=== %s e=%d (M,N)=(%d,%d) K=%s top %d weights, kappa=%s' % (name, e, M, N, K, Kst, res['kappa']))
    for m in sorted(res['F'], reverse=True):
        print('  F_%d =' % m, res['F'][m])
    for n in sorted(res['G'], reverse=True):
        print('  G_%d =' % n, res['G'][n])
    print('  constraints:', res['cons'])
