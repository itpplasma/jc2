#!/usr/bin/env python3
"""Escape-localisation test.

Claim (LOC, general form):  for every q=(c,b) on the line l_c = {P=c},
    mu - n_q  =  (escape multiplicity of the fibre P=c at q)
                 + (affine ramification defect of Q|_{F_c} at q),
and summing over q on l_c,
    mu = chi(F_c) + E(c) + R(c).
Here n_q = #F^{-1}(q) (distinct points).  For a Keller map R=0.

n_q is computed here by an INDEPENDENT oracle: exact polynomial system solving
(solve_poly_system / resultants), never from the parametrisation used in
P-S02-escape-identity-fib.py.
"""
import sympy as sp

x, y, a, b = sp.symbols('x y a b')


def npts(P, Q, av, bv):
    """number of distinct complex solutions of P=av, Q=bv (None if infinite)."""
    f1 = sp.expand(sp.together(P - av)); f2 = sp.expand(sp.together(Q - bv))
    f1 = sp.fraction(sp.cancel(f1))[0]; f2 = sp.fraction(sp.cancel(f2))[0]
    G = sp.groebner([f1, f2], x, y, order='lex')
    if G.exprs == [sp.Integer(1)] or G.exprs == [1]:
        return 0
    if not G.is_zero_dimensional:
        return None
    try:
        sols = sp.solve_poly_system([f1, f2], x, y)
    except Exception as ex:
        return ('ERR', ex)
    return len(set(tuple(sp.simplify(z) for z in s) for s in sols))


def report(name, P, Q, c, bs, mu_pt):
    print("=" * 72)
    print(name, "  c =", c)
    mu = npts(P, Q, mu_pt[0], mu_pt[1])
    print("  mu (generic point %s) = %s" % (mu_pt, mu))
    tot = 0
    for bv in bs:
        n = npts(P, Q, c, bv)
        if n is None:
            print("   q=(%s,%s): fibre is POSITIVE-DIMENSIONAL (contracted"
                  " component) -- n_q infinite, identity not applicable" % (c, bv))
            tot = None
            continue
        if tot is not None:
            tot += mu - n
        print("   q=(%s,%s): n_q=%s   defect mu-n_q = %s" % (c, bv, n, mu - n))
    print("  SUM of defects over the listed q =", tot)
    return mu, tot


if __name__ == "__main__":
    # ---- C1 (x,y^2), c=1.  S_F empty; only affine ramification at b=0.
    report("C1 F=(x,y^2)", x, y**2, 1, [0], (sp.Rational(5, 2), sp.Rational(7, 3)))
    # ---- C2 automorphism (x+y^2, y): no defects anywhere.
    report("C2 F=(x+y^2,y)", x + y**2, y, 1, [0, 1, sp.Rational(7, 3)],
           (sp.Rational(5, 2), sp.Rational(7, 3)))
    # ---- C3 automorphism (x+y^2, y+(x+y^2)^2)
    P3, Q3 = x + y**2, y + (x + y**2)**2
    report("C3 F=(x+y^2,y+(x+y^2)^2)", P3, Q3, 1, [0, 1, sp.Rational(7, 3)],
           (sp.Rational(5, 2), sp.Rational(7, 3)))
    # ---- C4 (x, y^3+xy), c=1.  S_F empty; two affine critical values.
    d = sp.sqrt(sp.Rational(-4, 27))
    report("C4 F=(x,y^3+xy)", x, y**3 + x*y, 1, [d, -d],
           (sp.Rational(5, 2), sp.Rational(7, 3)))
    # ---- C5 F_2=(x, xy^2+y), c=1: defect only at the critical value b=-1/4.
    report("C5 F=(x,xy^2+y)", x, x*y**2 + y, 1, [sp.Rational(-1, 4)],
           (sp.Rational(5, 2), sp.Rational(7, 3)))
    # ---- C6 (y^2(1+x^2), xy), c=1: two escape points b=+-1 on S_F={u=v^2}.
    report("C6 F=(y^2(1+x^2),xy)", y**2*(1 + x**2), x*y, 1, [1, -1],
           (sp.Rational(5, 2), sp.Rational(7, 3)))
    # ---- C7 (x+x^2y^2, x+x^3y^3), c=1: cusp points (1,1),(1,-1) and the
    #      affine critical value 23/27.
    P7, Q7 = x + x**2*y**2, x + x**3*y**3
    report("C7 F=(x+x^2y^2,x+x^3y^3)", P7, Q7, 1,
           [1, -1, sp.Rational(23, 27)], (sp.Rational(5, 2), sp.Rational(7, 3)))
    # ---- C7 at c=0: the line through the CUSP of S_F.
    report("C7 line through the cusp", P7, Q7, 0, [0], (sp.Rational(5, 2),
                                                        sp.Rational(7, 3)))
