#!/usr/bin/env python3
"""Exact sparse-polynomial oracle for the explicit SLE gate control.

No CAS or candidate ODE solver is used: direct bivariate differentiation,
convolution, and substitution check the displayed mathematical identities.
"""

from fractions import Fraction as Q
from math import gcd, lcm
import json


def poly(terms):
    return {e: Q(c) for e, c in terms.items() if c}


def add(*terms):
    out = {}
    for p in terms:
        for e, c in p.items():
            out[e] = out.get(e, 0) + c
    return poly(out)


def scale(p, c):
    return poly({e: c * a for e, a in p.items()})


def mul(p, q):
    out = {}
    for (i, j), a in p.items():
        for (k, ell), b in q.items():
            e = (i + k, j + ell)
            out[e] = out.get(e, 0) + a * b
    return poly(out)


def power(p, n):
    assert n >= 0
    ans = {(0, 0): Q(1)}
    for _ in range(n):
        ans = mul(ans, p)
    return ans


def deriv(p, axis):
    out = {}
    for e, c in p.items():
        if e[axis]:
            ee = list(e)
            ee[axis] -= 1
            out[tuple(ee)] = c * e[axis]
    return poly(out)


def bracket(p, q):
    return add(mul(deriv(p, 0), deriv(q, 1)),
               scale(mul(deriv(p, 1), deriv(q, 0)), -1))


def substitute(p, x, y):
    # Only nonnegative source exponents are needed; target exponents may be negative.
    out = {}
    for (i, j), c in p.items():
        out = add(out, scale(mul(power(x, i), power(y, j)), c))
    return out


def degree(p, direction):
    return max(direction[0] * i + direction[1] * j for i, j in p)


def face(p, direction):
    w = degree(p, direction)
    return {e: c for e, c in p.items()
            if direction[0] * e[0] + direction[1] * e[1] == w}


def start(p, direction):
    return max(face(p, direction), key=lambda e: e[0] - e[1])


one = {(0, 0): Q(1)}
x = {(1, 0): Q(1)}
y = {(0, 1): Q(1)}
t = {(7, 4): Q(1)}
tm1 = add(t, scale(one, -1))
r = mul(y, power(tm1, 5))
pface, qface = power(r, 2), power(r, 3)
p, q = add(pface, power(x, 2)), add(qface, power(x, 3))
f = scale(mul(mul(x, y), mul(tm1, add(scale(t, 7), scale(one, -8)))), Q(1, 16))
eta = (-4, 7)

assert bracket(f, r) == scale(r, Q(1, 2))
assert bracket(f, pface) == pface
assert bracket(f, qface) == scale(qface, Q(3, 2))
assert face(p, eta) == pface and face(q, eta) == qface
assert degree(f, eta) == 3
assert start(f, eta) == (15, 9)
assert start(p, eta) == (70, 42) and start(q, eta) == (105, 63)
assert Q(15, 35) == Q(9, 21) == Q(3, 7)
assert (degree(p, (0, 1)), degree(q, (0, 1))) == (42, 63)
assert (degree(p, (1, 1)), degree(q, (1, 1))) == (112, 168)
assert all(i - 3*j != 2 for i, j in pface)
assert degree(p, (1, -3)) == 2

# Negative/mutated controls: the same auxiliary with one coefficient changed
# fails the equation, and the complete pair has a nonconstant Jacobian.
bad_f = add(f, mul(x, y))
assert bracket(bad_f, pface) != pface
jac = bracket(p, q)
expected_jac = scale(mul(mul(mul(x, r), deriv(r, 1)), add(r, scale(x, -1))), 6)
assert jac == expected_jac and jac
assert all(j >= 1 for i, j in jac)  # identically zero along Y=0

# Entire literal chart, now using exponent pairs (z,L).
z_inv = {(-1, 0): Q(1)}
y_chart = {(2, 0): Q(1), (3, 1): Q(1)}
rp = substitute(r, z_inv, y_chart)
pp = substitute(p, z_inv, y_chart)
qp = substitute(q, z_inv, y_chart)
assert min(i for i, j in rp) == 2
assert min(i for i, j in pp) == -2
assert min(i for i, j in qp) == -3
assert max(j for i, j in pp) == 42 and max(j for i, j in qp) == 63
assert pp[(-2, 0)] == qp[(-3, 0)] == 1

# The integral centre shear is on the same rational source field.
y_shear = add(y, {(-2, 0): Q(1)})
h = substitute(p, x, y_shear)
k = substitute(q, x, y_shear)
assert face(h, eta) == {(-14, 0): Q(1)}
assert face(k, eta) == {(-21, 0): Q(1)}
assert degree(h, (1, -3)) == 2 and degree(k, (1, -3)) == 3

