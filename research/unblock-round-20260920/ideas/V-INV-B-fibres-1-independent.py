#!/usr/bin/env python3
"""INDEPENDENT check of P-INV-B-fibres-1 Theorem A by a different method.

Packet method: AMS-rectify C to {x=0}, then read J|_{x=0}=G(0,y)Q_y(0,y).
Method here : NO rectification, NO automorphism of A^2, NO AMS.  Work
directly with a polynomial parametrisation phi(t)=(f(t),g(t)) of C and the
2x2 linear system

    [[P_x,P_y],[Q_x,Q_y]]|_C . (f',g')^T = (d/dt P(f,g), d/dt Q(f,g))^T
                                          = (0, q')^T ,   q := Q(f,g).

det = J.  If J = 1 this inverts to  (f',g') = q' * (-P_y, P_x)|_C ,
so a zero of q' would force f'=g'=0, impossible because C[f,g]=C[t] gives
t = R(f,g) and hence 1 = R_x f' + R_y g'.  So q' is a nowhere-vanishing
polynomial, hence a nonzero constant, hence deg q = 1.
"""
import sympy as sp

x, y, t = sp.symbols('x y t')

def J(P, Q):
    return sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))

def check(name, P, Q, f, g, expect_const_J):
    print(name)
    Jv = J(P, Q)
    print("   J(P,Q) =", Jv, "  constant:", Jv.is_number)
    Pc = sp.expand(P.subs({x: f, y: g}))
    q  = sp.expand(Q.subs({x: f, y: g}))
    print("   P|_C  =", Pc, "   (must be the constant c)")
    fp, gp, qp = sp.diff(f, t), sp.diff(g, t), sp.diff(q, t)
    JC = sp.expand(Jv.subs({x: f, y: g}))
    # identity  JC*(f',g') == q'*(-P_y,P_x)|_C   (holds for ANY J, no Keller)
    lhs1 = sp.expand(JC*fp + qp*sp.diff(P, y).subs({x: f, y: g}))
    lhs2 = sp.expand(JC*gp - qp*sp.diff(P, x).subs({x: f, y: g}))
    print("   identity  J|_C*(f',g') = q'*(-P_y,P_x)|_C :",
          sp.simplify(lhs1) == 0 and sp.simplify(lhs2) == 0)
    print("   q  =", q, "   q' =", sp.factor(qp),
          "  deg q =", sp.Poly(q, t).degree())
    zer = sp.solve(sp.Poly(qp, t).as_expr(), t) if sp.Poly(qp, t).degree() > 0 else []
    print("   zeros of q' :", zer, " -> Theorem A conclusion deg=1:",
          sp.Poly(q, t).degree() == 1)
    print("   (expected constant J:", expect_const_J, ")")
    print()

print("sympy", sp.__version__)
print()

# ---- A. smallest case, done by hand in the report: P=x, Q=y+x^3, C={x=0}
check("A. P = x, Q = y + x^3 ; C = {x=0}, phi(t)=(0,t)  [KELLER]",
      x, y + x**3, sp.Integer(0)*t, t, True)

# ---- B. CURVED A^1 component, not rectified: automorphism built from shears
#        (x,y) -> (x, y+x^2) -> (x+(y+x^2)^3, y+x^2)
P = x + (y + x**2)**3
Q = y + x**2
for cval in [0, 2, sp.Rational(-5, 3)]:
    f = cval - t**3
    g = t - (cval - t**3)**2
    check("B. curved fibre of P = x+(y+x^2)^3, c = %s ; phi(t)=(c-t^3, t-(c-t^3)^2)"
          % cval, P, Q, f, g, True)

# ---- C. MUTATION: same shape, J nonconstant. A^1 component of a REDUCIBLE fibre
#        P = x + x^2 y (fibre {P=0} = {x=0} u {1+xy=0}), Q = y^2
check("C. MUTATION P = x + x^2*y, Q = y^2 ; C = {x=0} component of {P=0}  [NOT Keller]",
      x + x**2*y, y**2, sp.Integer(0)*t, t, False)

# ---- D. MUTATION: J nonvanishing on the component but nonconstant
check("D. MUTATION P = x, Q = x*y^2+y ; C = {x=1}, phi(t)=(1,t)  [NOT Keller]",
      x, x*y**2 + y, sp.Integer(1) + 0*t, t, False)
