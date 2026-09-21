#!/usr/bin/env python3
"""Exact source-polynomial and full-braid controls; not a topology review."""

import platform
import sympy as sp


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def invert_word(word):
    return tuple(-letter for letter in reversed(word))


def substitute(word, images):
    return reduce_word(letter for entry in word for letter in
                       (images[entry] if entry > 0 else invert_word(images[-entry])))


def compose(a, b):
    return tuple(a[i] for i in b)


def invert_permutation(a):
    return tuple(a.index(i) for i in range(len(a)))


def evaluate(word, images):
    out = tuple(range(len(next(iter(images.values())))))
    for entry in word:
        a = images[abs(entry)]
        out = compose(out, a if entry > 0 else invert_permutation(a))
    return out


def generated(generators):
    generators = list(generators)
    identity = tuple(range(len(generators[0])))
    found = {identity}
    pending = [identity]
    while pending:
        x = pending.pop()
        for y in generators:
            z = compose(x, y)
            if z not in found:
                found.add(z)
                pending.append(z)
    return found


s, t, z, r, epsilon = sp.symbols("s t z r epsilon")
wall = sp.Rational(45, 64)
d = wall+epsilon
P = s**4-s**6
Q = (s**9-sp.Rational(3, 2)*s**7+sp.Rational(3, 8)*s**5
     +(sp.Rational(19, 64)+d)*s**3+(-sp.Rational(3, 32)-2*d)*s)
H = z**4-sp.Rational(3, 2)*z**3+sp.Rational(3, 8)*z*z+z-sp.Rational(3, 2)+epsilon*(z-2)
assert sp.expand(s*H.subs(z, s*s)-Q) == 0
v2 = (1+r*r)/(1+r*r+r**4)
assert sp.cancel(v2**2-v2**3-(r*r*v2)**2+(r*r*v2)**3) == 0
m, p = r*r-r+1, r*r+r+1
gm = 5*r**4-7*r**3+13*r*r-7*r+5
gp = 5*r**4+7*r**3+13*r*r+7*r+5
assert sp.expand(gm-(1-r)**2*(5*r*r+3*r+5)-9*r*r) == 0
assert all(c > 0 for c in sp.Poly(gp, r).all_coeffs())
assert sp.expand(m-(r-sp.Rational(1, 2))**2-sp.Rational(3, 4)) == 0
dm = H.subs(z, v2)-r*H.subs(z, r*r*v2)
dp = H.subs(z, v2)+r*H.subs(z, r*r*v2)
target_dm = -(1-r)**3*(8*(1-r)**2*gm+64*epsilon*m**3)/(64*m**4)
target_dp = -(1+r)**3*(8*(1+r)**2*gp+64*epsilon*p**3)/(64*p**4)
assert sp.cancel(dm-target_dm) == 0
assert sp.cancel(dp-target_dp) == 0
assert sp.limit(-dm.subs(epsilon, 0)/(1-r)**5, r, 1) == sp.Rational(9, 8)
assert sp.limit(-dm.subs(epsilon, 0)/(1-r)**3, r, 1) == 0
# A source parameter just below the wall violates the claimed sign.
below_numerator = sp.cancel(dm.subs(epsilon, -sp.Rational(1, 64))*64*m**4/(1-r)**3)
assert below_numerator.subs(r, sp.Rational(9, 10)) == sp.Rational(160971, 1000000)
assert below_numerator.subs(r, 0) == -39
# Exact certificates for the two central noncollision estimates.
Hw = H.subs(epsilon, 0)
assert sp.expand(-Hw-sp.Rational(1, 8)
                 -z**3*(sp.Rational(3, 2)-z)-(1-z)-sp.Rational(3, 8)*(1-z*z)) == 0
assert (sp.Rational(1, 3)**4+sp.Rational(3, 2)*sp.Rational(1, 3)**3
        +sp.Rational(3, 8)*sp.Rational(1, 3)**2) == sp.Rational(71, 648)
assert sp.Rational(71, 648)-sp.Rational(3, 2) < 0
print("PASS: literal uniform ray inequalities; fifth-order A4 gap; below-wall mutation")

