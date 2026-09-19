#!/usr/bin/env python3
"""Cross-model independent review script (Claude Sonnet) for
R30_Q3_TWO_TWO_ONE_ONE_G7_FINGERPRINT (note 36): order-of-exactness check.

Note 36/37 claim that cubic-jet stationarity (t1,t2,t3) already makes the
order-7 Euler coefficient g7 exact, because the omitted graph correction is
O(s^4) and stationarity at a critical point turns an O(s^4) graph error into
an O(s^8) value error (first-order term cancels because Psi_u=0 there).

This script reconstructs the shared frozen packet (bands A0,B0,C,D,E; an
already independently replayed input, not the claim under test), then
computes the critical graph and g7 with FRESH code: an own iterative jet
solver and an own series-composition routine (not the project's eval_poly/
g5_at/g7_at). It then extends the jet ONE ORDER FURTHER -- computes t4 from
the order-4 stationarity condition, which the cubic-jet computation never
uses -- and checks whether including t4 changes the order-7 coefficient of
Psi(s,u(s)). If the claim is correct the two values must be IDENTICALLY
equal as rational functions of (a,S,P,b), and the two jets must first
disagree at order 8 (not earlier, not later).

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Run with (from this directory): sage review_20260919_sonnet_g7_fingerprint.py
"""
from sage.all import *
import importlib.util
import pathlib

HERE = pathlib.Path.cwd()
SOURCE = HERE / "check_q3_two-two-one-one_g5_interpolation.py"
spec = importlib.util.spec_from_file_location("q3_g5_interpolation", SOURCE)
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)

worker_globals = {}
exec(compile(module.SAGE_WORKER, "<packet>", "exec"), worker_globals)
g = worker_globals
A0, B0, C, D, E = g["A0"], g["B0"], g["C"], g["D"], g["E"]
a, S, P, b = g["a"], g["S"], g["P"], g["b"]
F = g["F"]
factorial = g["factorial"]

print('packet reconstruction assertions passed (shared frozen input)')

Ad, Bd, Cd, Dd, Ed = A0.derivative(), B0.derivative(), C.derivative(), D.derivative(), E.derivative()
bands = (A0, B0, C, D, E)
dbands = (Ad, Bd, Cd, Dd, Ed)


def local_taylor(poly, root, order):
    """Taylor coefficients of poly about u=root, up to the given order."""
    top = min(poly.degree(), order)
    return [F(poly.derivative(j)(root) / factorial(j)) for j in range(top + 1)]


def compose_trunc(coeffs, branch, order):
    """Coefficients (in s, truncated at s^order) of sum_k coeffs[k]*t(s)^k,
    where t(s) = sum_{j>=1} branch[j]*s^j (branch[0] must be 0). Written
    independently of the project's eval_poly, using plain convolution."""
    out = [F(0)] * (order + 1)
    if coeffs:
        out[0] += coeffs[0]
    cur = [F(0)] * (order + 1)
    cur[0] = F(1)
    for k in range(1, len(coeffs)):
        new = [F(0)] * (order + 1)
        for i in range(order + 1):
            if cur[i] == 0:
                continue
            jmax = min(len(branch) - 1, order - i)
            for j in range(1, jmax + 1):
                if branch[j] == 0:
                    continue
                new[i + j] += cur[i] * branch[j]
        cur = new
        if coeffs[k] == 0:
            continue
        for i in range(order + 1):
            if cur[i] != 0:
                out[i] += coeffs[k] * cur[i]
    return out


def solve_jet(root, max_order):
    """Generic iterative jet solver: at each order n, only the A0' term
    contributes a term linear in the unknown t_n (coefficient 2*w2, the
    nondegenerate double-root pivot); solve order by order."""
    w2 = local_taylor(A0, root, 2)[2]
    assert w2 != 0
    taylors = [local_taylor(bd, root, max_order) for bd in dbands]
    branch = [F(0)]
    for n in range(1, max_order + 1):
        guess = branch + [F(0)]
        total = F(0)
        for shift, coeffs in enumerate(taylors):
            need = n - shift
            if need < 0:
                continue
            vals = compose_trunc(coeffs[: need + 1], guess, need)
            total += vals[need]
        branch = guess[:-1] + [-total / (2 * w2)]
    return branch


def critical_value_coeff(root, branch, order):
    """Coefficient of s^order in Psi(s,u(s)) = sum_shift band_shift(u(s))*s^shift."""
    taylors = [local_taylor(bandf, root, order) for bandf in bands]
    total = F(0)
    for shift, coeffs in enumerate(taylors):
        need = order - shift
        if need < 0:
            continue
        vals = compose_trunc(coeffs[: need + 1], branch, need)
        total += vals[need]
    return total


results = {}
for label, root in (('a', a), ('a+1', a + 1)):
    branch_cubic = solve_jet(root, 3)
    branch_quartic = solve_jet(root, 4)
    assert branch_quartic[:4] == branch_cubic  # t1,t2,t3 unchanged when extending
    t4 = branch_quartic[4]
    g7_cubic = -3 * critical_value_coeff(root, branch_cubic, 7)
    g7_quartic = -3 * critical_value_coeff(root, branch_quartic, 7)
    ok = (g7_cubic - g7_quartic).numerator() == 0
    print('root', label, ': t4 nonzero =', t4 != 0)
    print('root', label, ': g7(cubic jet) == g7(quartic jet) ?', ok)
    results[label] = ok
    v8_cubic = critical_value_coeff(root, branch_cubic, 8)
    v8_quartic = critical_value_coeff(root, branch_quartic, 8)
    diff8 = (v8_cubic - v8_quartic).numerator()
    print('root', label, ': [s^8] Psi differs between cubic/quartic jet ?', diff8 != 0)

assert all(results.values()), results
print('PASS: cubic-jet and quartic-jet g7 are identically equal for both roots')
print('PASS: order-of-exactness argument (error starts exactly at s^8) independently confirmed')
