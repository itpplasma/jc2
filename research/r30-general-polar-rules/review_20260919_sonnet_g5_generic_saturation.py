"""Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Independent extra push on the R30 node 25/26 generic g5 saturation probe.

Different code from check_q3_two-two-one-one_g5_generic_saturation.py: this
script rebuilds the packet, the two primitive g5 residuals Q_a/Q_(a+1), and
the leakage numerator L from scratch (own Sage worker, not imported from the
checker module), to independently confirm their fingerprints and the legal
divisor D=T*P*(1-S+P)*(S-1)*(S^2-4P)*L. It then runs msolve directly on the
resulting ideal with a MUCH LONGER timeout (200s instead of the checker's
15s) as a genuine additional experiment: does the OPEN/timeout result sit
near the 15s boundary, or is it a robust computational wall?

Same SageMath 10.9 invocation pattern as the repaired checkers: `sage <file>`
instead of the removed `sage -python -` stdin passthrough.
"""
import subprocess
import sys
import tempfile
import pathlib

SAGE_WORKER = r'''
from sage.all import *

R = PolynomialRing(QQ, names=('a', 'S', 'P', 'b'), order='degrevlex')
a, S, P, b = R.gens()
F = R.fraction_field()
U = PolynomialRing(F, 'u')
u = U.gen()
t = u - a
A0 = t**2*(t-1)**2*(t**2 - S*t + P)
B0 = b*t*(t-1)
a_coeff = [A0[i] for i in range(7)]
a2, a3, a4, a5 = a_coeff[2], a_coeff[3], a_coeff[4], a_coeff[5]
tail_C = -2*a4*u**3 - 2*a5*u**4 - 2*u**5

rows, rhs = [], []
for root in (a, a+1):
    w2 = A0.derivative(2)(root)/2
    alpha3 = A0.derivative(3)(root)/6
    q = B0.derivative()(root)
    j2_const = tail_C(root) - q**2/(4*w2)
    j3_const = (-b*root - q*tail_C.derivative()(root)/(2*w2)
                + b*q**2/(4*w2**2) - alpha3*q**3/(8*w2**3))
    rows.extend(((1, root, root**2, 0), (0, -q/(2*w2), -q*root/w2, 1)))
    rhs.extend((-j2_const, -j3_const))
M = matrix(F, rows)
rhs = vector(F, rhs)
solution = M.solve_right(rhs)
C0, C1, C2, d0 = solution
C = C0 + C1*u + C2*u**2 + tail_C
D = d0 - b*u
E = u**4 + a5*u**3 + a4*u**2 - (C2+a3)*u - (C1+a2)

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
    w2 = local_A[2]; alpha3 = local_A[3]; q = local_B[1]
    t1 = -q/(2*w2)
    t2 = -(3*alpha3*t1**2 + 2*b*t1 + local_C[1])/(2*w2)
    branch = [F(0), t1, t2]
    local_derivatives = [
        [j*value for j, value in enumerate(coefficients[1:], 1)]
        for coefficients in (local_A, local_B, local_C, local_D, local_E)]
    stationary = [F(0)]*3
    for shift, coefficients in enumerate(local_derivatives[:3]):
        values = eval_poly(coefficients, branch, 2-shift)
        for index, value in enumerate(values):
            stationary[shift+index] += value
    assert stationary[1] == 0 and stationary[2] == 0
    phi = [F(0)]*6
    for shift, coefficients in enumerate((local_A, local_B, local_C, local_D, local_E)):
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
primitive_numerators = [primitive(v)[0] for v in g5_values]

QT = PolynomialRing(QQ, names=('a', 'S', 'P', 'T'), order='degrevlex')
aa, SS, PP, T = QT.gens()
def even_to_T(poly):
    result = QT.zero()
    for monomial, coefficient in poly.dict().items():
        result += (coefficient*aa**monomial[0]*SS**monomial[1]
                   *PP**monomial[2]*T**(monomial[3]//2))
    return result

residuals = [even_to_T(num // b) for num in primitive_numerators]
assert (residuals[0].total_degree(), len(residuals[0].monomials())) == (15, 193)
assert (residuals[1].total_degree(), len(residuals[1].monomials())) == (15, 235)
print("[indep] rebuilt Q_a, Q_(a+1) fingerprints match note 24/25: PASS")

lambda_value = solution[3] - b*(2*a+1)
lambda_num, _ = primitive(lambda_value)
leakage = even_to_T(lambda_num // b)
assert (leakage.total_degree(), len(leakage.monomials())) == (6, 17)
print("[indep] rebuilt leakage L fingerprint matches note 24/25: PASS")

root_discriminant = SS**2 - 4*PP
legal_divisor = (T*PP*(1-SS+PP)*(SS-1)*root_discriminant*leakage)
assert legal_divisor != 0
print("[indep] legal divisor D rebuilt from scratch, degree",
      legal_divisor.total_degree(), "terms", len(legal_divisor.monomials()))

SAT = PolynomialRing(QQ, names=('z', 'T', 'a', 'S', 'P'), order='degrevlex')
z, TT, aa2, SS2, PP2 = SAT.gens()
mapping = QT.hom([aa2, SS2, PP2, TT], SAT)
generators = [mapping(residuals[0]), mapping(residuals[1]), z*mapping(legal_divisor)-1]

payload = ('z,T,a,S,P\n0\n' +
           ',\n'.join(str(g).replace('**', '^') for g in generators) + '\n')
with open("__MS_PATH__", "w") as fh:
    fh.write(payload)
print("[indep] wrote independent .ms file for the extended msolve push")
'''

SAGE_CMD = 'sage'


def main() -> int:
    ms_path = tempfile.NamedTemporaryFile(
        suffix='.ms', prefix='jc2_indep_g5_sat_', delete=False).name
    worker = SAGE_WORKER.replace('__MS_PATH__', ms_path)
    worker_path = tempfile.NamedTemporaryFile(
        mode='w', suffix='.py', prefix='sage_worker_', delete=False).name
    with open(worker_path, 'w') as fh:
        fh.write(worker)

    sage_run = subprocess.run([SAGE_CMD, worker_path], capture_output=True,
                               text=True, timeout=100)
    sys.stdout.write(sage_run.stdout)
    sys.stderr.write(sage_run.stderr)
    if sage_run.returncode != 0:
        print("BLOCKED: independent Sage regeneration failed")
        return 2

    out_path = ms_path + '.out'
    print(f"[indep] running msolve directly with a 200s timeout "
          f"(13x the checker's 15s bound) on {ms_path}")
    try:
        completed = subprocess.run(
            ['msolve', '-f', ms_path, '-o', out_path, '-v', '0', '-l', '2'],
            check=False, capture_output=True, text=True, timeout=200,
        )
        result = pathlib.Path(out_path).read_text(encoding='utf-8').strip()
        print('[indep] msolve returned within 200s, output:', result[:2000])
    except subprocess.TimeoutExpired:
        print('[indep] OPEN: msolve still times out after 200s '
              '(13x longer than the frozen 15s check) -- the boundary is '
              'not a marginal timeout artifact.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
