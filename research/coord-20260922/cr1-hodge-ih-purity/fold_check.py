# Fold control W(z,w)=(x,w), x=z^3+w*z. Two independent checks of the cover data over U=C^2\Delta.
from sympy import symbols, factor_list, discriminant, Poly, Rational, roots, expand, gcd
z, w, x = symbols('z w x')
fx = z**3 + w*z - x
Delta = discriminant(fx, z)                    # target branch curve
print("Delta =", factor_list(Delta))
pull = expand(Delta.subs(x, z**3 + w*z))       # D = W^{-1}(Delta) in the source
print("W^*Delta =", factor_list(pull))
# Check 2 (independent): fibre multiplicities over a rational point of Delta.
# Delta: -4w^3-27x^2=0; parametrize w=-3s^2, x=2s^3 and take s=5/7.
s = Rational(5, 7); wv, xv = -3*s**2, 2*s**3
assert Delta.subs({w: wv, x: xv}) == 0
r = roots(Poly(fx.subs({w: wv, x: xv}), z))
print("fibre roots with multiplicity:", r)
for zz, m in r.items():
    print(" root", zz, "mult", m, "on 3z^2+w=0:", 3*zz**2 + wv == 0, "on 3z^2+4w=0:", 3*zz**2 + 4*wv == 0)
# Intersection of the two source components: 3z^2+w = 0 and 3z^2+4w = 0
print("common points: w = 0, z = 0 only:", gcd(Poly(3*z**2 + w, z, w), Poly(3*z**2 + 4*w, z, w)))
