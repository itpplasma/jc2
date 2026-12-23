# Print the first constraints of the top-down recursion (b-degree bounds 400) and the
# parametrized top components, for e=2 mod 2 and e=3 type T1 mod 3 and over QQ.
import sys
sys.path.insert(0, '.')
from wsys import solve_normal_form
Zq = PolynomialRing(QQ, 'Z'); Z = Zq.gen()
for (e, M, N, FM, GN, mP, mQ, K, Kst) in [(2, 1, 0, Z-1, Z, 3, 2, GF(2), 4), (2, 1, 0, Z-1, Z, 3, 2, QQ, 4),
                                           (3, 4, 0, (Z-1)**4, Z, 16, 3, GF(3), 7), (3, 4, 0, (Z-1)**4, Z, 16, 3, QQ, 7)]:
    res = solve_normal_form(e, K, M, N, FM, GN, mP, mQ, 400, 400, nsteps=Kst)
    print('=== e=%d (M,N)=(%d,%d) K=%s top %d weights, kappa=%s' % (e, M, N, K, Kst, res['kappa']))
    for m in sorted(res['F'], reverse=True):
        print('  F_%d =' % m, res['F'][m])
    for n in sorted(res['G'], reverse=True):
        print('  G_%d =' % n, res['G'][n])
    print('  constraints:', res['cons'])
