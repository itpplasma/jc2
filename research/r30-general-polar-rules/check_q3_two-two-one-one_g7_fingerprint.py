#!/usr/bin/env python3
"""Exact cubic-jet g7 fingerprints for generic q=3 [2,2,1,1]."""
from __future__ import annotations

import importlib.util
import pathlib
import subprocess
import sys


HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "check_q3_two-two-one-one_g5_interpolation.py"
spec = importlib.util.spec_from_file_location("q3_g5_interpolation", SOURCE)
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)


EXTRA = r'''

def g7_at(root):
    def taylor(poly):
        return [F(poly.derivative(j)(root)/factorial(j))
                for j in range(min(poly.degree(), 7)+1)]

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

    local_derivatives = [
        [j*value for j, value in enumerate(coefficients[1:], 1)]
        for coefficients in (local_A, local_B, local_C, local_D)]
    stationary = [F(0)]*4
    for shift, coefficients in enumerate(local_derivatives):
        values = eval_poly(coefficients, branch, 3-shift)
        for index, value in enumerate(values):
            stationary[shift+index] += value
    assert all(stationary[index] == 0 for index in (1, 2, 3))

    critical_value = [F(0)]*8
    for shift, coefficients in enumerate(
            (local_A, local_B, local_C, local_D, local_E)):
        values = eval_poly(coefficients, branch, 7-shift)
        for index, value in enumerate(values):
            critical_value[shift+index] += value
    return -3*critical_value[7]


def primitive(value):
    numerator = R(value.numerator())
    denominator = R(value.denominator())
    content = gcd(numerator.coefficients())
    numerator /= content
    if numerator.leading_coefficient() < 0:
        numerator = -numerator
    return numerator, denominator


def even_to_T(poly):
    result = QT.zero()
    for monomial, coefficient in poly.dict().items():
        assert monomial[3] % 2 == 0
        result += (coefficient*aa**monomial[0]*SS**monomial[1]
                   *PP**monomial[2]*T**(monomial[3]//2))
    return result


expected = ((23, 993, (6, 14, 16, 3)),
            (23, 1289, (6, 14, 16, 3)))
expected_denominators = (
    (S-1)**3 * P**11 * Rsep**6,
    (S-1)**3 * P**6 * Rsep**11,
)
for index, (root, expected_fp, expected_denominator) in enumerate(
        zip((a, a+1), expected, expected_denominators)):
    value = g7_at(root)
    numerator, denominator = primitive(value)
    assert denominator/expected_denominator in QQ
    assert all(monomial[3] % 2 == 1 for monomial in numerator.dict())
    reduced = even_to_T(numerator // b)
    fingerprint = (reduced.total_degree(), len(reduced.monomials()),
                   tuple(reduced.degree(variable)
                         for variable in (aa, SS, PP, T)))
    assert fingerprint == expected_fp
    print('root %d cubic-jet stationarity: PASS' % index)
    print('root %d g7 fingerprint:' % index, fingerprint)
    print('root %d denominator support:' % index, expected_denominator)

print('PASS R30 q3 [2,2,1,1] cubic-jet g7 fingerprints')
print('scope: exact characteristic-zero next-contact fingerprint only')
print('nonclaims: no asymmetric saturation, no generic closure, no JC2 conclusion')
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
            timeout=120,
        )
    except FileNotFoundError:
        print('BLOCKED: SageMath is required for the exact g7 replay.',
              file=sys.stderr)
        return 2
    except subprocess.TimeoutExpired:
        print('BLOCKED: SageMath replay exceeded 120 seconds.', file=sys.stderr)
        return 2
    sys.stdout.write(completed.stdout)
    sys.stderr.write(completed.stderr)
    return completed.returncode


if __name__ == '__main__':
    raise SystemExit(main())
