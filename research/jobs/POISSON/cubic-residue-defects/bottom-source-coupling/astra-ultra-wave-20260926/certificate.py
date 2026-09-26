#!/usr/bin/env python3
"""Exact bounded controls for the independent universal completion proof.

Field QQ; variables q,r,w; relation w²-w-q²r. No localization or saturation.
Named target: one common native lift, Poisson residual, and literal membership.
The native Poisson tensor is the independent oracle for the local recurrences.
"""
import hashlib
import json
from pathlib import Path
import sympy as S

q, r, w = S.symbols("q r w")
N = 4  # Verify bracket modulo q**N; retain the common native lift through q**N.
M = N + 3
T = w * (w - 1)
relation = w**2 - w - q**2 * r


def trunc(poly, order):
    return S.Add(*(c * q**k[0] for k, c in S.Poly(S.expand(poly), q).terms()
                   if k[0] < order))


def coeff(poly, degree):
    return S.expand(poly).coeff(q, degree)


def native_nf(poly):
    return S.expand(S.rem(poly, relation, w))


def native_bracket(f, g):
    return native_nf(
        q**2 * (S.diff(f, q) * S.diff(g, w) - S.diff(f, w) * S.diff(g, q))
        + (2*w-1) * (S.diff(f, q) * S.diff(g, r) - S.diff(f, r) * S.diff(g, q))
        + 2*q*r * (S.diff(f, w) * S.diff(g, r) - S.diff(f, r) * S.diff(g, w)))


# A genuinely independent E row, and all three positive layers, over QQ.
lam, v = S.Integer(1), S.Integer(2)
A, B, C, E = w-v, w+1, w**2+w+1, w**3+2*w
F = lam*r*w**2 + q**3*A**3 + q**2*A**2*B + q*A*C + E
s = sum(S.binomial(S.Rational(1, 2), k)*(4*q**2*r)**k for k in range(M))
sinv = sum(S.binomial(S.Rational(-1, 2), k)*(4*q**2*r)**k for k in range(M))
roots = [trunc((1-s)/2, M), trunc((1+s)/2, M)]
branch_mates = []
branch_leads = []
for branch, root in enumerate(roots):
    f = trunc(F.subs(w, root), M)
    signed_s = trunc(2*root-1, M)
    a = trunc(signed_s*S.diff(f, q), N+1)
    b = trunc(-signed_s*S.diff(f, r), N+1)
    a0, b0 = coeff(a, 0), coeff(b, 0)
    branch_leads.append([str(a0), str(b0), str(coeff(b, 1))])
    g = S.Integer(0)
    if branch == 0:
        assert a0 == v*C.subs(w, 0) and b0 == coeff(b, 1) == 0
        for n in range(N+1):
            known = coeff(a*S.diff(g, r)+b*S.diff(g, q), n)
            rhs = (S.Integer(n == 0)-known)/a0
            antiderivative = S.integrate(rhs, r)
            gn = antiderivative-antiderivative.subs(r, 0)
            g += q**n*gn
    else:
        assert b0 == -lam
        for n in range(N):
            known = coeff(a*S.diff(g, r)+b*S.diff(g, q), n)
            gn1 = (S.Integer(n == 0)-known)/(b0*(n+1))
            g += q**(n+1)*gn1
    branch_mates.append(S.expand(g))

g0, g1 = branch_mates
w0, w1 = roots
alpha = trunc(sinv*(w1*g0-w0*g1), N+1)
beta = trunc(sinv*(g1-g0), N+1)
G = S.expand(alpha+w*beta)

# Check CRT evaluations independently, then the bracket in the original ring.
crt_checks = [trunc(G.subs(w, root)-g, N+1) == 0
              for root, g in zip(roots, branch_mates)]
residual = native_bracket(F, G)-1
positive = trunc(residual, N) == 0
negative = trunc(native_bracket(F, S.Integer(0))-1, N) != 0
mutated = trunc(native_bracket(F, G+r)-1, N) != 0
opposite_sign = trunc(-native_bracket(F, G)-1, N) != 0
short_G = trunc(G, N)
short_residual = trunc(native_bracket(F, short_G)-1, N)

# Every Laurent coefficient is tested literally after r=T/q² substitution.
laurent = S.expand(G.subs(r, T/q**2))
rows = {}
for term in S.Add.make_args(laurent):
    exponent = int(term.as_powers_dict().get(q, 0))
    rows[exponent] = rows.get(exponent, 0)+term/q**exponent
membership = {}
for exponent, value in sorted(rows.items()):
    divisor = T**max(0, (-exponent+1)//2)
    membership[str(exponent)] = S.rem(S.expand(value), divisor, w) == 0

assert all(crt_checks) and positive and negative and mutated and opposite_sign
assert all(membership.values())
assert short_residual != 0  # This specialization detects the lost order.
out = {
    "target": "Native lift for both endpoint formal mates, bracket modulo q^4",
    "field": "QQ", "variables": ["q", "r", "w"],
    "relation": str(relation), "F": str(F), "native_G": str(G),
    "branch_leads_a0_b0_b1": branch_leads,
    "branch_mates_through_q4": [str(g) for g in branch_mates],
    "CRT_checks": crt_checks, "positive_bracket_control": positive,
    "zero_mate_rejected": negative, "add_r_mutation_rejected": mutated,
    "opposite_bracket_sign_rejected": opposite_sign,
    "missing_extra_order_residual": str(S.factor(short_residual)),
    "literal_Laurent_divisibility": membership,
    "native_G_sha256": hashlib.sha256(str(G).encode()).hexdigest(),
    "sympy_version": S.__version__,
    "nonclaim": "Finite controls do not prove the universal recurrence or a finite exact mate."
}
Path(__file__).with_name("certificate.json").write_text(json.dumps(out, indent=2)+"\n")
print(json.dumps({k: out[k] for k in (
    "positive_bracket_control", "zero_mate_rejected", "add_r_mutation_rejected",
    "opposite_bracket_sign_rejected", "missing_extra_order_residual",
    "literal_Laurent_divisibility")}, indent=2))
