"""Independent exact plane controls for joint critical modules and norms."""
from pathlib import Path
import hashlib
import json
import sympy as S
from sympy.matrices.normalforms import smith_normal_form

HERE = Path(__file__).resolve().parent
x, y, w = S.symbols("x y w")


def valuation(expression):
    polynomial = S.Poly(S.cancel(expression), x, domain=S.QQ)
    assert not polynomial.is_zero
    return min(exponent[0] for exponent, coefficient in polynomial.terms())


def multiplication(multiplier, modulus):
    degree = S.degree(modulus, w)
    columns = []
    for i in range(degree):
        remainder = S.Poly(S.rem(multiplier*w**i, modulus, w), w)
        columns.append(S.Matrix([remainder.nth(j) for j in range(degree)]))
    return S.Matrix.hstack(*columns)


H = x+y**2
P1 = H**2+y
Q1 = H+P1**2
P2 = x+y**3
Q2 = y+P2**2
controls = [("nonuniform_finite_lattice", P1, Q1, [6, 6, 9], [0, 0, 0, 0, 6, 6, 9]),
            ("nonreduced_finite_factor", P2, Q2, [5, 5], [0, 0, 0, 5, 5])]
results = []
for name, P, Q, expected_P, expected_Q in controls:
    jac = S.expand(S.diff(P, x)*S.diff(Q, y)-S.diff(P, y)*S.diff(Q, x))
    assert jac in (S.Integer(1), S.Integer(-1))
    n, m = int(S.degree(P, y)), int(S.degree(Q, y))
    a, b = n, m
    A = S.expand(x**a*P.subs(y, w/x))
    B = S.expand(x**b*Q.subs(y, w/x))
    Aw, Bw = S.diff(A, w), S.diff(B, w)
    f, g = Aw/n, Bw/m
    assert S.Poly(f, w).LC() == S.Poly(g, w).LC() == 1
    assert A.subs(x, 0) == w**n and B.subs(x, 0) == w**m
    CP, CQ = multiplication(Bw, f), multiplication(Aw, g)
    diagonal_P = smith_normal_form(CP, domain=S.QQ.poly_ring(x)).diagonal()
    diagonal_Q = smith_normal_form(CQ, domain=S.QQ.poly_ring(x)).diagonal()
    smith_P = sorted(valuation(entry) for entry in diagonal_P)
    smith_Q = sorted(valuation(entry) for entry in diagonal_Q)
    assert smith_P == expected_P and smith_Q == expected_Q
    assert smith_Q == [0]*(m-n)+smith_P
    rP = int(S.degree(S.diff(P, y).subs(x, 0), y))
    rQ = int(S.degree(S.diff(Q, y).subs(x, 0), y))
    N = valuation(CP.det())
    assert valuation(CQ.det()) == N == rP*rQ
    assert N == (b-1)*rP == (a-1)*rQ
    # Independently check the finite-critical disjointness in original y.
    assert S.degree(S.gcd(S.diff(P, y).subs(x, 0), S.diff(Q, y).subs(x, 0)), y) == 0
    V, W = x*S.diff(A, x)-a*A, x*S.diff(B, x)-b*B
    assert S.expand(V*Bw-W*Aw-jac*x**(a+b)) == 0
    results.append({"name": name, "n": n, "m": m, "a": a, "b": b,
                    "jacobian": str(jac), "rP": rP, "rQ": rQ,
                    "P_smith": smith_P, "Q_smith": smith_Q,
                    "N": N, "finite_finite_contribution": rP*rQ,
                    "remaining_contribution": 0})

# An arithmetic compatibility control, not an asserted polynomial branch.
# Residual parameters beta=5,L=1,p=8,q=12,s=1,rP=rQ=1.
a, b, n, m, s, rP, rQ = 8, 12, 40, 60, 1, 1, 1
contacts_P = [1]*38
contacts_Q = [1]*50+[-1]*8
assert len(contacts_P) == n-s-rP and len(contacts_Q) == m-s-rQ
assert sum(contacts_P)-sum(contacts_Q) == (a-b)*s+rQ-rP
NP = (b-1)*rP+sum(b-k for k in contacts_P)
NQ = (a-1)*rQ+sum(a-k for k in contacts_Q)
assert NP == NQ == 429
J = NP-(b-1)*rP-(a-1)*rQ+rP*rQ
assert J == 412

result = {"verdict": "PASS", "plane_controls": results,
          "arithmetic_only_compatibility": {"N": NP, "J": J,
                                            "P_contact_sum": sum(contacts_P),
                                            "Q_contact_sum": sum(contacts_Q)},
          "scope": "Exact controls, not independent review of the general proof",
          "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          "sympy_version": S.__version__}
(HERE/"evidence.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
