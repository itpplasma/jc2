"""Generator-side construction of the (2,n) high-row objects (n = 1,3,5,7)."""
import sympy as S
from common import r, w, A0, A1, A2, W, Y, U, dA0, dA1, dA2, dW, dY, dU, make_D, make_jac, ex

l1, l3, l5, kap, tv = S.symbols('lambda1 lambda3 lambda5 kappa t')

D = make_D(((A0, dA0), (A1, dA1), (A2, dA2), (W, dW), (Y, dY), (U, dU)))
jac = make_jac(D)

Kd = r * Y - A2 * W
A = -r * w**3 + A2 * w**2 + A1 * w + A0
Bq = r * W * w**2 + Kd * w + U
Cq = -r * W**2 * w - 2 * W * Kd - A2 * W**2
Ep = r * Y**2 + W * (2 * U + A1 * W)
R1 = r * A0 * W**2 + A1 * A2 * W**2 + 2 * A1 * W * Kd + 2 * Kd * U
R0 = U**2 + A0 * A2 * W**2 + 2 * A0 * W * Kd
Sigma = r * Ep * w**2 + R1 * w + R0
Q3 = Bq * Cq - r * W * Ep * w - W * R1 - r * Y * Ep
Q4 = A * Cq**2 + 2 * Cq * Sigma - r * Ep**2 * w - 2 * Ep * R1 - A2 * Ep**2
Q5 = -r**2 * W**5 * w - r * W**4 * (5 * Kd + 3 * A2 * W)
S3 = ex(Bq**3 - A * Q3)
S4 = ex(Bq**4 - A * Q4)
S5 = ex(Bq**5 - A**3 * Q5)
F = ex(A * A + Bq)
P = {1: ex(A),
     3: ex(A**3 + S.Rational(3, 2) * A * Bq + S.Rational(3, 8) * Cq),
     5: ex(A**5 + S.Rational(5, 2) * A**3 * Bq + S.Rational(15, 8) * A * Bq**2
           + S.Rational(5, 16) * Q3),
     7: ex(A**7 + S.Rational(7, 2) * A**5 * Bq + S.Rational(35, 8) * A**3 * Bq**2
           + S.Rational(35, 16) * A * Bq**3 + S.Rational(35, 128) * Q4
           - S.Rational(7, 256) * Q5)}


def _mul(x, y, N):
    out = [S.S.Zero] * (N + 1)
    for i, xi in enumerate(x[:N + 1]):
        if xi == 0:
            continue
        for j, yj in enumerate(y[:N - i + 1]):
            if yj != 0:
                out[i + j] += xi * yj
    return [S.expand(q) for q in out]


def _power_series(exponent, N):
    h = [0, -A2 / r, -A1 / r, -A0 / r] + [0] * max(0, N - 3)
    ans = [S.S.Zero] * (N + 1)
    q = [S.S.One] + [S.S.Zero] * N
    for j in range(N + 1):
        for i in range(N + 1):
            ans[i] += S.binomial(exponent, j) * q[i]
        q = _mul(q, h, N)
    return [S.expand(x) for x in ans]


def tails(n, N=5):
    """Coefficients t_1..t_N of the Laurent tail of F^(n/2) at w = infinity."""
    ans = [S.S.Zero] * (N + 1)
    for j in range((n + 1) // 2, (3 * n + N) // 4 + 1):
        e = n - 2 * j
        shift = 3 * n - 4 * j
        top = N + shift
        if top < 0:
            continue
        bj = [S.Poly((r * W + Kd * tv + U * tv * tv)**j, tv).nth(i) for i in range(2 * j + 1)]
        q = _mul(bj, _power_series(e, top), top)
        scale = S.binomial(S.Rational(n, 2), j) * (-r)**e
        for i in range(1, N + 1):
            if 0 <= i + shift < len(q):
                ans[i] += scale * q[i + shift]
    return [S.cancel(S.expand(x)) for x in ans]


TAILS = {n: tails(n) for n in (1, 3, 5, 7)}


def cleared(expr):
    """Return (numerator polynomial, integer const, r power) with expr = num/(const*r^k)."""
    num, den = S.fraction(S.cancel(S.together(S.expand(expr))))
    den = S.expand(den)
    k = S.degree(den, r) if den.has(r) else 0
    cst = S.expand(den / r**k)
    assert cst.is_Rational, den
    return S.expand(num), cst, int(k)


def numerators(n):
    """N_i = -r*t_i + A2*t_(i-1) + A1*t_(i-2) + A0*t_(i-3), with the lambda modes."""
    if n == 5:
        cs = [x + l1 * y for x, y in zip(TAILS[5], TAILS[1])]
    elif n == 7:
        cs = [x + l3 * y + l1 * q for x, y, q in zip(TAILS[7], TAILS[3], TAILS[1])]
    else:
        cs = list(TAILS[n])
    out = []
    for i in range(1, 6):
        val = -r * cs[i] + sum(ai * cs[j] for ai, j in ((A2, i - 1), (A1, i - 2), (A0, i - 3)) if j >= 1)
        val = S.cancel(S.expand(val))
        assert S.fraction(S.together(val))[1].is_Integer, (n, i)
        out.append(S.expand(val))
    return out
