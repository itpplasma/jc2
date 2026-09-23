"""Independent literal q-root check of the two exact (4,14) controls."""
import json
import sympy as sp

u, t, z = sp.symbols("u t z")
p = t**4 + 4*t
H5 = t**10 + 10*t**7 + 30*t**4 + 20*t
H7 = t**14 + 14*t**11 + 70*t**8 + 140*t**5 + 70*t**2
out = []

for c, f, wanted in [(sp.Integer(1), sp.Integer(50), 15),
                     (sp.Rational(14, 5), sp.Integer(14), 19)]:
    q = sp.expand(H7 + c*H5 + f*t**2)
    # Solve q(u^-1 T(u))=u^-14 one coefficient at a time. This uses the
    # literal q-root, independently of the author check's p-root expansion.
    T = sp.Integer(1)
    for k in range(1, wanted + 2):
        trial = T + z*u**k
        residual = sp.series(u**14*q.subs(t, trial/u) - 1,
                             u, 0, k + 1).removeO().expand()
        coefficient = residual.coeff(u, k)
        solution = sp.solve(coefficient, z)
        assert len(solution) == 1
        T = sp.expand(T + solution[0]*u**k)

    A = sp.series(T**4 + 4*u**3*T, u, 0, wanted + 2).removeO().expand()
    first_odd = next(k for k in range(1, wanted + 2, 2)
                     if A.coeff(u, k) != 0)
    assert first_odd == wanted

    derivative_gcd = sp.gcd(sp.diff(p, t), sp.diff(q, t))
    cusp_fiber_gcd = sp.gcd(p + 3, q - q.subs(t, -1))
    cusp_det = sp.expand(sp.diff(p, t, 2).subs(t, -1)*
                          sp.diff(q, t, 3).subs(t, -1) -
                          sp.diff(q, t, 2).subs(t, -1)*
                          sp.diff(p, t, 3).subs(t, -1))
    assert sp.degree(derivative_gcd, t) == 1
    assert sp.expand(sp.monic(derivative_gcd, t) - (t + 1)) == 0
    assert sp.expand(sp.monic(cusp_fiber_gcd, t) - (t + 1)**2) == 0
    assert cusp_det != 0
    out.append({"j": first_odd, "first_odd_coefficient": str(A.coeff(u, first_odd)),
                "derivative_gcd": str(sp.factor(derivative_gcd)),
                "cusp_fiber_gcd": str(sp.factor(cusp_fiber_gcd)),
                "cusp_determinant": str(cusp_det)})

print(json.dumps(out, indent=2))
