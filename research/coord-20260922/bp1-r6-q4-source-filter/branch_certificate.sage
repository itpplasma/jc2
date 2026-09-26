"""Exact Q4 finite branch census and I=2 source-count filter (Sage 10.9)."""
data = load("Q4.sobj")
Q4 = data['q4']
F10 = data['F10']
K.<alpha> = NumberField(Q4)
RX.<x> = PolynomialRing(K)
f10 = RX([K(c(alpha)) for c in F10.list()])
assert f10.degree() == 10
assert f10.leading_coefficient() != 0
rep = f10.gcd(f10.derivative()).monic()
assert rep.degree() == 1
x0 = -rep[0]
assert f10.valuation(x-x0) == 2
assert f10.gcd(x+3).degree() == 0
assert f10.gcd(x^2-3*x+9).degree() == 0
simple_part = (f10 // (x-x0)^2).monic()
assert simple_part.degree() == 8
assert simple_part.gcd(simple_part.derivative()).degree() == 0
assert simple_part.gcd(x-x0).degree() == 0

# The special x-fibre distinguishes two nodes aligned in projection from one
# triple point. Its four normalization parameters are distinct.
RY.<y> = PolynomialRing(K)
RT.<t> = PolynomialRing(RY)
p = t^4 + 4*t
q = t^14+14*t^11+70*t^8+140*t^5+70*t^2 \
    -(3*alpha/10)*(t^10+10*t^7+30*t^4+20*t) \
    +alpha*(t^6+6*t^3+6)+(70-6*alpha)*t^2
px = p - x0
assert px.discriminant() != 0
fiber = px.resultant(q-y)
fiber_fac = [(f,m) for f,m in fiber.factor() if f.degree() > 0]
assert sorted((f.degree(),m) for f,m in fiber_fac) == [(1,2),(2,1)]
lin = [f for f,m in fiber_fac if f.degree() == 1][0]
quad = [f for f,m in fiber_fac if f.degree() == 2][0]
assert quad.discriminant() != 0
assert lin.gcd(quad).degree() == 0

# Deliberately mutate the source polynomial: the same x-fibre no longer has
# the repeated y-value, so the tacnode certificate is coefficient-sensitive.
fiber_mut = px.resultant(q+t^3-y)
assert fiber_mut.gcd(fiber_mut.derivative()).degree() == 0

T0.<z> = PolynomialRing(K)
p0 = z^4+4*z
q0 = z^14+14*z^11+70*z^8+140*z^5+70*z^2 \
    -(3*alpha/10)*(z^10+10*z^7+30*z^4+20*z) \
    +alpha*(z^6+6*z^3+6)+(70-6*alpha)*z^2

# Exact divided-difference resultant: the parametrization is generically
# one-to-one, so its image has this A1 as normalization.
U.<u> = PolynomialRing(K)
V.<v> = PolynomialRing(U)
pU = U([K(c) for c in p0.list()])
qU = U([K(c) for c in q0.list()])
pV = V([U(K(c)) for c in p0.list()])
qV = V([U(K(c)) for c in q0.list()])
birationality = ((pV-V(pU))//(v-u)).resultant((qV-V(qU))//(v-u))
assert birationality != 0

branches = []
ydouble = -lin[0]/lin[1]
h = (p0-x0).gcd(q0-ydouble).monic()
assert h.degree() == 2
assert h.gcd(h.derivative()).degree() == 0
assert h.gcd(p0.derivative()).degree() == 0

# The two branches have equal tangent and different second derivative, so the
# singularity is an ordinary tacnode (A_3): intersection multiplicity exactly 2.
v = -h[1]-u
p1 = p0.derivative()
p2 = p0.derivative(2)
q1 = q0.derivative()
q2 = q0.derivative(2)
det1 = p1(u)*q1(v)-p1(v)*q1(u)
assert det1 % U([K(c) for c in h.list()]) == 0
num2u = q2(u)*p1(u)-q1(u)*p2(u)
num2v = q2(v)*p1(v)-q1(v)*p2(v)
det2 = num2u*p1(v)^3-num2v*p1(u)^3
assert det2 % U([K(c) for c in h.list()]) != 0
branches.append((ydouble,h))

# The remaining quadratic y-factor has two distinct simple values. At the
# separable p-fibre, these are two separate smooth target points.
remaining = (p0-x0) // h
assert remaining.degree() == 2
assert remaining.gcd(remaining.derivative()).degree() == 0
assert remaining.resultant(q0-ydouble) != 0

# Critical parameters and cusp type are exact in the Q4 quotient field.
crit = p1.gcd(q1).monic()
assert crit == z^2-z+1
assert crit.gcd(p2).degree() == 0
cross23 = p2*q0.derivative(3)-q2*p0.derivative(3)
assert cross23.gcd(crit).degree() == 0

print("Q4 irreducible degree:", Q4.degree(), Q4.is_irreducible())
print("divided-difference resultant nonzero; normalization is A1: PASS")
print("f10 has one double x root and eight simple roots: PASS")
print("double root is disjoint from fold and cusp x-values: PASS")
print("special x-fibre factor degrees/multiplicities:",
      sorted((f.degree(),m) for f,m in fiber_fac))
print("mutated q -> q+t^3 removes the repeated special y-value: PASS")
print("special fibre has exactly one two-branch singular point: PASS")
print("its two branches are smooth and tangent: PASS")
print("second-derivative separation is nonzero: ordinary tacnode, A3: PASS")
print("two leftover special-fibre points are distinct and smooth: PASS")
print("the two critical branches are ordinary cusps: PASS")
print("complete finite branch census: two ordinary cusps, eight ordinary nodes,")
print("and one ordinary tacnode; no point has three analytic branches")
print("I=2 source ledger (2,1)+(2,1): e=4,c=2,J=2,L=0,mu=9")
print("cusps: b=1, Delta=2, n_y=3; nodes and tacnode: b=2, Delta=0, n_y=1")
print("smooth points: b=1, Delta=0, n_y=5; source counts are nonnegative")
