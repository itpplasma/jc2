"""S06: mutation / negative controls.  Every block MUST report a mismatch."""
import importlib.util, os
from sympy import symbols, simplify, cancel, together, diff, oo, S, residue

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "lib", os.path.join(HERE, "P-S06-trace-residue-bridge-lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
x, y, c, d, t, s = lib.x, lib.y, lib.c, lib.d, lib.t, lib.s

detected = 0
P, Q, f, X, Y = x*y, y**2, x**4, c/t, t          # control G2
muA, trA = lib.trace_algebra(P, Q, f)
trB, rows = lib.trace_bridge(P, Q, f, [(X, Y)])
print("baseline G2 f=x^4 : Tr_A =", trA, " Tr_B =", trB,
      " agree =", simplify(trA - trB) == 0)

# M1 -- drop the escaping puncture from the residue sum
Qt = lib.sub(Q, X, Y); ft = lib.sub(f, X, Y)
om = cancel(ft*diff(Qt, t)/(Qt - d))
partial = -lib.res_place(om, oo)                  # pole branch only
ok = simplify(partial - trA) != 0
detected += ok
print("M1 drop escaping puncture      : Tr_B' =", partial, " -> mismatch:", bool(ok))

# M2 -- wrong f on the residue side only
trB2, _ = lib.trace_bridge(P, Q, f + x**2, [(X, Y)])
ok = simplify(trB2 - trA) != 0
detected += ok
print("M2 f -> f+x^2 on residue side  : Tr_B' =", trB2, " -> mismatch:", bool(ok))

# M3 -- wrong parametrisation (not on the fibre)
try:
    lib.trace_bridge(P, Q, f, [(c/t**2, t)])
    print("M3 wrong parametrisation       : NOT DETECTED ***")
except AssertionError as e:
    detected += 1
    print("M3 wrong parametrisation       : AssertionError(%s) -> detected" % e)

# M4 -- falsify m_gamma (claim 3 instead of 2): predicted order must break
A_gamma = [r['A'] for r in rows if r['kind'] == 'escape'][0]
m_true = [r['m'] for r in rows if r['kind'] == 'escape'][0]
act = lib.pole_order(trA, 0)
print("M4 principal-part order        : A=%d m_true=%d floor=%d actual=%d ; "
      "fake m=3 floor=%d -> bound violated: %s"
      % (A_gamma, m_true, A_gamma//m_true, act, A_gamma//3, A_gamma//3 < act))
detected += (A_gamma//3 < act)

# M5 -- wrong form: f dQ/(Q-d)^2 has no reason to reproduce the trace
om5 = cancel(ft*diff(Qt, t)/(Qt - d)**2)
tot5 = -(lib.res_place(om5, 0) + lib.res_place(om5, oo))
ok = simplify(tot5 - trA) != 0
detected += ok
print("M5 form f dQ/(Q-d)^2           : -sum Res =", tot5, " -> mismatch:", bool(ok))

# M6 -- does the residue functional have content?  On the Keller controls the
#       fibre is A^1 with a POLYNOMIAL parametrisation, so every residue of a
#       polynomial form vanishes for trivial reasons and R17 is vacuous there.
#       On the non-Keller control G2 the same functional is nonzero.
Pa, Qa = x + (y + x**3)**2, y + x**3
Xa, Ya = c - t**2, t - (c - t**2)**3
print("M6a AUT2 (Keller, fibre = A^1 with polynomial param): Res_oo(g dy)")
for g in [x, x**2, x**3, y, x*y]:
    r = lib.res_place(cancel(lib.sub(g, Xa, Ya)*diff(Ya, t)), oo)
    print("      g = %-5s Res = %s   (vacuous: polynomial form on A^1)" % (g, simplify(r)))
glG2 = cancel(diff(t, t)/diff(x*y, x).subs({x: c/t, y: t}))   # omega_GL = dy/P_x
fG2 = cancel(lib.sub(x*diff(x*y, x), c/t, t))                 # f = x*P_x
r0 = lib.res_place(cancel(fG2*glG2), 0)
print("M6b G2 (non-Keller): f = x*P_x = %s, omega_GL = %s dt, Res_0 = %s"
      % (fG2, glG2, simplify(r0)))
print("      => x*P_x is NOT in J(P, C[x,y]) for P = xy; for a Keller pair it IS")
print("         (g = R, dR = Q dP + x dy).  So (L4)+(K) is a real constraint.")
detected += (simplify(r0) != 0)
print()
print("MUTATIONS DETECTED:", detected, "of 6")
