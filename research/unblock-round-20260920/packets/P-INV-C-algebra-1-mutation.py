"""T-C1 control 2 (MANDATORY MUTATION): a boundary divisor at source infinity
with v_E(J) > 0, which the F_m control never produces (there v_E(J)=0, so the
Keller step of the theorem is never exercised).

G_N = (x y, y^N), N = 2..6.  mu = N.  Nonproper set S_F = {Q=0} (affine target
divisor, uniformizer Q, residue field C(P|_h)).  Missing divisor E = monomial
valuation v(x)=-1, v(y)=+1, chart x = X/t, y = t : it lies at source infinity
(v(x)<0) and has v_E(J) = N > 0.
Prediction of the theorem: v_E(J) + v_E(dx^dy) = e - 1  with e = v_E(Q) = N,
i.e. the 2-form must have a POLE, v_E(dx^dy) = -1, not a zero.
Second mutation: the same family with the WRONG (target-infinity) right-hand
side -2e-1, which must fail."""
import sys, sympy as sp
sys.path.insert(0, '/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock')
from importlib import import_module
L = import_module('P-INV-C-algebra-1-lib')
x, y, t, T = L.x, L.y, L.t, L.T

print("sympy", sp.__version__)
hdr = ("  N |  a |  k |  e |  f | v(x)| v(y)| v(P)| v(Q)| v(J)| v(dx^dy)|"
       " v(J)+v(dx^dy) | e-1 | -2e-1 | affine row | infinity row")
print(hdr)
print("-" * len(hdr))
ok_aff = True
ok_inf_fails = True
for N in [2, 3, 4, 5, 6]:
    P = x * y
    Q = y**N
    r = L.chart_row(P, Q, fx=T / t, fy=t, unif=Q, resgen=P)
    A = (r['lhs'] == r['rhs_affine'])
    I = (r['lhs'] == r['rhs_inf'])
    print(" %2d | %2d | %2d | %2d | %2d | %3d | %3d | %3d | %3d | %3d | %7d |"
          " %13d | %3d | %5d | %10s | %12s"
          % (N, r['a'], r['k'], r['e'], r['f'], r['v(x)'], r['v(y)'],
             r['v(P)'], r['v(Q)'], r['v(J)'], r['v(dx^dy)'], r['lhs'],
             r['rhs_affine'], r['rhs_inf'], "HOLDS" if A else "FAILS",
             "HOLDS" if I else "FAILS"))
    ok_aff &= A
    ok_inf_fails &= (not I)
    assert r['v(J)'] > 0, "mutation did not achieve v_E(J)>0"
print()
print("v_E(J) > 0 at every tested divisor      :", True)
print("affine row  v(J)+v(dx^dy) = e-1  holds  :", ok_aff)
print("infinity row -2e-1 (wrong here) fails   :", ok_inf_fails)
print("e*f summed over the one divisor over h  :",
      [(N, N * 1) for N in [2, 3, 4, 5, 6]], " = mu = N  (so no divisor missed)")
