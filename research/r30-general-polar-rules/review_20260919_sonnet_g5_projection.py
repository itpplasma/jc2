#!/usr/bin/env python3
"""Cross-model independent review script (Claude Sonnet) for
R30_Q3_TWO_TWO_ONE_ONE_G5_PROJECTION (note 32).

Independently reconstructs the two primitive g5 numerators (fresh jet
solver and series-composition code, not the project's eval_poly/g5_at),
recomputes the T-resultant with Sage's own resultant()/factor() machinery,
and checks the claimed factorization

    Res_T(Qa,Q_(a+1)) = const*a*(a+1)*P^8*R^8*(S-1)^8*H

together with gcd(H, P*R*(S-1)*(S^2-4P)*a*(a+1)) = 1 and the fingerprint of
H. This is a different computational path from the project's own checker
(which never forms the resultant via Sage's resultant(); it eliminates via
matrix subresultants), so agreement is a genuine independent confirmation.

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Run with (from this directory): sage review_20260919_sonnet_g5_projection.py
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

# Re-run the shared, already-independently-replayed packet reconstruction
# (SAGE_WORKER) to get the frozen bands A0,B0,C,D,E and the ring F,R,QT.
# This is common frozen input, not the claim under test.
worker_globals = {}
exec(compile(module.SAGE_WORKER, "<packet>", "exec"), worker_globals)
g = worker_globals
A0, B0, C, D, E = g["A0"], g["B0"], g["C"], g["D"], g["E"]
a, S, P, b = g["a"], g["S"], g["P"], g["b"]
F, R, QT = g["F"], g["R"], g["QT"]
aa, SS, PP, T = g["aa"], g["SS"], g["PP"], g["T"]
factorial = g["factorial"]

Ad, Bd, Cd, Dd = A0.derivative(), B0.derivative(), C.derivative(), D.derivative()
bands = (A0, B0, C, D, E)
dbands = (Ad, Bd, Cd, Dd)


def local_taylor(poly, root, order):
    top = min(poly.degree(), order)
    return [F(poly.derivative(j)(root) / factorial(j)) for j in range(top + 1)]


def compose_trunc(coeffs, branch, order):
    """Coefficients of sum_k coeffs[k]*t(s)^k truncated at s^order, written
    independently of the project's eval_poly."""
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
    """Generic order-by-order stationarity solver (own code, not the
    project's closed-form t1/t2/t3 formulas)."""
    w2 = local_taylor(A0, root, 2)[2]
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


def critical_coeff(root, branch, order):
    taylors = [local_taylor(bandf, root, order) for bandf in bands]
    total = F(0)
    for shift, coeffs in enumerate(taylors):
        need = order - shift
        if need < 0:
            continue
        vals = compose_trunc(coeffs[: need + 1], branch, need)
        total += vals[need]
    return total


def primitive_numerator(value, strip_b=False):
    numerator = R(value.numerator())
    if strip_b:
        numerator = numerator // b
    content = gcd(numerator.coefficients())
    numerator /= content
    if numerator.leading_coefficient() < 0:
        numerator = -numerator
    return numerator


def to_QT(numerator):
    result = QT.zero()
    for monomial, coefficient in numerator.dict().items():
        assert monomial[3] % 2 == 0
        result += (coefficient * aa ** monomial[0] * SS ** monomial[1]
                    * PP ** monomial[2] * T ** (monomial[3] // 2))
    return result


g5_fresh = []
for root in (a, a + 1):
    branch = solve_jet(root, 2)
    g5v = -1 * critical_coeff(root, branch, 5)
    g5_fresh.append(to_QT(primitive_numerator(g5v, strip_b=True)))

Qa, Qb = g5_fresh
fp5 = [(p.total_degree(), len(p.monomials())) for p in (Qa, Qb)]
assert fp5 == [(15, 193), (15, 235)]
print('fresh g5 fingerprints match notes 24/32:', fp5)

QTu = PolynomialRing(QQ, names=('a', 'S', 'P'), order='degrevlex')
QTT = PolynomialRing(QTu, 'T')
aa2, SS2, PP2 = QTu.gens()
Tv = QTT.gen()


def reinject(poly):
    out = QTT.zero()
    for monomial, coeff in poly.dict().items():
        out += coeff * aa2 ** monomial[0] * SS2 ** monomial[1] * PP2 ** monomial[2] * Tv ** monomial[3]
    return out


res = QTu(reinject(Qa).resultant(reinject(Qb)))
content = gcd(res.coefficients())
res_primitive = res // content
if res_primitive.lc() < 0:
    res_primitive = -res_primitive
print('own resultant: total degree', res_primitive.total_degree(),
      'terms', len(res_primitive.monomials()))

Rsep2 = 1 - SS2 + PP2
quo = res_primitive
for fct, mult, name in ((aa2, 1, 'a'), (aa2 + 1, 1, 'a+1'), (PP2, 8, 'P^8'),
                         (Rsep2, 8, 'R^8'), (SS2 - 1, 8, '(S-1)^8')):
    for _ in range(mult):
        q, r = quo.quo_rem(fct)
        assert r == 0, ('exact division failed for', name)
        quo = q
H = quo
if H.lc() < 0:
    H = -H
H_fp = (H.total_degree(), len(H.monomials()), (H.degree(aa2), H.degree(SS2), H.degree(PP2)))
print('H fingerprint:', H_fp)
assert H_fp == (22, 814, (6, 17, 13))

for fct, name in ((PP2, 'P'), (Rsep2, 'R'), (SS2 - 1, 'S-1'), (SS2 ** 2 - 4 * PP2, 'S^2-4P'),
                  (aa2, 'a'), (aa2 + 1, 'a+1')):
    assert gcd(H, fct).degree() == 0, ('nontrivial gcd with', name)
    print('gcd(H,', name, ') is a unit: True')

print('PASS: independent resultant/factorization reproduces note-32 T-projection')
print('scope: fresh reconstruction only; H=0, U=0, a=0/a=-1 slices remain OPEN as in note 32')
