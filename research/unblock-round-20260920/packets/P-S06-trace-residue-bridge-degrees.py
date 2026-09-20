"""S06: the degree dictionary predicted by the bridge.

Polynomial part of Tr(f) in d comes from the Q -> oo punctures:
    deg_d Pol(f)  <=  max over pole branches gamma of floor(A_gamma / e_gamma).
Principal part comes from the escaping punctures (checked in the main script).
Also records E(c) = sum over escaping punctures of m_gamma and tests the
framework identity (ESC)  mu = chi(fibre) + E(c)  on every control.
"""
import importlib.util, os
from sympy import symbols, cancel, together, div, Poly, numer, denom, simplify, S, oo

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "lib", os.path.join(HERE, "P-S06-trace-residue-bridge-lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
x, y, c, d, t = lib.x, lib.y, lib.c, lib.d, lib.t

CONTROLS = [
    ("ID",     x,                 y,            [1, x, y, x*y],           [(c, t)]),
    ("SHEAR3", x,                 y + x**3,     [1, x, y, x*y],           [(c, t)]),
    ("AUT2",   x + (y + x**3)**2, y + x**3,     [1, x, y, x*y],           [(c - t**2, t - (c - t**2)**3)]),
    ("N1",     x*y,               x,            [1, y, x, x*y, y**2],     [(t, c/t)]),
    ("PARA",   x*y,               x + (x*y)**2, [1, y, x*y, y**2],        [(t, c/t)]),
    ("F2",     x,                 x*y**2 + y,   [1, y, y**2, x*y],        [(c, t)]),
    ("G2",     x*y,               y**2,         [1, x**2, x**3, x**4],    [(c/t, t)]),
    ("G3",     x*y,               y**3,         [1, x**3, x**6],          [(c/t, t)]),
    ("XY2",    x*y**2,            y,            [1, x, x**2, x*y],        [(c/t**2, t)]),
]

fails = 0
for (nm, P, Q, fl, params) in CONTROLS:
    mu0 = None
    for f in fl:
        mu, tr = lib.trace_algebra(P, Q, S(f))
        mu0 = mu
        _, rows = lib.trace_bridge(P, Q, S(f), params)
        num, den = numer(cancel(together(tr))), denom(cancel(together(tr)))
        q, _ = div(Poly(num, d), Poly(den, d)) if Poly(den, d).degree() >= 0 else (None, None)
        degpol = q.degree() if not q.is_zero else 0
        pred = max([int(r['A'] // r['e']) for r in rows
                    if r['kind'] == 'pole' and r['A'] > 0] + [0])
        ok = degpol <= pred
        fails += 0 if ok else 1
        print("  %-7s f=%-6s Tr=%-28s deg_d(poly part)=%d  <= max floor(A/e)=%d  %s"
              % (nm, f, tr, degpol, pred, "OK" if ok else "*** FAIL ***"))
    # (ESC) check with f = 1 data
    _, rows = lib.trace_bridge(P, Q, S(1), params)
    npunc = len(rows)
    chi = 2 - npunc        # all controls have rational (genus 0) irreducible fibres
    E = sum(r['m'] for r in rows if r['kind'] == 'escape')
    print("  %-7s (ESC): mu=%d  chi(fibre)=%d  E(c)=%d  mu-chi-E=%d  %s"
          % (nm, mu0, chi, E, mu0 - chi - E,
             "holds" if mu0 - chi - E == 0 else "FAILS (see packet section 7)"))
print("TOTAL DEGREE-BOUND FAILURES:", fails)