Qw = sp.expand(Q.subs(epsilon, 0))
a = sp.sqrt(6)/3
assert Qw.subs(s, 1) == -sp.Rational(5, 8)
assert sp.diff(Qw, s).subs(s, 0) == -sp.Rational(3, 2)
assert sp.Poly(sp.gcd(P, Qw), s).monic().as_expr() == s
for point in (a, -a):
    ordinate = sp.simplify(Qw.subs(s, point))
    local_gcd = sp.Poly(sp.gcd(P-sp.Rational(4, 27), Qw-ordinate,
                             extension=sp.sqrt(6)), s).monic().as_expr()
    assert sp.simplify(local_gcd-(s-point)**2) == 0
h = sp.symbols("h")
X = sp.expand(P.subs(s, a+h)-P.subs(s, a))
Y = sp.expand(Qw.subs(s, a+h)-Qw.subs(s, a))
transverse = sp.expand(Y+13*sp.sqrt(6)*X/48-747*sp.sqrt(6)*X**2/1024)
assert all(transverse.coeff(h, k) == 0 for k in range(5))
assert transverse.coeff(h, 5) == -sp.Rational(81, 2)
print("PASS: isolated selected preimages, smooth centre and actual (2,5) endpoints")

# Derive the entire collision divisor from the literal source polynomials.
U4 = 8*z**4-12*z**3+3*z*z+8*z-12
V4 = 225*z**4+15*z**3-119*z*z+279*z+225
div_p = sp.cancel((P.subs(s, t)-P)/(t-s))
div_q = sp.cancel((Qw.subs(s, t)-Qw)/(t-s))
collision = sp.resultant(div_p, div_q, t)
assert sp.expand(2**15*collision-(3*s*s-2)**4*U4.subs(z, s*s)*V4.subs(z, s*s)) == 0
assert sp.discriminant(U4, z) != 0 and sp.discriminant(V4, z) != 0
assert sp.resultant(U4, V4, z) != 0
assert all(poly.subs(z, val) != 0 for poly in (U4, V4) for val in (0, sp.Rational(2, 3)))
# Infinity is retained in the original projective coordinates.
qhat = sp.expand(t**9*Qw.subs(s, 1/t))
xinfty, zinfty = t**3*(-1+t*t)/qhat, t**9/qhat
normal_inf = sp.series(zinfty+xinfty**3+(2*wall+sp.Rational(15, 32))*xinfty**5,
                       t, 0, 18).removeO().expand()
assert all(normal_inf.coeff(t, k) == 0 for k in range(17))
assert normal_inf.coeff(t, 17) == -sp.Rational(135, 64)
assert sp.limit(zinfty/t**9, t, 0) == 1
print("PASS: complete finite collision divisor; actual infinity (3,17), line contact nine")

sigma = {1: (1,), 2: (2, 3, -2), 3: (2,)}
twisted = substitute(substitute((1, 2), sigma), sigma)
assert twisted == (1, 2, 3, 2, -3, -2)
assert len(twisted) == 6 and twisted[0] != -twisted[-1]
alpha_c = (3,)
for _ in range(4):
    alpha_c = substitute(alpha_c, sigma)
images = {1: (1, 0, 2), 2: (1, 0, 2), 3: (0, 2, 1)}
assert len(generated(images.values())) == 6
assert len(generated([images[1], images[2], evaluate(alpha_c, images)])) == 2
# A genuine A4 local quotient retains five half-twists and rejects three.
two_sigma = {1: (1, 2, -1), 2: (1,)}
reflections = {1: tuple((-i) % 5 for i in range(5)),
               2: tuple((1-i) % 5 for i in range(5))}
for k in (3, 5):
    outputs = []
    for j in (1, 2):
        word = (j,)
        for _ in range(k):
            word = substitute(word, two_sigma)
        outputs.append(evaluate(word, reflections))
    assert (outputs == [reflections[1], reflections[2]]) == (k == 5)
assert len(generated(reflections.values())) == 10
print("PASS: wrong-frame subgroup control and D5 full-A4-braid/A2 mutation")
print(f"Python {platform.python_version()}; SymPy {sp.__version__}")
print("LIMIT: no independent audit of disk/tube construction or Keller applicability")
