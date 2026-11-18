"""Exact controls for the scaling argument and its source equation."""

from sympy import Poly, cancel, diff, expand, residue, symbols

r, z, a, b, scale, magnitude = symbols("r z a b R M", nonzero=True)


def residual(variable, u, k):
    return 3 * (k**2 - k - variable) - 2 * u * (u + variable * diff(u, variable) - 1)


# A normalized pair of degree one survives for each root of this quadratic.
degree_one = Poly(residual(r, 1 + a*r, 1 + b*r), r)
assert degree_one.nth(1) == 3*b - 4*a - 3
eliminant = expand(3 * degree_one.nth(2).subs(b, 1 + 4*a/3))
assert eliminant == 4*a**2 + 24*a + 9

u = 1 - 3*r + 5*r**2 - 2*r**5
shear = 7*r + r**2
k = u - r*shear**2
v = cancel((u - 2*r*diff(u, r) - 6*r*shear**2 - 1) / (3*r))
assert expand(residual(r, u, k) - 3*r*(u*v - 1 + shear**2 + r*shear**4)) == 0

scaled_u = u.subs(r, scale*z) / magnitude
scaled_k = k.subs(r, scale*z) / magnitude
scaled_residual = (
    3*(scaled_k**2 - scaled_k/magnitude - scale*z/magnitude**2)
    - 2*scaled_u*(scaled_u + z*diff(scaled_u, z) - 1/magnitude)
)
assert expand(scaled_residual - residual(r, u, k).subs(r, scale*z)/magnitude**2) == 0

# A repeated nonzero root still contributes a simple pole.
limit_u = z**2 * (z - 2)**3
logarithmic_term = cancel(2 * (1 + z*diff(limit_u, z)/limit_u))
assert residue(logarithmic_term, z, 2) == 12
assert cancel(logarithmic_term).as_numer_denom()[1] == z - 2
assert cancel(2*(1 + z*diff(z**5, z)/z**5)) == 12
print("Verified the degree-one eliminant, source identity, rescaling and simple pole")
