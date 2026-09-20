"""T-C1 control 1: F_m = (x, x y^m + y), m = 2..6, 9.
Missing divisor E = free blow-up of X=-1 on the exceptional divisor of the
monomial valuation v(x)=m-1, v(y)=-1; chart s=t, X = -1 + t*T.
Target divisor h = {P=0} (uniformizer P, residue field C(Q|_h)).
Checks: v_E(J)+v_E(dx^dy) = e-1  and  k-3a+v_E(J) = e-1,
plus the independent tree value k = alpha+beta-1+1 in the chart
(u,w)=(x/y,1/y) at the centre [0:1:0] with weights (alpha,beta)=(m,1)."""
import sys, sympy as sp
sys.path.insert(0, '/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock')
from importlib import import_module
L = import_module('P-INV-C-algebra-1-lib')
x, y, t, T = L.x, L.y, L.t, L.T

print("sympy", sp.__version__)
hdr = ("  m | centre   |  a |  k |  e |  f | v(x)| v(y)| v(P)| v(Q)| v(J)|"
       " v(dx^dy)| v(J)+v(dx^dy) | e-1 | k-3a+v(J) | k_tree")
print(hdr)
print("-" * len(hdr))
ok = True
for m in [2, 3, 4, 5, 6, 9]:
    P = x
    Q = x * y**m + y
    fx = t**(m - 1) * (-1 + t * T)
    fy = 1 / t
    r = L.chart_row(P, Q, fx, fy, unif=P, resgen=Q)
    # independent (a,k) from the blow-up tree at the centre [0:1:0]:
    # chart u=x/y, w=1/y ; v(u)=m, v(w)=1 ; monomial (m,1) then ONE free blow-up
    alpha, beta = m, 1
    k_tree = alpha + beta - 1 + 1
    centre = "[0:1:0]" if r['v(x)'] > r['v(y)'] else "[1:0:0]"
    print(" %2d | %-8s | %2d | %2d | %2d | %2d | %3d | %3d | %3d | %3d | %3d |"
          " %7d | %13d | %3d | %9d | %6d"
          % (m, centre, r['a'], r['k'], r['e'], r['f'], r['v(x)'], r['v(y)'],
             r['v(P)'], r['v(Q)'], r['v(J)'], r['v(dx^dy)'], r['lhs'],
             r['rhs_affine'], r['k-3a+v(J)'], k_tree))
    ok &= (r['lhs'] == r['rhs_affine'] == r['k-3a+v(J)']) and (r['k'] == k_tree)
    ok &= (r['a'] == 1) and (-r['a'] == min(r['v(x)'], r['v(y)']))
print()
print("residue of Q along E (generator of C(E) over C(h)):",
      L.leadco((x * y**9 + y).subs({x: t**8 * (-1 + t * T), y: 1 / t})))
print("ALL CHECKS PASS:", ok)
