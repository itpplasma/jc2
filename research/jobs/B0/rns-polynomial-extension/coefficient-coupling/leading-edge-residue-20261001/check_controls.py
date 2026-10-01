"""Bounded residue controls; not a universal proof or an RNS source producer."""
import json
from pathlib import Path
import sympy as s

x, y, t = s.symbols("x y t")


def jac(p, q):
    return s.expand(s.diff(p, x) * s.diff(q, y) - s.diff(p, y) * s.diff(q, x))


def residue_b(p, q, m, A):
    n = max(int(term.as_powers_dict().get(x, 0)) for term in s.expand(q).as_ordered_terms())
    N = m + n - 1
    z = s.expand((p / (x**m * A) - 1).subs(x, 1 / t))
    vmin = min(k[0] for k, c in s.Poly(z, t).terms() if c != 0)
    coeff = {}
    for j in range(N // vmin + 1):
        for k, c in s.Poly(s.expand(s.binomial(-s.Rational(1, m), j) * z**j), t).terms():
            if k[0] <= N:
                coeff[k[0]] = s.simplify(coeff.get(k[0], 0) + c)
    C = sum(c * t**k for k, c in coeff.items())
    S = s.expand((q * s.diff(p, x)).subs(x, 1 / t) * t**(m + n - 1))
    return s.simplify(s.expand(S * C).coeff(t, N) / m)


out = []
for u in (1, 2, 3):
    for r in (2, 3):
        p, q = (x**u + y)**r + x, x**u + y
        J, b = jac(p, q), residue_b(p, q, u * r, s.Integer(1))
        assert J == 1 and s.simplify(u * s.diff(b, y) - s.Rational(1, r)) == 0
        out.append(dict(type="polynomial Keller calibration outside literal RNS", u=u, r=r, jacobian=str(J), b=str(b)))

p = x**16 * y**4 + x**3 * y
q = x**24 * y**6 + s.Rational(3, 2) * x**11 * y**3 + s.Rational(3, 8) / x**2
J, b = jac(p, q), residue_b(p, q, 16, y**4)
assert J == s.Rational(3, 4) and b == y / 16
assert s.expand(8 * y**2 * s.diff(b, y) - 2 * y * b - s.Rational(3, 8) * y**2) == 0
out.append(dict(type="rational full-J control; residue row survives", jacobian=str(J), b=str(b), Q_source_pole="x=0"))
qbad = q + s.Rational(1, 8) / x**2
Jbad, bbad = jac(p, qbad), residue_b(p, qbad, 16, y**4)
defect = s.expand(8 * y**2 * s.diff(bbad, y) - 2 * y * bbad - s.Rational(3, 8) * y**2)
assert Jbad != s.Rational(3, 4) and defect != 0
out.append(dict(type="deliberately mutated negative control", jacobian=str(Jbad), b=str(bbad), row_defect=str(defect)))
result = dict(scope="8 exact bounded controls; no existence in literal RNS or universal proof", checks=out)
Path(__file__).with_name("controls.json").write_text(json.dumps(result, indent=2) + "\n")
print("PASS: 6 polynomial calibrations, 1 rational survivor, 1 rejected Jacobian mutation")
