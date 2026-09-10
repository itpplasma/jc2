"""Independent pilot certificate replay; separate coverage-ledger checks."""
import copy
import gzip
import hashlib
import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import sympy as S

HERE = Path(__file__).resolve().parent
LANE = HERE.parent
inputs = [HERE/"three-term-search.py", HERE/"three-term-certificates.json.gz",
          LANE/"coverage/ledger.py", LANE/"sparse/search.py",
          LANE/"sparse/two-lower-target-certificates.json.gz"]
hashes = lambda: {str(p.relative_to(LANE)): hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in inputs}
frozen = hashes()
data = json.loads(gzip.decompress(inputs[1].read_bytes()))
assert data["Q_rectangle"] == [[0, 48], [0, 60]]
records = data["cases"]
expected = set()
for u in range(32):
    for c in (-1, 1):
        for d in (-1, 1):
            for e in (-1, 1):
                expected.add(((1, 0, 1), (32, 40, 1), (2, 0, c), (0, 2, d), (u, 1, e)))
actual = [tuple(tuple(term) for term in r["p"]) for r in records]
assert len(actual) == len(set(actual)) == len(expected) == 256
assert set(actual) == expected


def adjoint(p, functional):
    values = {}
    for (a, b), weight in functional.items():
        for r, s, c in p:
            i, j = a-r+1, b-s+1
            if 0 <= i <= 48 and 0 <= j <= 60:
                values[i, j] = values.get((i, j), 0)+weight*c*(r*j-s*i)
    return {ij: value for ij, value in values.items() if value}


for record in records:
    assert record["status"] == "excluded"
    cert = {(i, j): F(v) for i, j, v in record["certificate"]}
    assert len(cert) == len(record["certificate"])
    assert cert.get((0, 0), 0) == 1
    assert not adjoint(record["p"], cert)

x, y = S.symbols("x y")
support = [(i, j) for i in range(49) for j in range(61)]
synthetic = {exponent: F(k+1, k+2) for k, exponent in enumerate(
    [(0, 0), (31, 40), (32, 39), (2, 2), (0, 1), (3, 7), (47, 58)])}
for index in (0, 255):
    record = records[index]
    p = S.Poly(sum(c*x**r*y**s for r, s, c in record["p"]), x, y, domain=S.QQ)
    px, py = p.diff(x), p.diff(y)
    cert = {(i, j): F(v) for i, j, v in record["certificate"]}
    functionals = [cert, synthetic]
    direct = [{}, {}]
    for ij in support:
        q = S.Poly(x**ij[0]*y**ij[1], x, y, domain=S.QQ)
        result = px*q.diff(y)-py*q.diff(x)
        for k, functional in enumerate(functionals):
            value = sum(functional.get(exp, 0)*F(int(coef)) for exp, coef in result.terms())
            if value:
                direct[k][ij] = value
    for functional, values in zip(functionals, direct):
        assert values == adjoint(record["p"], functional)
    assert not direct[0] and direct[1]
assert adjoint([[1, 0, 1]], {(0, 0): F(1)}) == {(0, 1): F(1)}
bad = {(i, j): F(v) for i, j, v in records[0]["certificate"]}
bad[(31, 40)] = bad.get((31, 40), 0)+1
assert bad[0, 0] == 1
assert adjoint(records[0]["p"], bad)[0, 1] == 32

# The certificate verification above is independent of ledger.py.
# Import that module only now to test its distinct ID/ingestion behavior.
spec = importlib.util.spec_from_file_location("ledger_under_review", inputs[2])
ledger = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ledger)
lower = [(i, j) for i in range(32) for j in range(40)
         if (i, j) not in {(0, 0), (1, 0)}]
assert ledger.LOWER == lower and ledger.TOTAL == 3264012
pair_offset = 0
id_checks = 0
for i in range(len(lower)-1):
    assert ledger.STARTS[i] == pair_offset
    for j in {i+1, len(lower)-1}:
        for sign, (c, d) in enumerate([(-1, -1), (-1, 1), (1, -1), (1, 1)]):
            k = 4*(pair_offset+j-i-1)+sign
            p = [[1, 0, 1], [32, 40, 1], [*lower[i], c], [*lower[j], d]]
            assert ledger.decode(k) == p and ledger.encode(p) == k
            id_checks += 1
    pair_offset += len(lower)-i-1
assert 4*pair_offset == ledger.TOTAL
for k in (-1, ledger.TOTAL):
    try:
        ledger.decode(k)
    except ValueError:
        pass
    else:
        raise AssertionError("out-of-range ID accepted")
assert ledger.intervals([9, 3, 4, 5, 3, 11, 10, 0]) == [[0, 0], [3, 5], [9, 11]]
assert ledger.expand([[0, 0], [3, 5], [9, 11]]) == {0, 3, 4, 5, 9, 10, 11}

# Failed ingestion must not partially promote earlier valid records.
prior = json.loads(gzip.decompress((LANE/"sparse/two-lower-target-certificates.json.gz").read_bytes()))["cases"]
valid, corrupted = copy.deepcopy(prior[0]), copy.deepcopy(prior[1])
corrupted["certificate"].append([999, 999, "1"])
corrupted["certificate"].append([999, 999, "1"])  # Invalid duplicate weight.
state = {"domain": ledger.SPEC, "verified_excluded_intervals": [],
         "unresolved_intervals": [], "evidence": [], "verified_excluded_count": 0,
         "unresolved_count": 0, "not_yet_verified_count": ledger.TOTAL}
before = copy.deepcopy(state)
with TemporaryDirectory(dir=HERE) as temporary:
    path = Path(temporary)/"input.json.gz"
    path.write_bytes(gzip.compress(json.dumps({"cases": [valid, corrupted]}).encode()))
    try:
        ledger.ingest(path, state)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid ingestion accepted")
    assert state == before
    path.write_bytes(gzip.compress(json.dumps({"cases": [valid]}).encode()))
    ledger.ingest(path, state)
    assert state["verified_excluded_count"] == 1
    ledger.ingest(path, state)
    assert state["verified_excluded_count"] == 1 and len(state["evidence"]) == 1

assert hashes() == frozen
result = {"verdict": "PASS", "input_sha256": frozen, "cases": 256,
          "Q_monomials_including_constant": len(support),
          "adjoint_monomial_identities": 256*len(support),
          "direct_sympy_nonzero_and_certificate_pairings": 4*len(support),
          "positive_and_corrupted_certificate_oracles": "PASS",
          "ledger_boundary_encode_decode_checks": id_checks,
          "ledger_invalid_ingestion_no_partial_promotion": "PASS",
          "ledger_repeat_ingestion_idempotence": "PASS",
          "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(HERE/"three-term-verification.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
