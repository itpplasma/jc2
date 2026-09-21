#!/usr/bin/env sage
# Driver: sage run_cert.sage <case> [lam] [PREC]   (cases below; vertices exact in Q(sqrt3))
import sys, time
load('si_pl_certificate.sage')
from sage.all import *
case = sys.argv[1]
lam = QQ(sys.argv[2]) if len(sys.argv) > 2 else QQ(3)
q = q_lam(lam)
K = QuadraticField(3, 's3'); s3 = K.gen()
Zc = CDF(-0.5, 0.8660254037844386)
C1 = (QQ(3)/2, -3*s3/2); C2 = (QQ(3)/2, 3*s3/2); C0 = (QQ(-3), QQ(0))
TC = {0: CDF(-1), 1: -Zc, 2: -Zc**2}
def conj(path): return [(a, -b) for a, b in path]
F1_P1 = [C1, (QQ(3)/2, QQ(-7)/2), (QQ(3), QQ(-5)), (QQ(5), QQ(-5)), (QQ(5), QQ(-3)), (QQ(4), QQ(-2)),
         (QQ(5)/2, QQ(-3)/2), (QQ(3)/2, QQ(-7)/5), (QQ(3)/5, QQ(-2)), (QQ(0), QQ(-2)), (QQ(0), QQ(0))]
F1_P2 = [C1, (QQ(3)/2, QQ(-7)/2), (QQ(3), QQ(-5)), (QQ(5), QQ(-5)), (QQ(5), QQ(-3)), (QQ(4), QQ(-2)),
         (QQ(5)/2, QQ(-3)/2), (QQ(0), QQ(-3)/2), (QQ(0), QQ(0))]
cases = {
 'cusp_real': (0, [C0, (QQ(0), QQ(0))]),
 'cusp_through_node': (0, [C0, (QQ(-5), QQ(0))]),          # passes the real node value -4.2799 (expected FAIL)
 'ray1': (1, [C1, (QQ(0), QQ(0))]),
 'ray2': (2, [C2, (QQ(0), QQ(0))]),
 'fold1_P1': (1, F1_P1), 'fold2_P1': (2, conj(F1_P1)),
 'fold1_P2': (1, F1_P2), 'fold2_P2': (2, conj(F1_P2)),
}
j, path = cases[case]
print(f"case {case}: lam={lam} PREC={PREC} critical index {j}, vertices {path}")
t0 = time.time()
state, C = certify_path(q, path, TC[j], verbose=True)
print(f"boxes {C.nboxes}, max depth {C.maxdepth}, kinds {C.kinds}, time {time.time()-t0:.1f}s")
if state is None:
    print("RESULT: FAIL ->", C.log[-1])
else:
    RHO = RIF(4) ** (RIF(1)/3); ZI = CIF(RIF(-1)/2, RIF(3).sqrt()/2)
    exp = {0: [CIF(0), CIF(-RHO)], 1: [CIF(0), -RHO*ZI], 2: [CIF(0), -RHO*ZI**2]}[j]
    hits = final_pair_check(state, exp)
    print("final pair disks contain expected roots (t=0, t=-rho zeta^j):", hits, " pair", state['pair'])
    print("RESULT: PASS" if all(len(h) == 1 for h in hits) and hits[0] != hits[1] else "RESULT: PASS-but-final-pair-mismatch")
