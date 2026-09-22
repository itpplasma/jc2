"""Independent controls; universal assertions are reviewed in review.md."""
import sympy as s

x, y, z = s.symbols('x y z')
h = 1+x*y
G = s.Matrix([h**3*z+y**2*h*(4+3*x*y),
              y+3*x*h**2*z+3*x*y**2*(4+3*x*y),
              2*x-3*x**2*y-x**3*z])
assert s.expand(G.jacobian([x,y,z]).det()) == -2
points = [(0,0,-s.Rational(1,4)),
          (1,-s.Rational(3,2),s.Rational(13,2)),
          (-1,s.Rational(3,2),s.Rational(13,2))]
images = [G.subs(dict(zip([x,y,z],p))) for p in points]
assert len(set(points)) == 3
assert all(a == s.Matrix([-s.Rational(1,4),0,0]) for a in images)
# A mutation destroys the claimed collision.
assert G.subs({x:0,y:0,z:0}) != images[0]

# Real four-dimensional oracle for the complex shear's failure of convexity.
a,b,c,d = s.symbols('a b c d', real=True)
energy = ((a+c*c-d*d)**2+(b+2*c*d)**2+c*c+d*d)/2
H = s.hessian(energy,(a,b,c,d)).subs({a:-1,b:0,c:0,d:0})
assert H == s.diag(1,1,-1,3)

# Independent nonproper holomorphic control for the PS argument: w=0,
# z=(0,-t), target=0. Action is zero; derivative is (0,0,0,exp(-t)).
t,u,v = s.symbols('t u v', real=True)
phase = u*x*s.exp(-y)+v*s.exp(y)
grad = s.Matrix([s.diff(phase,k) for k in (x,y,u,v)])
path = {x:0,y:-t,u:0,v:0}
assert phase.subs(path) == 0
assert grad.subs(path) == s.Matrix([0,0,0,s.exp(-t)])
assert s.limit(s.exp(-t),t,s.oo) == 0
print('PASS: exact C3 collision/Jacobian and mutation; real Hessian; escaping zero-action control')
