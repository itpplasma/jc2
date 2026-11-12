"""Independent reviewer check (python-flint fmpq_mpoly / nmod_mpoly, not Sage).

Regenerates every polynomial from the stated equations; imports nothing from the author.
  A. Lemma 1 on random exact instances (+ a negative control with a wrong formula).
  B. Family II: R found by LINEAR ALGEBRA (not the recursion) as the unique solution of
     3R'(x^3-1) - 3(3m0-2)x^2 R = const != 0; positive control (deg 3m0-2 solvable),
     negative control (deg 3m0-3 not solvable); comparison with the stated recursion.
  C. Jacobian identities J(h0,T0)=3h0, J(h1,T1)=3h1^m0, J(h2,T2)=3h2^m0 (X=x+y^2) exactly
     over QQ for m0=1..4, and mod p=1000003 for m0=5..7; perturbed-R negative control.
  D. Structural factorisation: with u=(x^3-1)^m0 y+1, s=xu one has h1 = s^3-u^3 and
     T1 = F(s,u) := u^(3m0-2) R(s/u), a binary form, and J_{s,u}(s^3-u^3, F) = 3 u^(3m0-1).
  E. Family I (c,n,m) and the submersion control x + x^k y: Jacobian identities, critical points.
"""
import random, time, sys
from fractions import Fraction as Fr
import flint

T0 = time.time()
random.seed(20261111)
ctx = flint.fmpq_mpoly_ctx.get(('x', 'y'), 'degrevlex')
x, y = ctx.gens()
ctx4 = flint.fmpq_mpoly_ctx.get(('s', 'u'), 'degrevlex')
S, U = ctx4.gens()


def jac(f, g):
    return f.derivative('x') * g.derivative('y') - f.derivative('y') * g.derivative('x')


def poly_x(coeffs, var):
    out = var * 0
    for j, c in enumerate(coeffs):
        if c:
            out += flint.fmpq(c.numerator, c.denominator) * var ** j
    return out


def compose(f, X, Y):
    """f(X, Y) for f in ctx, X, Y in ctx (Horner over terms)."""
    return f.compose(X, Y)


# ---------------- A. Lemma 1 ----------------
nA = 0
for trial in range(60):
    k = random.randint(1, 3)
    xs = random.sample(range(-5, 6), k)
    a = [random.randint(1, 6) for _ in xs]
    c = random.randint(1, 5)
    Rc = [Fr(random.randint(-4, 4)) for _ in range(random.randint(1, 4))]
    R = poly_x(Rc, x)
    G = ctx.from_dict({(0, 0): 1})
    Pi = ctx.from_dict({(0, 0): 1})
    for xi, ai in zip(xs, a):
        G *= (x - xi) ** ai
        Pi *= (x - xi)
    h = y ** c * G
    T = y * R * Pi
    L = c * R.derivative('x') * Pi
    for xj, aj in zip(xs, a):
        Pj = ctx.from_dict({(0, 0): 1})
        for xi in xs:
            if xi != xj:
                Pj *= (x - xi)
        L += R * (c - aj) * Pj
    lhs = jac(h, T)
    assert lhs == -y ** c * G * L, (xs, a, c, Rc)
    # negative control: the sign-flipped bracket must fail unless L == 0
    if L != 0:
        assert lhs != y ** c * G * L
    nA += 1
print('A. Lemma 1: %d random exact instances agree; sign-flipped formula rejected' % nA)


