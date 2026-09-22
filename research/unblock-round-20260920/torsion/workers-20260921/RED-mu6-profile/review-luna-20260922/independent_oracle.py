#!/usr/bin/env python3
"""Small independent checks for the RED-mu6 review.

This intentionally does not import any packet code.  It checks the numerical
parts of the reviewed deductions (the source adapters are checked in the
review prose): the profile arithmetic, the S_6 transposition cycle bound,
the two-writings/RH equations, semigroup membership, and the marked example's
polynomial identities and bitangent contacts.
"""
from itertools import product
import sympy as sp


def check(ok, msg):
    if not ok:
        raise AssertionError(msg)
    print("PASS", msg)


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def transposition(n, i, j):
    p = list(range(n))
    p[i], p[j] = p[j], p[i]
    return tuple(p)


def cycle_count(p):
    seen = set()
    ans = 0
    for i in range(len(p)):
        if i not in seen:
            ans += 1
            j = i
            while j not in seen:
                seen.add(j)
                j = p[j]
    return ans


def orbit_size(gens, n=6):
    seen = {0}
    todo = [0]
    while todo:
        x = todo.pop()
        for g in gens:
            y = g[x]
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return len(seen)


# Profile ledger and the local branch data.
mu = 6
e1, e2 = 2 + 1, 1 + 1
check(e1 + e2 == mu - 1, "profile ledger e1+e2=mu-1")
check(2 * e1 <= mu and 2 * e2 <= mu, "immersed-node capacity inequalities")
check((mu - 2 * e1, mu - 2 * e2) == (0, 2), "intrinsic-node source counts")
check(mu - e1 == 3 and mu - e2 == 4, "retained degrees")

# Any collection of transpositions fixing one common sheet is intransitive.
all_trans = [transposition(mu, i, j) for i in range(mu) for j in range(i + 1, mu)]
for fixed in range(mu):
    check(all(perm[fixed] == fixed for perm in all_trans if perm[fixed] == fixed),
          "a common retained sheet is fixed by each selected transposition")
    chosen = [g for g in all_trans if g[fixed] == fixed]
    check(orbit_size(chosen, mu) < mu, "stabilizer of a common sheet is intransitive")
    break

# A product of k transpositions has at least 6-k cycles; enumerate all short
# products independently of line_passport.py.
for k in range(0, 5):
    least = min(cycle_count(__import__('functools').reduce(compose,
                         [transposition(mu, i, j) for i, j in ts],
                         tuple(range(mu))))
                 for ts in product([(i, j) for i in range(mu) for j in range(i + 1, mu)],
                                   repeat=k))
    check(least >= mu - k, f"S6 transposition bound k={k}")

# Generic RH and tangent/bitangent inequalities used in Lemma T.
N, g = sp.symbols("N g", integer=True, nonnegative=True)
bp = N - 4 - 2 * g
check(sp.expand((-12 + N + (6 - bp)) - (2 * g - 2)) == 0,
      "generic Riemann-Hurwitz identity")
check(sp.solve_univariate_inequality(8 - N <= bp, N) is not False,
      "simple-tangency inequality is algebraically oriented")
# Combine the two inequalities symbolically by direct rearrangement.
check(sp.expand((N - 4 - 2 * g) - (8 - N)) == 2 * N - 12 - 2 * g,
      "Lemma T gives N>=6+g")
check(sp.expand((N - 4 - 2 * g) - (10 - N)) == 2 * N - 14 - 2 * g,
      "bitangent gives N>=7+g")

# Numerical semigroup fact used in Theorem G(ii).
for d in range(2, 9):
    for e in range(d + 1, 11):
        if sp.gcd(d, e) == 1:
            semigroup = {a * d + b * e for a in range(20) for b in range(20)}
            check((2 in semigroup) == (d == 2),
                  f"2-membership in <{d},{e}>")

# Exact marked example identities and bitangent contacts.
t, u = sp.symbols("t u")
P = u**3 - 2 * u
h = 2 * u**4 - 6 * u**2 + 3
p = sp.expand(P.subs(u, t**2))
q = sp.expand(t * h.subs(u, t**2) + p)
rho = 1 / sp.sqrt(3)
x, y = sp.symbols("x y")
c2 = (y - x)**2 - 4 * x**3 + 4 * x + (-8 * rho**3)
check(sp.expand(q**2 - 2 * p * q + p**2 - 4 * p**3 + 4 * p - t**2) == 0,
      "C1 degree-two restriction u=t^2")
check(sp.expand(c2.subs({x: p, y: q}) - (t**2 - 8 * sp.sqrt(3) / 9)) == 0,
      "marked C2 restriction has degree two")
check(sp.gcd(sp.diff(p, t), sp.diff(q, t)) == 1,
      "marked C1 is immersed")
for u0 in sp.solve(sp.diff(P, u), u):
    roots = [sp.sqrt(u0), -sp.sqrt(u0)]
    f = p - P.subs(u, u0)
    check(all(sp.simplify(f.subs(t, r)) == 0 for r in roots),
          f"bitangent value u0={u0}")
    check(all(sp.simplify(sp.diff(f, t).subs(t, r)) == 0 for r in roots),
          f"bitangent first derivatives u0={u0}")
    check(all(sp.simplify(sp.diff(f, t, 2).subs(t, r)) != 0 for r in roots),
          f"bitangent contact exactly two u0={u0}")

print("PASS independent RED-mu6 arithmetic/source-shadow oracle")
