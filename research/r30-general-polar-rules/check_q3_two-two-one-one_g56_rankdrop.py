#!/usr/bin/env python3
"""Exact q=3 [2,2,1,1] S=1 rank-drop g5/g6 checkpoint.

The two legal compatibility strata are specialized separately at a=0 and
a=-1.  The packet is reconstructed in the absolute coordinate u, with one
free J2/J3 parameter r=C1.  The checker derives the first two later contact
coefficients at both double roots and probes their legal characteristic-zero
saturation.  A g5-only non-unit result is deliberately reported as OPEN;
the g5=g6 unit result is only the displayed finite contact system.
"""
from __future__ import annotations

import subprocess
import sys


SAGE_WORKER = r'''
from sage.all import *
import pathlib
import subprocess
import tempfile


# p is the simple-root product P at S=1, b is the nonzero quadratic-band
# coefficient, and r is the free C1 parameter left by rank-deficient J2/J3.
R = PolynomialRing(QQ, names=('p', 'b', 'r'), order='degrevlex')
p, b, r = R.gens()
F = R.fraction_field()
U = PolynomialRing(F, 'u')
u = U.gen()


def eval_poly(coefficients, branch, order):
    if order < 0:
        return []
    branch = list(branch) + [F(0)]*(order + 1 - len(branch))
    out = [F(0)]*(order + 1)
    for coefficient in reversed(coefficients):
        new = [F(0)]*(order + 1)
        for i, value in enumerate(out):
            if value:
                for j in range(order + 1 - i):
                    new[i + j] += value*branch[j]
        new[0] += F(coefficient)
        out = new
    return out


def derivative_series(local, branch, order):
    """Return the stationary-series coefficients through ``order``."""
    total = [F(0)]*(order + 1)
    for shift, coefficients in enumerate(local):
        if shift > order:
            continue
        derivative = [j*value for j, value in
                      enumerate(coefficients[1:], 1)]
        values = eval_poly(derivative, branch, order - shift)
        for index, value in enumerate(values):
            total[shift + index] += value
    return total


def value_series(local, branch, order):
    total = [F(0)]*(order + 1)
    for shift, coefficients in enumerate(local):
        values = eval_poly(coefficients, branch, order - shift)
        for index, value in enumerate(values):
            total[shift + index] += value
    return total


def contact_coefficient(packet, root, order):
    """Return g_order from G=(4-s*d/ds)Psi at a double root.

    t1,t2 solve stationarity through s^2.  For g6 the additional t3 solves
    stationarity through s^3; this is the first order at which the omitted
    critical-graph term can affect the critical value.
    """
    def taylor(poly):
        return [F(poly.derivative(j)(root)/factorial(j))
                for j in range(min(poly.degree(), order) + 1)]

    local = [taylor(poly) for poly in packet]
    w = local[0][2]
    q = local[1][1]
    alpha3 = local[0][3]
    t1 = -q/(2*w)
    t2 = -(3*alpha3*t1**2 + 2*b*t1 + local[2][1])/(2*w)
    branch = [F(0), t1, t2, F(0)]
    stationary = derivative_series(local, branch, 3)
    assert stationary[1] == 0 and stationary[2] == 0
    if order >= 6:
        t3 = -stationary[3]/(2*w)
        branch[3] = t3
        assert derivative_series(local, branch, 3)[3] == 0
    values = value_series(local, branch, order)
    return (4 - order)*values[order]


QT = PolynomialRing(QQ, names=('p', 'r', 'T'), order='degrevlex')
pp, rr, T = QT.gens()


def primitive_T(poly, odd_b=False):
    """Remove scalar content and replace every even b-power by T."""
    poly = R(poly)
    result = QT.zero()
    for monomial, coefficient in poly.dict().items():
        exponent = monomial[1] - (1 if odd_b else 0)
        assert exponent >= 0 and exponent % 2 == 0
        result += (coefficient*pp**monomial[0]
                   *T**(exponent//2)*rr**monomial[2])
    content = gcd([ZZ(coefficient) for coefficient in result.coefficients()])
    result = result*(QQ(1)/content)
    if result.leading_coefficient() < 0:
        result = -result
    return result


def fingerprint(poly):
    return (poly.total_degree(), len(poly.monomials()),
            tuple(poly.degree(variable) for variable in QT.gens()))


def msolve_probe(label, generators):
    """Run exact QQ saturation; timeout/non-unit is an OPEN result."""
    SAT = generators[0].parent()
    with tempfile.TemporaryDirectory(prefix='jc2-q3-2211-s1-') as directory:
        input_path = pathlib.Path(directory)/(label + '.ms')
        output_path = pathlib.Path(directory)/(label + '.out')
        payload = ('z,T,p,r\n0\n' +
                   ',\n'.join(str(generator).replace('**', '^')
                               for generator in generators) + '\n')
        input_path.write_text(payload, encoding='utf-8')
        try:
            completed = subprocess.run(
                ['msolve', '-f', str(input_path), '-o', str(output_path),
                 '-v', '0', '-l', '2'],
                check=False, capture_output=True, text=True, timeout=20,
            )
        except subprocess.TimeoutExpired:
            print(label + ': OPEN: msolve timeout after 20 seconds')
            return None
        result = output_path.read_text(encoding='utf-8').strip()
        print(label + ' msolve output:', result[:4000])
        unit = result.rstrip(':').strip() == '[-1]'
        print(label + (' EXACT-COMPUTATION-SCOPED: unit ideal'
                       if unit else
                       ' OPEN: no unit certificate'))
        return unit


all_data = []
for aval in (0, -1):
    # Literal packet-13 after legal h=1 scaling.  The absolute root location
    # is retained; this is not a source translation.
    t = u - aval
    A0 = t**2*(t - 1)**2*(t**2 - t + p)
    B0 = b*t*(t - 1)
    coefficients = [A0[i] for i in range(7)]
    a2, a3, a4, a5 = coefficients[2:6]
    tail_C = -2*a4*u**3 - 2*a5*u**4 - 2*u**5

    if aval == 0:
        C0 = b**2/(4*p)
        C1 = r
        C2 = 2*p - r + 2
        d0 = -b*r/(2*p) + b**3/(8*p**3)
        leakage_L = 8*p**3 + 4*p**2*r - b**2
        expected_lambda = -b*leakage_L/(8*p**3)
    else:
        C0 = b**2/(4*p)
        C1 = r
        C2 = -2*p + r - 2
        d0 = b*r/(2*p) + b**3/(8*p**3)
        leakage_L = 8*p**3 + 4*p**2*r + b**2
        expected_lambda = b*leakage_L/(8*p**3)

    # Verify the rank-deficient J2/J3 system directly, without a (1-S)
    # division.  The displayed vector is the one-parameter solution.
    rows = []
    rhs = []
    for root in (F(aval), F(aval + 1)):
        w2 = A0.derivative(2)(root)/2
        alpha3 = A0.derivative(3)(root)/6
        q = B0.derivative()(root)
        j2_const = tail_C(root) - q**2/(4*w2)
        j3_const = (-b*root - q*tail_C.derivative()(root)/(2*w2)
                    + b*q**2/(4*w2**2)
                    - alpha3*q**3/(8*w2**3))
        rows.extend(((1, root, root**2, 0),
                     (0, -q/(2*w2), -q*root/w2, 1)))
        rhs.extend((-j2_const, -j3_const))
    M = matrix(F, rows)
    rhs = vector(F, rhs)
    solution = vector(F, (C0, C1, C2, d0))
    assert M.rank() == 3
    assert len(M.right_kernel().basis()) == 1
    assert M*solution == rhs

    C = C0 + C1*u + C2*u**2 + tail_C
    D = d0 - b*u
    E = (u**4 + a5*u**3 + a4*u**2
         - (C2 + a3)*u - (C1 + a2))
    assert C.degree() == 5 and C[5] == -2
    assert D.degree() == 1 and D[1] == -b
    assert E.degree() == 4 and E[4] == 1
    packet = (A0, B0, C, D, E)
    lambda_value = d0 - b*(2*aval + 1)
    assert lambda_value - expected_lambda == 0

    contacts = {}
    for order in (5, 6):
        values = []
        for root in (aval, aval + 1):
            expression = contact_coefficient(packet, F(root), order)
            denominator = R(expression.denominator())
            assert denominator/(p**(7 if order == 5 else 9)) in QQ
            numerator = R(expression.numerator())
            values.append(primitive_T(numerator, odd_b=(order == 5)))
        contacts[order] = values

    expected = ((6, 7, (6, 2, 2)), (6, 7, (6, 2, 2)),
                (9, 13, (8, 3, 3)), (9, 14, (9, 3, 3)))
    if aval == -1:
        expected = ((6, 7, (6, 2, 2)), (6, 7, (6, 2, 2)),
                    (9, 14, (9, 3, 3)), (9, 13, (8, 3, 3)))
    actual = tuple(fingerprint(poly)
                   for poly in (contacts[5] + contacts[6]))
    assert actual == expected

    # T enforces b != 0; p separates the simple roots from the double roots;
    # 1-4p separates the two simple roots; L enforces lambda != 0.
    SAT = PolynomialRing(QQ, names=('z', 'T', 'p', 'r'), order='degrevlex')
    z, TT, p2, r2 = SAT.gens()
    mapping = QT.hom([p2, r2, TT], SAT)
    L = mapping(primitive_T(R(leakage_L)))
    Dlegal = TT*p2*(1 - 4*p2)*L
    generators_g5 = [mapping(poly) for poly in contacts[5]]
    generators_g56 = generators_g5 + [mapping(poly) for poly in contacts[6]]
    assert all(all(coefficient in ZZ for coefficient in generator.coefficients())
               for generator in generators_g56)
    generators_g5.append(z*Dlegal - 1)
    generators_g56.append(z*Dlegal - 1)
    all_data.append((aval, contacts, L, generators_g5, generators_g56))

    print('stratum a=%s: rank(M)=3, free parameter r=C1' % aval)
    print('  lambda numerator L:', L)
    print('  legal divisor D=T*p*(1-4*p)*L')
    print('  g5 fingerprints:', tuple(fingerprint(poly)
                                     for poly in contacts[5]))
    print('  g6 fingerprints:', tuple(fingerprint(poly)
                                     for poly in contacts[6]))
    msolve_probe('a%s_g5' % ('0' if aval == 0 else 'minus1'),
                 generators_g5)
    msolve_probe('a%s_g56' % ('0' if aval == 0 else 'minus1'),
                 generators_g56)

print('PASS R30 q3 [2,2,1,1] S=1 rank-drop packet/g5/g6 replay')
print('compatibility strata: a=0 and a=-1, treated separately')
print('rank-drop legal factors retained: b*p*(1-4*p)*lambda')
print('scope: exact QQ finite contact filters; no full rank-drop closure')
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
            [SAGE_CMD, _sage_worker_file(SAGE_WORKER)], text=True, capture_output=True, timeout=100,
        )
    except FileNotFoundError:
        print('BLOCKED: SageMath is required for the exact rank-drop replay.',
              file=sys.stderr)
        return 2
    except subprocess.TimeoutExpired:
        print('BLOCKED: SageMath wrapper exceeded 100 seconds.',
              file=sys.stderr)
        return 2
    sys.stdout.write(completed.stdout)
    sys.stderr.write(completed.stderr)
    return completed.returncode


if __name__ == '__main__':
    raise SystemExit(main())
