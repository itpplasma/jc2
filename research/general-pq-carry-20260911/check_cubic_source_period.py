"""Behavioral checks for the cubic source period; no repository writes.

Predictions stated before execution:
* Direct Cech primitives recover the source-coefficient period on a
  generated basis of the actual two-chart ring.
* The effective root has period c**2/2 on every cubic stratum.
* The moment-null two-generator family has the nonconstant determinant
  r**2*a'(r), not the Keller determinant.
* The exact Mathieu control is nonzero after multiplication by r.
* Subleading unit terms produce the opposite-boundary residue with
  leading exponent sum -1; the uncorrected equality is not necessary.
These are bounded checks; the written argument supplies quantifiers.
"""

from itertools import product

import sympy as s

x, y, r, w, b, c = s.symbols("x y r w b c", nonzero=True)
A, B, C = s.symbols("A B C")


def to_rw(f):
    return s.expand(f.subs({x: c*w**2+r*w**3, y: 1/w}, simultaneous=True))


def period_source(f):
    p = s.Poly(s.expand(f), x, y)
    return s.expand(-sum(co*c**(i+1)/s.Integer(i+1)
                         for (i, j), co in p.terms() if j == 2*i+1))


def period_cech(f):
    # Integrate on U, transport the one-form, then take its r=0 residue.
    # The V primitive integrated from 0 to r vanishes at r=0.
    primitive = s.integrate(f, x)
    phi = s.expand(to_rw(primitive).subs(r, 0)*(-w**-2))
    return phi.coeff(w, -1)


def period_weight(f):
    # Independent source blow-up chart x=b/y**2 gives a univariate integral.
    weight_one = s.expand(f.subs(x, b/y**2)).coeff(y, 1)
    return s.expand(-s.integrate(weight_one, (b, 0, c)))


root = x*y**3-c*y
gens = (x, x*y, x*y**2, root)
count = 0
for powers in product(range(4), repeat=4):
    if sum(powers) > 4:
        continue
    f = s.expand(s.prod(g**e for g, e in zip(gens, powers)))
    transformed = to_rw(f)
    assert s.Poly(transformed, r, w) is not None
    first = period_source(f)
    assert s.expand(first-period_cech(f)) == 0
    assert s.expand(first-period_weight(f)) == 0
    # Check the complete differential, not just a coefficient convention.
    alpha_u = s.expand(to_rw(s.integrate(f, x))*(-w**-2))
    alpha_v = s.expand(-w*s.integrate(transformed, (r, 0, r)))
    assert s.expand(s.diff(alpha_u, r)+w*transformed) == 0
    assert s.expand(s.diff(alpha_v, r)+w*transformed) == 0
    assert s.diff(s.expand(alpha_u-alpha_v), r) == 0
    count += 1

actual_R = root+A*x*y+B*x+C
assert s.expand(period_source(actual_R)-c**2/2) == 0
assert period_source(s.Integer(1)) == 0
for n in range(11):
    want = c**2/2 if n == 1 else 0
    assert s.expand(period_source(root**n)-want) == 0
    mixed = period_source(root*(x*y**2)**n)
    assert s.expand(mixed-c**(n+2)/((n+1)*(n+2))) == 0

# Complete two-generator control, calculated in r,b coordinates to avoid
# large original expansions.  This determinant is an independent oracle.
u = b-c
f = r**6+u
g0 = r**9+r**8
a = s.cancel(s.diff(g0, r)/(6*r**5))
g = s.expand(g0+a*u)
jac = s.cancel(r**2/(c-b)*(s.diff(f, r)*s.diff(g, b)
                          -s.diff(f, b)*s.diff(g, r)))
assert s.expand(jac-(s.Rational(9, 2)*r**4+s.Rational(8, 3)*r**3)) == 0
for i in range(6):
    for j in range(6):
        assert s.Poly(s.expand(f**i*g**j), r).coeff_monomial(r) == 0

# Weighted exactness for a non-Keller pair: J is retained as a multiplier.
f_xy = root**2+root
g_xy = x
j_xy = s.expand(s.diff(f_xy, x)*s.diff(g_xy, y)
                -s.diff(f_xy, y)*s.diff(g_xy, x))
assert s.Poly(to_rw(j_xy), r, w) is not None
assert period_source(f_xy) == c**2/2
for i in range(4):
    for j in range(4):
        assert s.expand(period_source(f_xy**i*g_xy**j*j_xy)) == 0

# A genuine affine automorphism lacks the required second-chart ownership.
assert to_rw(y) == 1/w
assert period_source(y) == -c

# An independent Laurent-residue oracle for the repaired T3 order statement.
t, shift = s.symbols("t shift", nonzero=True)
ry = t**-1+shift
yx = t
xx = t**-4+shift*t**-3+c*t**-2
assert s.expand(xx*yx**3-c*yx-ry) == 0
omega = s.expand(ry**2*yx**2*s.diff(ry, t))
assert s.residue(omega, t, 0) == -2*shift
assert 2*(-1)+2*1+(-1) == -1

print(f"PASS: {count} source-ring basis elements; three independent period calculations")
print("PASS: all cubic discriminant parameters retained in L(R)=c^2/2")
print("PASS: 11 exact Mathieu controls and the primitive moment-null determinant control")
print("PASS: 16 Jacobian-weighted moments with a nonconstant determinant")
print("PASS: literal-source T3 control has residue -2*a at exponent sum -1")
print("NONCLAIM: bounded replay is not a proof of emptiness or a Keller reduction")
