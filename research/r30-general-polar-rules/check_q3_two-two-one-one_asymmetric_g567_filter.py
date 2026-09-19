#!/usr/bin/env python3
"""Exact generic q=3 asymmetric g5/g6/g7 saturation filter."""
from __future__ import annotations

import importlib.util
import pathlib
import subprocess
import sys
import tempfile


HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "check_q3_two-two-one-one_g5_interpolation.py"
spec = importlib.util.spec_from_file_location("q3_g5_interpolation", SOURCE)
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)


EXTRA = r'''

import pathlib
import subprocess
import tempfile

def critical_value_coeff(root, order, euler_factor):
    def taylor(poly):
        return [F(poly.derivative(j)(root)/factorial(j))
                for j in range(min(poly.degree(), order)+1)]

    local_A, local_B, local_C, local_D, local_E = [
        taylor(poly) for poly in (A0, B0, C, D, E)]
    w2 = local_A[2]
    alpha3 = local_A[3]
    q = local_B[1]
    t1 = -q/(2*w2)
    t2 = -(3*alpha3*t1**2 + 2*b*t1 + local_C[1])/(2*w2)
    a4 = local_A[4] if len(local_A) > 4 else F(0)
    b2 = local_B[2] if len(local_B) > 2 else F(0)
    b3 = local_B[3] if len(local_B) > 3 else F(0)
    c2 = local_C[2] if len(local_C) > 2 else F(0)
    d1 = local_D[1] if len(local_D) > 1 else F(0)
    t3 = -(6*alpha3*t1*t2 + 4*a4*t1**3 + 2*b2*t2
           + 3*b3*t1**2 + 2*c2*t1 + d1)/(2*w2)
    branch = [F(0), t1, t2, t3]

    # The cubic jet is stationary through order three.  For order 6 and 7
    # this is enough because the omitted graph correction affects phi first
    # at order 8.
    local_derivatives = [
        [j*value for j, value in enumerate(coefficients[1:], 1)]
        for coefficients in (local_A, local_B, local_C, local_D)]
    stationary = [F(0)]*4
    for shift, coefficients in enumerate(local_derivatives):
        values = eval_poly(coefficients, branch, 3-shift)
        for index, value in enumerate(values):
            stationary[shift+index] += value
    assert all(stationary[index] == 0 for index in (1, 2, 3))

    critical_value = [F(0)]*(order+1)
    for shift, coefficients in enumerate(
            (local_A, local_B, local_C, local_D, local_E)):
        values = eval_poly(coefficients, branch, order-shift)
        for index, value in enumerate(values):
            critical_value[shift+index] += value
    return euler_factor*critical_value[order]


def primitive_numerator(value, divide_b=False):
    numerator = R(value.numerator())
    if divide_b:
        numerator = numerator // b
    content = gcd(numerator.coefficients())
    numerator /= content
    if numerator.leading_coefficient() < 0:
        numerator = -numerator
    return numerator


def even_to_T(numerator):
    assert {monomial[3] % 2 for monomial in numerator.dict()} == {0}
    result = QT.zero()
    for monomial, coefficient in numerator.dict().items():
        result += (coefficient*aa**monomial[0]*SS**monomial[1]
                   *PP**monomial[2]*T**(monomial[3]//2))
    return result


g6_values = [
    even_to_T(primitive_numerator(
        critical_value_coeff(root, 6, -2)))
    for root in (a, a+1)
]
g7_values = [
    even_to_T(primitive_numerator(
        critical_value_coeff(root, 7, -3), divide_b=True))
    for root in (a, a+1)
]

expected = {
    'g5': ((15, 193, (4, 9, 10, 2)),
           (15, 235, (4, 9, 10, 2))),
    'g6': ((22, 780, (6, 13, 15, 3)),
           (22, 865, (6, 13, 15, 3))),
    'g7': ((23, 993, (6, 14, 16, 3)),
           (23, 1289, (6, 14, 16, 3))),
}
actual = {
    'g5': tuple((p.total_degree(), len(p.monomials()),
                 tuple(p.degree(v) for v in (aa, SS, PP, T)))
                for p in residuals),
    'g6': tuple((p.total_degree(), len(p.monomials()),
                 tuple(p.degree(v) for v in (aa, SS, PP, T)))
                for p in g6_values),
    'g7': tuple((p.total_degree(), len(p.monomials()),
                 tuple(p.degree(v) for v in (aa, SS, PP, T)))
                for p in g7_values),
}
assert actual == expected
for name in ('g5', 'g6', 'g7'):
    print(name, 'fingerprints:', actual[name])

Rsep_T = 1 - SS + PP
D = T*PP*Rsep_T*(SS**2 - 4*PP)*(SS - 1)*leakage
SAT = PolynomialRing(QQ, names=('z', 'a', 'S', 'P', 'T'),
                      order='degrevlex')
z, a_sat, S_sat, P_sat, T_sat = SAT.gens()
mapping = QT.hom([a_sat, S_sat, P_sat, T_sat], SAT)


def run_saturation(label, high_root):
    equations = [mapping(residuals[0]), mapping(g6_values[0]),
                 mapping(g7_values[high_root]), mapping(residuals[1]),
                 mapping(g6_values[1]), z*mapping(D) - 1]
    with tempfile.TemporaryDirectory(prefix='jc2-q3-asym-g567-') as directory:
        input_path = pathlib.Path(directory)/(label + '.ms')
        output_path = pathlib.Path(directory)/(label + '.out')
        input_path.write_text(
            'z,a,S,P,T\n0\n' +
            ',\n'.join(str(equation).replace('**', '^')
                       for equation in equations) + '\n',
            encoding='utf-8')
        try:
            completed = subprocess.run(
                ['msolve', '-f', str(input_path), '-o', str(output_path),
                 '-v', '0', '-l', '2'],
                check=False, capture_output=True, text=True, timeout=60,
            )
        except subprocess.TimeoutExpired:
            print(label + ': OPEN: msolve timeout after 60 seconds')
            return False
        result = output_path.read_text(encoding='utf-8').strip()
        print(label + ' msolve output:', result[:1000])
        if result.rstrip(':').strip() != '[-1]':
            print(label + ': OPEN: no unit certificate')
            return False
        print(label + ': EXACT-COMPUTATION-SCOPED unit ideal')
        return True


assert run_saturation('g7_at_a', 0)
assert run_saturation('g7_at_a_plus_1', 1)
print('PASS R30 q3 [2,2,1,1] asymmetric g5/g6/g7 filter')
print('legal divisor retained: T*P*(1-S+P)*(S^2-4P)*(S-1)*L')
print('both designated high-contact branches return [-1]')
print('scope: generic S!=1 and fixed K0!=K1 necessity; K0=K1 remains OPEN')
'''



