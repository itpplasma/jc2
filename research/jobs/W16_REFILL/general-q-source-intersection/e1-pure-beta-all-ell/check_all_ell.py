"""Checks for e1-pure-beta-all-ell/result.md (q=2, e=1, beta=w^2)."""
import sympy as sp

x, y, u, c, z, xp, t = sp.symbols('x y u c z xp t')
X = u**-2; Y = u**3*c - u                      # chart (1), q=2
Z = x*y**2; B = x*(Z - 1)
sub = lambda f: sp.expand(sp.simplify(f.subs({x: X, y: Y}, simultaneous=True)))
ok = []
# 1. generators of I_2 regular on chart; relation Y^2 B = Z(Z-1)
for g in (y, Z, B):
    e = sub(g); ok.append(sp.denom(sp.together(e)) == 1)
ok.append(sp.expand(y**2*B - Z*(Z - 1)) == 0)
# 2. second Danielewski chart: x' = (Z-1)/y^2 = x - y^-2 is regular on (u,c)
xprime = sp.simplify((sub(Z) - 1)/sub(y)**2)
ok.append(sp.simplify(xprime - (u**2*c**2 - 2*c)/(u**2*c - 1)**2) == 0)
ok.append(sp.simplify(sub(x - y**-2) - xprime) == 0)
# 3. membership <=> F(x'+y^-2, y) polynomial: test on generators and a non-member
def second_chart_poly(f):
    g = sp.expand(f.subs(x, xp + y**-2))
    return all(m.as_powers_dict()[y] >= 0 for m in sp.Add.make_args(g))
ok += [second_chart_poly(g) for g in (y, Z, B, B*y + Z**3)]
ok.append(not second_chart_poly(x))            # x is not a member
# 4. omega-Jacobian: J_{x,y} in (y,z) coords, x=z/y^2 ; graded row formula
J = lambda f, g: sp.diff(f, x)*sp.diff(g, y) - sp.diff(f, y)*sp.diff(g, x)
Jw = lambda f, g: y**2*(sp.diff(f, y)*sp.diff(g, z) - sp.diff(f, z)*sp.diff(g, y))
f1, g1 = y*Z**2 + B, B**2*y + Z
lhs = sp.expand(J(f1, g1).subs(x, z/y**2)); fz = lambda f: f.subs(x, z/y**2)
ok.append(sp.simplify(lhs + Jw(fz(f1), fz(g1))) == 0)   # J_xy = -J_omega
p, q = sp.Function('p')(z), sp.Function('q')(z); a, b = sp.symbols('a b')
row = Jw(y**(-a)*p, y**(-b)*q)
ok.append(sp.simplify(row - y**(1 - a - b)*(b*sp.diff(p, z)*q - a*p*sp.diff(q, z))) == 0)
# 5. chart Jacobian constant: J_{u,c}(X,Y) = -2
ok.append(sp.simplify(sp.diff(X, u)*sp.diff(Y, c) - sp.diff(X, c)*sp.diff(Y, u)) == -2)
# 6. Euler field is pullback of target Euler field for ANY constant-J pair (control
#    with a genuine automorphism pair, J=1): V(P)=hP, V(Q)=kQ identically
h, k = sp.symbols('h k')
P0, Q0 = x + y**3, y + (x + y**3)**2
kap = sp.simplify(J(P0, Q0))
U = (h*P0*sp.diff(Q0, y) - k*Q0*sp.diff(P0, y))/kap
W = (k*Q0*sp.diff(P0, x) - h*P0*sp.diff(Q0, x))/kap
ok.append(sp.expand(U*sp.diff(P0, x) + W*sp.diff(P0, y) - h*P0) == 0)
ok.append(sp.expand(U*sp.diff(Q0, x) + W*sp.diff(Q0, y) - k*Q0) == 0)
# 7. single-pair row s=1 impossibility identity: p^(b-1)*(b p'q - a p q') ... (p^b q^-a)'
ok.append(sp.simplify(sp.expand(sp.diff(p**b*q**(-a), z)/(p**b*q**(-a))) - sp.expand((b*sp.diff(p, z)*q - a*p*sp.diff(q, z))/(p*q))) == 0)
# 8. controls: members with nonconstant J; non-member with J const
ok.append(sp.simplify(Jw(y, fz(B)) - (2*z - 1)) == 0)  # nonconstant J
ok.append(J(x, y) == 1 and not second_chart_poly(x))
# 9. involution sigma: z -> 1-z preserves y^2 b = z(z-1)
ok.append(sp.expand((z*(z - 1)).subs(z, 1 - z) - z*(z - 1)) == 0)
print(len(ok), all(ok), [i for i, v in enumerate(ok) if not v])
