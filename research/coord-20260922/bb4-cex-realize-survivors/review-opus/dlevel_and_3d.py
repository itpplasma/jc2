"""Independent checks (different code path from tangent_config.py): (1) substitute the C2 parametrisation
into f1 (u-side, not t-side), multiplicities, smoothness at mutual points, ends; (2) 3D control: factor Delta."""
import sympy as sp
u,x,y,a,b,c=sp.symbols('u x y a b c')
X2=u**3-sp.Rational(5,6)*u**2+sp.Rational(5,6); Y2=u**2
h=sp.Poly(sp.expand(X2**3-Y2**2),u)
print('deg_u', h.degree(), 'sqf', [(p.degree(),m) for p,m in sp.sqf_list(h)[1]])
print('double root u=1 ->', (X2.subs(u,1),Y2.subs(u,1)))
# param injective off u=0: x(u)-x(-u)=2u^3
print('x(u)-x(-u) =', sp.expand(X2-X2.subs(u,-u)))
# smoothness at mutual points: C2 singular only where x'(u)=y'(u)=0
print('C2 singular params', sp.solve([sp.diff(X2,u),sp.diff(Y2,u)],u))
# gradient of f1 at (1,1) and C2 tangent at u=1 -> tangency
g1=sp.Matrix([3*x**2,-2*y]).subs({x:1,y:1}); tv=sp.Matrix([sp.diff(X2,u),sp.diff(Y2,u)]).subs(u,1)
print('grad f1 . C2-tangent at (1,1) =', (g1.T*tv)[0])
# ends: leading homogeneous parts
print('C1 end: y^2=x^3 top form x^3 -> [0:1:0];  C2: x~u^3,y~u^2 -> [1:0:0]; distinct')
D=4*b**2-4*c*b**3-64*a+72*a*b*c-108*a**2*c**2
print('3D control Delta factor_list:', sp.factor_list(D))
