#!/usr/bin/env python3
"""Exact generic-position g5/g6 filter for the q=3 [2,2,2] two-zero chart.

The algebra is generated in Sage over QQ and handed to msolve over the
characteristic-zero field.  The checker deliberately certifies only the
four equations

    g5(a)=g6(a)=g5(a+h)=g6(a+h)=0

on the normalized generic chart h=1, with the legal divisor saturated.  The
normalization argument and the midpoint h=2*k chart are stated in the
companion note; neither is silently folded into this certificate.
"""
from __future__ import annotations

import subprocess
import sys


SAGE_WORKER = r'''
from sage.all import QQ, PolynomialRing
import os
import subprocess
import tempfile


R = PolynomialRing(QQ, names=('a', 'k', 'T'))
a, k, T = R.gens()
F = R.fraction_field()
U = PolynomialRing(F, 't')
t = U.gen()
BB = PolynomialRing(F, 'b')
b = BB.gen()
Q = BB.quotient(b*b - F(T), 'bb')
bb = Q.gen()


# Literal packet-13 source after h=1 normalization.  The source roots are
# a, a+1, a+k and B0=b*(u-a)*(u-a-1).
Aglobal = (t-a)**2*(t-a-1)**2*(t-a-k)**2
a2, a3, a4, a5 = [Aglobal[i] for i in (2, 3, 4, 5)]
tail_global = -2*a4*t**3 - 2*a5*t**4 - 2*t**5
tail = tail_global(t+a)

# J2 at the two simple B0 zeros, followed by the nonresonant J3 pivot.
C0 = F(T)/(4*k**2)
C1 = F(T)/(4*(1-k)**2)
Cbase = tail + (C0-tail[0]) + (C1-tail(1)-C0+tail[0])*t


def j3_over_b(C, r, w, z, qbar):
    return (qbar*C.derivative()(r)/(2*w**2) - F(T)/(4*w**4)
            + z*qbar**3*F(T)/(4*w**5))


La0 = j3_over_b(Cbase, 0, F(k), F(-1-k), -1)
Lc0 = j3_over_b(Cbase, 1, F(1-k), F(2-k), 1)
pivot = F(1)/(2*k**2)-F(1)/(2*(1-k)**2)
assert pivot == F(1-2*k)/(2*k**2*(1-k)**2)
quadratic = -(La0-1-Lc0)/pivot
C = Cbase + quadratic*t*(t-1)
La = j3_over_b(C, 0, F(k), F(-1-k), -1)
Lc = j3_over_b(C, 1, F(1-k), F(2-k), 1)
assert La-1-Lc == 0
Cglobal = C(t-a)
Bglobal = (t-a)*(t-a-1)
Dglobal = La+a-t
Eglobal = t**4+a5*t**3+a4*t**2-(quadratic+a3)*t-(Cglobal[1]+a2)


def multiply(left, right, order):
    out = [Q.zero()]*(order+1)
    for i in range(min(len(left), order+1)):
        if not left[i]:
            continue
        for j in range(min(len(right), order+1-i)):
            if right[j]:
                out[i+j] += left[i]*right[j]
    return out


def eval_local(coefficients, branch, order):
    out = [Q.zero()]*(order+1)
    for value in reversed(coefficients):
        out = multiply(out, branch, order)
        out[0] += Q(value)
    return out


def compose(parts, branch, order):
    out = [Q.zero()]*(order+1)
    for shift, coefficients in enumerate(parts):
        if shift > order:
            break
        value = eval_local(coefficients, branch, order-shift)
        for j in range(order-shift+1):
            out[shift+j] += value[j]
    return out


def primitive_numerator(value):
    value = F(value)
    numerator = R(value.numerator())
    return R(numerator/numerator.content())


residuals = []
rational_residuals = []
for r, w, z, qbar in ((0, F(k), F(-1-k), -1),
                       (1, F(1-k), F(2-k), 1)):
    local_A = [0, 0, w*w, 2*w*z, z*z+2*w, 2*z, 1]
    local_B = [bb*v for v in Bglobal(t+a+r).list()]
    local_C = C(t+r).list()
    local_D = [bb*v for v in Dglobal(t+a+r).list()]
    local_E = Eglobal(t+a+r).list()
    bands = [local_A, local_B, local_C, local_D, local_E]
    derivatives = [[(j+1)*v for j, v in enumerate(band[1:])]
                   for band in bands]

    # For g5 and g6 the critical graph is needed only through t^3: the
    # omitted terms multiply the stationary derivative at order >=4.
    branch = [Q.zero()]*4
    for n in range(1, 4):
        branch[n] = -compose(derivatives, branch, n)[n]/Q(2*w*w)
    assert all(v == 0 for v in compose(derivatives, branch, 3))

    phi = compose(bands, branch, 7)
    assert phi[1] == phi[2] == phi[3] == 0
    for n in (5, 6):
        g = ((4-n)*phi[n]).lift()
        parity = n % 2
        assert all(g[j] == 0 for j in range(2) if j != parity)
        value = F(g[parity])
        numerator = primitive_numerator(value)
        residuals.append(numerator)
        rational_residuals.append(value)


# Fingerprints are an audit of the generated exact system, not a substitute
# for regenerating it.  They also detect accidental truncation or a different
# packet reconstruction.
expected = ((20, 63, 2), (30, 180, 3),
            (20, 66, 2), (30, 179, 3))
for polynomial, fingerprint in zip(residuals, expected):
    assert (polynomial.total_degree(), len(polynomial.monomials()),
            polynomial.degree(T)) == fingerprint


# The packet residual is lambda=b*(La-a-1).  Its primitive numerator is the
# legal leakage factor up to sign.
lambda_over_b = F(La-a-1)
leakage = primitive_numerator(lambda_over_b)
L = R(4*a*(a+1)*k**3*(1-k)**3 + T*(1-2*k))
assert leakage == -L
D = T*k*(k-1)*(2*k-1)*L

# All divisions used above are visible here.  In particular no a-dependent
# factor, leading coefficient, or lambda was inverted while deriving g5/g6.
for value in rational_residuals:
    denominator = R(F(value).denominator())
    factors = denominator.factor()
    assert factors
    for factor, _exponent in factors:
        assert factor in (k, k-1, 2*k-1) or factor.is_constant()


# Exact QQ certificate.  The auxiliary z enforces D != 0.  msolve's [-1]
# output means that the system has no solution in an algebraic closure of QQ;
# this is not a finite-field computation.
S = PolynomialRing(QQ, names=('z', 'T', 'a', 'k'), order='degrevlex')
z, TT, aa, kk = S.gens()
mapping = R.hom([aa, kk, TT], S)
indices = (0, 1, 2, 3)
generators = [mapping(residuals[i]) for i in indices]
generators.append(z*mapping(D)-1)
assert all(all(c.denominator() == 1 for c in f.coefficients())
           for f in generators)

payload = ('z,T,a,k\n0\n' +
           ',\n'.join(str(f).replace('**', '^') for f in generators) + '\n')
with tempfile.TemporaryDirectory(prefix='jc2-q3-g56-') as directory:
    input_path = os.path.join(directory, 'g56.ms')
    output_path = os.path.join(directory, 'g56.out')
    with open(input_path, 'w', encoding='utf-8') as handle:
        handle.write(payload)
    completed = subprocess.run(
        ['msolve', '-f', input_path, '-o', output_path, '-v', '0', '-l', '2'],
        check=True, capture_output=True, text=True, timeout=60)
    result = open(output_path, encoding='utf-8').read().strip()
    assert result.rstrip(':').strip() == '[-1]'

print('PASS R30 q3 [2,2,2] generic two-zero g5/g6 QQ saturation')
print('normalized variables: h=1, q=k/h, p=a/h, T=b^2/h^7')
print('residual fingerprints (g5_a,g6_a,g5_c,g6_c):', expected)
print('legal divisor: T*k*(k-1)*(2*k-1)*L, L=4*a*(a+1)*k^3*(1-k)^3+T*(1-2*k)')
print('msolve QQbar result: [-1]')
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
            [SAGE_CMD, _sage_worker_file(SAGE_WORKER)], text=True,
            capture_output=True, timeout=90,
        )
    except FileNotFoundError:
        print('BLOCKED: SageMath is required for the exact packet replay.',
              file=sys.stderr)
        return 2
    except subprocess.TimeoutExpired:
        print('BLOCKED: SageMath replay exceeded 90 seconds.', file=sys.stderr)
        return 2
    sys.stdout.write(completed.stdout)
    sys.stderr.write(completed.stderr)
    return completed.returncode


if __name__ == '__main__':
    raise SystemExit(main())
