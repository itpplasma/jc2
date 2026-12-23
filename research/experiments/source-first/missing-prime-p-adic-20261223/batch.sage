# Batch of normal-form systems: elimination recursion, then a unit-ideal test with msolve
# (prime fields) or Singular (QQ).  Each case has a wall-clock limit.
# usage: sage batch.sage CASEFILE LOGFILE limit
import sys, time
sys.path.insert(0, '.')
from wsys import solve_normal_form, decide, decide_msolve
Zq = PolynomialRing(QQ, 'Z'); Z = Zq.gen()
casefile, logfile, limit = sys.argv[1], sys.argv[2], int(sys.argv[3])
log = open(logfile, 'a')
for line in open(casefile):
    line = line.strip()
    if not line or line.startswith('#'): continue
    name, e, M, N, FMs, GNs, mP, mQ, DP, DQ, p = line.split()
    e, M, N, mP, mQ, DP, DQ, p = map(int, (e, M, N, mP, mQ, DP, DQ, p))
    FM = Zq(sage_eval(FMs, locals={'Z': Z})); GN = Zq(sage_eval(GNs, locals={'Z': Z}))
    K = QQ if p == 0 else GF(p)
    t0 = time.time()
    alarm(limit)
    try:
        res = solve_normal_form(e, K, M, N, FM, GN, mP, mQ, DP, DQ)
        if res['status'] != 'ok':
            msg = 'top not proportional'
        else:
            if p > 0:
                cancel_alarm()
                u = decide_msolve(res, p, path='/tmp/batch_%s_%d' % (name, p), timeout=limit)
            else:
                u, d, gb = decide(res, K)
                cancel_alarm()
            msg = 'kappa=%s params=%d constraints=%d  unit ideal (no solution): %s' % (
                res['kappa'], res['nparams'], len(res['cons']), u)
    except AlarmInterrupt:
        msg = 'TIMEOUT %d s' % limit
    cancel_alarm()
    out = '%-6s e=%d (M,N)=(%d,%d) F_M=%s G_N=%s (mP,mQ)=(%d,%d) (DP,DQ)=(%d,%d) p=%d: %s (%.1fs)' % (
        name, e, M, N, FMs, GNs, mP, mQ, DP, DQ, p, msg, time.time() - t0)
    print(out); sys.stdout.flush(); log.write(out + '\n'); log.flush()
