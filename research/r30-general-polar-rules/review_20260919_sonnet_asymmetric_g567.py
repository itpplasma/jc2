#!/usr/bin/env python3
"""Cross-model independent review script (Claude Sonnet) for
R30_Q3_TWO_TWO_ONE_ONE_ASYMMETRIC_G567 (note 38).

Independently reconstructs g5, g6, g7 for both marked roots with FRESH code
(the same own jet solver/series-composition routine used for the g7
order-of-exactness review, not the project's eval_poly/critical_value_coeff),
rebuilds the legal saturation divisor D = T*P*(1-S+P)*(S^2-4P)*(S-1)*L from
the shared packet's own leakage numerator, and runs an independently written
msolve saturation for both choices of which marked branch supplies the
budget-forced g7 equation (the K0!=K1 necessity from note 34/35).

This retains every stratum the notes name for this chart: root separation
(P, R=1-S+P, S^2-4P retained as legal factors, not divided out), b!=0 (T),
the S!=1 interpolation pivot, and lambda!=0 (leakage L). The S=1 rank-drop
chart is out of scope here (closed separately by
R30_Q3_TWO_TWO_ONE_ONE_S1_RANKDROP_DELTA) and the K0=K1 stratum is out of
scope here (closed separately by
R30_Q3_TWO_TWO_ONE_ONE_KSAME_DELTA_CLOSURE, reviewed in a companion file).

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Run with (from this directory): sage review_20260919_sonnet_asymmetric_g567.py
"""
from sage.all import *
import importlib.util
import pathlib
import subprocess
import tempfile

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
F, R, QT = g["F"], g["R"], g["QT"]
aa, SS, PP, T = g["aa"], g["SS"], g["PP"], g["T"]
leakage = g["leakage"]
factorial = g["factorial"]

print('packet reconstruction assertions passed (shared frozen input)')

Ad, Bd, Cd, Dd, Ed = A0.derivative(), B0.derivative(), C.derivative(), D.derivative(), E.derivative()
bands = (A0, B0, C, D, E)
dbands = (Ad, Bd, Cd, Dd, Ed)


def local_taylor(poly, root, order):
    top = min(poly.degree(), order)
    return [F(poly.derivative(j)(root) / factorial(j)) for j in range(top + 1)]


def compose_trunc(coeffs, branch, order):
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


g5_fresh, g6_fresh, g7_fresh = [], [], []
for root in (a, a + 1):
    branch = solve_jet(root, 3)
    g5v = -1 * critical_coeff(root, branch, 5)
    g6v = -2 * critical_coeff(root, branch, 6)
    g7v = -3 * critical_coeff(root, branch, 7)
    g5_fresh.append(to_QT(primitive_numerator(g5v, strip_b=True)))
    g6_fresh.append(to_QT(primitive_numerator(g6v, strip_b=False)))
    g7_fresh.append(to_QT(primitive_numerator(g7v, strip_b=True)))

fp = lambda p: (p.total_degree(), len(p.monomials()),
                 tuple(p.degree(v) for v in (aa, SS, PP, T)))
expected = {
    'g5': [(15, 193, (4, 9, 10, 2)), (15, 235, (4, 9, 10, 2))],
    'g6': [(22, 780, (6, 13, 15, 3)), (22, 865, (6, 13, 15, 3))],
    'g7': [(23, 993, (6, 14, 16, 3)), (23, 1289, (6, 14, 16, 3))],
}
actual = {'g5': [fp(p) for p in g5_fresh], 'g6': [fp(p) for p in g6_fresh],
          'g7': [fp(p) for p in g7_fresh]}
for name in ('g5', 'g6', 'g7'):
    print('fresh', name, 'fingerprints:', actual[name])
assert actual == expected
print('PASS: freshly derived g5/g6/g7 fingerprints match notes 24/36/38')

Rsep_T = 1 - SS + PP
Dfull = T * PP * Rsep_T * (SS ** 2 - 4 * PP) * (SS - 1) * leakage
print('divisor factors retained: T(b), P, R=1-S+P, S^2-4P, S-1, leakage L')

SAT = PolynomialRing(QQ, names=('z', 'a', 'S', 'P', 'T'), order='degrevlex')
zz, aS, SS2, PS, TS = SAT.gens()
hom = QT.hom([aS, SS2, PS, TS], SAT)


def run(label, high_root):
    eqs = [hom(g5_fresh[0]), hom(g6_fresh[0]), hom(g7_fresh[high_root]),
           hom(g5_fresh[1]), hom(g6_fresh[1]), zz * hom(Dfull) - 1]
    with tempfile.TemporaryDirectory(prefix='sonnet-asym-') as d:
        inp = pathlib.Path(d) / (label + '.ms')
        outp = pathlib.Path(d) / (label + '.out')
        inp.write_text('z,a,S,P,T\n0\n' +
                        ',\n'.join(str(e).replace('**', '^') for e in eqs) + '\n')
        subprocess.run(
            ['msolve', '-f', str(inp), '-o', str(outp), '-v', '0', '-l', '2'],
            check=False, capture_output=True, text=True, timeout=120)
        result = outp.read_text().strip()
        print(label, 'msolve output:', result[:200])
        return result.rstrip(':').strip() == '[-1]'


ok_a = run('fresh_g7_at_a', 0)
ok_b = run('fresh_g7_at_aplus1', 1)
print('fresh saturation g7-at-a unit ideal:', ok_a)
print('fresh saturation g7-at-(a+1) unit ideal:', ok_b)
assert ok_a and ok_b
print('PASS: independently reconstructed asymmetric g5/g6/g7 system is empty')
print('for both branch choices, matching note 38/39')
print('scope: generic S!=1, fixed K0!=K1 necessity only; K0=K1 and S=1 handled elsewhere')
