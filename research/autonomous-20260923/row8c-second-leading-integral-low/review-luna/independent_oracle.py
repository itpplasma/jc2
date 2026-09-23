import sympy as S

B, w, Z = S.symbols('B w Z')
h0, h1, h2, h3 = S.symbols('h0 h1 h2 h3')
# Invert Z=u/t+d+O(t) directly, with u^6=a and d=u*b/(6a).
u = S.symbols('u', nonzero=True)
a = B**6*(B-1)**4
b = B**3*(B-1)**3*(h0+h1*B+h2*B**2+h3*B**3)
d = S.cancel(u*b/(6*a))
# Substitute t=u/Z+c/Z^2, compare the coefficient of Z^-1 in
# Z = u/t + d + O(t), which fixes c=u*d.
c = S.simplify(u*d)
# Algebraic check of the inverse coefficient, using the exact truncated reciprocal.
t2 = u/Z + c/Z**2
expr = u/t2 + d
assert S.limit(expr-Z, Z, S.oo) == 0
v2 = S.factor(c)
# Normalize u=B*w^2, B=w^3+1; compare with the coefficient formula.
subs = {B: w**3+1, u: (w**3+1)*w**2}
assert S.factor(v2.subs(subs) - (h0+h1*(w**3+1)+h2*(w**3+1)**2+h3*(w**3+1)**3)*w/6/(w**3+1)) == 0

# Pull the second differential to the w-line.  Its logarithmic residue at
# the three ramification points over B=0 is computed by local Laurent series.
h = h0+h1*B+h2*B**2+h3*B**3
omega_w = S.cancel((h*w/(6*B**2)).subs(B,w**3+1) * 3*w**2)
residues = [S.residue(omega_w, w, root) for root in S.solve(w**3+1, w)]
expected = [S.simplify(root*(h1-h0/3)/6) for root in S.solve(w**3+1,w)]
assert all(S.simplify(x-y)==0 for x,y in zip(residues,expected))

# Check sufficiency on generators of the residue-zero affine family:
# h=h0(1+B/3)+B^2 H, for H=1,B,B^2.
for H in (1, B, B**2):
    hc = h0*(1+B/3)+B**2*H
    omega = S.cancel((hc*w/(6*B**2)).subs(B,w**3+1)*3*w**2)
    primitive = h0*w**4/(6*(w**3+1)) + S.integrate((w**3)*S.sympify(H).subs(B,w**3+1)/2, w)
    assert S.cancel(S.diff(primitive,w)-omega)==0

# The former second-layer control has h=-2B and nonzero residue at w=-1.
hold = -2*B
omega_old = S.cancel((hold*w/(6*B**2)).subs(B,w**3+1)*3*w**2)
assert S.residue(omega_old,w,-1) == S.Rational(1,3)
print('PASS independent inverse coefficient, three residue branches, residue-zero primitives, old-control obstruction')
