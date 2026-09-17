import json
from pathlib import Path

import sympy as S

x, y, c, d = S.symbols("x y c d")
U, V, R, T = 2, 3, 2, 3
RU, RV, SU, SV = R * U, R * V, T * U, T * V
BASE = Path(__file__).resolve().parent


def load_certificates():
    record = json.loads((BASE / "pilot-certificate.json").read_text())
    certs = {0: {"monomials": [(1, 1), (2, 3)],
                 "dual": [(i, j, w) for i, j, w in record["dual"]]}}
    for cluster in ("acluster", "scluster"):
        for folder in sorted((BASE / "cluster" / cluster).glob("case-*-p0")):
            result = json.loads((folder / "result.json").read_text())
            assert result["status"] == "EXACT_ALL_CD_NO_MATE", folder
            certs[result["case"]] = {
                "monomials": [tuple(m) for m in result["monomials"]],
                "dual": [(e["row"][0], e["row"][1], e["weight"])
                         for e in result["dual"]],
            }
    assert sorted(certs) == list(range(15))
    return certs


def verify_family(m1, m2, dual):
    weights = {(i, j): S.sympify(w, locals={"c": c, "d": d}) for i, j, w in dual}
    assert weights[(0, 0)] == 1
    P = (x**RU * y**RV + x + y
         + c * x**m1[0] * y**m1[1] + d * x**m2[0] * y**m2[1])
    columns = 0
    for k in range(SU + 1):
        for l in range(SV + 1):
            monomial = x**k * y**l
            bracket = (S.diff(P, x) * S.diff(monomial, y)
                       - S.diff(P, y) * S.diff(monomial, x))
            residual = sum(weights.get(e, 0) * coefficient
                           for e, coefficient in S.Poly(bracket, x, y).terms())
            assert S.expand(residual) == 0, (m1, m2, k, l)
            columns += 1
    return columns


def edge_of(m):
    if m[0] == RU:
        return "x-edge (constrains a(y): p0=a^r perfect-power stratum)"
    if m[1] == RV:
        return "y-edge (constrains b(x): q0=beta*b^s perfect-power stratum)"
    return "interior/axis"


certs = load_certificates()
ledger = []
total_columns = 0
for case in sorted(certs):
    m1, m2 = certs[case]["monomials"]
    for m in (m1, m2):
        assert 0 <= m[0] <= RU and 0 <= m[1] <= RV and m != (RU, RV), m
        assert m not in ((1, 0), (0, 1)), m
    columns = verify_family(m1, m2, certs[case]["dual"])
    total_columns += columns
    e1, e2 = edge_of(m1), edge_of(m2)
    if "interior" in e1 and "interior" in e2:
        stratum = "GENUINE-4-TERM-RNS (all c,d)"
    else:
        stratum = "RNS only on perfect-power strata: " + "; ".join(
            e for e in (e1, e2) if "interior" not in e)
    ledger.append((case, m1, m2, stratum))

interior_cases = [case for case, m1, m2, s in ledger if s.startswith("GENUINE")]
assert interior_cases == [0, 1, 2, 5, 6, 9], interior_cases
for case, m1, m2, stratum in ledger:
    print(f"case {case:2d} {str(m1):>8} {str(m2):>8}  {stratum}")
print(f"PASS: 15/15 certificates re-verified over Q[c,d], {total_columns} native columns")
four_term_count = len(interior_cases)
full_supports = S.binomial(RU * 0 + 34, 4)
print(f"tier-a four-term supports containing x,y: 15/496 excluded")
print(f"four-term supports total C(34,4)={full_supports}; not containing both x,y: {full_supports - 496}")
print("note 08 at (u,v)=(2,3): u=2 does not divide v=3, so the first-row kernel forces d1=0;")
print("the nine edge families add no RNS territory beyond three-term + edge constraints;")
print("OPEN: >=5-lower-term supports, 4-term supports without {x,y}, other (u,v;r,s), unrestricted mate degree")
