"""Exact finite controls for the target-logarithmic lifting criterion.

Independent oracle: invert the differential matrix of the explicit finite map,
then compare regularity/tangency with the target-curve directional derivative.
These are finite-cover controls, not polynomial Keller sources.
"""
import sympy as s

t, z, U, V = s.symbols("t z U V")


def order(expr):
    expr = s.cancel(expr)
    if expr == 0:
        return s.oo
    num, den = s.fraction(expr)
    return min(m[0] for m in s.Poly(num, t).monoms()) - min(
        m[0] for m in s.Poly(den, t).monoms()
    )


h = U - V**2
cases = [
    ("P translation", 1, 0, False),
    ("Q translation", 0, 1, False),
    ("tangent shear", 2*V, 1, True),
    ("normal multiple", h, 0, True),
    ("weighted tangent", U, V/2, True),
    ("mutated shear", 2*V+1, 1, False),
]
count = 0
for a in (1, 2, 3, 5):
    # f>1 also checks the separable, nontrivial residue-extension case.
    for f in (1, 2):
        P, Q = t**a + z**(2*f), z**f
        matrix = s.Matrix([[s.diff(P,t), s.diff(P,z)],
                           [s.diff(Q,t), s.diff(Q,z)]])
        for name, b, c, tangent in cases:
            values = s.Matrix([s.sympify(b), s.sympify(c)]).subs({U:P,V:Q})
            lifted = (matrix.inv()*values).applyfunc(s.cancel)
            assert matrix*lifted == values or all(
                s.cancel(v) == 0 for v in matrix*lifted-values
            )
            normal = s.expand(s.sympify(b)-2*V*s.sympify(c))
            target_tangent = s.rem(normal, h, U) == 0
            assert target_tangent == tangent
            regular = min(order(lifted[0]), order(lifted[1])) >= 0
            logarithmic = order(lifted[0]) >= 1 and order(lifted[1]) >= 0
            assert regular == (a == 1 or tangent)
            assert logarithmic == tangent
            if a > 1 and not tangent:
                assert order(lifted[0]) == 1-a
            count += 1
print(f"PASS: {count} exact local controls; a=1 mutation and residue degrees f=1,2.")

# A separate rational exact-J control records its failed polynomial adapter.
a = 3
x, y = 1/t, t**(a+1)*z
P, Q = t**a+z**2, z
num = s.det(s.Matrix([[s.diff(P,t),s.diff(P,z)],
                     [s.diff(Q,t),s.diff(Q,z)]]))
den = s.det(s.Matrix([[s.diff(x,t),s.diff(x,z)],
                     [s.diff(y,t),s.diff(y,z)]]))
assert s.cancel(num/den) == -a
print("PASS: rational source Jacobian is -3; P contains x^(-3), so source adapter fails.")
