"""Exact hostile controls for rational-cubic-right-factor-reduction.md.

These direct algebraic checks are not a finite proof of its universal claims.
"""

import sympy as s

r, w, y, c, x = s.symbols("r w y c x")

# Prediction: the squarefree logarithmic map can have degree three.
cubic = y * (y - 1) * (y - 3)
h0 = y**2 * (y - 3) / (y - 1)**3
assert s.cancel(s.diff(h0, y) / h0 - 6 / cubic) == 0
num, den = s.fraction(h0)
assert max(s.degree(num, y), s.degree(den, y)) == 3

# Predictions: Jac=w; primitive critical degrees 4,10; failure to descend.
S = w + r**2
U = s.expand(S**2 + r)
V = s.expand(-S**5 / 5 + s.Rational(2, 3) * U * S**3 + S**2 / 2 - U**2 * S)
assert s.expand(s.diff(U, r) * s.diff(V, w) - s.diff(U, w) * s.diff(V, r) - w) == 0
assert s.expand(U.subs(w, 0) - (r**4 + r)) == 0
assert s.expand(V.subs(w, 0) + s.Rational(8, 15) * r**10 + s.Rational(4, 3) * r**7 + r**4 / 2) == 0
assert s.expand(U.subs({r: -c * y, w: 1 / y}, simultaneous=True) - (c**4 * y**4 + (2 * c**2 - c) * y + y**-2)) == 0

# Prediction: the fourth-root correction starts below polynomial y-order.
rxy = x * y**3 - c * y
upull = s.expand(U.subs({r: rxy, w: 1 / y}, simultaneous=True))
root_rem = s.expand(upull - rxy**4)
assert max(term.as_powers_dict().get(y, 0) for term in s.Add.make_args(root_rem)) == 5

# Predictions: these exact intersection-ring generators descend to x,xy.
assert s.expand((w**2 * (c + r * w)).subs({r: rxy, w: 1 / y}, simultaneous=True) - x) == 0
assert s.expand((w * (c + r * w)).subs({r: rxy, w: 1 / y}, simultaneous=True) - x * y) == 0

# Prediction: det d(x,y)/d(r,w)=-w in the triple-root chart.
xchart, ychart = c * w**2 + r * w**3, 1 / w
chart_det = s.det(s.Matrix([[s.diff(xchart, r), s.diff(xchart, w)], [s.diff(ychart, r), s.diff(ychart, w)]]))
assert s.expand(chart_det + w) == 0

# Prediction: every surviving monomial satisfies deg<=floor(5p/2)<4p.
count = 0
for p in range(1, 13):
    for i in range(p + 1):
        for j in range(3 * p + 1):
            for a in range(i + 1):
                expo = 2 * i - j + a
                if expo >= 0 and expo % 2 == 0:
                    b = expo // 2
                    assert a + b < 4 * p
                    assert 2 * (a + b) <= 5 * p
                    count += 1

print("PASS: degree-three logarithmic control, critical map, descent failure,")
print("root remainder, descent generators, chart determinant, and", count, "monomial controls.")
