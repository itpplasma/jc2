"""S06: the Keller input of the bridge, the R17 link, and mutation controls.

(L4) For ANY P and any g in C[x,y]:  dg restricted to the fibre P=c equals
     J(P,g) * omega_GL, omega_GL = dy/P_x = -dx/P_y the Gelfand-Leray form;
     hence Res_gamma(J(P,g) omega_GL) = 0 at every puncture gamma.  Not Keller.
(K)  For a Keller pair, dQ restricted to the fibre EQUALS omega_GL (J=1).
(R17) For a Keller pair, Q dP + x dy = dR with R polynomial, J(P,R) = x*P_x,
     so Res_gamma(x dy) = Res_gamma(x*P_x*dQ) = 0 at every puncture:
     R17 is the g = R instance of (L4) read through (K).
"""
import importlib.util, os
from sympy import (symbols, diff, simplify, cancel, together, integrate, expand,
                   residue, oo, S, Rational)

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "lib", os.path.join(HERE, "P-S06-trace-residue-bridge-lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
x, y, c, d, t, s = lib.x, lib.y, lib.c, lib.d, lib.t, lib.s
u = symbols('u')

def J(A, B):
    return expand(diff(A, x)*diff(B, y) - diff(A, y)*diff(B, x))

def potential(A, B):
    """R with dR = A dx + B dy for a closed form on A^2 (homotopy formula)."""
    Au = A.subs({x: u*x, y: u*y}, simultaneous=True)
    Bu = B.subs({x: u*x, y: u*y}, simultaneous=True)
    return simplify(integrate(x*Au + y*Bu, (u, 0, 1)))

def res_form(coeff_t, place):
    """residue of coeff_t(t) dt at a place of P^1_t."""
    if place is oo:
        return simplify(residue(cancel(coeff_t.subs(t, 1/s)*(-1/s**2)), s, 0))
    return simplify(residue(coeff_t, t, place))

CTRL = [("ID", x, y, [(c, t)], True),
        ("SHEAR3", x, y + x**3, [(c, t)], True),
        ("AUT2", x + (y + x**3)**2, y + x**3, [(c - t**2, t - (c - t**2)**3)], True),
        ("N1", x*y, x, [(t, c/t)], False),
        ("PARA", x*y, x + (x*y)**2, [(t, c/t)], False),
        ("F2", x, x*y**2 + y, [(c, t)], False),
        ("G2", x*y, y**2, [(c/t, t)], False),
        ("G3", x*y, y**3, [(c/t, t)], False),
        ("XY2", x*y**2, y, [(c/t**2, t)], False)]

GS = [x, y, x*y, x**2, x**2*y, y**3]
fails = 0
print("### (L4) Res_gamma(J(P,g)*omega_GL) = 0, every P, every g, every puncture")
for (nm, P, Q, params, kel) in CTRL:
    vals = []
    for (X, Y) in params:
        gl = cancel(together(diff(Y, t)/diff(P, x).subs({x: X, y: Y})))
        for g in GS:
            # control 1: the GL identity  d(g|fibre) = J(P,g)*omega_GL
            lhs = cancel(diff(cancel(g.subs({x: X, y: Y}, simultaneous=True)), t))
            rhs = cancel(J(P, g).subs({x: X, y: Y}, simultaneous=True)*gl)
            if simplify(lhs - rhs) != 0:
                fails += 1; print("   *** GL identity fails", nm, g)
            for pl in lib.punctures(X, Y):
                vals.append(res_form(rhs, pl))
    bad = [v for v in vals if simplify(v) != 0]
    fails += len(bad)
    print("  %-7s %d residues, %d nonzero  %s" % (nm, len(vals), len(bad),
                                                  "OK" if not bad else "*** FAIL ***"))

print()
print("### (K) Keller: dQ|fibre == omega_GL ;  non-Keller: dQ|fibre == J*omega_GL")
for (nm, P, Q, params, kel) in CTRL:
    ok = True
    for (X, Y) in params:
        gl = cancel(together(diff(Y, t)/diff(P, x).subs({x: X, y: Y})))
        dQt = cancel(diff(cancel(Q.subs({x: X, y: Y}, simultaneous=True)), t))
        Jt = cancel(J(P, Q).subs({x: X, y: Y}, simultaneous=True))
        ok &= (simplify(dQt - Jt*gl) == 0)
        eq_gl = (simplify(dQt - gl) == 0)
    fails += 0 if ok else 1
    print("  %-7s J(P,Q) = %-12s dQ==J*omega_GL: %s   dQ==omega_GL: %s"
          % (nm, J(P, Q), ok, eq_gl))

print()
print("### (R17) Res_gamma(x dy) at every puncture; Keller => 0 (negative control below)")
for (nm, P, Q, params, kel) in CTRL:
    vals = []
    for (X, Y) in params:
        form = cancel(X*diff(Y, t))
        for pl in lib.punctures(X, Y):
            vals.append((str(pl), res_form(form, pl)))
    allzero = all(simplify(v) == 0 for (_, v) in vals)
    verdict = ("OK (Keller, all zero)" if kel and allzero else
               "*** FAIL: Keller with nonzero residue ***" if kel else
               "negative control: nonzero" if not allzero else
               "non-Keller but happens to vanish")
    if kel and not allzero:
        fails += 1
    print("  %-7s Keller=%-5s residues %s -> %s" % (nm, kel, vals, verdict))

print()
print("### (R17 link) R with dR = Q dP + x dy, and J(P,R) == x*P_x  (Keller only)")
for (nm, P, Q, params, kel) in CTRL:
    if not kel:
        continue
    A = expand(Q*diff(P, x)); B = expand(Q*diff(P, y) + x)
    closed = simplify(diff(A, y) - diff(B, x))
    R = potential(A, B)
    ok = (closed == 0) and simplify(J(P, R) - x*diff(P, x)) == 0
    fails += 0 if ok else 1
    print("  %-7s closed=%s  R=%s  J(P,R)-x*P_x=%s  %s"
          % (nm, closed == 0, R, simplify(J(P, R) - x*diff(P, x)),
             "OK" if ok else "*** FAIL ***"))
print()
print("TOTAL FAILURES:", fails)
