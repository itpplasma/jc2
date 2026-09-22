"""Exact controls for the independent de Rham projection audit.

Run with ``sage -python``. The trace is computed in the integral basis
(1,W,V), independently of the candidate's companion basis (1,t,t^2).
The ramified Reynolds control tests the necessity of the Keller hypothesis.
"""

from sage.all import QQ, PolynomialRing, identity_matrix, matrix

R = PolynomialRing(QQ, names=("a", "b", "c"))
a, b, c = R.gens()
K = R.fraction_field()
I = identity_matrix(K, 3)
MW = matrix(K, [[0, 0, 2*a*c], [1, 2, -b], [0, c, 0]])
MV = matrix(K, [[0, 2*a*c, -4*a], [0, -b, 2*a], [1, 0, -b]])

# Reconstruct multiplication from the three integral relations.
assert MW*MV == MV*MW
assert MW**2 == 2*MW+c*MV
assert MW*MV == -b*MW+2*a*c*I
assert MV**2 == 2*a*MW-b*MV-4*a*I
Delta = 4*b**2-4*c*b**3-64*a+72*a*b*c-108*a**2*c**2
Mx = 2*c*(3*MW**2-4*MW+b*c*I).inverse()
assert Mx.trace() == 0
trace_square = (Mx**2).trace()
assert trace_square == 8*(4-3*b*c)/Delta
assert trace_square.subs({b: 0, c: 1}) == -8/(a*(27*a+16))
assert trace_square.denominator().degree() > 0

# Independent elimination oracle: eliminate t from g(t) and X*g'(t)-2.
T = PolynomialRing(K, names=("t", "X"))
t, X = T.gens()
g = c*t**3-2*t**2+b*t-2*a
resultant = g.resultant(X*g.derivative(t)-2, t)
charpoly_numerator = -Delta*X**3+4*(4-3*b*c)*X-8*c
assert resultant == c*charpoly_numerator
# Newton's second identity: zero first trace makes trace(x^2)=-2*e_2.
assert -2*(-4*(4-3*b*c)/Delta) == trace_square

# A normalization mutation changes the second trace and must be rejected.
assert ((Mx/2)**2).trace() != trace_square

# Independently link the cubic field to the actual whole polynomial source.
C3 = PolynomialRing(QQ, names=("u", "v", "w"))
u, v, w = C3.gens()
K3 = C3.fraction_field()
h3 = 1+u*v
A3 = h3**3*w+v**2*h3*(4+3*u*v)
B3 = v+3*u*h3**2*w+3*u*v**2*(4+3*u*v)
C3_coordinate = 2*u-3*u**2*v-u**3*w
source_map = (A3, B3, C3_coordinate)
assert matrix(C3, [[f.derivative(q) for q in (u,v,w)] for f in source_map]).det() == -2
t3 = K3(v+1/u)
assert C3_coordinate*t3**3-2*t3**2+B3*t3-2*A3 == 0
assert u*(3*C3_coordinate*t3**2-4*t3+B3) == 2
for point in [(0,0,-QQ(1)/4), (1,-QQ(3)/2,QQ(13)/2), (-1,QQ(3)/2,QQ(13)/2)]:
    substitution = dict(zip((u,v,w), point))
    assert tuple(f.subs(substitution) for f in source_map) == (-QQ(1)/4,0,0)

# Ramified positive control: R0=Q[x^2,y] is proper in Q[x,y], but averaging
# the involution x -> -x gives an R0-linear polynomial cochain retraction.
S = PolynomialRing(QQ, names=("x", "y"))
x, y = S.gens()

def reflect(f):
    return f.subs({x: -x})

def project0(f):
    return (f+reflect(f))/2

def project1(form):
    u, v = form
    return ((u-reflect(u))/2, (v+reflect(v))/2)

def project2(f):
    return (f-reflect(f))/2

def d0(f):
    return (f.derivative(x), f.derivative(y))

def d1(form):
    u, v = form
    return v.derivative(x)-u.derivative(y)

for i in range(7):
    for j in range(5):
        f = x**i*y**j
        assert project1(d0(f)) == d0(project0(f))
        for form in [(f, S.zero()), (S.zero(), f)]:
            assert d1(project1(form)) == project2(d1(form))
            assert project1(project1(form)) == project1(form)
        assert project0(project0(f)) == project0(f)
        assert project2(project2(f)) == project2(f)
        for coefficient in [x**2, y, x**2*y+1]:
            assert project0(coefficient*f) == coefficient*project0(f)
            assert project2(coefficient*f) == coefficient*project2(f)

assert project0(x) == 0 and project0(x**2) == x**2
assert project0(x*x) != project0(x)*project0(x)
assert d0(x**2)[0] == 2*x  # Nonconstant Jacobian: the Keller hypothesis fails.
print("PASS: integral-basis trace, independent elimination, normalization mutation, and ramified cochain control")
