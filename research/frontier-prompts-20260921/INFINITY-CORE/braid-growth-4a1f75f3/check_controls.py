#!/usr/bin/env python3
"""Exact controls only: no assertion certifies marked isotopy or generation."""

from itertools import permutations
import platform
import sympy as sp


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def inverse_word(word):
    return tuple(-letter for letter in reversed(word))


def substitute(word, images):
    return reduce_word(
        letter
        for item in word
        for letter in (
            images[item] if item > 0 else inverse_word(images[-item])
        )
    )


def compose(p, q):
    """Left permutation composition p after q, on {0,1,2}."""
    return tuple(p[q[i]] for i in range(3))


def inverse_permutation(p):
    return tuple(p.index(i) for i in range(3))


def evaluate(word, images):
    result = (0, 1, 2)
    for item in word:
        p = images[abs(item)]
        result = compose(result, p if item > 0 else inverse_permutation(p))
    return result


def generated(generators):
    found = {(0, 1, 2)}
    pending = [(0, 1, 2)]
    while pending:
        x = pending.pop()
        for y in generators:
            z = compose(x, y)
            if z not in found:
                found.add(z)
                pending.append(z)
    return found


# The free-word construction and the permutation evaluation are independent
# descriptions. The latter witnesses failure of subgroup generation.
sigma = {1: (1,), 2: (2, 3, -2), 3: (2,)}
ab2 = substitute(substitute((1, 2), sigma), sigma)
assert ab2 == (1, 2, 3, 2, -3, -2)
assert ab2[0] != -ab2[-1] and len(ab2) == 6
alpha_c = (3,)
for _ in range(4):
    alpha_c = substitute(alpha_c, sigma)
bc2 = (2, 3, 2, 3)
assert alpha_c == reduce_word(bc2 + (3,) + inverse_word(bc2))
perms = {1: (1, 0, 2), 2: (1, 0, 2), 3: (0, 2, 1)}
assert generated(perms.values()) == set(permutations(range(3)))
assert evaluate(alpha_c, perms) == perms[2]
assert len(generated([perms[1], perms[2], evaluate(alpha_c, perms)])) == 2
# Mutation: deleting the actual twist restores all six permutations.
assert len(generated([perms[1], perms[2], evaluate((3,), perms)])) == 6
print("PASS: full pure-braid word; generation countercontrol; no-twist mutation")

s, h, delta = sp.symbols("s h delta")
P = s**4 - s**6
Q = (s**9 - sp.Rational(3, 2)*s**7 + sp.Rational(3, 8)*s**5
     + (sp.Rational(19, 64)+delta)*s**3
     + (-sp.Rational(3, 32)-2*delta)*s)
det = sp.diff(P, s, 2)*sp.diff(Q, s, 3) - sp.diff(Q, s, 2)*sp.diff(P, s, 3)
assert sp.rem(det, 3*s*s-2, s) == 3*(64*delta-45)
special = sp.Rational(45, 64)
a = sp.sqrt(6)/3
X = sp.expand(P.subs(s, a+h)-P.subs(s, a))
Ys = sp.expand(Q.subs({s: a+h, delta: special})-Q.subs({s: a, delta: special}))
tangent = sp.simplify(Ys.coeff(h, 2)/X.coeff(h, 2))
remainder = sp.expand(Ys-tangent*X)
quadratic = sp.simplify(remainder.coeff(h, 4)/sp.expand(X*X).coeff(h, 4))
normal = sp.expand(remainder-quadratic*X*X)
assert all(normal.coeff(h, k) == 0 for k in range(5))
assert normal.coeff(h, 5) == -sp.Rational(81, 2)
assert tangent == -13*sp.sqrt(6)/48
assert quadratic == 747*sp.sqrt(6)/1024
# Independent preimage support check in the actual fixed critical fibre.
for point in (a, -a):
    ordinate = sp.simplify(Q.subs({s: point, delta: special}))
    fibre_gcd = sp.Poly(sp.gcd(P-sp.Rational(4, 27), Q.subs(delta, special)-ordinate,
                             extension=sp.sqrt(6)), s).monic().as_expr()
    assert sp.simplify(fibre_gcd-(s-point)**2) == 0
# Mutation: a nearby parameter has a nonzero cubic transverse term.
assert sp.rem(det.subs(delta, special+sp.Rational(1, 64)), 3*s*s-2, s) == 3
print("PASS: exact 45/64 A4 wall, unique selected preimages, nearby A2 mutation")

