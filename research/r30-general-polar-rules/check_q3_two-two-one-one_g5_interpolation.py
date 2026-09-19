#!/usr/bin/env python3
"""Exact bounded interpolation and g5 fingerprints for q=3 [2,2,1,1].

The Sage payload keeps the absolute repeated-root position ``a`` and the
simple-root symmetric coordinates ``S=k+l`` and ``P=k*l`` after the legal
normalization h=1.  It reconstructs the literal packet, solves the four
J2/J3 equations on S != 1, derives the two g5 numerators from the critical
value, and checks the S=1 augmented-minor compatibility separately.

This is a fingerprint/checkpoint only: no saturation or closure of the
simultaneous-g5 system is asserted.
"""
from __future__ import annotations

import subprocess
import sys


SAGE_WORKER = r'''
from sage.all import *


# ---------------------------------------------------------------------------
# Position-honest normalized packet.
# ---------------------------------------------------------------------------
R = PolynomialRing(QQ, names=('a', 'S', 'P', 'b'), order='degrevlex')
a, S, P, b = R.gens()
F = R.fraction_field()
U = PolynomialRing(F, 'u')
u = U.gen()

# h=1 is obtained only by the legal weighted scaling
# u=h*u_tilde, s=h^(1/2)*s_tilde, b=h^(7/2)*b_tilde.  The variable a below
# is the rescaled absolute position, not a translated root coordinate.
t = u-a
A0 = t**2*(t-1)**2*(t**2-S*t+P)
B0 = b*t*(t-1)
a_coeff = [A0[i] for i in range(7)]
a2, a3, a4, a5 = a_coeff[2], a_coeff[3], a_coeff[4], a_coeff[5]
tail_C = -2*a4*u**3 - 2*a5*u**4 - 2*u**5

# Literal packet-13 bands.  C0,C1,C2 are solved below; D0 and E0 are the
# native packet bands, not an independently chosen local normal form.
rows = []
rhs = []
for root in (a, a+1):
    w2 = A0.derivative(2)(root)/2
    alpha3 = A0.derivative(3)(root)/6
    q = B0.derivative()(root)
    j2_const = tail_C(root) - q**2/(4*w2)
    j3_const = (-b*root - q*tail_C.derivative()(root)/(2*w2)
                + b*q**2/(4*w2**2) - alpha3*q**3/(8*w2**3))
    rows.extend(((1, root, root**2, 0),
                 (0, -q/(2*w2), -q*root/w2, 1)))
    rhs.extend((-j2_const, -j3_const))

M = matrix(F, rows)
rhs = vector(F, rhs)
Rsep = 1-S+P
assert M.det() - b*(1-S)/(2*P*Rsep) == 0
assert A0 == t**2*(t-1)**2*(t**2-S*t+P)
assert B0 == b*t*(t-1)

# Reconstruct all packet bands after the generic (S != 1) interpolation.
solution = M.solve_right(rhs)
C0, C1, C2, d0 = solution
C = C0 + C1*u + C2*u**2 + tail_C
D = d0 - b*u
E = u**4 + a5*u**3 + a4*u**2 - (C2+a3)*u - (C1+a2)
assert C.degree() == 5 and C[5] == -2
assert D.degree() == 1 and D[1] == -b
assert E.degree() == 4 and E[4] == 1

# A direct band reconstruction audit in a separate polynomial ring.
XY = PolynomialRing(F, names=('x', 'y'))
x, y = XY.gens()
def in_y(poly):
    return sum(F(poly[i])*y**i for i in range(poly.degree()+1))
Pxy = (x**4*in_y(A0) + x**3*in_y(B0) + x**2*in_y(C)
       + x*in_y(D) + in_y(E))
assert Pxy.degree(x) == 4 and Pxy.degree(y) == 6
assert Pxy.coefficient({x: 4, y: 6}) == 1
assert in_y(A0).degree() == 6 and in_y(E).degree() == 4


# ---------------------------------------------------------------------------
# Rank-drop compatibility at S=1, without dividing by S-1.
# ---------------------------------------------------------------------------
def specialize_one(value):
    return F(value.numerator().subs({S: 1}) / value.denominator().subs({S: 1}))

M1 = matrix(F, [[specialize_one(entry) for entry in row] for row in M.rows()])
rhs1 = vector(F, [specialize_one(entry) for entry in rhs])
aug1 = M1.augment(matrix(F, 4, 1, list(rhs1)))
expected_minors = (
    a**2*b*(a+1)**2/P,
    a*b*(a+1)*(2*a+1)/P,
    a*b*(a+1)/P,
    -a*b**2*(a+1)/(2*P**2),
    0,
)
for omitted, expected in enumerate(expected_minors):
    cols = [j for j in range(5) if j != omitted]
    assert aug1.matrix_from_columns(cols).det() - expected == 0
# On the legal rank-drop locus b*P != 0, these minors force a*(a+1)=0.


# ---------------------------------------------------------------------------
# Critical-value g5, using the exact two-jet stationary approximation.
# ---------------------------------------------------------------------------
def eval_poly(coeffs, branch, order):
    branch = list(branch) + [F(0)]*(order+1-len(branch))
    out = [F(0)]*(order+1)
    for coefficient in reversed(coeffs):
        new = [F(0)]*(order+1)
        for i, value in enumerate(out):
            if value:
                for j in range(order+1-i):
                    new[i+j] += value*branch[j]
        new[0] += F(coefficient)
        out = new
    return out


def g5_at(root):
    def taylor(poly):
        return [F(poly.derivative(j)(root)/factorial(j))
                for j in range(min(poly.degree(), 5)+1)]

    local_A, local_B, local_C, local_D, local_E = [
        taylor(poly) for poly in (A0, B0, C, D, E)]
    w2 = local_A[2]
    alpha3 = local_A[3]
    q = local_B[1]
    t1 = -q/(2*w2)
    t2 = -(3*alpha3*t1**2 + 2*b*t1 + local_C[1])/(2*w2)
    branch = [F(0), t1, t2]

    local_derivatives = [
        [j*value for j, value in enumerate(coefficients[1:], 1)]
        for coefficients in (local_A, local_B, local_C, local_D, local_E)
    ]
    stationary = [F(0)]*3
    for shift, coefficients in enumerate(local_derivatives[:3]):
        values = eval_poly(coefficients, branch, 2-shift)
        for index, value in enumerate(values):
            stationary[shift+index] += value
    assert stationary[1] == 0 and stationary[2] == 0

    # F=Psi_u vanishes through order two.  Hence the omitted branch error is
    # O(s^3), and stationarity makes its critical-value error O(s^6).  Since
    # G=(4-s*d/ds)Psi, g5=-[s^5]Psi on this two-jet approximation.
    phi = [F(0)]*6
    for shift, coefficients in enumerate((local_A, local_B, local_C,
                                           local_D, local_E)):
        values = eval_poly(coefficients, branch, 5-shift)
        for index, value in enumerate(values):
            phi[shift+index] += value
    return -phi[5]


def primitive(value):
    numerator = R(value.numerator())
    denominator = R(value.denominator())
    content = gcd(numerator.coefficients())
    return numerator/content, denominator


g5_values = [g5_at(root) for root in (a, a+1)]
primitive_numerators = []
for index, value in enumerate(g5_values):
    numerator, denominator = primitive(value)
    primitive_numerators.append(numerator)
    assert all(monomial[3] % 2 == 1 for monomial in numerator.dict())
    expected_denominator = ((S-1)**2 * P**7 * Rsep**4
                            if index == 0 else
                            (S-1)**2 * P**4 * Rsep**7)
    assert denominator/expected_denominator in QQ


# Remove the legal nonzero b factor and encode b^2 as T.  This makes the
# fingerprints independent of a choice of square root for T.
QT = PolynomialRing(QQ, names=('a', 'S', 'P', 'T'), order='degrevlex')
aa, SS, PP, T = QT.gens()

def even_to_T(poly):
    result = QT.zero()
    for monomial, coefficient in poly.dict().items():
        assert monomial[3] % 2 == 0
        result += (coefficient*aa**monomial[0]*SS**monomial[1]
                   *PP**monomial[2]*T**(monomial[3]//2))
    return result


residuals = []
for numerator in primitive_numerators:
    quotient = numerator // b
    residuals.append(even_to_T(quotient))

fingerprints = tuple((poly.total_degree(), len(poly.monomials()),
                      tuple(poly.degree(variable)
                            for variable in (aa, SS, PP, T)))
                     for poly in residuals)
assert fingerprints == (
    (15, 193, (4, 9, 10, 2)),
    (15, 235, (4, 9, 10, 2)),
)


# The packet leakage scalar is retained, not inverted.  Its primitive
# numerator is b*L(a,S,P,T), with denominator supported only on the displayed
# generic pivot factors.
lambda_value = solution[3] - b*(2*a+1)
lambda_num, lambda_den = primitive(lambda_value)
assert all(monomial[3] % 2 == 1 for monomial in lambda_num.dict())
assert lambda_den/((S-1)*P**2*Rsep**2) in QQ
leakage = even_to_T(lambda_num // b)
assert (leakage.total_degree(), len(leakage.monomials()),
        tuple(leakage.degree(variable) for variable in (aa, SS, PP, T))) == (
            6, 17, (2, 3, 4, 1))

print('PASS R30 q3 [2,2,1,1] generic J2/J3 and g5 fingerprints')
print('normalized roots: a,a+1,a+k,a+l; S=k+l, P=k*l, T=b^2')
print('J2/J3 determinant: b*(1-S)/(2*P*(1-S+P))')
print('S=1 augmented minors force a*(a+1)=0 on b*P != 0')
print('g5 residual fingerprints (root a, root a+1):', fingerprints)
print('g5 denominator factors: (S-1)^2*P^7*(1-S+P)^4 and',
      '(S-1)^2*P^4*(1-S+P)^7')
print('root-separation divisor retained: b*P*(1-S+P)*(S^2-4*P)')
print('lambda numerator fingerprint:',
      (leakage.total_degree(), len(leakage.monomials()),
       tuple(leakage.degree(variable) for variable in (aa, SS, PP, T))))
print('scope: exact characteristic-zero packet replay; no g5 saturation/closure')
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
            [SAGE_CMD, _sage_worker_file(SAGE_WORKER)], text=True, capture_output=True, timeout=90,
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
