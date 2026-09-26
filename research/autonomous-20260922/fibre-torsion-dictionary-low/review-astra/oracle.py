"""Independent generic-curve residue/primitive and special-component oracle."""
import sympy as s
x,u=s.symbols('x u')

# Parameterize first; alpha=-dx/x^2. A Laurent derivative has zero residue.
# This checks generic exactness independently of the author's quotient recurrence.
for n in range(13):
    coefficient=s.expand(-(u-x)**n/x**(2*n+2))
    assert s.residue(coefficient,x,0)==0
    primitive=s.integrate(coefficient,x)
    assert not primitive.has(s.log)
    assert s.cancel(s.diff(primitive,x)-coefficient)==0
assert s.residue(-1/x,x,0)==-1  # logarithmic generator remains nonzero

# On the special components, xy has distinct constants. Any expression
# p(u)+u*h has equal constants there, so xy cannot have this form.
y,z=s.symbols('y z')
source_u=x+x*x*y
component_maps=[{x:0,y:z},{x:z,y:-1/z}]
values=[s.cancel((x*y).subs(m,simultaneous=True)) for m in component_maps]
assert values==[0,-1]
assert all(s.cancel(source_u.subs(m,simultaneous=True))==0 for m in component_maps)
assert values[0]-values[1]==1

# Check the correction via a rational fixed-x lift, distinct from E0.
# E0-F=h*delta; the induced difference must be relatively exact.
delta=lambda f:s.expand(-x*x*s.diff(f,x)+(1+2*x*y)*s.diff(f,y))
fixed=lambda f:s.diff(f,y)/x**2
h=-(1-2*x*y)/x**2
T=lambda f:(1-2*x*y)*s.diff(f,x)+4*y*y*s.diff(f,y)+6*y*f
for f in [1+x, y, x*y, x*x+y**4]:
    assert s.cancel(T(f)-fixed(f)-delta(h*f))==0
    assert s.cancel(T(f)-fixed(f)+delta(h*f))!=0
print('PASS: generic Laurent primitives/residues, nonzero component jump, corrected connection and sign mutation')
