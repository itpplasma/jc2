#!/usr/bin/env python3
"""Controls for packet P-INV-B-fibres-1 (A^1-component rigidity).

All computations are exact over QQ with sympy.  Each block prints a
CONTROL line, the data, and a PASS/FAIL against an oracle that is stated
independently of the theorem being tested (a directly computed degree of
Q restricted to an explicit parametrisation of the component).
"""
import sympy as sp

x, y, t, c, lam = sp.symbols('x y t c lam')

def J(P, Q):
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))

def deg_on_param(Q, px, py, par):
    """degree of Q restricted to the parametrised curve par -> (px,py)."""
    e = sp.simplify(sp.expand(Q.subs({x: px, y: py})))
    e = sp.Poly(sp.expand(e), par)
    return e.degree()

print("sympy", sp.__version__)
print()

# ---------------------------------------------------------------- CONTROL 1
# POSITIVE: genuine Keller pair (automorphism) with a rectified A^1 fibre.
print("CONTROL 1 (positive): F = (x, y + x^3)")
P, Q = x, y + x**3
print("  J(P,Q) =", J(P, Q), " constant:", J(P, Q).is_number)
for cv in [0, 1, -2, sp.Rational(3, 7)]:
    # fibre {P = cv} = {x = cv}, parametrised t -> (cv, t); it is A^1.
    d = deg_on_param(Q, sp.Integer(0)*t + cv, t, t)
    print("   c =", cv, " component {x=c} iso A^1, deg(Q|_C) =", d,
          "PASS" if d == 1 else "FAIL")
print()

# ---------------------------------------------------------------- CONTROL 2
# MUTATION: same fibre shape, non-constant Jacobian.
print("CONTROL 2 (mutation): F = (x, x*y^2 + y)  [NOT Keller]")
P, Q = x, x*y**2 + y
print("  J(P,Q) =", J(P, Q), " constant:", J(P, Q).is_number)
for cv in [0, 1, -2, sp.Rational(3, 7)]:
    d = deg_on_param(Q, sp.Integer(0)*t + cv, t, t)
    print("   c =", cv, " component {x=c} iso A^1, deg(Q|_C) =", d,
          "(theorem's conclusion d_C=1 FAILS)" if d != 1 else "(d_C=1)")
print("  where the proof breaks: with P-c = x-c, G = 1, the proof needs")
print("  G(c,y)*Q_y(c,y) = J|_{x=c} to be a nonzero CONSTANT in y; here")
for cv in [0, 1]:
    print("     J|_{x=%s} =" % cv, sp.expand(J(P, Q).subs(x, cv)))
print()

# ---------------------------------------------------------------- CONTROL 3
# MUTATION of the order-one step: P - c vanishing to order 2 on the line.
print("CONTROL 3 (mutation of step 3, order of vanishing):")
for P in [x**2, x**2*(1 + y), x**3 + x**2]:
    Qg = sp.Function('Q')(x, y)
    Jg = sp.diff(P, x) * sp.diff(Qg, y) - sp.diff(P, y) * sp.diff(Qg, x)
    print("  P =", P, " P-0 vanishes on {x=0} to order",
          sp.Poly(P, x).monoms()[-1][0],
          " -> J|_{x=0} =", sp.simplify(Jg.subs(x, 0)),
          "(identically 0: no Keller mate; step 3 is load-bearing)")
print()

# ---------------------------------------------------------------- CONTROL 4
# REDUCIBLE CONTROL: P = x(1+xy), fibre {P=0} = {x=0} u {xy=-1}.
print("CONTROL 4 (reducible control): P = x*(1+x*y) = x + x^2*y, c = 0")
P = x + x**2*y
print("  P_x =", sp.diff(P, x), " P_y =", sp.diff(P, y))
gb = sp.groebner([sp.diff(P, x), sp.diff(P, y)], x, y, order='lex')
print("  Groebner basis of (P_x,P_y) =", list(gb.exprs),
      "-> critical set empty" if list(gb.exprs) == [sp.Integer(1)] else "")
