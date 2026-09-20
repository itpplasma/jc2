"""Controls for packet P-INV-D-construction-1.

Positive control  : (x,y) and the shear (x, y+x^N): mu=1, Cbar=B, no missing divisor.
Positive control 2: (x, y^2): finite, Cbar=B, no missing divisor (s=0).
Negative control  : F_2 = (x, xy^2+y), NON-Keller.  Y = Spec C[u,v,z]/(z^2+z-uv),
                    E = {u=0, z=-1}.  Shows v_E(P)=+1>0 and P|_E constant, i.e.
                    the exact failure of Theorem 2 (ii) when Chau's m'_i r >= 1 is dropped.
Mutation control  : drop Chau (allow deg_P(h_i)=0) -> (ii) fails, witnessed by F_2.
Lemma J control   : v_E(dx^dy) = e_E - 1 - v_E(J)  (Keller form v_E(dx^dy)=e_E-1).
"""
import sympy as sp

x, y, u, v, z, w, t, N = sp.symbols('x y u v z w t N')

def jac(P, Q, a, b):
    return sp.simplify(sp.diff(P,a)*sp.diff(Q,b) - sp.diff(P,b)*sp.diff(Q,a))

print("sympy", sp.__version__)
print("=== POSITIVE CONTROL 1: identity and shear ===")
print("J(x,y)          =", jac(x, y, x, y))
print("J(x, y+x**5)    =", jac(x, y+x**5, x, y))
print("both Keller, mu=1, A=Cbar=B, no E_j: (i),(ii) vacuously true; "
      "every divisorial valuation at infinity is unconstrained.")

print()
print("=== POSITIVE CONTROL 2: (x, y**2), finite non-etale ===")
print("J(x,y**2)       =", jac(x, y**2, x, y), " (vanishes on y=0, not Keller)")
print("A = C[x,y^2]; C[x,y] is integrally closed and finite over A (basis 1,y),")
print("so Cbar = C[x,y] = B, Spec B = Y, no missing divisor.  (i) reads B = B.")

print()
print("=== NEGATIVE CONTROL: F_2 = (x, x*y**2+y) ===")
P2, Q2 = x, x*y**2 + y
print("J(P2,Q2)        =", jac(P2, Q2, x, y), "  -> NOT constant, F_2 is not Keller")
# integrality of z = xy
rel = sp.expand((x*y)**2 + (x*y) - P2*Q2)
print("z=xy: z^2+z-uv with (u,v)=(P2,Q2) gives", rel, " -> z integral over A, deg 2")
# Y smooth
F = z**2 + z - u*v
grad = [sp.diff(F, s) for s in (u, v, z)]
sol = sp.solve([F] + grad, [u, v, z], dict=True)
print("singular points of Y: solve(F=0, grad F=0) ->", sol, " -> Y is SMOOTH, hence normal")
print("Cbar = C[u,v,z]/(z^2+z-uv) = A + A z is finite over A, normal, Frac = C(x,y)")
print("   (y = z/u), so it IS the integral closure; mu = [L:K] = 2.")

# exact local parametrisation of Y along E = {u=0, z=-1}: put w = z+1, use (v,w) as
# local coordinates, u = w(w-1)/v.  Then v_E = ord_w.
xw = w*(w-1)/v
yw = v/w
print()
print("local chart of Y along E: (x,y) = (w(w-1)/v, v/w); v_E = ord_w")
print("   check x*y - z :", sp.simplify(xw*yw - (w-1)))
print("   check x*y**2+y - v :", sp.simplify(sp.expand(xw*yw**2 + yw) - v))

def ordw(expr):
    """order in w of a rational function of (v,w), i.e. v_E on the chart (v,w)."""
    e = sp.cancel(sp.together(sp.expand(expr)))
    num, den = sp.fraction(e)
    def mult(poly):
        if poly == 0:
            return None
        P = sp.Poly(sp.expand(poly), w)
        cs = P.all_coeffs()[::-1]   # ascending
        for i, c in enumerate(cs):
            if sp.simplify(c) != 0:
                return i
        return None
    a, b = mult(num), mult(den)
    if a is None:
        return None
    return a - (b or 0)

tests = {'x': xw, 'y': yw, 'x*y': xw*yw, 'x*y**2+y': sp.expand(xw*yw**2+yw),
         'x*y+1': xw*yw+1, 'x*y**2': xw*yw**2, 'J=1+2xy': 1+2*xw*yw}
print("   valuations v_E:")
for k, e in tests.items():
    print("     v_E(%-10s) = %s" % (k, ordw(e)))
print("   => v_E(x)=+1 > 0 and x|_E = 0 is CONSTANT: (ii) FAILS for F_2.")
print("   => v_E(x*y+1)=1 but min(v_E(xy),v_E(1))=0: v_E is NOT a monomial valuation.")
print("   => v_E(x*y**2+y)=0 but each monomial has v_E=-1: cancellation, non-monomial.")

# Lemma J control on F_2
Jx = sp.Matrix([[sp.diff(xw, v), sp.diff(xw, w)], [sp.diff(yw, v), sp.diff(yw, w)]]).det()
Ju = sp.Matrix([[sp.diff(xw, v), sp.diff(xw, w)], [sp.diff(v, v), sp.diff(v, w)]]).det()
print()
print("=== LEMMA J CONTROL (v_E(dx^dy) = e_E - 1 - v_E(J)) ===")
print("  d(x)^d(y)  = (%s) dv^dw,  ord_w = %s" % (sp.simplify(Jx), ordw(sp.simplify(Jx))))
print("  d(P)^d(Q)  = (%s) dv^dw,  ord_w = %s" % (sp.simplify(Ju), ordw(sp.simplify(Ju))))
print("  e_E = v_E(u) = %s   (u is the local equation of h={u=0} at its generic point)" % ordw(xw))
print("  v_E(J) = %s" % ordw(1+2*xw*yw))
print("  check: v_E(dx^dy) = e_E - 1 - v_E(J)  ->  %s = %s - 1 - %s"
      % (ordw(sp.simplify(Jx)), ordw(xw), ordw(1+2*xw*yw)))

print()
print("=== MUTATION CONTROL: drop Chau's m'_i r >= 1 ===")
print("h = pi(E) = {u=0}, parametrised v |-> (0,v).  P|_h = u|_h = 0,")
print("so deg_P(h) = 0, i.e. 'm' r = 0'.  With Chau (m'_i r >= 1) this is impossible;")
print("without it, v_E(P) = 1 > 0 is realised.  So (ii) is FALSE without Chau: the")
print("Keller hypothesis enters exactly through Chau's parametrisation degrees.")

print()
print("=== MEMBERSHIP CONTROL for Theorem 1 (i) on F_2 ===")
print("Cbar = C[u,v,z] = C[x, xy^2+y, xy].  Claim (i): Cbar = {f in C[x,y] : v_E(f)>=0}.")
for f, name in [(x, 'x'), (x*y, 'xy'), (x*y**2+y, 'xy^2+y'), (y, 'y'), (x*y**2, 'xy^2'),
                (x**2*y**3, 'x^2y^3'), (x**3*y**2, 'x^3y^2')]:
    fw = sp.expand(f.subs({x: xw, y: yw}))
    print("   f=%-8s v_E=%2s" % (name, ordw(fw)))
print("   monomials: v_E(x^i y^j) = i-j, and x^i y^j = u^{i-j} z^j in Cbar iff i>=j. OK")
print("   xy^2 = v - y has v_E=-1 and is NOT in Cbar (since y is not). OK")
