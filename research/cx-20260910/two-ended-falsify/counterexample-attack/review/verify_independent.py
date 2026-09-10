"""Independent direct differentiation oracle; imports no search code."""
from pathlib import Path
import gzip
import hashlib
import json
from fractions import Fraction
import sympy as S

HERE = Path(__file__).resolve().parent
LANE = HERE.parent
BASE = "f136afd39398ff2b65e0129edf8b905e650141c1"
INPUTS = [LANE / "target/obstruction.md", LANE / "target/all-monomial-charts.md",
          LANE / "sparse/search.py", LANE / "sparse/certificates.json.gz"]
DIGESTS = {str(p.relative_to(LANE)): hashlib.sha256(p.read_bytes()).hexdigest()
           for p in INPUTS}
data = json.loads(gzip.decompress(INPUTS[-1].read_bytes()))
x, y = S.symbols("x y")
monomials = [S.Poly(x**i * y**j, x, y, domain=S.QQ)
             for i in range(10) for j in range(19)]
q_derivatives = [(q.diff(x), q.diff(y)) for q in monomials]


def brackets(p):
    px, py = p.diff(x), p.diff(y)
    return [px*qy-py*qx for qx, qy in q_derivatives]


def annihilates(certificate, outputs):
    if certificate.get((0, 0), S.Rational(0)) != 1:
        return False
    return all(sum(certificate.get(exponent, 0)*coefficient
                   for exponent, coefficient in result.terms()) == 0
               for result in outputs)


# Independently enumerate the declared family, including coefficient signs.
expected = {((1, 0, 1), (6, 12, 1))}
for r in range(7):
    for s in range(13):
        if (r, s) not in {(0, 0), (1, 0), (6, 12)}:
            for c in (-2, -1, 1, 2):
                expected.add(((1, 0, 1), (6, 12, 1), (r, s, c)))
actual = [tuple(tuple(term) for term in case["p"]) for case in data["cases"]]
lower = [(r, s) for r in range(7) for s in range(13)
         if (r, s) not in {(0, 0), (1, 0), (6, 12)}]
for first in range(len(lower)):
    for second in range(first+1, len(lower)):
        r, s = lower[first]
        u, v = lower[second]
        for c in (-1, 1):
            for d in (-1, 1):
                expected.add(((1, 0, 1), (6, 12, 1), (r, s, c), (u, v, d)))
assert len(actual) == 15665 == len(set(actual))
assert set(actual) == expected

# Directly differentiate each possible source monomial against every Q
# monomial once. Index those independently obtained polynomial coefficients
# by output exponent to accelerate the many sparse functional pairings.
source_exponents = {(r, s) for case in actual for r, s, c in case}
contributions = {}
for r, s in source_exponents:
    lookup = {}
    for column, result in enumerate(brackets(S.Poly(x**r*y**s, x, y, domain=S.QQ))):
        for exponent, coefficient in result.terms():
            if coefficient:
                lookup.setdefault(exponent, []).append((column, int(coefficient)))
    contributions[(r, s)] = lookup

checked = 0
baseline_outputs = baseline_certificate = None
for case in data["cases"]:
    assert case["status"] == "excluded"
    entries = case["certificate"]
    certificate = {(i, j): Fraction(c) for i, j, c in entries}
    assert len(certificate) == len(entries)
    assert certificate.get((0, 0), 0) == 1
    residuals = {}
    for r, s, c in case["p"]:
        lookup = contributions[(r, s)]
        for exponent, weight in certificate.items():
            for column, coefficient in lookup.get(exponent, []):
                residuals[column] = residuals.get(column, 0)+c*coefficient*weight
    assert all(value == 0 for value in residuals.values()), case["name"]
    checked += len(monomials)
    if case["name"] == "baseline":
        p = S.Poly(sum(S.Rational(c)*x**r*y**s for r, s, c in case["p"]),
                   x, y, domain=S.QQ)
        baseline_outputs, baseline_certificate = brackets(p), certificate

# Positive oracle: P=x has the polynomial Keller mate Q=y in this rectangle.
positive = brackets(S.Poly(x, x, y, domain=S.QQ))
assert positive[1].as_expr() == 1
assert not annihilates({(0, 0): S.Rational(1)}, positive)

# Corrupt a nonconstant coefficient while preserving lambda(1)=1.
# For baseline, D_P(y)=1+6*x^5*y^12, so this change must be detected.
bad = dict(baseline_certificate)
bad[(5, 12)] = bad.get((5, 12), 0) + 1
assert bad[(0, 0)] == 1
assert not annihilates(bad, baseline_outputs)

# Independently replay the target parity packet's explicit polynomial data.
H = 2*y+x*y**2
P = H**2+1+x*y
Q = H**3+S.Rational(3, 2)*(1+x*y)*H+S.Rational(3, 8)*x
jac = S.expand(S.diff(P, x)*S.diff(Q, y)-S.diff(P, y)*S.diff(Q, x))
assert jac == -3*x/8
disc = lambda u, v: 4*v**2-(u-1)*(2*u+1)**2
E = 8*x*y**3+24*y**2+9
assert S.expand(disc(P, Q)-x**2*E/16) == 0
assert S.expand(P.subs(x, 0)-(4*y**2+1)) == 0
assert S.expand(Q.subs(x, 0)-(8*y**3+3*y)) == 0
xe = -(24*y**2+9)/(8*y**3)
Pe = (64*y**4+16*y**2+9)/(64*y**2)
Qe = -(8*y**2-3)*(8*y**2+3)**2/(512*y**3)
assert S.cancel(P.subs(x, xe)-Pe) == 0
assert S.cancel(Q.subs(x, xe)-Qe) == 0
assert S.diff(Pe, y) != 0
Wrat = (y**2-1)/x
Prat = Wrat**2+y
Qrat = Wrat**3+S.Rational(3, 2)*y*Wrat+S.Rational(3, 8)*x
assert S.cancel(S.diff(Prat, x)*S.diff(Qrat, y)
                - S.diff(Prat, y)*S.diff(Qrat, x)) == -S.Rational(3, 8)

# Reject concurrent input mutation during verification.
assert DIGESTS == {str(p.relative_to(LANE)): hashlib.sha256(p.read_bytes()).hexdigest()
                   for p in INPUTS}

result = {
    "verdict": "PASS",
    "base_commit": BASE,
    "input_sha256": DIGESTS,
    "cases": len(actual),
    "Q_monomials_per_case_including_constant": len(monomials),
    "direct_bracket_pairings": checked,
    "certificate_normalizations": len(actual),
    "positive_P_x_Q_y_oracle": "PASS",
    "nonconstant_corruption_preserving_normalization_rejected": True,
    "target_explicit_polynomial_checks": "PASS",
    "sympy_version": S.__version__,
    "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(HERE / "verification.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
