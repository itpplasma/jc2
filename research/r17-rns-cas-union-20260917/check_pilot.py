import json
from pathlib import Path

import sympy as S

x, y, c, d = S.symbols("x y c d")
record = json.loads(Path(__file__).with_name("pilot-certificate.json").read_text())
weights = {(a, b): S.sympify(value, locals={"c": c, "d": d})
           for a, b, value in record["dual"]}
assert len(weights) == len(record["dual"])
assert weights[(0, 0)] == 1
for value in weights.values():
    S.Poly(value, c, d, domain=S.QQ)
P = x**4 * y**6 + x + y + c * x * y + d * x**2 * y**3
columns = []
for i in range(7):
    for j in range(10):
        Q = x**i * y**j
        column = S.Poly(S.diff(P, x) * S.diff(Q, y) - S.diff(P, y) * S.diff(Q, x), x, y)
        residual = sum(weights.get(exponent, 0) * coefficient
                       for exponent, coefficient in column.terms())
        assert S.expand(residual) == 0, (i, j, residual)
        assert S.expand(residual.subs({c: 1, d: 1})) == 0
        columns.append(column)
mutated = dict(weights)
mutated[(3, 6)] = 0
assert any(S.expand(sum(mutated.get(exponent, 0) * coefficient
                        for exponent, coefficient in column.terms())) != 0
           for column in columns)
assert weights[(0, 0)] != 0
print("PASS: 70 symbolic native columns; polynomial parameter dual; mutation rejected")
print("EXACT: no mate in [0,6]x[0,9] for any c,d; in particular c=d=1")
print("OPEN: unrestricted Q degree, other supports, unrestricted JC2")
