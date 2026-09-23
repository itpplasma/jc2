"""Exact check of the single C3-to-collapsed-fibre obstruction control."""
import sympy as S

s, t, a, b, z, U, V = S.symbols("s t a b z U V")


def p(x):
    return x**2 + x**3


def q(x):
    return 80*x**3 + 135*x**4 + 54*x**5


F = a*b
G = (-a**2/S.Integer(2) - a*b**3 - a*b**5/S.Integer(2)
     + b**6/S.Integer(6) + b**8/S.Integer(4) + b**10/S.Integer(10))
Q = -60*G
J = S.expand(S.diff(F,a)*S.diff(G,b) - S.diff(F,b)*S.diff(G,a))
assert S.expand(J - (a-b**3-b**5)**2) == 0
assert S.expand(F.subs(a,b**3+b**5) - p(b**2)) == 0
assert S.expand(Q.subs(a,b**3+b**5) - q(b**2)) == 0
integrality = (6*b**12 + 15*b**10 + 10*b**8 - 30*F*b**6
               - 60*F*b**4 + Q*b**2 - 30*F**2)
assert S.expand(integrality) == 0
print("PASS exact Jacobian, boundary restriction, and integrality identity")

# Direct resultant: independent of the following symmetric calculation.
Pdiff = S.cancel((p(s)-p(t))/(s-t))
Qdiff = S.cancel((q(s)-q(t))/(s-t))
resultant = S.factor(S.resultant(Pdiff,Qdiff,t))
assert S.expand(resultant - s**2*(3*s+2)**4*(36*s**2+30*s-5)) == 0
print("Collision resultant:", resultant)

# Complete homogeneous polynomials for the symmetric divided differences.
h = [S.Integer(1), U]
for k in range(2,5):
    h.append(S.expand(U*h[-1] - V*h[-2]))
Psym = h[2] + h[1]
Qsym = 80*h[2] + 135*h[3] + 54*h[4]
assert S.expand(Psym.subs({U:s+t,V:s*t})-Pdiff) == 0
assert S.expand(Qsym.subs({U:s+t,V:s*t})-Qdiff) == 0
assert S.expand(Psym.subs(V,U**2+U)) == 0
assert S.expand(Qsym.subs(V,U**2+U)+U*(3*U+4)**2*(6*U+5)) == 0
for usum in [S.Integer(0), -S.Rational(4,3)]:
    assert usum**2-4*(usum**2+usum) == 0
print("PASS symmetric calculation exhausts all off-diagonal collisions")

roots = [(-5+3*S.sqrt(5))/12, (-5-3*S.sqrt(5))/12]
for r in roots:
    assert S.simplify(p(r)-S.Rational(5,216)) == 0
    assert S.simplify(q(r)-S.Rational(125,432)) == 0
    assert S.simplify(S.diff(p(s),s).subs(s,r)) != 0
    assert r not in [S.Integer(0), -S.Rational(2,3)]
r0, r1 = roots
tangent = S.simplify(
    S.diff(p(s),s).subs(s,r0)*S.diff(q(s),s).subs(s,r1)
    - S.diff(q(s),s).subs(s,r0)*S.diff(p(s),s).subs(s,r1))
assert tangent == -225*S.sqrt(5)/32
print("Node:", (S.Rational(5,216),S.Rational(125,432)))
print("Node tangent determinant:", tangent)

critical = S.Poly(S.gcd(S.diff(p(s),s),S.diff(q(s),s)),s).monic().as_expr()
assert S.expand(critical-s*(s+S.Rational(2,3))) == 0
p1 = S.expand(p(z-S.Rational(2,3))-p(-S.Rational(2,3)))
q1 = S.expand(q(z-S.Rational(2,3))-q(-S.Rational(2,3))+40*p1+45*p1**2)
assert p1 == -z**2+z**3
assert q1 == -36*z**5+45*z**6
for c in [S.Integer(0), -S.Rational(2,3)]:
    fibre = S.Poly(S.gcd(p(s)-p(c),q(s)-q(c)),s).monic().as_expr()
    assert S.expand(fibre-(s-c)**2) == 0
print("PASS exactly two cusps, of types (2,3) and (2,5), in distinct singleton fibres")
print("PASS no-collapse hypotheses: both cusp parameters lie outside the unique node fibre")
print("Universal no-collapse conclusion uses the derivative argument in proof.md section 3")
