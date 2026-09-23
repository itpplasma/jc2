"""Direct bivariate differentiation oracle for the auxiliary identity."""
import sympy as s
U,V,a=s.symbols('U V a', nonzero=True)
t=U*V**4
P=U**6*V**2*(t-a)**16
Q=U**9*V**3*(t-a)**24
F=-U*V*(t-a)*(11*t-13*a)/(52*a*a)
br=lambda f,g:s.diff(f,U)*s.diff(g,V)-s.diff(f,V)*s.diff(g,U)
assert s.factor(br(F,P)-P)==0
assert s.factor(br(s.Rational(2,3)*F,Q)-Q)==0
assert s.factor(br(P,Q))==0
# Mutating the auxiliary's constant term destroys its defining identity.
assert s.factor(br(F+U*V,P)-P)!=0
print('PASS: direct bivariate P/Q identities, dependent-face control, mutated auxiliary rejected')
