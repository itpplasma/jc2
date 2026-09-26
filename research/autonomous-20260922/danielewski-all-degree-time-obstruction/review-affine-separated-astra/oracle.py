"""Independent critical-locus oracle: direct plane-chart gradient ideals over QQ."""
import sympy as s
x,u,z=s.symbols('x u z')
w=x*x*u*u-2*u
samples=[('additive', 3*w*w+x+x*x),
         ('simple coefficient', (x-1)*w*w+x),
         ('multiple coefficient', (x-1)**5*w*w+x),
         ('constant coefficient', w*w+x)]
for name,F in samples:
    basis=s.groebner([s.diff(F,x),s.diff(F,u),z*x-1],u,z,x,domain=s.QQ)
    assert not basis.contains(s.Integer(1)), name
# Unit gradient ideal is the independent negative behavioral control.
F=x+x*x*u**3
assert s.groebner([s.diff(F,x),s.diff(F,u)],u,x,domain=s.QQ).contains(s.Integer(1))
# A mutation deleting the nonlinear coefficient also has no critical point.
assert s.groebner([s.diff(x,x),s.diff(x,u),z*x-1],u,z,x,domain=s.QQ).contains(s.Integer(1))
print('PASS: four proper localized gradient ideals; one-root and deletion controls are unit ideals')
