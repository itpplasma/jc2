# One depth of the top-local test (elimination + msolve).  usage: sage deep1.sage name e M N FM GN mP mQ p K limit
import sys, time
sys.path.insert(0, '.')
from wsys import solve_normal_form, decide_msolve
Zq = PolynomialRing(QQ, 'Z'); Z = Zq.gen()
name = sys.argv[1]; e, M, N = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
FM = Zq(sage_eval(sys.argv[5], locals={'Z': Z})); GN = Zq(sage_eval(sys.argv[6], locals={'Z': Z}))
mP, mQ, p, Kst, limit = [int(a) for a in sys.argv[7:12]]
t0 = time.time()
res = solve_normal_form(e, GF(p), M, N, FM, GN, mP, mQ, 400, 400, nsteps=Kst)
u = decide_msolve(res, p, path='/tmp/deep_%s_%d_%d' % (name, p, Kst), threads=6, timeout=limit)
print('%s e=%d p=%d K=%d: params %d constraints %d unit ideal: %s (%.1fs)' % (name, e, p, Kst, res['nparams'], len(res['cons']), u, time.time() - t0))
