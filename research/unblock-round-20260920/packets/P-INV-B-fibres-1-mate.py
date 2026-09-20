#!/usr/bin/env python3
"""Does P = x(1+xy) = x + x^2 y admit a Jacobian mate?

Solve  J(P,Q) = (1+2xy) Q_y - x^2 Q_x = lam  over QQ for Q polynomial of
bounded bidegree, and report whether lam can be nonzero.  This is a BOUNDED
computation, not a proof for all degrees; the unbounded statement is quoted
from Heitmann's gcd bound in the packet.

Positive control: the same solver on P = x (which HAS mates, e.g. Q = y).
Mutation control: the same solver on P = x + x^2 y but with the equation
J = lam replaced by J = lam*(1+2xy) (a deliberately solvable variant).
"""
import sympy as sp

x, y = sp.symbols('x y')


def solve_mate(P, Dx, Dy, rhs=None):
    """Return (has_nonzero_lam, example) for J(P,Q) = rhs (default: lam)."""
    lam = sp.Symbol('lam')
    coeffs = []
    Q = 0
    for i in range(Dx + 1):
        for j in range(Dy + 1):
            a = sp.Symbol('a_%d_%d' % (i, j))
            coeffs.append(a)
            Q += a * x**i * y**j
    Jexpr = sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))
    target = lam if rhs is None else rhs
    eq = sp.expand(Jexpr - target)
    poly = sp.Poly(eq, x, y)
    eqs = list(poly.coeffs())
    sol = sp.solve(eqs, coeffs + [lam], dict=True)
    if not sol:
        return False, None
    out = []
    for s in sol:
        lv = s.get(lam, lam)
        out.append(lv)
    return out, sol


print("sympy", sp.__version__)
print()
print("=== POSITIVE CONTROL: P = x (mates exist) ===")
for D in [2, 3]:
    res, sol = solve_mate(x, D, D)
    lams = set(sp.simplify(v) for v in res) if res else set()
    free = any(v != 0 for v in lams) or any(v.free_symbols for v in lams if hasattr(v, 'free_symbols'))
    print("  Dx=Dy=%d: lam values in general solution: %s -> nonzero lam possible: %s"
          % (D, lams, free))
print()

print("=== TARGET: P = x + x^2*y ===")
P = x + x**2*y
for D in range(1, 9):
    res, sol = solve_mate(P, D, D)
    if not res:
        print("  Dx=Dy=%2d: no solution at all (not even lam=0)" % D)
        continue
    lams = set(sp.simplify(v) for v in res)
    nonzero_possible = any((v != 0) for v in lams)
    print("  Dx=Dy=%2d: lam values forced to %s -> nonzero constant Jacobian: %s"
          % (D, lams, "POSSIBLE" if nonzero_possible else "IMPOSSIBLE"))
print()

print("=== ASYMMETRIC BOX (higher y-degree) ===")
for Dx, Dy in [(4, 8), (6, 12), (8, 10)]:
    res, sol = solve_mate(P, Dx, Dy)
    lams = set(sp.simplify(v) for v in res) if res else set()
    nonzero_possible = any((v != 0) for v in lams)
    print("  Dx=%d,Dy=%d: lam in %s -> nonzero: %s"
          % (Dx, Dy, lams, "POSSIBLE" if nonzero_possible else "IMPOSSIBLE"))
print()

print("=== MUTATION CONTROL: same solver, solvable right-hand side ===")
mu = sp.Symbol('lam')
res, sol = solve_mate(P, 3, 3, rhs=mu * (1 + 2*x*y))
lams = set(sp.simplify(v) for v in res) if res else set()
print("  J(P,Q) = lam*(1+2xy):  lam in", lams,
      "-> solver does find nonzero lam:", any(v != 0 for v in lams))
if sol:
    s = sol[0]
    Qex = 0
    for i in range(4):
        for j in range(4):
            a = sp.Symbol('a_%d_%d' % (i, j))
            Qex += s.get(a, a) * x**i * y**j
    Qex = Qex.subs({sp.Symbol('a_%d_%d' % (i, j)): 0
                    for i in range(4) for j in range(4)}).subs(mu, 1)
    Jx = sp.expand(sp.diff(P, x)*sp.diff(Qex, y) - sp.diff(P, y)*sp.diff(Qex, x))
    print("  witness Q =", sp.expand(Qex), " J =", Jx)
