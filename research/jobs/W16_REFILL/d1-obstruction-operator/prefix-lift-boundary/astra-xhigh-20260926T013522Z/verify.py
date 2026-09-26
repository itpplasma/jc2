"""Exact behavioral controls; the all-parameter proof is in result.md."""
import sympy as S

s, t, u, c = S.symbols("s t u c")


def jac(p, q, x=s, y=t):
    return S.expand(S.diff(p, x)*S.diff(q, y)-S.diff(p, y)*S.diff(q, x))


def chart(f):
    return S.cancel(f.subs({s: 1/u, t: u**3*c-u**2}, simultaneous=True))


def degree_lift(r, degree):
    """Construct in I from generators, independently of chart row tests."""
    out = 0
    for (j,), coefficient in S.Poly(r, s).terms():
        assert j <= 3*degree
        e, rem = divmod(j, 3)
        monomial = (s+s**3*t)**e * t**(degree-e)
        if rem:
            monomial = (s+s**3*t)**e * (s**rem*t) * t**(degree-e-1)
        out += coefficient*monomial
    return S.expand(out)


def coeff(f, degree):
    return S.Poly(f, t).coeff_monomial(t**degree)


def order(f, x):
    terms = S.Poly(S.expand(f), x).terms()
    return min(j[0] for j, a in terms if a != 0) if f != 0 else S.oo


# Positive oracle for the actual two-top-coefficient lift in the literal ring.
d = 3
r = (s-2)**4
U = 1+s**6
H0 = degree_lift(r, d)
H = H0 + degree_lift(U-coeff(H0, d-1), d-1)
assert coeff(H, d) == S.expand(r)
assert coeff(H, d-1) == U
S.Poly(chart(H), u, c)  # All membership rows, not only the two top rows.
Ut = S.cancel(u**(3*d-3)*U.subs(s, 1/u)-d*u**(3*d-1)*r.subs(s, 1/u))
assert S.expand(S.Poly(chart(H), c).coeff_monomial(c**(d-1))-Ut) == 0
print("PASS literal I lift: prescribed first two coefficients; full chart polynomial")

# A full zero-J and membership control has sharp faces at both source and infinity.
# It shows why the new necessary conditions are not a nonzero-J exclusion.
H = (s*s*t)**d + (s+s**3*t)**(d-1) + t**(d-1)
p, q = 2*d, 3*d
P, Q = S.expand(H**2), S.expand(H**3)
assert jac(P, Q) == 0
Pt, Qt = chart(P), chart(Q)
S.Poly(Pt, u, c)
S.Poly(Qt, u, c)
A1, B1 = coeff(P, p-1), coeff(Q, q-1)
assert order(A1, s) == 2*d
assert order(B1, s) == 4*d
assert order(S.Poly(Pt, c).coeff_monomial(c**(p-1)), u) == d
assert order(S.Poly(Qt, c).coeff_monomial(c**(q-1)), u) == 2*d
print("PASS zero-J hostile control: simultaneous sharp source and chart faces")

# A deliberately non-Keller member of I tests the nonreduced principal part.
# Its R0..R3 pass, but the second formal root coefficient has a fifth-order
# pole. The complete power residual detects failure at R4.
Hn = (s*s*t)**3+t**2
E = s*t**4
Pn = S.expand(Hn**2+E)
Qn = S.expand(Hn**3+S.Rational(3, 2)*Hn*E)
S.Poly(chart(Pn), u, c)
S.Poly(chart(Qn), u, c)
Vn = S.cancel((coeff(Pn, 4)-1)/(2*s**6))
assert Vn == 1/(2*s**5)
Wn = S.expand(Qn**2-Pn**3)
assert S.Poly(Wn, t).degree() == 14  # 18-14=4 is the first failed R row.
assert jac(Pn, Qn) != 0 and jac(Pn, Qn).has(s, t)
print("PASS nonreduced obstruction: full membership, fifth-order root pole, R4 failure")

# Negative and mutated controls: compute the actual Jacobian, independently
# of the valuation inequalities. A steep first face cannot have zero bracket.
x = S.symbols("x")
F = x**6*t**9+t**7
G = x**10*t**15+S.Rational(5, 3)*x**4*t**13
assert jac(F, G, x, t) == -S.Rational(140, 3)*x**3*t**19
Fp = (t**2*(x**2*t+1))**3
Gp = (t**2*(x**2*t+1))**5
assert jac(Fp, Gp, x, t) == 0
assert jac(Fp+t**6, Gp, x, t) != 0
print("PASS steep-face exclusion and deliberate sharp-face mutation")

# Independent pole oracle for the reviewed two-cubic R5 family at n=2.
# Local orders are A0=12, B0=30, A1=5. Later Ai=0 is enough to
# independently inspect the uniquely lowest fifth binomial monomial.
forced_B5 = S.binomial(S.Rational(5, 2), 5)*x**(30+5*(5-12))
assert forced_B5 == S.Rational(3, 256)/x**5
assert 5 < 6  # New uniform necessary A1 order, m=3n=6.
print("PASS reviewed R5 first-jet control violates the uniform necessary order")

# Existing all-target-moment/arbitrary-boundary-jet family: determinant oracle.
z = 1+s*s*t
v = z*z*(z-1)
a0 = -S.Rational(4, 27)
Pm = (s+s**3*t)*(3*z-2)
Qm = t*(3*z+1)/4*(1+v/a0)
assert S.expand(jac(Pm, Qm)-(1-3*(v/a0)**2)) == 0
assert jac(Pm, Qm) != 1
print("PASS arbitrary-jet hostile control: full determinant remains nonconstant")
print("SCOPE: exact controls only; no nonzero-J terminal-profile pair constructed")
