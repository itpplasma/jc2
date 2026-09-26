# Independent replay of the 3D control's Jacobian and fibre (docs/control-normalization.md, Theorem C)
from sympy import symbols, Matrix, expand, Rational
x,y,z=symbols('x y z')
h=1+x*y
a=h**3*z+y**2*h*(4+3*x*y); b=y+3*x*h**2*z+3*x*y**2*(4+3*x*y); c=2*x-3*x**2*y-x**3*z
J=expand(Matrix([a,b,c]).jacobian([x,y,z]).det()); print('Jacobian =',J)
for pt in [(0,0,Rational(-1,4)),(1,Rational(-3,2),Rational(13,2)),(-1,Rational(3,2),Rational(13,2))]:
    print(pt,[e.subs(dict(zip((x,y,z),pt))) for e in (a,b,c)])
