#!/usr/bin/env python3
"""S08 controls: reducedness and local-analytic-type of Sigma = F^{-1}(S).

Invariants used (all analytic invariants of a plane curve germ):
  mult   = order of the lowest homogeneous part
  milnor = dim C{x,y}/(f_x,f_y) = I_0(f_x,f_y), by Fulton's algorithm
A local analytic isomorphism of germs preserves both exactly.
"""
import sympy as sp

x, y = sp.symbols('x y')
u, v = sp.symbols('u v')
oo = sp.oo


def ordx(p):
    """order at x=0 of a univariate poly in x (oo for the zero poly)."""
    p = sp.expand(p)
    if p == 0:
        return oo
    return sp.Poly(p, x).monoms()[-1][0]


def degx(p):
    """degree in x of a univariate poly (None for the zero poly)."""
    p = sp.expand(p)
    if p == 0:
        return None
    return sp.Poly(p, x).degree()


def I0(f, g, depth=0):
    """Intersection multiplicity at the origin (Fulton, Algebraic Curves 3.3).

    Reduction step cancels the TOP x-degree term of g(x,0), so deg g(x,0)
    strictly drops and the recursion terminates.
    """
    f = sp.expand(f); g = sp.expand(g)
    if depth > 400:
        raise RuntimeError('recursion')
    if (f != 0 and f.subs({x: 0, y: 0}) != 0) or (g != 0 and g.subs({x: 0, y: 0}) != 0):
        return sp.Integer(0)           # a smooth point of one of the two
    if f == 0 or g == 0:
        return oo
    f0 = sp.expand(f.subs(y, 0)); g0 = sp.expand(g.subs(y, 0))
    if f0 == 0 and g0 == 0:
        return oo                      # common component y
    if f0 == 0:
        f, g = g, f
        f0, g0 = g0, f0
    if g0 == 0:                        # g = y*h ; I(f,y) = ord_x f(x,0)
        h = sp.expand(sp.cancel(g / y))
        return ordx(f0) + I0(f, h, depth + 1)
    r, s = degx(f0), degx(g0)
    if r > s:
        f, g = g, f
        f0, g0 = g0, f0
        r, s = s, r
    cf = sp.Poly(f0, x).coeff_monomial(x**r)
    cg = sp.Poly(g0, x).coeff_monomial(x**s)
    g2 = sp.expand(g - (cg / cf) * x**(s - r) * f)
    return I0(f, g2, depth + 1)


def mult(f, pt=(0, 0)):
    f = sp.expand(f.subs({x: x + pt[0], y: y + pt[1]}))
    if f == 0:
        return oo
    return min(sum(m) for m in sp.Poly(f, x, y).monoms())


def milnor(f, pt=(0, 0)):
    f = sp.expand(f.subs({x: x + pt[0], y: y + pt[1]}))
    return I0(sp.diff(f, x), sp.diff(f, y))


def germ(f, pt=(0, 0), name=''):
    f = sp.expand(f)
    m, mu = mult(f, pt), milnor(f, pt)
    sq = sp.factor_list(f)
    reduced = all(e == 1 for _, e in sq[1])
    print(f'  {name}: at {pt}  mult={m}  milnor={mu}  reduced={reduced}')
    return (m, mu, reduced)


def banner(t):
    print('=' * 68)
    print(t)
    print('=' * 68)


# ---------------------------------------------------------------- control 1
banner('CONTROL 1 (NEGATIVE, non-Keller): F=(x, y^3+xy), a = discriminant')
P1, Q1 = x, y**3 + x*y
a1 = 4*u**3 + 27*v**2                       # cusp, the critical-value curve
print('  check a vanishes on the critical-value parametrization t->(-3t^2,-2t^3):')
t = sp.symbols('t')
print('   ', sp.simplify(a1.subs({u: -3*t**2, v: -2*t**3})))
A1 = sp.expand(a1.subs({u: P1, v: Q1}))
print('  a(P,Q) =', A1)
print('  factor :', sp.factor(A1))
print('  [target] germ of S at the cusp point (0,0):')
S_cusp = a1.subs({u: x, v: y})
germ(S_cusp, (0, 0), 'S=cusp')
print('  [source] germ of Sigma = V(a(P,Q))_red at its preimage (0,0):')
A1red = sp.prod([p for p, _ in sp.factor_list(A1)[1]])
print('    reduced equation:', sp.expand(A1red))
germ(A1red, (0, 0), 'Sigma_red')
germ(A1, (0, 0), 'Sigma_scheme')

