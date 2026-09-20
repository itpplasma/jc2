#!/usr/bin/env python3
"""S12: exact check of the degree identity (DEG)

    mu = sum over reduced irreducible components C of {P=c} of deg(Q|_C)

for every value c.  (DEG) is claimed for polynomial KELLER pairs; the script
also runs non-Keller controls where it must, and does, fail.
mu and deg(Q|_C) are computed as vector-space dimensions of exact
zero-dimensional quotient rings over QQ at random rational parameters.
"""
import random
import sympy as sp

x, y = sp.symbols('x y')
random.seed(20260920)


def quot_dim(gens):
    """dim_C C[x,y]/(gens) via a Groebner basis; None if positive dimensional."""
    G = sp.groebner([sp.expand(g) for g in gens], x, y, order='grevlex')
    if list(G.exprs) == [sp.Integer(1)]:
        return 0
    lead = []
    for g in G.polys:
        lead.append(g.LM(order='grevlex').exponents)
    # standard monomials
    bound = 60
    n = 0
    for i in range(bound):
        for j in range(bound):
            if not any(i >= a and j >= b for (a, b) in lead):
                n += 1
                if n > 2000:
                    return None
    return n


def mu_of(P, Q):
    c0, d0 = sp.Rational(random.randint(3, 40)), sp.Rational(random.randint(3, 40))
    return quot_dim([P - c0, Q - d0])


def deg_on_component(f, Q):
    d0 = sp.Rational(random.randint(101, 400))
    return quot_dim([f, Q - d0])


def report(name, P, Q, cvals):
    print('=== %s ===' % name)
    print('  P =', P, '   Q =', Q, '   J =', sp.expand(sp.diff(P, x) * sp.diff(Q, y)
                                                       - sp.diff(P, y) * sp.diff(Q, x)))
    mu = mu_of(P, Q)
    print('  mu (generic # preimages) =', mu)
    for c in cvals:
        facs = sp.factor_list(sp.expand(P - c))[1]
        tot, parts = 0, []
        for (f, m) in facs:
            d = deg_on_component(f, Q)
            parts.append('deg(Q|{%s=0})=%s (mult %d in P-c)' % (f, d, m))
            tot += d
        print('  c=%-3s sum_C deg(Q|_C) = %-3s  [%s]  ->  %s'
              % (c, tot, '; '.join(parts), 'OK' if tot == mu else '*** FAILS (DEG) ***'))
    print()


report('identity (Keller, mu=1)', x, y, [0, 1, -2])
report('shear (Keller, mu=1)', x, y + x**3, [0, 1, -2])
report('finite non-Keller (x, y^2)', x, y**2, [0, 1, -2])
report('G_2 = (xy, y^2), J = 0', x * y, y**2, [0, 1, -2])
report('G_3 = (xy, y^3), J = 0', x * y, y**3, [0, 1, -2])
report('F_2 = (x, x y^2 + y), non-Keller quasi-finite', x, x * y**2 + y, [0, 1, -2])
report('F_3 = (x, x y^3 + y), non-Keller quasi-finite', x, x * y**3 + y, [0, 1, -2])
