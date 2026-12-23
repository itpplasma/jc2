# Top-local test over QQ (Singular) at the depths where the p | e case became a unit ideal.
# usage: sage toplocal_qq.sage name e M N FM GN mP mQ K1,K2,...
import sys, time
sys.path.insert(0, '.')
from wsys import solve_normal_form, decide
Zq = PolynomialRing(QQ, 'Z'); Z = Zq.gen()
name = sys.argv[1]
e, M, N = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
FMs, GNs = sys.argv[5], sys.argv[6]
FM = Zq(sage_eval(FMs, locals={'Z': Z})); GN = Zq(sage_eval(GNs, locals={'Z': Z}))
mP, mQ = int(sys.argv[7]), int(sys.argv[8])
for Kst in [int(k) for k in sys.argv[9].split(',')]:
    t0 = time.time()
    res = solve_normal_form(e, QQ, M, N, FM, GN, mP, mQ, 400, 400, nsteps=Kst)
    unit, dim, gb = decide(res, QQ)
    print('%-6s e=%d (M,N)=(%d,%d) QQ top %d weights: kappa=%s params=%d constraints=%d unit ideal: %s dim: %s (%.1fs)' % (
        name, e, M, N, Kst, res['kappa'], res['nparams'], len(res['cons']), unit, dim, time.time() - t0))
    sys.stdout.flush()