# ---------------------------------------------------------------- control 2
banner('CONTROL 2 (NEGATIVE, non-Keller quasi-finite): F_2=(x, x y^2+y)')
P2, Q2 = x, x*y**2 + y
J2 = sp.expand(sp.diff(P2, x)*sp.diff(Q2, y) - sp.diff(P2, y)*sp.diff(Q2, x))
print('  J =', J2)
print('  critical set 1+2xy=0 -> image: P=x, Q =', sp.simplify((Q2).subs(y, -1/(2*x))))
a2 = 4*u*v + 1                              # the discriminant 4uv+1=0
A2 = sp.expand(a2.subs({u: P2, v: Q2}))
print('  a = 4uv+1 (reduced, smooth);  a(P,Q) =', A2, ' =', sp.factor(A2))
print('  -> scheme preimage of a REDUCED curve is NON-reduced (etaleness fails)')
# nonproper set of F_2 is the line u=0; there F_2 IS etale
a2b = u
A2b = sp.expand(a2b.subs({u: P2, v: Q2}))
print('  nonproper component a = u :  a(P,Q) =', A2b, '  reduced=True')

# ---------------------------------------------------------------- control 3
banner('CONTROL 3 (POSITIVE): same F_2, cusp based at an ETALE target point')
p = (1, 0)                                   # F_2(1,0)=(1,0), F_2(1,-1)=(1,0)
a3 = 4*(u - 1)**3 + 27*v**2                  # cusp at (1,0)
A3 = sp.expand(a3.subs({u: P2, v: Q2}))
fl = sp.factor_list(A3)
print('  a(P,Q) factors:', sp.factor(A3))
print('  squarefree:', all(e == 1 for _, e in fl[1]))
print('  preimages of (1,0):', sp.solve([P2 - 1, Q2 - 0], [x, y], dict=True))
germ(a3.subs({u: x, v: y}), (1, 0), 'S=cusp   ')
for z in [(1, 0), (1, -1)]:
    print('    J at', z, '=', J2.subs({x: z[0], y: z[1]}))
    germ(A3, z, 'Sigma    ')

# ---------------------------------------------------------------- control 4
banner('CONTROL 4 (POSITIVE, Keller): automorphism phi=(x+y^2, y)')
P4, Q4 = x + y**2, y
print('  J =', sp.expand(sp.diff(P4, x)*sp.diff(Q4, y) - sp.diff(P4, y)*sp.diff(Q4, x)))
a4 = 4*u**3 + 27*v**2
A4 = sp.expand(a4.subs({u: P4, v: Q4}))
print('  a(P,Q) =', A4, ' squarefree:',
      all(e == 1 for _, e in sp.factor_list(A4)[1]))
germ(a4.subs({u: x, v: y}), (0, 0), 'S=cusp   ')
germ(A4, (0, 0), 'Sigma    ')

# ---------------------------------------------------------------- control 5
banner('CONTROL 5 (MUTATION): same F_2, same cusp, but based ON a critical value')
pc = (1, sp.Rational(-1, 4))                 # = F_2(1,-1/2), critical point
print('  F_2(1,-1/2) =', (P2.subs({x: 1, y: sp.Rational(-1, 2)}),
                          sp.simplify(Q2.subs({x: 1, y: sp.Rational(-1, 2)}))))
print('  J at (1,-1/2) =', J2.subs({x: 1, y: sp.Rational(-1, 2)}))
a5 = 4*(u - 1)**3 + 27*(v + sp.Rational(1, 4))**2
A5 = sp.expand(a5.subs({u: P2, v: Q2}))
print('  a(P,Q) squarefree:', all(e == 1 for _, e in sp.factor_list(A5)[1]))
germ(a5.subs({u: x, v: y}), (1, sp.Rational(-1, 4)), 'S=cusp   ')
germ(A5, (1, sp.Rational(-1, 2)), 'Sigma    ')
print('  (preimages of the cusp point on P=1: y with y(y+1)... )')
print('  solve:', sp.solve([P2 - 1, Q2 + sp.Rational(1, 4)], [x, y], dict=True))
