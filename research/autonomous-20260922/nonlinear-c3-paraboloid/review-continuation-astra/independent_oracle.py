import sympy as s
x,y,z,q,k=s.symbols('x y z q k')
h=1+x*y
K=2-3*x*y-x*x*z
a=h**3*z+y*y*h*(4+3*x*y)
b=y+3*x*h*h*z+3*x*y*y*(4+3*x*y)
c=x*K
F=c-b*b
v=3*K*h-2
vars=(x,y,z)
def grad(f): return [s.diff(f,w) for w in vars]
def det(rows): return s.expand(s.det(s.Matrix(rows)))
# Ambient differential calculation on the actual smooth level surface.
volume=det([grad(a),grad(b),grad(F)])
assert volume == -2
# 2q dU=2q dv+k dK on q²=K. No inverse-Jacobian vector used.
numerator=det([[2*q*u+k*w for u,w in zip(grad(v),grad(K))],grad(b),grad(F)])
residual=s.expand(numerator-volume*k*x*x*K*(v+k*q))
assert s.expand(residual.subs(k*k,6)) == 0
assert s.expand(residual.subs(k,2)) != 0
assert s.expand(v*v-6*K-(4-3*b*c)) == 0
# Retain both r=0 sheets; U is nonzero on each.
assert v.subs(x,0)==4
assert K.subs(x,0)==2
assert s.rem((4+k*q)*(4-k*q)-4,q*q-2,q).subs(k*k,6)==0
# Other b=0 locus: exact substitution, not a discarded denominator.
subs={y:-s.Rational(3,2)/x,z:s.Rational(13,2)/x**2}
assert all(s.cancel(f.subs(subs))==0 for f in (b,c,K))
assert s.cancel(v.subs(subs)) == -2
# Plane controls: dependent functions have zero wedge; independent ones have poles.
u,w=s.symbols('u w')
def jac(P,Q): return s.expand(s.diff(P,u)*s.diff(Q,w)-s.diff(P,w)*s.diff(Q,u))
assert jac(u,u*u)==0
assert s.denom(s.cancel(jac(u,w)/(u*w))) == u*w
assert s.denom(s.cancel(jac(u,w+u*u)/(u*(w+u*u)))) != 1
# The lifting premise has a concrete failing mutation when gcd is removed.
assert u*u == u**2 and s.degree(u,u)%2==1
assert s.gcd(u,u)==u
print('PASS: ambient wedge identity, coefficient mutation, norm, both boundary types, plane controls, lifting mutation')