# SageMath 10.9 removed the `-python` passthrough that this checker used to
# feed its worker on stdin (repaired 19 September 2026). The worker source is
# unchanged; only the invocation is. `sage <file>` runs the file under Sage's
# own Python, which is what `sage -python -` did.
SAGE_CMD = 'sage'


def _sage_worker_file(source: str) -> str:
    """Write the worker to a temporary .py file and return its path."""
    import tempfile
    handle = tempfile.NamedTemporaryFile(
        mode='w', suffix='.py', prefix='sage_worker_', delete=False)
    handle.write(source)
    handle.close()
    return handle.name

def main() -> int:
    try:
        completed = subprocess.run(
            [SAGE_CMD, _sage_worker_file(module.SAGE_WORKER + EXTRA)],
            text=True,
            capture_output=True,
            timeout=240,
        )
    except FileNotFoundError:
        print('BLOCKED: SageMath is required for the asymmetric replay.',
              file=sys.stderr)
        return 2
    except subprocess.TimeoutExpired:
        print('BLOCKED: SageMath wrapper exceeded 240 seconds.', file=sys.stderr)
        return 2
    sys.stdout.write(completed.stdout)
    sys.stderr.write(completed.stderr)
    return completed.returncode


if __name__ == '__main__':
    raise SystemExit(main())