# GGHV valid-edge and generated/final-corner arithmetic, in orientation (Y,X).
a0, b0, aprime, bprime, ell0 = 21, 35, 1, 0, 1
rho, sigma, mu = 7, -4, 3
delta = gcd(a0, b0)
assert delta == 7 and (a0 - aprime, b0 - bprime) == (20, 35)
assert gcd(rho, sigma) == 1 and rho > -sigma > 0
assert a0 - b0 < 0 < aprime - bprime
enf = (Q(mu*a0, delta), Q(mu*b0, delta))
assert enf == (9, 15) and rho*enf[0] + sigma*enf[1] == rho+sigma
assert mu % delta != 0 and mu < delta
assert mu <= ell0*(b0*ell0-a0) + Q(1, b0//delta)
gap = rho//gcd(rho, ell0)
assert enf[1]-1 != gap  # not simple
gamma_max = min(Q(b0-bprime, gap), b0-1)
gamma = 5
assert gamma_max == 5 and bprime < gamma <= gamma_max
ell1 = lcm(ell0, rho)
a1 = a0*ell1//ell0 + (gamma-b0)*(-sigma)*ell1//rho
b1 = gamma
assert (a1, ell1, b1) == (27, 7, 5)
assert Q(a1, ell1) < b1 and ell1-Q(a1, b1) == Q(8, 5) > 1
m, n, terminal_k = 2, 3, 1
assert terminal_k < ell1-Q(a1, b1)
assert gcd(b1, (b1*ell1-a1)//gcd(terminal_k, b1*ell1-a1)) == 1
assert (m+n)*b1*terminal_k - n*(b1*ell1-a1) == terminal_k
assert Q(rho+sigma, rho*a0+sigma*b0) == Q(3, 7)
assert 1 % 7 != 0  # q0 does not divide maximal extra face-power d0=1

# The terminal direction/endpoint ledger has the required weights.
rho1, sigma1 = 21, -16
assert Q(sigma1, rho1) < Q(sigma, rho)
assert rho1*Q(a1, ell1)+sigma1*b1 == 1
assert rho1*Q(6, 7)+sigma1 == 2 and rho1*Q(1, 7) == 3
assert rho1+sigma1 == 2+3

# A wrong generated multiplicity does not pass the (2,3) terminal equation.
bad_gamma = 4
bad_a1 = a0*ell1 + (bad_gamma-b0)*(-sigma)*ell1//rho
assert (m+n)*bad_gamma-n*(bad_gamma*ell1-bad_a1) != 1

# Direct root shift of the actual faces. Use x=s^7 and y -> y+s^-4,
# with exponent pairs (s,y); this clears every fractional exponent.
original_pface = {(j, i): c for (i, j), c in pface.items()}
original_qface = {(j, i): c for (i, j), c in qface.items()}
root_p = substitute(original_pface, {(7, 0): Q(1)}, add(y, {(-4, 0): Q(1)}))
root_q = substitute(original_qface, {(7, 0): Q(1)}, add(y, {(-4, 0): Q(1)}))
yp = min(j for i, j in root_p)
yq = min(j for i, j in root_q)
assert yp == 10 and yq == 15
assert {(i, j) for i, j in root_p if j == yp} == {(54, 10)}
assert {(i, j) for i, j in root_q if j == yq} == {(81, 15)}
assert root_p[(54, 10)] == 7**10 and root_q[(81, 15)] == 7**15
assert (Q(54, 7*m), Q(10, m)) == (Q(81, 7*n), Q(15, n)) == (Q(27, 7), 5)

print(json.dumps({
    "result": "PASS: explicit non-Keller necessary-chain and auxiliary-face escape",
    "degree_data": {"d": 42, "g": 21, "G": 56, "ordinary": [112, 168]},
    "edge": {"eta": [-4, 7], "p": 3, "q": 7, "SLE_b_gt_2a": False},
    "chain": {"A0": [21, 35], "A0prime": [1, 0], "A1": ["27/7", 5], "length": 1},
    "E1_orders": [-2, -3],
    "auxiliary_identity": True,
    "full_Jacobian_constant": False,
    "mutated_auxiliary_rejected": True,
    "wrong_terminal_multiplicity_rejected": True,
    "nonclaims": ["Keller pair", "actual terminal type-I face", "full G0 certificate", "JC2"]
}, indent=2))
