#!/usr/bin/env python3
"""Bounded generic legal-saturation probe for q=3 [2,2,1,1] g5.

The adjacent interpolation checker regenerates the literal packet residuals.
This wrapper adds the full legal divisor and sends the exact characteristic-
zero system to msolve.  A timeout or a non-unit positive-dimensional output is
reported as OPEN; it is not converted into an exclusion claim.
"""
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

# The full generic legal divisor.  T=b^2 enforces b != 0; P and R enforce
# separation from the double roots; S^2-4P separates the two simple roots;
# S-1 is the interpolation pivot; leakage is the explicit lambda numerator.
root_discriminant = SS**2 - 4*PP
legal_divisor = (T*PP*(1-SS+PP)*(SS-1)*root_discriminant*leakage)
assert legal_divisor != 0

SAT = PolynomialRing(QQ, names=('z', 'T', 'a', 'S', 'P'),
                     order='degrevlex')
z, TT, aa, SS2, PP2 = SAT.gens()
mapping = QT.hom([aa, SS2, PP2, TT], SAT)
generators = [mapping(residuals[0]), mapping(residuals[1]),
              z*mapping(legal_divisor)-1]
assert all(generator.parent() is SAT for generator in generators)
assert all(all(coefficient in ZZ for coefficient in generator.coefficients())
           for generator in generators)

print('generic saturated variables: z,T,a,S,P')
print('generic saturated equations: 2 primitive g5 residuals + z*D-1')
print('legal divisor D=T*P*(1-S+P)*(S-1)*(S^2-4P)*L')
print('residual fingerprints:',
      ((residuals[0].total_degree(), len(residuals[0].monomials())),
       (residuals[1].total_degree(), len(residuals[1].monomials()))))

# This is deliberately a bounded probe.  The system has four source
# variables before saturation and is not presumed zero-dimensional.
with tempfile.TemporaryDirectory(prefix='jc2-q3-2211-g5-sat-') as directory:
    input_path = pathlib.Path(directory)/'generic_g5.ms'
    output_path = pathlib.Path(directory)/'generic_g5.out'
    payload = ('z,T,a,S,P\n0\n' +
               ',\n'.join(str(generator).replace('**', '^')
                           for generator in generators) + '\n')
    input_path.write_text(payload, encoding='utf-8')
    try:
        completed = subprocess.run(
            ['msolve', '-f', str(input_path), '-o', str(output_path),
             '-v', '0', '-l', '2'],
            check=False, capture_output=True, text=True, timeout=15,
        )
    except subprocess.TimeoutExpired:
        print('OPEN: msolve timeout after 15 seconds; no saturation certificate')
    else:
        result = output_path.read_text(encoding='utf-8').strip()
        print('msolve return code:', completed.returncode)
        print('msolve output:', result[:12000])
        if result.rstrip(':').strip() == '[-1]':
            print('EXACT-COMPUTATION-SCOPED: generic legal ideal is unit')
        else:
            print('OPEN: msolve returned no unit certificate')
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
    worker = module.SAGE_WORKER + EXTRA
    try:
        completed = subprocess.run(
            [SAGE_CMD, _sage_worker_file(worker)], text=True, capture_output=True, timeout=70,
        )
    except FileNotFoundError:
        print('BLOCKED: SageMath is required for the exact saturation probe.',
              file=sys.stderr)
        return 2
    except subprocess.TimeoutExpired:
        print('BLOCKED: SageMath wrapper exceeded 70 seconds.', file=sys.stderr)
        return 2
    sys.stdout.write(completed.stdout)
    sys.stderr.write(completed.stderr)
    return completed.returncode


if __name__ == '__main__':
    raise SystemExit(main())
