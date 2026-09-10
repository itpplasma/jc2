"""Independent gradient and direct-differentiation certificate verification."""
import gzip
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sympy as S

HERE = Path(__file__).resolve().parent
LANE = HERE.parent
paths = [LANE/"sparse/target_search.py", LANE/"sparse/search.py",
         LANE/"sparse/target-certificates.json.gz"]
digest = lambda: {str(p.relative_to(LANE)): hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in paths}
frozen = digest()
records = json.loads(gzip.decompress(paths[-1].read_bytes()))["cases"]
x, y = S.symbols("x y")
A, B = 32, 40
expected = {((1, 0, 1), (A, B, 1))}
for r in range(A+1):
    for s in range(B+1):
        if (r, s) not in {(0, 0), (1, 0), (A, B)}:
            for c in (-2, -1, 1, 2):
                expected.add(((1, 0, 1), (A, B, 1), (r, s, c)))
actual = [tuple(tuple(term) for term in rec["p"]) for rec in records]
assert len(actual) == len(set(actual)) == 5401
assert set(actual) == expected

# Cache genuine SymPy differentiation, independently of the search formula.
gradients = {}
for terms in actual:
    for r, s, c in terms:
        if (r, s) not in gradients:
            mon = S.Poly(x**r*y**s, x, y, domain=S.QQ)
            gradients[(r, s)] = (mon.diff(x), mon.diff(y))

counts = {"torus_critical_point": 0, "axis_critical_point": 0,
          "exact_linear_solve": 0}
linear = []
for rec in records:
    assert rec["status"] == "excluded"
    method = rec["method"]
    counts[method] += 1
    if method == "exact_linear_solve":
        linear.append(rec)
        continue
    r, s, c = rec["p"][-1]
    px = sum((coeff*gradients[(i, j)][0] for i, j, coeff in rec["p"]),
             S.Poly(0, x, y, domain=S.QQ))
    py = sum((coeff*gradients[(i, j)][1] for i, j, coeff in rec["p"]),
             S.Poly(0, x, y, domain=S.QQ))
    if method == "torus_critical_point":
        u, v = F(rec["u"]), F(rec["v"])
        det = (A-1)*s-B*(r-1)
        assert det == rec["exponent_determinant"] != 0
        assert u and v
        # Evaluate each differentiated Laurent monomial on the prescribed
        # nonzero monomial values; det !=0 ensures they have a torus lift.
        values = {(0, 0): F(1), (A-1, B): u, (r-1, s): v}
        vx = sum(F(int(coeff))*values[exponent] for exponent, coeff in px.terms()
                 if coeff)
        vy = sum(F(int(coeff))*values[(exponent[0]-1, exponent[1]+1)]
                 for exponent, coeff in py.terms() if coeff)
        assert vx == vy == 0
    elif method == "axis_critical_point":
        assert s == 0 and r >= 2
        assert py.eval(y, 0).is_zero
        univariate = px.eval(y, 0)
        assert univariate.as_expr() == 1+c*r*x**(r-1)
        assert F(-1, c*r) != 0  # A complex root exists and is nonzero.

support = [(i, j) for i in range(49) for j in range(61)]
q_grad = []
for i, j in support:
    q = S.Poly(x**i*y**j, x, y, domain=S.QQ)
    q_grad.append((q.diff(x), q.diff(y)))
contributions = {}
for r, s in {(r, s) for rec in linear for r, s, c in rec["p"]}:
    px, py = gradients[(r, s)]
    lookup = {}
    for column, (qx, qy) in enumerate(q_grad):
        result = px*qy-py*qx
        for exponent, coeff in result.terms():
            if coeff:
                lookup.setdefault(exponent, []).append((column, int(coeff)))
    contributions[(r, s)] = lookup
for rec in linear:
    cert = {(i, j): F(c) for i, j, c in rec["certificate"]}
    assert len(cert) == len(rec["certificate"])
    assert cert.get((0, 0), 0) == 1
    residual = {}
    for r, s, c in rec["p"]:
        for exponent, weight in cert.items():
            for column, coeff in contributions[(r, s)].get(exponent, []):
                residual[column] = residual.get(column, 0)+c*coeff*weight
    assert all(value == 0 for value in residual.values()), rec["name"]

assert counts == {"torus_critical_point": 5248, "axis_critical_point": 124,
                  "exact_linear_solve": 29}
assert digest() == frozen
result = {"verdict": "PASS", "base_commit": "f136afd39398ff2b65e0129edf8b905e650141c1",
          "input_sha256": frozen, "cases": len(records), "methods": counts,
          "linear_monomial_pairings": len(linear)*len(support),
          "linear_Q_monomials_including_constant": len(support),
          "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          "sympy_version": S.__version__}
(HERE/"target-verification.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
