"""Exact author certificate for the sheared cubic-cover secant theorem.

Run: sage -python check_exact.py
Coefficient fields: QQ, QQ(s,t,b), and exact polynomial quotient rings.
The universal line claim is proved in proof.md; this is not finite sampling.
"""

from sage.all import QQ, PolynomialRing


R = PolynomialRing(QQ, names=("s", "t", "b"))
s, t, b = R.gens()
k = 1 + s**2 * t
P = s * k * (3 * k - 2)
v = k**2 * (k - 1)
W = t * (3 * k + 1) / 27
X = s + t**2
Y = t + X**2
H = s * t - QQ(2) / 3 * t**3 - X**3 / 3


def bracket(f, g):
    return f.derivative(s) * g.derivative(t) - f.derivative(t) * g.derivative(s)


assert P**2 * W == v * (v + QQ(4) / 27)
assert bracket(P, v) == P**2
assert bracket(P, W) == 2 * v + QQ(4) / 27
assert bracket(v, W) == 2 * P * W
assert bracket(X, Y) == 1
assert v.derivative(s) == 2 * P * t
assert v.derivative(t) == P * s
for z in (s, t):
    assert -v.derivative(z) == P * (-Y * X.derivative(z) - H.derivative(z))

# Mutated target coordinate fails the actual defining equation.
assert P**2 * (-W) != v * (v + QQ(4) / 27)

# Independent behavioural negative control: before the shear, s=0 is an
# injective line, because its full output is (0,0,4t/27).
assert P(s=0) == 0 and v(s=0) == 0 and W(s=0) == QQ(4) / 27 * t

# Derive both residual source sheets in the quadratic algebra. Its basis
# is 1,u, with conjugate sum 1-k and product k(k-1).
K = R.fraction_field()
Q = PolynomialRing(K, "h")
h = Q.gen()
A = Q.quotient(h**2 + (k - 1) * h + k * (k - 1), "u")
u = A.gen()
sp = A(P) / (u * (3 * u - 2))
tp = (u - 1) / sp**2
kp = 1 + sp**2 * tp
assert kp == u
assert sp * kp * (3 * kp - 2) == A(P)
assert kp**2 * (kp - 1) == A(v)
assert tp * (3 * kp + 1) / 27 == A(W)
Xp = sp + tp**2
Yp = tp + Xp**2


def norm(f):
    coeffs = f.lift().list() + [K(0), K(0)]
    a0, a1 = coeffs[:2]
    return a0**2 + a0 * a1 * (1 - k) + a1**2 * k * (k - 1)


G = norm(Yp - Y - b * (Xp - X))
GV = norm(Xp - X)
N, D = G.numerator(), G.denominator()
NV, DV = GV.numerator(), GV.denominator()
f = 3 * s**2 * t + 1
assert D == t**2 * (3 * s**2 * t + 4)**2 * f**8
assert DV == t * (3 * s**2 * t + 4) * f**4

# Exact residues at k=2/3. These encode the finite opposite-s sheet and
# the escaping t-sheet, including arbitrary intersection multiplicity.
assert (N - 2 * 3**10 * s * t**6 * (b - 2 * t**2)) % f == 0
assert (NV + 2 * 3**5 * s * t**3) % f == 0

# Symbolic line parameters: no sample replaces the quantified cases.
S = PolynomialRing(QQ, names=("bb", "cc", "z"))
bb, cc, z = S.gens()
tz = -z**2 + bb * z + cc
sz = z - tz**2
subst = R.hom([sz, tz, bb], S)
ng, dg = subst(N), subst(D)
assert (ng.degree(z), dg.degree(z)) == (106, 104)
assert ng.coefficient({z: 106}) == 3**11 * bb**2
assert dg.coefficient({z: 104}) == 3**10
ng0 = ng(bb=0)
assert ng0.degree(z) == 104
assert ng0.coefficient({z: 104}) == 3**11 * cc**2
ng00 = ng(bb=0, cc=0)
assert ng00.degree(z) == 94
assert ng00.coefficient({z: 94}) == 64 * 3**9

subst_v = R.hom([cc - z**2, z, S(0)], S)
nv, dv = subst_v(NV), subst_v(DV)
assert (nv.degree(z), dv.degree(z)) == (26, 26)
assert nv.coefficient({z: 26}) == 3**6 * cc**2
assert dv.coefficient({z: 26}) == 3**5
nv0 = nv(cc=0)
assert nv0.degree(z) == 20
assert nv0.coefficient({z: 20}) == 16 * 3**4

# Exact full-output boundary controls, evaluated independently of (6).
T = PolynomialRing(QQ, "a")
a = T.gen()
L = T.fraction_field()
a = L(a)


def output(ss, tt):
    kk = 1 + ss**2 * tt
    return (ss * kk * (3 * kk - 2), kk**2 * (kk - 1), tt * (3 * kk + 1) / 27)


assert output(a, -1 / a**2) == output(-a, -1 / a**2)
assert output(a, -1 / a**2) == output(L(0), -1 / (4 * a**2))
assert output(a, -1 / (3 * a**2)) == output(-a, -1 / (3 * a**2))
assert output(a, -1 / a**2) != output(a, -1 / (3 * a**2))

# Independent positive oracle: exact distinct X=0 collision in the
# original three polynomials, not an evaluation of the residual norm.
C = PolynomialRing(QQ, names=("hh", "zz"))
hh, zz = C.gens()
q = hh**4 - 5 * hh**3 + 4 * hh**2 - 5 * hh + 1
I = C.ideal([q, 12 * zz**5 - 3 * hh + 13])
assert not I.is_one()
for lhs, rhs in zip(output(-zz**2, zz), output(-(hh * zz)**2, hh * zz)):
    assert I.reduce(lhs - rhs) == 0
assert C.ideal([q, hh - 1]).is_one()
assert C.ideal([q, 3 * hh - 13]).is_one()

print("PASS: source primitive and full outputs; exact residual norm;")
print("      boundary residues; all five symbolic infinity cases;")
print("      distinct X=0 collision and negative controls.")
