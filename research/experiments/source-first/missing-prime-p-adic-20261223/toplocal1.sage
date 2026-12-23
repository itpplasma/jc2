# Top-local test for one normal form (one process per case; msolve over GF(p)).
# Constraints of the K highest weights only, b-degree bounds 400 (no basis used there is
# truncated).  A unit ideal at some K excludes the normal form mod p for all b-degrees.
# usage: sage toplocal1.sage name e M N FM GN mP mQ p Kmax step limit_per_K
import sys, time
sys.path.insert(0, '.')
from wsys import solve_normal_form, decide_msolve
Zq = PolynomialRing(QQ, 'Z'); Z = Zq.gen()
name = sys.argv[1]
e, M, N = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
FMs, GNs = sys.argv[5], sys.argv[6]
FM = Zq(sage_eval(FMs, locals={'Z': Z})); GN = Zq(sage_eval(GNs, locals={'Z': Z}))
mP, mQ, p, Kmax, step, limit = [int(a) for a in sys.argv[7:13]]
K = GF(p)
Ks = list(range(1, min(12, Kmax) + 1)) + list(range(12 + step, Kmax + 1, step))
last = None; verdict = None
for Kst in Ks:
    t0 = time.time()
    res = solve_normal_form(e, K, M, N, FM, GN, mP, mQ, 400, 400, nsteps=Kst)
    if res['status'] != 'ok':
        verdict = 'top not proportional'; break
    u = decide_msolve(res, p, path='/tmp/tl_%s_%d_%d' % (name, p, Kst), timeout=limit)
    if u is None:
        verdict = 'msolve timeout at K=%d; consistent up to K=%s' % (Kst, last); break
    if u:
        verdict = 'UNIT IDEAL at K=%d (params %d, constraints %d)' % (Kst, res['nparams'], len(res['cons'])); break
    last = Kst
    lastinfo = (res['nparams'], len(res['cons']))
    print('   %s p=%d: K=%d not unit (params %d, constraints %d, %.1fs)' % (name, p, Kst, lastinfo[0], lastinfo[1], time.time() - t0))
    sys.stdout.flush()
if verdict is None:
    verdict = 'consistent (not unit) up to K=%d (params %d, constraints %d)' % (last, lastinfo[0], lastinfo[1])
print('%-6s e=%d (M,N)=(%d,%d) F_M=%s G_N=%s (mP,mQ)=(%d,%d) p=%d kappa=%s: %s' % (
    name, e, M, N, FMs, GNs, mP, mQ, p, res['kappa'], verdict))
