#!/usr/bin/env python3
"""S12 control: the C*-fibre submersion P = x^2 y + x has no polynomial
Jacobian mate.  Exact linear algebra over QQ, plus positive / mutation
controls for the solver itself."""
import sympy as sp

x, y = sp.symbols('x y')


def jac(P, Q):
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))


def mate_search(P, D, rhs=1):
    """Return a Q with deg Q <= D and J(P,Q)=rhs, or None.  Exact over QQ."""
    cs, Q = [], 0
    for i in range(D + 1):
        for j in range(D + 1 - i):
            c = sp.Symbol('c_%d_%d' % (i, j))
            cs.append(c)
            Q += c * x**i * y**j
    eq = sp.expand(jac(P, Q) - rhs)
    p = sp.Poly(eq, x, y)
    eqs = [sp.expand(co) for co in p.coeffs()]
    sol = sp.solve(eqs, cs, dict=True)
    if not sol:
        return None
    s = sol[0]
    Qs = Q.subs(s)
    # free parameters -> set to 0
    Qs = Qs.subs({c: 0 for c in cs})
    return sp.expand(Qs)


def submersion(P):
    G = sp.groebner([sp.diff(P, x), sp.diff(P, y)], x, y, order='lex')
    return list(G.exprs) == [sp.Integer(1)]


P0 = x**2 * y + x
print('== target P0 = x^2*y + x ==')
print('P0 submersion (ideal(P0_x,P0_y) = (1)):', submersion(P0))
print('J(P0, 1/x) =', sp.simplify(jac(P0, 1 / x)))
print('P0 irreducible:', sp.factor_list(P0))
# fibre parametrisation x = t, y = (c-t)/t^2
t, c = sp.symbols('t c')
print('P0(t,(c-t)/t^2) - c =', sp.simplify(P0.subs({x: t, y: (c - t) / t**2}) - c))
print('unit check on fibre: x*(x*y+1)/c - 1 =',
      sp.simplify((x * (x * y + 1) / c - 1).subs({x: t, y: (c - t) / t**2})))

print()
print('== mate search for P0, J = 1 ==')
for D in range(1, 15):
    r = mate_search(P0, D, 1)
    print('  deg <= %2d : %s' % (D, 'NO SOLUTION' if r is None else 'Q = %s' % r))

print()
print('== positive controls (mate must exist) ==')
for P, name in [(x, 'P = x'), (y + x**5, 'P = y + x^5'),
                (y + x**2 + x**3, 'P = y + x^2 + x^3')]:
    r = mate_search(P, 6, 1)
    print('  %-22s deg<=6 : %s' % (name, r))

print()
print('== solver sanity: J(P0,Q) = 0 must have nonconstant solutions ==')
r = mate_search(P0, 4, 0)
print('  J=0, deg<=4 :', r, ' (0 = only the trivial branch after zeroing free params)')
cs2 = []
Q = 0
for i in range(5):
    for j in range(5 - i):
        cc = sp.Symbol('d_%d_%d' % (i, j)); cs2.append(cc); Q += cc * x**i * y**j
eqs = [sp.expand(co) for co in sp.Poly(sp.expand(jac(P0, Q)), x, y).coeffs()]
sol = sp.solve(eqs, cs2, dict=True)[0]
Qg = sp.expand(Q.subs(sol))
print('  general J=0 solution space (deg<=4):', Qg)

print()
print('== mutation control: P0 twisted by the automorphism (x,y)->(x,y+x) ==')
P1 = sp.expand(P0.subs(y, y + x))
print('  P1 =', P1, ' submersion:', submersion(P1))
for D in range(1, 11):
    r = mate_search(P1, D, 1)
    print('  deg <= %2d : %s' % (D, 'NO SOLUTION' if r is None else 'Q = %s' % r))
