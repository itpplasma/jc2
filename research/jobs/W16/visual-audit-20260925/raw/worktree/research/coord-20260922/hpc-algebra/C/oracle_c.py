"""Independent behavioural oracle for fullspace.py's equation generator.

The explicit pair A=(x^k+y)^2+2a*x, B=(x^k+y)^3+3a*x*(x^k+y),
with 6a^2=1 in GF(1000003), has J(A,B)=x (checked here
directly with sympy).  Plugging its coefficients into every J-degree layer built by
fullspace.jac (target c=1) must give zero residuals; perturbing one coefficient must not.
Also checks fullspace.shape_S against sympy expansions.
"""
import sys, sympy as sp
from fullspace import Run, jac, shape_S

x, y = sp.symbols('x y')
p = 1000003


def layers(expr, deg):
    P = sp.Poly(sp.expand(expr), x, y).as_dict()
    def mod(c):
        c = sp.Rational(c)
        return int(c.p) * pow(int(c.q), -1, p) % p
    return {d: [mod(P.get((i, d - i), 0)) for i in range(d + 1)] for d in range(deg + 1)}


def check(k, perturb=False):
    # A square root exists at the smoke prime; the witness obeys c=1 exactly mod p.
    a = int(sp.sqrt_mod(pow(6, -1, p), p))
    A = sp.expand((x**k + y)**2 + 2 * a * x)
    B = sp.expand((x**k + y)**3 + 3 * a * x * (x**k + y))
    J = sp.expand(sp.diff(A, x) * sp.diff(B, y) - sp.diff(A, y) * sp.diff(B, x))
    assert sp.Poly(J, x, y).as_dict() == {(1, 0): 6 * a * a}, J
    assert 6 * a * a % p == 1
    La, Lb = layers(A, 2 * k), layers(B, 3 * k)
    if perturb:
        La[2][1] = (La[2][1] + 5) % p
    bad = 0
    for D in range(0, 5 * k - 2):
        E = [0] * (D + 1)
        for d1 in range(1, 2 * k + 1):
            d2 = D + 2 - d1
            if 1 <= d2 <= 3 * k:
                for i, v in enumerate(jac(La[d1], d1, Lb[d2], d2, 0)):
                    E[i] = (E[i] + v) % p
        if D == 1:
            E[1] = (E[1] - 1) % p
        bad += sum(1 for v in E if v % p)
    return bad


ok = True
for k in (2, 3, 4, 5):
    b0, b1 = check(k), check(k, True)
    r = b0 == 0 and b1 > 0
    ok &= r
    print('k=%d explicit pair residual layers=%d, perturbed=%d -> %s' % (k, b0, b1, 'PASS' if r else 'FAIL'))
for name, e in (('g44', lambda k: y**3 * (y - x)**(k - 3)), ('ymxk', lambda k: (y - x)**k),
                ('yk1ymx', lambda k: y**(k - 1) * (y - x)), ('xyk1', lambda k: x * y**(k - 1))):
    for k in (3, 5):
        want = layers(e(k), k)[k]
        got = shape_S(name, k, p)
        r = [w % p for w in want] == got
        ok &= r
        print('shape %s k=%d -> %s' % (name, k, 'PASS' if r else 'FAIL'))
print('ORACLE_C', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
