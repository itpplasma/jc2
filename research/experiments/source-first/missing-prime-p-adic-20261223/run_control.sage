# Control: Wright's ring (e = 2), normal form of the packet (fibre degrees (3,2)):
# F_1 = (Z-1), G_0 = Z, deg_b P = 3n+1, deg_b Q = 2n+1.  Expect: no solution over QQ
# (packet, n <= 3) and none over GF(2) (Theorem A).  Contrast primes 3, 5, 7.
import sys, time
sys.path.insert(0, '.')
from wsys import solve_normal_form, decide
Zq = PolynomialRing(QQ, 'Z'); Z = Zq.gen()
for n in [1, 2, 3]:
    for K in [GF(2), GF(3), GF(5), GF(7), QQ]:
        if K == QQ and n > 2: continue
        t0 = time.time()
        res = solve_normal_form(2, K, 1, 0, Z - 1, Z, 3, 2, 3*n + 1, 2*n + 1)
        unit, dim, gb = decide(res, K)
        print('e=2 n=%d K=%s kappa=%s params=%d constraints=%d  unit ideal: %s  dim: %s  (%.1fs)' %
              (n, K, res['kappa'], res['nparams'], len(res['cons']), unit, dim, time.time() - t0))
        sys.stdout.flush()
