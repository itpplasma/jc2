#!/usr/bin/env python3
"""P-INV-C-algebra-6, control script 1.

Independent numerical/exact ORACLE for the two sides of

    (i)   mu  =  sum_{C irreducible component of {P=c} in A^2} deg(Q|_C)

for c ranging over a test set, where deg(Q|_C) = [C(C):C(Q|_C)] is the FIELD
degree of the map Q|_C : C -> A^1 (NOT a polynomial degree).

Oracle used (independent of the norm/(N4) proof):
  for a fixed c and a RANDOM d, #{(x,y) in C^2 : P=c, Q=d}
  = sum_C #(Q|_C)^{-1}(d) = sum_C deg(Q|_C)   for all but finitely many d.
  With c ALSO random this returns mu = [C(x,y):C(P,Q)] (generic fibre count).

Solutions are counted by exact resultant elimination plus numerical root
finding and back-substitution with tolerance; multiplicity is discarded
(DISTINCT points), which is what the field-degree count needs.
"""
import sympy as sp
import itertools, random

x, y = sp.symbols('x y')
TOL = 1e-7


def distinct_solutions(P, Q, c, d):
    """Return the number of distinct complex solutions of P=c, Q=d."""
    f1 = sp.expand(P - c)
    f2 = sp.expand(Q - d)
    # eliminate x, then eliminate y, then pair up numerically
    p1, p2 = sp.Poly(f1, x, y), sp.Poly(f2, x, y)
    Ry = sp.resultant(p1, p2, x)          # polynomial in y
    Rx = sp.resultant(p1, p2, y)          # polynomial in x
    ys = roots_of(Ry, y)
    xs = roots_of(Rx, x)
    pts = []
    for xv, yv in itertools.product(xs, ys):
        v1 = complex(sp.N(f1.subs({x: xv, y: yv})))
        v2 = complex(sp.N(f2.subs({x: xv, y: yv})))
        if abs(v1) < TOL and abs(v2) < TOL:
            if not any(abs(xv - a) < TOL and abs(yv - b) < TOL for a, b in pts):
                pts.append((xv, yv))
    return len(pts), pts


def roots_of(R, v):
    """Distinct complex roots of a univariate polynomial; [] if R is a nonzero
    constant, None-safe.  Raises if R == 0 (positive-dimensional slice)."""
    R = sp.expand(R)
    if R == 0:
        raise ValueError("resultant vanishes identically (common component)")
    if R.free_symbols == set():
        return []
    p = sp.Poly(R, v)
    p = p.quo(sp.gcd(p, p.diff(v)))       # squarefree part
    rs = sp.nroots(p, n=30, maxsteps=200)
    out = []
    for r in rs:
        rv = complex(r)
        if not any(abs(rv - o) < TOL for o in out):
            out.append(rv)
    return out


def mu_of(P, Q, trials=3):
    """mu = generic fibre cardinality, by random generic (c,d)."""
    random.seed(20260920)
    vals = []
    for _ in range(trials):
        c = sp.Rational(random.randint(3, 40), random.randint(1, 7))
        d = sp.Rational(random.randint(3, 40), random.randint(1, 7))
        n, _pts = distinct_solutions(P, Q, c, d)
        vals.append(n)
    assert len(set(vals)) == 1, ("nonconstant generic fibre count", vals)
    return vals[0]


def sum_deg_at(P, Q, c, trials=3):
    """sum_C deg(Q|_C) for the fibre {P=c}, by random generic d."""
    random.seed(4711)
    vals = []
    for _ in range(trials):
        d = sp.Rational(random.randint(3, 40), random.randint(1, 7))
        n, _pts = distinct_solutions(P, Q, c, d)
        vals.append(n)
    assert len(set(vals)) == 1, ("nonconstant count at c=%s" % c, vals)
    return vals[0]


CONTROLS = [
    # (name, P, Q, list of test c, note)
    ("(x, y^2)            NON-KELLER J=2y", x, y**2, [0, 1, -3]),
    ("(x, y+x^3)          KELLER, automorphism", x, y + x**3, [0, 1, -3]),
    ("(x, y^3+x*y)        NON-KELLER J=3y^2+x", x, y**3 + x*y, [0, 1, -3]),
    ("F_2=(x, x*y^2+y)    NON-KELLER quasi-finite", x, x*y**2 + y, [0, 1, -3]),
    ("F_3=(x, x*y^3+y)    NON-KELLER quasi-finite", x, x*y**3 + y, [0, 1, -3]),
    ("(x*y, x+y)          NON-KELLER finite deg 2", x*y, x + y, [0, 1, -3]),
    ("(x*y, x)            NON-KELLER birational", x*y, x, [1, -3]),
    ("(x^2, y)            NON-KELLER, dP=0 on x=0", x**2, y, [0, 1, 4]),
]

if __name__ == "__main__":
    print("sympy", sp.__version__)
    print()
    print("%-38s %6s %6s %6s %s" % ("pair", "c", "mu", "sum", "verdict"))
    print("-" * 78)
    for name, P, Q, cs in CONTROLS:
        mu = mu_of(P, Q)
        for c in cs:
            try:
                s = sum_deg_at(P, Q, sp.Integer(c))
            except ValueError as e:
                print("%-38s %6s %6d %6s %s" % (name, c, mu, "-", "SKIP: %s" % e))
                continue
            verdict = "OK  (i) holds" if s == mu else "FAILS (i): %d != mu=%d" % (s, mu)
            print("%-38s %6s %6d %6d %s" % (name, c, mu, s, verdict))
        print("-" * 78)

    # ---- MUTATION CONTROLS -------------------------------------------------
    # (M1) the ORACLE needs a generic d: at a critical value of Q|_C the
    #      DISTINCT-point count drops below sum_C deg(Q|_C).  This is a
    #      limitation of the oracle, not of identity (i).
    print()
    print("MUTATION M1 (oracle needs generic d; identity (i) is unaffected):")
    for name, P, Q, c, d, expect in [
            ("(x, y^2)", x, y**2, 1, 0, "y^2=0 is a double root"),
            ("(x, y^3+x*y)", x, y**3 + x*y, 1, 0, "t^3+t=0 has 3 simple roots"),
            ("(x, y^3+x*y)", x, y**3 + x*y, -3, sp.Rational(-2, 1), "t^3-3t=-2 has a double root t=1"),
    ]:
        n, _ = distinct_solutions(P, Q, sp.Integer(c), sp.nsimplify(d))
        print("   %-14s c=%s d=%s -> %d distinct points   (%s)" % (name, c, d, n, expect))

    # (M2) replacing the FIELD degree deg(Q|_C)=[C(C):C(Q|_C)] by the number of
    #      components of {P=c} breaks (i) immediately.
    print()
    print("MUTATION M2 (field degree replaced by component count):")
    for name, P, Q, c, ncomp in [("(x, y^2)", x, y**2, 1, 1),
                                 ("(x, y^3+x*y)", x, y**3 + x*y, 1, 1),
                                 ("(x*y, x+y)", x*y, x + y, 1, 1)]:
        mu = mu_of(P, Q)
        print("   %-14s c=%s  #components=%d  mu=%d  -> %s"
              % (name, c, ncomp, mu, "breaks" if ncomp != mu else "coincidence"))
