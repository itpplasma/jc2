# Exact source checks and hostile controls for the affine-slice theorem.
R.<x,y,z,al,be,ga,rr,ll,s,t> = PolynomialRing(QQ)
K = R.fraction_field()
h = 1+x*y
a = h^3*z+y^2*h*(4+3*x*y)
b = y+3*x*h^2*z+3*x*y^2*(4+3*x*y)
c = 2*x-3*x^2*y-x^3*z

def jac2(f,g,u,v):
    return f.derivative(u)*g.derivative(v)-f.derivative(v)*g.derivative(u)

J = matrix(R, [[f.derivative(u) for u in [x,y,z]] for f in [a,b,c]])
assert J.det() == -2
L = al*a+be*b+ga*c
E = L.derivative(z)
assert E == al*h^3+3*be*x*h^2-ga*x^3
assert jac2(x,h,x,y) == x
assert jac2(x,h-rr*x,x,y) == x

# Root-condition factorization and the discarded vertical surfaces.
Er = E.subs(ga=al*rr^3+3*be*rr^2)
E1 = al*(h^2+rr*x*h+rr^2*x^2)+3*be*x*(h+rr*x)
assert Er == (h-rr*x)*E1
assert K((h-rr*x).subs(y=rr-1/x)) == 0
L_on_vertical = K(L.subs(y=rr-1/x,ga=al*rr^3+3*be*rr^2))
assert L_on_vertical == (al*rr+2*be)/x+al*rr^2+4*be*rr

# Derive the residue form independently in rational coordinates (x,t,c).
# These inverse formulas follow by solving c and t=y+1/x.
y_inverse = t-1/x
z_inverse = K((2*x-3*x^2*y_inverse-ll)/x^3)
a_inverse = K(a.subs(y=y_inverse,z=z_inverse))
b_inverse = K(b.subs(y=y_inverse,z=z_inverse))
assert a_inverse == t^2+t/x-ll*t^3
assert b_inverse == 4*t+2/x-3*ll*t^2
assert K(c.subs(y=y_inverse,z=z_inverse)) == ll
assert K(L.subs(y=y_inverse,z=z_inverse)) == (
    al*t^2+4*be*t+(al*t+2*be)/x
    +ll*(ga-al*t^3-3*be*t^2))

# A general nonzero c fiber and both zero-fiber components.
assert K(c.subs(z=(2*x-3*x^2*y-ll)/x^3)) == ll
assert c == x*(2-3*x*y-x^2*z)
assert (2-3*x*y-x^2*z).subs(x=0) == 2
assert a.subs(x=0) == z+4*y^2
assert b.subs(x=0) == y
assert jac2(a.subs(x=0),b.subs(x=0),y,z) == -1
assert (a.subs(x=0)).subs(y=t,z=s-4*t^2) == s

# Negative guard: on the plane the logarithmic rational form is not regular.
assert K(jac2(s,t,s,t)/(s*t)).denominator() != 1

# Hostile carrier control: the reviewed Danielewski surface IS plane-dominated.
k = s^2*t+1
P = s*k*(3*k-2)
v = k^2*(k-1)
W = t*(3*k+1)/27
assert P^2*W == v*(v+4/27)
assert jac2(P,v,s,t) == P^2
assert K(jac2(P,v,s,t)/P^2) == 1
# Replacing its square denominator by a product creates a genuine pole.
assert K(jac2(P,v,s,t)/(P*v)).denominator() != 1

print('PASS: original map, residue coordinates, all exceptional strata, and carrier controls')