# ---------------- B. Family II R by linear algebra ----------------
def solve_R(m0, D):
    """Solve 3R'(x^3-1) - 3(3m0-2)x^2 R = -3 for R of degree <= D (exact, Fractions)."""
    n = D + 1
    # coefficients of L in x^0..x^(D+2)
    rows = D + 3
    A = [[Fr(0)] * n for _ in range(rows)]
    for j in range(n):
        # R = x^j: 3 j x^(j-1)(x^3-1) - 3(3m0-2) x^(j+2)
        if j >= 1:
            A[j + 2][j] += 3 * j
            A[j - 1][j] += -3 * j
        A[j + 2][j] += -3 * (3 * m0 - 2)
    b = [Fr(0)] * rows
    b[0] = Fr(-3)
    # Gaussian elimination on augmented matrix
    M = [A[i] + [b[i]] for i in range(rows)]
    piv = []
    r = 0
    for col in range(n):
        p = next((i for i in range(r, rows) if M[i][col] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][col]
        M[r] = [v * inv for v in M[r]]
        for i in range(rows):
            if i != r and M[i][col] != 0:
                f = M[i][col]
                M[i] = [vi - f * vr for vi, vr in zip(M[i], M[r])]
        piv.append(col)
        r += 1
    for i in range(r, rows):
        if M[i][n] != 0:
            return None
    sol = [Fr(0)] * n
    for i, col in enumerate(piv):
        sol[col] = M[i][n]
    free = [c for c in range(n) if c not in piv]
    return sol, free


def recursion_R(m0):
    r = {1: Fr(1)}
    N = 3
    while True:
        nxt = Fr(N - 3 * m0, N + 1) * r[N - 2]
        if nxt == 0:
            break
        r[N + 1] = nxt
        N += 3
    D = max(r)
    return [r.get(j, Fr(0)) for j in range(D + 1)]


Rs = {}
for m0 in range(1, 8):
    D = 3 * m0 - 2
    pos = solve_R(m0, D)
    neg = solve_R(m0, D - 1)
    big = solve_R(m0, D + 6)
    assert pos is not None and not pos[1], (m0, 'positive control failed')
    assert neg is None, (m0, 'negative control: lower degree solvable')
    assert big is not None and not big[1] and big[0][:D + 1] == pos[0] and all(v == 0 for v in big[0][D + 1:])
    rec = recursion_R(m0)
    assert rec == pos[0], (m0, rec, pos[0])
    assert pos[0][D] != 0
    Rs[m0] = pos[0]
    # R(zeta) = 1/((3m0-2) zeta^2): (3m0-2) x^2 R - 1 divisible by x^3 - 1
    Rx = flint.fmpq_poly([flint.fmpq(c.numerator, c.denominator) for c in pos[0]])
    q = flint.fmpq_poly([0, 0, 3 * m0 - 2]) * Rx - 1
    assert q % flint.fmpq_poly([-1, 0, 0, 1]) == 0
print('B. R from linear algebra: unique for deg <= 3m0-2 (also unique up to deg 3m0+4), '
      'unsolvable for deg 3m0-3, equals the stated recursion, R(zeta)=1/((3m0-2)zeta^2): m0=1..7')

# ---------------- C. Jacobian identities ----------------
for m0 in range(1, 5):
    t1 = time.time()
    R = poly_x(Rs[m0], x)
    q3 = x ** 3 - 1
    h0 = y ** 3 * q3 ** (3 * m0 + 1)
    T0_ = R * q3 * y
    assert jac(h0, T0_) == 3 * h0
    w = q3 ** m0 * y + 1
    h1 = w ** 3 * q3
    T1 = R * w ** (3 * m0 - 2)
    assert jac(h1, T1) == 3 * h1 ** m0
    h2 = h1.compose(x - y ** 2, y)
    T2 = T1.compose(x - y ** 2, y)
    assert jac(h2, T2) == 3 * h2 ** m0
    # perturbed R must break the identity
    Rbad = R + flint.fmpq(1, 7) * x ** (3 * m0 - 2)
    assert jac(h1, Rbad * w ** (3 * m0 - 2)) != 3 * h1 ** m0
    print('C. m0=%d exact over QQ: J(h0,T0)=3h0, J(h1,T1)=3h1^m0, J(h2,T2)=3h2^m0; '
          'deg h1=%d h2=%d T1=%d T2=%d; perturbed R fails (%.1fs)'
          % (m0, h1.total_degree(), h2.total_degree(), T1.total_degree(), T2.total_degree(), time.time() - t1))

p = 1000003
cp = flint.nmod_mpoly_ctx.get(('x', 'y'), modulus=p, ordering='degrevlex')
xp, yp = cp.gens()
for m0 in range(5, 8):
    t1 = time.time()
    R = cp.from_dict({(j, 0): int(flint.nmod(c.numerator, p) / flint.nmod(c.denominator, p))
                      for j, c in enumerate(Rs[m0]) if c})
    q3 = xp ** 3 - 1
    w = q3 ** m0 * yp + 1
    h1 = w ** 3 * q3
    T1 = R * w ** (3 * m0 - 2)
    J = h1.derivative('x') * T1.derivative('y') - h1.derivative('y') * T1.derivative('x')
    assert J == 3 * h1 ** m0
    h2 = h1.compose(xp - yp ** 2, yp)
    T2 = T1.compose(xp - yp ** 2, yp)
    J2 = h2.derivative('x') * T2.derivative('y') - h2.derivative('y') * T2.derivative('x')
    assert J2 == 3 * h2 ** m0
    print('C. m0=%d mod %d: J(h1,T1)=3h1^m0, J(h2,T2)=3h2^m0; deg h2=%d (%.1fs)'
          % (m0, p, h2.total_degree(), time.time() - t1))

# ---------------- D. factorisation through a homogeneous map ----------------
for m0 in range(1, 8):
    D = 3 * m0 - 2
    F = ctx4.from_dict({(j, D - j): flint.fmpq(c.numerator, c.denominator) for j, c in enumerate(Rs[m0]) if c})
    JF = (S ** 3 - U ** 3).derivative('s') * F.derivative('u') - (S ** 3 - U ** 3).derivative('u') * F.derivative('s')
    assert JF == 3 * U ** (3 * m0 - 1), m0
    if m0 <= 4:
        R = poly_x(Rs[m0], x)
        q3 = x ** 3 - 1
        uu = q3 ** m0 * y + 1
        ss = x * uu
        h1 = uu ** 3 * q3
        T1 = R * uu ** (3 * m0 - 2)
        assert ss ** 3 - uu ** 3 == h1
        assert F.compose(ss, uu) == T1
        # det D(s,u)/D(x,y) = u (x^3-1)^m0
        det = ss.derivative('x') * uu.derivative('y') - ss.derivative('y') * uu.derivative('x')
        assert det == uu * q3 ** m0
    # finiteness of (s^3-u^3, F): F(zeta,1) = R(zeta) != 0 already shown in B.
print('D. h1 = s^3-u^3 and T1 = F(s,u) (binary form of degree 3m0-2) with s=xu, u=(x^3-1)^m0 y+1; '
      'J_su(s^3-u^3,F) = 3u^(3m0-1) for m0=1..7; det d(s,u)/d(x,y) = u (x^3-1)^m0')

# ---------------- E. Family I and submersion control ----------------
for (c, n, m) in [(2, 2, 2), (3, 2, 2), (3, 3, 3), (4, 3, 3), (4, 4, 4), (5, 3, 3),
                  (3, 3, 1), (3, 3, 2), (4, 3, 2), (5, 4, 3)]:
    a0 = c + (c - 1) * n
    h0 = y ** c * x ** a0 * (x ** n - 1)
    T0_ = x * (x ** n - 1) * y
    assert jac(h0, T0_) == -(c - 1) * n * h0
    # shear y -> y + x^(-m): h1 = (x^m y + 1)^c x^(a0-cm) (x^n-1),
    # T0 o alpha = (x^n-1)(x^m y+1) x^(1-m)
    e1 = a0 - c * m
    assert e1 >= 0
    h1 = (x ** m * y + 1) ** c * x ** e1 * (x ** n - 1)
    base = (x ** n - 1) * (x ** m * y + 1)  # = x^(m-1) (T0 o alpha)
    if c == n == m:
        qh = h1 + 1
        Nq = None
    else:
        Nq = -(-(m - 1) // e1) if m > 1 else 0
        qh = h1 ** Nq
    num = qh * base
    T1, rem = divmod(num, x ** (m - 1))
    assert rem == 0, (c, n, m)
    J = jac(h1, T1)
    assert J == -(c - 1) * n * h1 * qh, (c, n, m)
print('E. Family I: J(h0,T0) = -(c-1)n h0 and repaired sheared J(h1,T1) = -(c-1)n h1 q(h1), '
      'T1 polynomial, for 10 (c,n,m) triples')

for k in range(3, 9):
    h = x + x ** k * y
    T = (1 + x ** (k - 1) * y) ** (k - 1)
    assert jac(h, T) == (k - 1) * h ** (k - 1)
    # h_x = 1 + k x^(k-1) y, h_y = x^k: common zero forces x = 0, then h_x = 1
    hx, hy = h.derivative('x'), h.derivative('y')
    # explicit unit-ideal certificate: 1 = hx - k*y*x^(k-1)... use hx - k y x^(-1) hy is not polynomial;
    # certificate: hx * 1 - (k*y) * (x^(k-1)) with x^k = hy: 1 = hx - k y x^(k-1); and x^(k-1) * x = hy.
    # So (1 - hx)^? : (hx - 1)^k = (k y)^k x^(k(k-1)) = (k y)^k hy^(k-1) -> 1 in (hx, hy).
    lhs = (hx - 1) ** k - (k * y) ** k * hy ** (k - 1)
    assert lhs == 0
print('E. x + x^k y: J(h,(1+x^(k-1)y)^(k-1)) = (k-1)h^(k-1), and (h_x-1)^k = (ky)^k h_y^(k-1) '
      'certifies 1 in (h_x,h_y) (no critical point): k=3..8')
print('ALL REVIEW JACOBIAN CHECKS PASSED (%.1fs)' % (time.time() - T0))
