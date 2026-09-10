"""Independent sparse adjoint verifier with direct SymPy behavioral oracles."""
import gzip
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sympy as S

HERE = Path(__file__).resolve().parent
LANE = HERE.parent
paths = [LANE/"sparse/two_lower_target.py", LANE/"sparse/search.py",
         LANE/"sparse/two-lower-target-certificates.json.gz"]
digest = lambda: {str(p.relative_to(LANE)): hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in paths}
frozen = digest()
data = json.loads(gzip.decompress(paths[-1].read_bytes()))
records = data["cases"]
assert data["Q_rectangle"] == [[0, 48], [0, 60]]
assert data["lower_window"] == [[0, 6], [0, 12]]
assert data["coefficients"] == [-1, 1]
support = [(i, j) for i in range(49) for j in range(61)]


def adjoint(p, functional):
    """Pair a functional with each bracket, using inverse exponent lookup."""
    result = {}
    for (e, f), weight in functional.items():
        for r, s, coefficient in p:
            i, j = e-r+1, f-s+1
            if 0 <= i <= 48 and 0 <= j <= 60:
                value = weight*coefficient*(r*j-s*i)
                if value:
                    result[(i, j)] = result.get((i, j), 0)+value
    return {ij: value for ij, value in result.items() if value}


lower = [(r, s) for r in range(7) for s in range(13)
         if (r, s) not in {(0, 0), (1, 0)}]
expected = set()
for i in range(len(lower)):
    for j in range(i+1, len(lower)):
        r, s = lower[i]
        u, v = lower[j]
        for c in (-1, 1):
            for d in (-1, 1):
                expected.add(((1, 0, 1), (32, 40, 1), (r, s, c), (u, v, d)))
actual = [tuple(tuple(term) for term in record["p"]) for record in records]
assert len(lower) == 89
assert len(actual) == len(set(actual)) == len(expected) == 15664
assert set(actual) == expected

for number, record in enumerate(records):
    assert record["status"] == "excluded", number
    cert = {(i, j): F(value) for i, j, value in record["certificate"]}
    assert len(cert) == len(record["certificate"])
    assert cert.get((0, 0), 0) == 1
    assert not adjoint(record["p"], cert), number

# Independent behavioral oracle for the sparse adjoint: direct SymPy
# differentiation of full P and every Q monomial at deterministic cases.
# Non-annihilating synthetic functionals prevent a vacuous all-zero oracle.
x, y = S.symbols("x y")
q_grad = []
for i, j in support:
    q = S.Poly(x**i*y**j, x, y, domain=S.QQ)
    q_grad.append((q.diff(x), q.diff(y)))
sample_indices = [0, 1, 997, 4095, 8191, len(records)-1]
synthetic = {exponent: F(k+1, k+2) for k, exponent in enumerate(
    [(0, 0), (31, 40), (32, 39), (63, 79), (48, 60),
     (1, 1), (4, 7), (9, 13), (37, 51)])}
direct_pairings = 0
for index in sample_indices:
    rec = records[index]
    p = S.Poly(sum(c*x**r*y**s for r, s, c in rec["p"]), x, y, domain=S.QQ)
    px, py = p.diff(x), p.diff(y)
    cert = {(i, j): F(value) for i, j, value in rec["certificate"]}
    functionals = [cert, synthetic]
    direct = [{}, {}]
    for ij, (qx, qy) in zip(support, q_grad):
        result = px*qy-py*qx
        for k, functional in enumerate(functionals):
            value = sum(functional.get(exponent, 0)*F(int(coefficient))
                        for exponent, coefficient in result.terms())
            if value:
                direct[k][ij] = value
            direct_pairings += 1
    for functional, values in zip(functionals, direct):
        assert values == adjoint(rec["p"], functional)
    assert not direct[0]
    assert direct[1]  # Synthetic oracle actually exercises nonzero outputs.

# Positive mate oracle and deliberately damaged exclusion certificate.
assert S.diff(x, x)*S.diff(y, y)-S.diff(x, y)*S.diff(y, x) == 1
assert adjoint([[1, 0, 1]], {(0, 0): F(1)}) == {(0, 1): F(1)}
bad = {(i, j): F(value) for i, j, value in records[0]["certificate"]}
bad[(31, 40)] = bad.get((31, 40), 0)+1
assert bad[(0, 0)] == 1
assert adjoint(records[0]["p"], bad).get((0, 1), 0) == 32

assert digest() == frozen
result = {
    "verdict": "PASS", "base_commit": "182b2401e6e5dcfd9b9847d394920fa721e2d1b1",
    "input_sha256": frozen,
    "cases": len(records), "Q_monomials_including_constant": len(support),
    "adjoint_monomial_identities": len(records)*len(support),
    "direct_sympy_sample_indices": sample_indices,
    "direct_sympy_pairings_including_nonzero_oracles": direct_pairings,
    "positive_mate_oracle": "PASS",
    "corrupted_nonconstant_weight_preserving_lambda_one_rejected": True,
    "sympy_version": S.__version__,
    "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(HERE/"two-lower-verification.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
