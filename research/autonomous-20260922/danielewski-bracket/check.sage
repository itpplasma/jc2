# Exact identity checks for proof.md. Global geometry is proved in the text.
R.<a,x,u,q,v,w,z,r,t> = PolynomialRing(QQ)
K = R.fraction_field()
f = x^2*(x-1)^2
g = a*(x-1)^2+x^2

def jac(A, B, X, Y):
    return A.derivative(X)*B.derivative(Y)-A.derivative(Y)*B.derivative(X)

# The two original charts: independent direct pullback of the rational form.
v0 = x^2*u
w0 = x^2*u^2-a*u
va = a+x^2*q
wa = x^2*q^2+a*q
assert x^2*w0 == v0*(v0-a)
assert x^2*wa == va*(va-a)
assert jac(x,v0,x,u) == x^2
assert jac(x,va,x,q) == x^2
assert K(va.subs(q=K(u-a/x^2))) == v0

# The original relation is an independent oracle for the polynomial inclusion.
IY = R.ideal(x^2*w-v*(v-a))
zi = (x-1)^2*v
ri = (x-1)^2*w-v
ti = (x-1)*v*ri
relations = [f*r-z*(z-g), (x-1)*t-z*r,
             (z-g)*t-x^2*(x-1)*r^2]
for h in relations:
    assert IY.reduce(h.subs(z=zi,r=ri,t=ti)) == 0

# Pullback computed in the original plane chart, not from the hypersurface law.
z0 = zi.subs(v=v0)
r0 = ri.subs(v=v0,w=w0)
assert f*r0 == z0*(z0-g)
assert jac(x,z0,x,u) == f

# Boundary chart after eliminating r; its derivative certifies the stated unit.
C = z^2*(z-g)-x^2*(x-1)^3*t
assert C.derivative(z) == z*(3*z-2*g)
assert C.subs(x=1,z=1) == 0
assert C.derivative(z).subs(x=1,z=1) == 1
omega_coefficient = -K(C.derivative(t))/(K(f)*C.derivative(z))
assert omega_coefficient == K(x-1)/(z*(3*z-2*g))
assert (omega_coefficient/K(x-1)).subs(x=1,z=1) == 1

# Inverse on the retained line at x=1 is checked using the original relation.
inverse_v = K(x^2*r)/(z-g)
assert IY.reduce((x^2*ri-v*(zi-g))) == 0

# Exact primitive: compute the transition defect and differentiate it directly.
c = x*(x-1)*(1-2*x)
ell = -2*(a+1)*x+3*a-1
rho = K(g)/f
primitive = -K(a)/x-K(1)/(x-1)
assert primitive.derivative(x) == rho
assert K(c)*rho-ell == primitive
assert -rho+primitive.derivative(x) == 0

# d[-u dx+d(cu-ell)] has coefficient +1 against dx wedge du.
alpha_dx = -u+c.derivative(x)*u-ell.derivative(x)
alpha_du = c
assert alpha_du.derivative(x)-alpha_dx.derivative(u) == 1

print('PASS: chart Jacobians, inclusion relations, boundary zero order, primitive gluing')
