# Reviewer exact geometry: intersections, singular points, discriminant in y (sympy, exact).
from sympy import *
x, y = symbols('x y')
for name, b, e0 in [("MTnN1", Rational(-8,9), 4*I/27), ("MTnN2", Rational(-8,3), 4*sqrt(3)/9)]:
    c1 = 1 + Rational(3,2)*b
    f1 = y**2 - x*(x+1)**2
    f2 = expand((y-e0)**2 - (x-b)*(x-b+c1)**2)
    r = factor(resultant(f1, f2, y), extension=[I, sqrt(3)])
    print(name, "Res_y(f1,f2) =", r)
    sols = solve([f1, f2], [x, y], dict=True)
    print("  affine C1nC2:", sols)
    d = factor(discriminant(expand(f1*f2), y), extension=[I, sqrt(3)])
    print("  disc_y(f1 f2) =", d)
    # singular points of each curve
    for nm, f in (("C1", f1), ("C2", f2)):
        s = solve([f, diff(f, x), diff(f, y)], [x, y], dict=True)
        print("  sing", nm, s)
    # tangent directions at the intersection point: gradient of smooth curve vs tangent cone of nodal one
    for s in sols:
        g1 = [simplify(diff(f1, v).subs(s)) for v in (x, y)]
        g2 = [simplify(diff(f2, v).subs(s)) for v in (x, y)]
        print("  at", s, "grad f1", g1, "grad f2", g2)
