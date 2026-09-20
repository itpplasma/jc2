"""Bounded exact checks of the all-ordinary extension's algebraic bridges."""
import sympy as s

t, u, z = s.symbols("t u z")
matrix = s.Matrix([[2*(t-u), 3*(t*t-u*u)],
                   [-(t*t-u*u), -2*(t**3-u**3)]])
assert s.expand(matrix.det() + (t-u)**4) == 0
print("Maxwell incidence determinant = -(t-u)^4: verified")

for n in range(4, 13):
    witness = z**n-(n-2)*z**3+(n-3)*z**2
    critical = s.diff(witness, z)
    assert witness.subs(z, 0) == witness.subs(z, 1) == 0
    assert critical.subs(z, 0) == critical.subs(z, 1) == 0
    assert s.degree(s.gcd(critical, s.diff(critical, z)), z) == 0
    f = z**n+sum((j*j+1)*z**j for j in range(2, n))
    F = s.expand(u**n*f.subs(z, 1/u))
    G = s.expand(u**(n-1)*s.diff(f, z).subs(z, 1/u))
    x = -u*G/(G-F)
    y = u**n/(G-F)
    ratio = (-1)**n*(G-F)**(n-1)/G**n
    assert s.cancel(y-x**n*ratio) == 0
    assert s.diff(x, u).subs(u, 0) == -s.Rational(n, n-1)
    assert ratio.subs(u, 0) == (-1)**n*s.Rational((n-1)**(n-1), n**n)
    print(f"n={n}: simple-critical Maxwell witness and infinity identities verified")

f = z**4-6*z*z
parameter = 1+u
a = -s.diff(f, z).subs(z, parameter)
b = (z*s.diff(f, z)-f).subs(z, parameter)
X = -(a-a.subs(u, 0))
Y = b-b.subs(u, 0)+(a-a.subs(u, 0))
assert s.expand(X) == 12*u*u+4*u**3
assert s.expand(Y) == 8*u**3+3*u**4
print("canonical quartic cusp orders and leading units verified")