print("  factor(P - 0) =", sp.factor(P))
print("  component A = {x=0}: parametrise t -> (0,t); iso A^1")
print("  component B = {1+xy=0}: parametrise t -> (t,-1/t), t in C^*; iso C^*")
# do the two components meet?
print("  A cap B: solve x=0, 1+xy=0 ->",
      sp.solve([x, 1 + x*y], [x, y], dict=True), "(empty: Kaliman NOMULT ok)")
# generic symbolic Q: what does the Keller equation force on {x=0}?
Qs = sp.Function('Q')
Jg = sp.diff(P, x)*sp.Derivative(Qs(x, y), y) - sp.diff(P, y)*sp.Derivative(Qs(x, y), x)
print("  Keller equation: (1+2xy)*Q_y - x^2*Q_x = lam")
print("  restrict to x=0 :", sp.simplify(Jg.subs(x, 0)), "= lam")
print("  => Q_y(0,y) = lam constant => Q(0,y) = lam*y + const => deg(Q|_A) = 1")
print("  MATCHES the theorem (G(0,y) = (1+xy)|_{x=0} = 1).")
print()
# ---------------------------------------------------------------- CONTROL 5
# NEGATIVE control on CONTROL 4: a NON-Keller mate for the same P puts
# degree > 1 on the A^1 component, so the conclusion is not automatic.
print("CONTROL 5 (negative / mutation on the reducible control):")
P = x + x**2*y
for Q in [y, y**2, y**3 + x, x*y]:
    d = deg_on_param(Q, sp.Integer(0)*t, t, t)
    jj = J(P, Q)
    print("  Q =", Q, " J =", jj, " constant:", jj.is_number,
          " deg(Q|_{x=0}) =", d)
print("  -> with non-constant J the A^1 component carries degree 2,3,...:")
print("     d_C = 1 is a consequence of constancy of J, not of the fibre shape.")
print()

# ---------------------------------------------------------------- CONTROL 6
# The C^* component of CONTROL 4: unramifiedness alone already pins the
# shape of Q there (Laurent polynomial with nowhere-vanishing derivative).
print("CONTROL 6: unramified restriction to the C^* component {xy=-1}")
print("  Q|_B(t) = Q(t,-1/t) is a Laurent polynomial q(t); dP^dQ != 0 on B")
print("  forces q'(t) != 0 for all t in C^*, i.e. t*q'(t) is a monomial,")
print("  hence q(t) = a0 + am*t^m with m != 0, so deg(Q|_B) = |m| >= 1.")
print("  sanity: check that a non-monomial derivative does vanish somewhere:")
for q in [t**2 + t, t**3 - 3*t, t + 1/t]:
    dq = sp.simplify(sp.diff(q, t))
    zer = sp.solve(sp.numer(sp.together(dq)), t)
    print("   q =", q, " q' =", dq, " zeros in C^*:",
          [z for z in zer if z != 0])
print()

# ---------------------------------------------------------------- CONTROL 7
# Randomised check of the rectified identity  J|_{x=0} = G(0,y)*Q_y(0,y)
# for P - c = x*G.  This tests the algebra of step 4, not the theorem.
print("CONTROL 7 (randomised identity check, step 4 algebra):")
import random
random.seed(20260920)
ok = True
for k in range(8):
    G = sum(random.randint(-3, 3) * x**i * y**j
            for i in range(3) for j in range(3))
    Q = sum(random.randint(-3, 3) * x**i * y**j
            for i in range(3) for j in range(4))
    P = x * G                      # so P - 0 = x*G
    lhs = sp.expand(J(P, Q).subs(x, 0))
    rhs = sp.expand((G.subs(x, 0)) * sp.diff(Q, y).subs(x, 0))
    same = sp.simplify(lhs - rhs) == 0
    ok = ok and same
    print("   trial", k, " J|_{x=0} - G(0,y)Q_y(0,y) == 0 :", same)
print("  ALL PASS" if ok else "  FAIL")
