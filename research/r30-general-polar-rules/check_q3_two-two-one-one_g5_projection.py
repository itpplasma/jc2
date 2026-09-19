#!/usr/bin/env python3
"""Exact T-projection checkpoint for generic q=3 [2,2,1,1] g5.

The note-24 Sage replay regenerates the two primitive g5 residuals.  This
checker computes their exact resultant in T, the linear T-subresultant, and
the two legal absolute-position slices a=0,-1.  It records OPEN boundaries;
it does not claim saturation or closure of the remaining H=0 locus.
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


Q0, Q1 = residuals
Rsep = 1 - SS + PP
disc = SS**2 - 4*PP


def tcoef(poly, exponent):
    result = QT.zero()
    for monomial, coefficient in poly.dict().items():
        if monomial[3] == exponent:
            result += (coefficient*aa**monomial[0]
                       *SS**monomial[1]*PP**monomial[2])
    return result


def primitive(poly):
    poly = QT(poly)
    content = gcd([ZZ(coefficient) for coefficient in poly.coefficients()])
    poly = poly*(QQ(1)/content)
    if poly.leading_coefficient() < 0:
        poly = -poly
    return poly


def fingerprint(poly, variables=(aa, SS, PP)):
    return (poly.total_degree(), len(poly.monomials()),
            tuple(poly.degree(variable) for variable in variables))


q02, q01, q00 = [tcoef(Q0, exponent) for exponent in (2, 1, 0)]
q12, q11, q10 = [tcoef(Q1, exponent) for exponent in (2, 1, 0)]
assert Q0.degree(T) == 2 and Q1.degree(T) == 2

# The resultant is a necessary projection condition, including all leading-
# coefficient degeneracies.  Only the already-legal generic factors are
# removed from the displayed residual; a and a+1 are retained as slices.
resultant = QT(Q0.resultant(Q1, T))
resultant_factor = aa*(aa + 1)*Rsep**8*PP**8*(SS - 1)**8
H_raw = QT(resultant/resultant_factor)
H = primitive(H_raw)
assert H_raw == (QQ(H_raw.leading_coefficient())
                 / QQ(H.leading_coefficient()))*H
assert fingerprint(H) == (22, 814, (6, 17, 13))
for legal_projection_factor in (PP, Rsep, SS - 1, disc):
    assert gcd(H, legal_projection_factor).total_degree() == 0
for retained_position_factor in (aa, aa + 1):
    assert gcd(H, retained_position_factor).total_degree() == 0

# Eliminate T^2 by q12*Q0-q02*Q1.  The common factor consists only of legal
# generic factors.  The resulting relation is U*T+V=0; U=0 is retained as a
# separate exceptional stratum rather than divided out.
linear_raw = QT(q12*Q0 - q02*Q1)
linear_factor = 16*Rsep**2*PP**2*(SS - 1)**5
linear_reduced = primitive(QT(linear_raw/linear_factor))
assert linear_reduced.degree(T) == 1
U = tcoef(linear_reduced, 1)
V = tcoef(linear_reduced, 0)
assert fingerprint(linear_reduced, (aa, SS, PP, T)) == (15, 295, (4, 11, 9, 1))
assert fingerprint(U) == (12, 138, (2, 11, 7))
assert fingerprint(V) == (15, 157, (4, 9, 9))
assert gcd(U, V).total_degree() == 0
assert U % (SS - 1) == 0
assert V % (aa*(aa + 1)*PP*Rsep) == 0

# On U != 0, T=-V/U.  The numerator obtained by substituting this into Q0 is
# divisible by H; this is an exact consistency identity, not a division in
# the checker.  The quotient is retained as a fingerprint for replay.
substitution_numerator = QT(q02*V**2 - q01*V*U + q00*U**2)
assert substitution_numerator % H == 0
quotient = QT(substitution_numerator/H)
assert fingerprint(quotient) == (17, 126, (2, 11, 11))

print('PASS R30 q3 [2,2,1,1] generic g5 T-projection replay')
print('resultant factor: const*a*(a+1)*P^8*R^8*(S-1)^8*H')
print('H fingerprint (degree,terms,deg_a,deg_S,deg_P):', fingerprint(H))
print('gcd(H,P*R*(S-1)*(S^2-4P)) = 1')
print('gcd(H,a*(a+1)) = 1')
print('linear subresultant: U*T+V=0')
print('linear reduced fingerprint:',
      fingerprint(linear_reduced, (aa, SS, PP, T)))
print('U fingerprint:', fingerprint(U))
print('V fingerprint:', fingerprint(V))
print('U and V gcd: 1; U has factor S-1; V has factors a*(a+1)*P*R')
print('U!=0 route: T=-V/U with H=0; U=0 route retained separately')
print('substitution numerator quotient fingerprint:', fingerprint(quotient))


def msolve_probe(label, generators, variables):
    sat = generators[0].parent()
    with tempfile.TemporaryDirectory(prefix='jc2-q3-2211-proj-') as directory:
        input_path = pathlib.Path(directory)/(label + '.ms')
        output_path = pathlib.Path(directory)/(label + '.out')
        payload = (','.join(variables) + '\n0\n' +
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
            return
        result = output_path.read_text(encoding='utf-8').strip()
        print(label + ' msolve output:', result[:3000])
        if result.rstrip(':').strip() == '[-1]':
            print(label + ': EXACT-COMPUTATION-SCOPED unit ideal')
        else:
            print(label + ': OPEN: no unit certificate')


# The resultant factor a*(a+1) is not legal to invert.  Replay both slices
# with the complete generic legal divisor, including leakage.
for absolute_a in (0, -1):
    SAT = PolynomialRing(QQ, names=('z', 'T', 'S', 'P'), order='degrevlex')
    z, TT, SS2, PP2 = SAT.gens()
    mapping = QT.hom([absolute_a, SS2, PP2, TT], SAT)
    leakage_slice = leakage.subs({aa: absolute_a})
    D_sat = (TT*PP2*(1 - SS2 + PP2)*(SS2**2 - 4*PP2)
             *(SS2 - 1)*mapping(leakage_slice))
    generators = [mapping(Q0.subs({aa: absolute_a})),
                  mapping(Q1.subs({aa: absolute_a})), z*D_sat - 1]
    print('a=%s slice legal variables: z,T,S,P' % absolute_a)
    msolve_probe('a%s_slice' % ('0' if absolute_a == 0 else 'minus1'),
                 generators, ('z', 'T', 'S', 'P'))

# Probe the projection-only U=0 exceptional stratum.  This intentionally
# retains no T-dependent leakage condition because T has been projected out;
# a non-unit result is only an OPEN boundary for the next split.
SATP = PolynomialRing(QQ, names=('z', 'a', 'S', 'P'), order='degrevlex')
z2, aa2, SS3, PP3 = SATP.gens()
projection_mapping = QT.hom([aa2, SS3, PP3, 0], SATP)
projection_divisor = (PP3*(1 - SS3 + PP3)
                      *(SS3**2 - 4*PP3)*(SS3 - 1))
exception_generators = [projection_mapping(U), projection_mapping(V),
                        projection_mapping(H), z2*projection_divisor - 1]
msolve_probe('U0_projection', exception_generators, ('z', 'a', 'S', 'P'))

# An exact legal g5-only point explains why the generic saturation probe must
# remain OPEN.  Keep the absolute position a=0; this is not a translation of
# the packet.  With S=2, P=p and T=2*p^2*(p-1)^3, both g5 equations vanish on
# the cubic f(p)=9*p^3-32*p^2+40*p-12.
RP = PolynomialRing(QQ, 'p')
p = RP.gen()
f = 9*p**3 - 32*p**2 + 40*p - 12
T_survivor = 2*p**2*(p - 1)**3
survivor_map = QT.hom([0, 2, p, T_survivor], RP)
Q0_survivor = RP(survivor_map(Q0))
Q1_survivor = RP(survivor_map(Q1))
L_survivor = RP(survivor_map(leakage))
assert Q0_survivor == -32*p**4*(p - 1)**6*f
assert Q1_survivor == 0
assert L_survivor == 4*p**2*(p - 1)**4
assert gcd(f, p*(p - 1)) == 1
print('legal g5 witness: a=0, S=2, P=p, T=2*p^2*(p-1)^3')
print('witness cubic:', f)
print('witness leakage numerator:', L_survivor)
print('witness legal factors gcd:', gcd(f, p*(p - 1)))

# Independent sixth-contact replay on this witness.  The packet critical
# branch t=t1*s+t2*s^2+t3*s^3 is solved from Psi_u=0 through order three;
# g6 is (4-6) times the order-six critical-value coefficient.  This is only a
# witness audit, not a general g6 computation.
def g6_at(root):
    def taylor6(poly):
        root_F = F(root)
        return [F(poly.derivative(j)(root_F)/factorial(j))
                for j in range(min(poly.degree(), 6)+1)]

    local_A, local_B, local_C, local_D, local_E = [
        taylor6(poly) for poly in (A0, B0, C, D, E)]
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

    critical_value = [F(0)]*7
    for shift, coefficients in enumerate(
            (local_A, local_B, local_C, local_D, local_E)):
        values = eval_poly(coefficients, branch, 6-shift)
        for index, value in enumerate(values):
            critical_value[shift+index] += value
    return -2*critical_value[6]


def even_b_to_T(value):
    numerator = R(value.numerator())
    denominator = R(value.denominator())

    def convert(poly):
        result = QT.zero()
        for monomial, coefficient in poly.dict().items():
            assert monomial[3] % 2 == 0
            result += (coefficient*aa**monomial[0]*SS**monomial[1]
                       *PP**monomial[2]*T**(monomial[3]//2))
        return result

    return convert(numerator)/convert(denominator)


g6_a = even_b_to_T(g6_at(F(a)))
g6_a1 = even_b_to_T(g6_at(F(a+1)))
g6_map = QT.hom([0, 2, p, T_survivor], RP)
g6_a_survivor = RP(g6_map(g6_a.numerator()))/RP(g6_map(g6_a.denominator()))
g6_a1_survivor = RP(g6_map(g6_a1.numerator()))/RP(g6_map(g6_a1.denominator()))
g6_a_expected = (-88*p**2 + 238*p - 205)/108
g6_a1_expected = (-560*p**2 + 601*p - 156)/108
assert (g6_a_survivor - g6_a_expected).numerator() % f == 0
assert (g6_a1_survivor - g6_a1_expected).numerator() % f == 0
assert gcd(f, -88*p**2 + 238*p - 205) == 1
assert gcd(f, -560*p**2 + 601*p - 156) == 1
print('witness g6 residues modulo f:',
      '(-88*p^2+238*p-205)/108,',
      '(-560*p^2+601*p-156)/108')
print('witness g6 gcds with f: 1, 1; both contacts are exactly 6')

print('scope: exact characteristic-zero projection only; generic g5 closure OPEN')
print('nonclaims: no generic g6 computation, no full survivor classification, no JC2 conclusion')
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
            [SAGE_CMD, _sage_worker_file(worker)], text=True, capture_output=True, timeout=100,
        )
    except FileNotFoundError:
        print('BLOCKED: SageMath is required for the exact projection replay.',
              file=sys.stderr)
        return 2
    except subprocess.TimeoutExpired:
        print('BLOCKED: SageMath wrapper exceeded 100 seconds.', file=sys.stderr)
        return 2
    sys.stdout.write(completed.stdout)
    sys.stderr.write(completed.stderr)
    return completed.returncode


if __name__ == '__main__':
    raise SystemExit(main())