wall = -sp.Rational(3, 64)
assert sp.diff(Q, s).subs({s: 0, delta: wall}) == 0
assert sp.expand(Q.subs(delta, wall)).coeff(s, 3) == sp.Rational(1, 4)
assert sp.diff(Q, s).subs({s: 0, delta: wall+sp.Rational(1, 64)}) != 0
print("PASS: central (4,3) wall and smooth-neighbor mutation")

# Independent elimination of the literal divided differences, followed by
# discriminants in z. This checks the full symbolic parameter, not samples.
t, z = sp.symbols("t z")
A = sp.cancel((P.subs(s, t)-P)/(t-s))
D = sp.cancel((Q.subs(s, t)-Q)/(t-s))
U = 64*z**4-96*z**3+24*z**2+(19+64*delta)*z-6-128*delta
V = (2**24*delta**4 + 2**20*delta**3*(32*z**3-20*z**2-16*z-1)
     + 2**13*delta**2*(2048*z**6-2560*z**5-384*z**4+1152*z**3-8*z**2-160*z-13)
     + 2**8*delta*(-768*z**5+640*z**4+288*z**3-252*z**2-48*z+15)
     + 2304*z**4-1536*z**3-944*z**2+576*z+225)
collision = sp.resultant(A, D, t)
assert sp.expand(2**30*collision-(3*s*s-2)**2*U.subs(z, s*s)*V.subs(z, s*s)) == 0
L = 262144*delta**3+9768960*delta**2+388800*delta-10125
M = 2048*delta**2+32*delta+1
N = 110592*delta**2+3200*delta+99
expected_disc_u = -2**12*(1728*delta-31)*L
expected_disc_v = (-2**76*delta**2*(64*delta-45)*(64*delta-1)**6
                   *(64*delta+3)**2*(1728*delta-31)*M**4*N**4)
expected_res = 2**40*(64*delta-5)*(64*delta+3)**2*(1728*delta-31)**3*M**4
assert sp.expand(sp.discriminant(U, z)-expected_disc_u) == 0
assert sp.expand(sp.discriminant(V, z)-expected_disc_v) == 0
assert sp.expand(sp.resultant(U, V, z)-expected_res) == 0
assert sp.expand(U.subs(z, 0)+2*(64*delta+3)) == 0
assert sp.expand(V.subs(z, 0)-(64*delta-5)**2*(64*delta+3)**2) == 0
assert sp.expand(U.subs(z, sp.Rational(2, 3))+4*(1728*delta-31)/81) == 0
assert sp.expand(V.subs(z, sp.Rational(2, 3))-(64*delta-45)*(1728*delta-31)*N/729) == 0
Pi = delta*(64*delta+3)*(64*delta-5)*(1728*delta-31)*(64*delta-45)*(64*delta-1)*L*M*N
assert sp.degree(Pi, delta) == 13
assert sp.degree(sp.gcd(Pi, sp.diff(Pi, delta)), delta) == 0
assert Pi.subs(delta, -1) != 0
assert Pi.subs(delta, -sp.Rational(431, 12096)) != 0
assert Pi.subs(delta, special) == 0
# Mutation: changing a coefficient of U breaks the source resultant identity.
assert sp.expand(2**30*collision-(3*s*s-2)**2*(U.subs(z, s*s)+1)*V.subs(z, s*s)) != 0
print("PASS: full collision resultant, discriminant envelope, thirteen simple parameters")

qhat = (1-sp.Rational(3, 2)*t**2+sp.Rational(3, 8)*t**4
        +(sp.Rational(19, 64)+delta)*t**6
        +(-sp.Rational(3, 32)-2*delta)*t**8)
xinfty = t**3*(-1+t*t)/qhat
zinfty = t**9/qhat
transverse = sp.series(zinfty+xinfty**3+(2*delta+sp.Rational(15, 32))*xinfty**5,
                       t, 0, 21).removeO().expand()
assert all(transverse.coeff(t, k) == 0 for k in range(17))
assert transverse.coeff(t, 17) == -3*delta
assert transverse.coeff(t, 19) == sp.Rational(9, 256)-35*delta/4
assert transverse.subs(delta, 0).coeff(t, 19) != 0
print("PASS: actual infinity (3,17) expansion and delta=0 (3,19) boundary")
print(f"Python {platform.python_version()}; SymPy {sp.__version__}")
print("LIMIT: no marked topology, seed proof, or Keller realization checked")
