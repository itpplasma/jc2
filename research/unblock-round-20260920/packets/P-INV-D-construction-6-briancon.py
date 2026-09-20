#!/usr/bin/env python3
"""Scan the fibres of Briancon's critical-point-free polynomial for A^1
components.

B = x^2 w^4 + 3 x w^3 + (3 - (8/3) x) w^2 - 4 w + y,  w = 1 + x y,
as banked in research/r29-q3-submersion-search/selftest.py and
research/counterexample-target-20260910/literature/check_witnesses.py.

Two independent exclusions of an A^1 component are computed, both applied to
each C-irreducible component of a fibre:

 (I)  points at infinity.  A curve C ~= A^1 has ONE place at infinity, so its
      projective closure meets the line at infinity in exactly one point; the
      points at infinity are the roots of the top homogeneous form of its
      equation.  A top form with two distinct linear factors => n_inf >= 2.

 (II) Abhyankar-Moh-Suzuki.  If C ~= A^1 is embedded in A^2 by t -> (f,g)
      then deg f | deg g or deg g | deg f; and deg_y(eq) = deg f,
      deg_x(eq) = deg g.  So deg_x(eq) and deg_y(eq) must divide one another.
"""
import sympy as sp

x, y, c, T = sp.symbols('x y c T')
w = 1 + x * y
B = sp.expand(x**2 * w**4 + 3 * x * w**3 + (3 - sp.Rational(8, 3) * x) * w**2 - 4 * w + y)

print('B =', B)
P = sp.Poly(B, x, y)
print('total degree      :', P.total_degree())
print('deg_x, deg_y      :', sp.Poly(B, x).degree(), sp.Poly(B, y).degree())
top = sum(co * x**m[0] * y**m[1] for m, co in zip(P.monoms(), P.coeffs())
          if m[0] + m[1] == P.total_degree())
print('top form          :', sp.factor(top))

Bx, By = sp.diff(B, x), sp.diff(B, y)
G = sp.groebner([Bx, By], x, y, order='lex')
print('(B_x,B_y) Groebner:', list(G.exprs), ' -> critical-point-free:',
      list(G.exprs) == [sp.Integer(1)])
G2 = sp.groebner([sp.expand(B - c), Bx, By], x, y, c, order='lex')
print('(B-c,B_x,B_y)     :', list(G2.exprs), ' -> every fibre smooth:',
      list(G2.exprs) == [sp.Integer(1)])


def scan_fibre(poly, cval, label):
    print(f'-- {label}: c = {cval}')
    fl = sp.factor_list(sp.expand(poly))
    facs = [(f, k) for f, k in fl[1]]
    print(f'   factorisation over Q: unit {fl[0]}, {len(facs)} factor(s), '
          f'multiplicities {[k for _, k in facs]}')
    found = []
    for f, k in facs:
        pf = sp.Poly(f, x, y)
        dx, dy = sp.Poly(f, x).degree(), sp.Poly(f, y).degree()
        td = pf.total_degree()
        tf = sum(co * x**m[0] * y**m[1] for m, co in zip(pf.monoms(), pf.coeffs())
                 if m[0] + m[1] == td)
        tfac = sp.factor(tf)
        deh = sp.Poly(sp.expand(tf.subs({x: 1, y: T})), T)
        rts = sp.roots(deh)
        # distinct points at infinity of the projective closure: the distinct
        # roots [1:T] of the binary top form, plus [0:1] when x divides it.
        n_pts = len(rts) + (1 if deh.degree() < td else 0)
        if min(dx, dy) == 0:
            ams = True          # a coordinate line x=a or y=a; it IS A^1
        else:
            ams = (dx % dy == 0) or (dy % dx == 0)
        print(f'   factor deg {td} (deg_x={dx}, deg_y={dy}), top form {tfac}')
        print(f'     (I)  distinct points at infinity = {n_pts}'
              f'  -> n_inf >= {n_pts};  A^1 needs 1: {"POSSIBLE" if n_pts==1 else "EXCLUDED"}')
        print(f'     (II) AMS divisibility deg_x|deg_y or deg_y|deg_x: {ams}'
              f'  -> A^1 {"POSSIBLE" if ams else "EXCLUDED"}')
        if n_pts == 1 and ams:
            found.append(f)
    print(f'   A^1 components found: {len(found)}')
    return found


print()
print('=== Briancon fibres (c = the two atypical values and generic ones) ===')
tot = 0
for cval in (sp.Integer(0), sp.Rational(-16, 9), sp.Integer(1), sp.Integer(-1),
             sp.Rational(5, 7), sp.Integer(3)):
    tot += len(scan_fibre(B - cval, cval, 'Briancon'))
print(f'TOTAL A^1 components found over the scanned values: {tot}')

print()
print('=== scanner sanity: the same routine on P = x + y^3 (all A^1) ======')
for cval in (sp.Integer(0), sp.Rational(5, 7)):
    scan_fibre(x + y**3 - cval, cval, 'x+y^3')

print()
print('=== scanner sanity: P = x*y, c = 0 (two lines) and c = 1 (C*) ======')
scan_fibre(x * y, sp.Integer(0), 'x*y')
scan_fibre(x * y - 1, sp.Integer(1), 'x*y')
