# Exact identity checks for continuation-max.md.
# The universal plane-dominance exclusion is the proof, not a finite search.

R.<x,y,z> = PolynomialRing(QQ)
h = 1+x*y
K = 2-3*x*y-x^2*z
a = h^3*z+y^2*h*(4+3*x*y)
b = y+3*x*h^2*z+3*x*y^2*(4+3*x*y)
c = 2*x-3*x^2*y-x^3*z
v = 3*K*h-2
variables = (x,y,z)
Jac = matrix(R, [[f.derivative(w) for w in variables] for f in (a,b,c)])
assert Jac.det() == -2
assert c == x*K

# Independent carrier calculation: the original inverse-Jacobian vector,
# not differentiation of the rational chart used in the proof.
db = vector(R, [b.derivative(w) for w in variables])
dc = vector(R, [c.derivative(w) for w in variables])
delta_vector = db.cross_product(dc)/(-2)
def delta(f):
    return sum(delta_vector[i]*f.derivative(variables[i]) for i in range(3))

assert delta(a) == 1
assert delta(b) == 0
assert delta(c) == 0
assert delta(c-b^2) == 0
assert delta(x) == -v*x^3
assert delta(K) == v*x^2*K
assert delta(v) == 3*x^2*K
assert v^2-6*K == 4-3*b*c

# The original rational identities, without silently setting c=b^2.
L = R.fraction_field()
t = L(h)/x
D = 3*c*t^2-4*t+b
assert c*t^3-2*t^2+b*t-2*a == 0
assert x*D == 2
assert 3*c*t-2 == v

# Exact quadratic coefficient field and the proposed logarithmic numerator.
Qk.<k> = QuadraticField(6)
A.<r,q,H> = PolynomialRing(Qk)
vv = 3*q^2*H-2
U = vv+k*q
V = vv-k*q
dv = 3*r^4*q^2
dq = vv*r^4*q/2
dU = dv+k*dq
assert dU == (k/2)*r^4*q*U
assert dU == (k/2)*r^3*(r*q)*U

# The normalized-cover equation; the norm identity is checked modulo it.
G = 3*q^2*H^2+r^3*q-4*H-2
assert U*V-(4-3*(r*q)^3) == 3*q^2*G

# Mutation: coefficient 2 does not provide the asserted logarithmic factor.
wrong_U = vv+2*q
wrong_derivative = dv+2*dq
assert wrong_derivative-r^4*q*wrong_U == r^4*q^2
assert wrong_derivative-r^4*q*wrong_U != 0

# Both retained r=0 lines are present: q^2=2 and h=1.
# Their two U values have product 4, so neither vanishes.
B.<q0> = PolynomialRing(Qk)
assert ((4+k*q0)*(4-k*q0)-4).mod(q0^2-2) == 0
assert R(a(x=0,y=0)) == z
assert R(b(x=0,y=0)) == 0
assert R(K(x=0,y=0)) == 2
assert R(v(x=0,y=0)) == 4

# The other b=0 component has q=0 and x invertible; no r=0 point is lost.
ys = -3/(2*L(x))
zs = 13/(2*L(x)^2)
evaluate = R.hom([L(x),ys,zs], L)
assert evaluate(b) == 0
assert evaluate(c) == 0
assert evaluate(K) == 0
assert evaluate(h) == -1/2
assert evaluate(v) == -2
assert evaluate(a) == -1/(4*L(x)^2)

# Degree-obstruction controls: the identity map has a genuine logarithmic
# pole, whereas dependent polynomials have zero wedge and are not excluded.
C.<s,t0> = PolynomialRing(QQ)
def jacobian(f,g):
    return f.derivative(s)*g.derivative(t0)-f.derivative(t0)*g.derivative(s)

assert jacobian(s,t0) == 1
identity_log_coefficient = C.fraction_field()(1)/(s*t0)
assert identity_log_coefficient.denominator() == s*t0
assert jacobian(s,s^2) == 0

# Coprimality is a necessary input to the lifting step: X=K0=B=s
# satisfies X*K0=B^2, but X is not a square. Our actual K0=2 modulo X
# forbids this mutation.
assert s*s == s^2
assert not s.is_square()
assert gcd(s,s) == s

print("PASS: original derivation, logarithmic identity, full boundary, and controls")
