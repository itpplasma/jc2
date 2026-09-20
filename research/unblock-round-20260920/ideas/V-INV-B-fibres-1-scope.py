#!/usr/bin/env python3
"""Adversarial scope probe of P-INV-B-fibres-1 section 5.1 'Reading of Control 2':
   packet claim: "J = 2xy+1 nowhere zero on {x=1} yet non-constant ...
                  constancy of J, not mere nonvanishing, is load-bearing."
Test 1: is J = 2xy+1 really nowhere zero on {x=1}?
Test 2: weakened hypothesis  J nowhere zero ON C (J non-constant) -> d_C = 1 ?"""
import sympy as sp
x, y, t = sp.symbols('x y t')
def J(P, Q):
    return sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))

print("sympy", sp.__version__); print()
print("TEST 1  packet's Control-2 gloss: J = 2xy+1 on the component {x=1}")
Jv = J(x, x*y**2 + y)
Jc = sp.expand(Jv.subs(x, 1))
print("   J =", Jv, "   J|_{x=1} =", Jc,
      "   zeros on the component:", sp.solve(Jc, y))
print("   J at (x,y)=(1,-1/2):", Jv.subs({x: 1, y: sp.Rational(-1, 2)}))
print("   -> packet's 'nowhere zero on {x=1}' is FALSE; J vanishes at (1,-1/2),")
print("      exactly the point where Q|_C ramifies (q' = 2t+1 vanishes at -1/2).")
print()
print("TEST 2  weakened hypothesis: J NON-CONSTANT but nowhere zero on C")
for (P, Q, c0) in [(x, y + x*y**2, 0), (x + x**2*y, y, 0), (x, y + x**3*y**4, 0)]:
    f, g = sp.Integer(c0) + 0*t, t
    Jv = J(P, Q); JC = sp.expand(Jv.subs({x: f, y: g}))
    q = sp.expand(Q.subs({x: f, y: g})); qp = sp.diff(q, t)
    print("   P =", P, " Q =", Q, " C = {x=%s}" % c0)
    print("      J =", Jv, " constant:", Jv.is_number, "  J|_C =", JC,
          " zeros on C:", sp.solve(JC, t) if not JC.is_number else [])
    print("      q =", q, " q' =", qp, " deg =", sp.Poly(q, t).degree(),
          " -> Theorem A conclusion holds:", sp.Poly(q, t).degree() == 1)
print()
print("CONCLUSION: the load-bearing hypothesis is nonvanishing of J ALONG C,")
print("not constancy of J.  Theorem A* (weakened): P,Q in C[x,y], C a closed")
print("irreducible curve iso A^1 inside {P=c} with J(P,Q) nowhere zero on C")
print("=> Q|_C is an isomorphism and E_C = 0.  Keller is the special case.")
