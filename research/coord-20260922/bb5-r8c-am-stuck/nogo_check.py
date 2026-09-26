"""Checks (sympy): (1) J(m^a, m^(1-a) Y) = a J(m,Y) for symbolic m, Y, a;
(2) the t-expansion of (t-R)S_f - R'S/2 = -k/(2a) forces 1/a = d/df G(R)
    (solve it for S of t-degree <= 2 with unknown s_j(f), generic R);
(3) the leading-form model numbers at N=(4,-19), E3=(1,-5)."""
import sympy as sp
f, u, a_, t, k = sp.symbols('f u a t k')
m, Y = sp.Function('m')(f, u), sp.Function('Y')(f, u)
J = lambda A, B: sp.diff(A, f)*sp.diff(B, u) - sp.diff(A, u)*sp.diff(B, f)
print("(1)", sp.simplify(J(m**a_, m**(1-a_)*Y) - a_*J(m, Y)) == 0)
R, a = sp.Function('R')(f), sp.Function('a')(f)
s = [sp.Function(f's{j}')(f) for j in range(3)]
S = sum(s[j]*t**j for j in range(3))
eq = sp.expand((t-R)*sp.diff(S, f) - sp.diff(R, f)*S/2 + k/(2*a))
co = sp.Poly(eq, t).all_coeffs()[::-1]  # t^0..t^3
# t^3: s2'=0 -> s2=c2 ; t^2: s1'=R's2/2 ; t^1: s0'=R s1'+R' s1/2
c2, c1, c0 = sp.symbols('c2 c1 c0')
sub = {s[2]: c2}
s1 = sp.integrate(sp.diff(R, f)*c2/2, f) + c1   # = c2 R/2 + c1
sub[s[1]] = s1
s0 = c2*3*R**2/8 + c1*R/2 + c0
chk = sp.simplify(sp.diff(s0, f) - (R*sp.diff(s1, f) + sp.diff(R, f)*s1/2))
t0 = sp.simplify(co[0].subs({s[0]: s0, s[1]: s1, s[2]: c2}).doit())
X = sp.symbols('X')
Ghat = -(2/k)*(c2*5*X**3/16 + c1*3*X**2/4 + c0*X/2)  # candidate primitive
res = sp.simplify(t0.subs(k/(2*a), 0) - 0)
lhs = sp.simplify(-(R*sp.diff(s0, f) + sp.diff(R, f)*s0/2))
print("(2) recursion ok:", chk == 0,
      "| t^0 eq is -k/(2a) = d/df[P(R)], P =",
      sp.factor(sp.integrate(lhs.subs(sp.diff(R, f), 1).subs(R, X), X)))
vN = lambda i, j: 4*i - 19*j
vE3 = lambda i, j: i - 5*j
print("(3) vN(u^2),vN(u^3),vN(f)=", vN(0, 2), vN(0, 3), vN(1, 0),
      "| J(u,f)=", J(u, f), "| N weight vN(u)+vN(f)+15 =", vN(0, 1)+vN(1, 0)+15,
      "| E3 weight vE3(u)+vE3(f)+4 =", vE3(0, 1)+vE3(1, 0)+4)
for z1 in range(5):
    z = (z1, 8-2*z1, z1); zp = (z1, 12-2*z1, z1)
    print("   z=", z, "p3,pN=", 2+2*z[0]+z[1], 6+7*z[0]+4*z[1]+z[2],
          "| z'=", zp, "q3,qN=", 3+2*zp[0]+zp[1], 9+7*zp[0]+4*zp[1]+zp[2])
