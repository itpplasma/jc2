"""S06: main checker for the K1 trace-residue bridge.

Oracle A (algebra trace, Groebner)  versus  Oracle B (branch residues).
Also checks, per escaping puncture, the predicted principal-part order
floor(A_gamma/m_gamma) against the actual pole order of Tr(f) at d=b_gamma.
"""
import importlib.util, os, sys
from sympy import symbols, simplify, cancel, together, oo, S

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "lib", os.path.join(HERE, "P-S06-trace-residue-bridge-lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
x, y, c, d, t = lib.x, lib.y, lib.c, lib.d, lib.t

CONTROLS = [
    # name, P, Q, [f], [fibre parametrisations (X(t),Y(t))], Keller?
    ("ID",     x,                      y,            [1, x, y, x*y],
     [(c, t)], True),
    ("SHEAR3", x,                      y + x**3,     [1, x, y, x*y],
     [(c, t)], True),
    ("AUT2",   x + (y + x**3)**2,      y + x**3,     [1, x, y, x*y],
     [(c - t**2, t - (c - t**2)**3)], True),
    ("N1",     x*y,                    x,            [1, y, x, x*y, y**2],
     [(t, c/t)], False),
    ("PARA",   x*y,                    x + (x*y)**2, [1, y, x*y, y**2],
     [(t, c/t)], False),
    ("F2",     x,                      x*y**2 + y,   [1, y, y**2, x*y],
     [(c, t)], False),
    ("G2",     x*y,                    y**2,         [1, x**2, x**3, x**4],
     [(c/t, t)], False),
    ("G3",     x*y,                    y**3,         [1, x**3, x**6],
     [(c/t, t)], False),
    ("XY2",    x*y**2,                 y,            [1, x, x**2, x*y],
     [(c/t**2, t)], False),
]

fails = 0
for (name, P, Q, fl, params, keller) in CONTROLS:
    print("=" * 66)
    print("%s :  P = %s ,  Q = %s ,  Keller = %s" % (name, P, Q, keller))
    for f in fl:
        muA, trA = lib.trace_algebra(P, Q, S(f))
        trB, rows = lib.trace_bridge(P, Q, S(f), params)
        ok = simplify(cancel(together(trA - trB))) == 0
        fails += 0 if ok else 1
        print("  f = %-6s mu = %d  Tr_A = %-22s Tr_B = %-22s %s"
              % (f, muA, trA, trB, "OK" if ok else "*** MISMATCH ***"))
        # per-puncture record and principal-part order prediction
        for r in rows:
            if r['kind'] == 'pole':
                print("      puncture t=%-4s pole branch  e=%d  A=%s  res=%s"
                      % (r['place'], r['e'], r['A'], r['res']))
            else:
                print("      puncture t=%-4s ESCAPE b=%s  m=%d  A=%s  res=%s"
                      % (r['place'], r['b'], r['m'], r['A'], r['res']))
        bs = set(r['b'] for r in rows if r['kind'] == 'escape')
        for b in bs:
            pred = max(r['ppord'] for r in rows
                       if r['kind'] == 'escape' and r['b'] == b)
            act = lib.pole_order(trA, b)
            good = act <= pred
            fails += 0 if good else 1
            print("      pole of Tr(f) at d=%s : actual %d <= predicted %d  %s"
                  % (b, act, pred, "OK" if good else "*** BOUND VIOLATED ***"))
print("=" * 66)
print("TOTAL FAILURES:", fails)
