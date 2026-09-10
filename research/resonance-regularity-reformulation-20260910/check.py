"""Exact self-checks for reformulation.md (Theorems A, B', corner identity).

Run:  python -I check.py   (SymPy required).  Prints assertion count and a
digest of the evidence.  These are bounded finite checks of the stated
identities and equivalences on explicit examples; they are not a proof of any
universal statement and not independent review.
"""
import hashlib, json, random, sys
from fractions import Fraction
import sympy as sp

x, y = sp.symbols('x y')
ASSERTS = 0
def ok(cond, msg):
    global ASSERTS
    if not cond:
        print('FAIL:', msg); sys.exit(1)
    ASSERTS += 1

# ---------- double-descending series, truncated at total depth D ----------
# A series is (a, b, D, coeffs) with coeffs {(I,J): c}, monomial x^(a-I) y^(b-J),
# I,J >= 0, I+J <= D.  Correct to depth D under the operations below.
def ser_from_poly(poly, a, b, D):
    P = sp.Poly(sp.expand(poly), x, y)
    co = {}
    for (i, l), c in P.terms():
        I, J = a - i, b - l
        assert I >= 0 and J >= 0
        if I + J <= D:
            co[(I, J)] = sp.Rational(c)
    return (a, b, D, co)

def ser_mul(s, t):
    a1, b1, D1, c1 = s; a2, b2, D2, c2 = t
    D = min(D1, D2); co = {}
    for (I1, J1), u in c1.items():
        for (I2, J2), v in c2.items():
            I, J = I1 + I2, J1 + J2
            if I + J <= D:
                co[(I, J)] = co.get((I, J), 0) + u * v
    return (a1 + a2, b1 + b2, D, {k: v for k, v in co.items() if v != 0})

def ser_add(s, t, coef=1):
    a1, b1, D1, c1 = s; a2, b2, D2, c2 = t
    a, b = max(a1, a2), max(b1, b2)
    D = min(D1 - (a - a1) - (b - b1), D2 - (a - a2) - (b - b2))
    co = {}
    for (I, J), u in c1.items():
        k = (I + a - a1, J + b - b1)
        if sum(k) <= D: co[k] = co.get(k, 0) + u
    for (I, J), u in c2.items():
        k = (I + a - a2, J + b - b2)
        if sum(k) <= D: co[k] = co.get(k, 0) + coef * u
    return (a, b, D, {k: v for k, v in co.items() if v != 0})

def ser_scale(s, c):
    a, b, D, co = s
    return (a, b, D, {k: c * v for k, v in co.items()})

def binom_power(pi, s_exp, D):
    """(1+pi)^s_exp to depth D; pi is a series with corner (0,0) and no constant."""
    a, b, _, co = pi
    assert a == 0 and b == 0 and (0, 0) not in co
    res = (0, 0, D, {(0, 0): sp.Integer(1)})
    term = (0, 0, D, {(0, 0): sp.Integer(1)})
    for k in range(1, D + 1):
        term = ser_mul(term, pi)
        res = ser_add(res, term, sp.binomial(s_exp, k))
    return res

def frac_power(P, alpha, beta, p, ell, D):
    """P^(ell/p) as a series, P satisfying (H) with corner (alpha p, beta p)."""
    a, b = alpha * p, beta * p
    S = ser_from_poly(P, a, b, D)
    pi = (0, 0, D, {k: v for k, v in S[3].items() if k != (0, 0)})
    ok(S[3][(0, 0)] == 1, 'corner coefficient must be one')
    B = binom_power(pi, sp.Rational(ell, p), D)
    return (alpha * ell, beta * ell, D, B[3])

def ser_to_dict(s):
    a, b, D, co = s
    return {(a - I, b - J): v for (I, J), v in co.items()}

# ---------- Theorem A: chart-Y regularity <=> beta*i >= alpha*l ----------
def chart_y_coeffs(P, alpha, beta, p):
    """Return list of Laurent polynomials in z: k, u_2..u_n (chart Y)."""
    z, t = sp.symbols('z t')
    n = beta * p
    Pz = sp.expand(P.subs(x, z ** beta))
    f1 = sp.Poly(Pz, y).coeff_monomial(y ** (n - 1))
    k = sp.cancel(f1 / (n * z ** (alpha * (n - 1))))
    A = sp.expand(sp.cancel(Pz.subs(y, (t - k) / z ** alpha)))
    Ap = sp.Poly(A, t)
    ok(Ap.degree() == n and sp.simplify(Ap.LC() - 1) == 0, 'A monic of degree n')
    ok(sp.simplify(Ap.coeff_monomial(t ** (n - 1))) == 0, 'A depressed')
    coeffs = [k] + [sp.cancel(Ap.coeff_monomial(t ** (n - j))) for j in range(2, n + 1)]
    return z, coeffs

def is_regular_at_zero(expr, z):
    num, den = sp.fraction(sp.cancel(sp.together(expr)))
    return sp.Poly(den, z).eval(0) != 0

def support_below_diagonal(P, alpha, beta):
    return all(beta * i >= alpha * l for (i, l) in sp.Poly(P, x, y).monoms())

random.seed(20260910)
def rnd():
    return sp.Rational(random.randint(-5, 5), random.randint(1, 3))

def random_pair_H_RAy(alpha, beta, p, keep_only_below=False, full=False):
    """Random P with (H) and (RA_y); optionally restricted to beta*i>=alpha*l."""
    terms = [x ** (alpha * p) * y ** (beta * p)]
    for i in range(0, alpha * p + 1):
        for l in range(0, beta * p):  # (RA_y): row y^(beta p) is the pure corner
            if keep_only_below and beta * i < alpha * l:
                continue
            c = rnd() if (full or random.random() < 0.6) else 0
            if c != 0:
                terms.append(c * x ** i * y ** l)
    return sp.expand(sum(terms))

for (alpha, beta, p) in [(1, 2, 2), (2, 3, 1), (1, 3, 1), (2, 3, 2)]:
    # (a) random pair: expect some monomial above the diagonal and a pole
    P = random_pair_H_RAy(alpha, beta, p, full=True)
    z, cs = chart_y_coeffs(P, alpha, beta, p)
    reg = all(is_regular_at_zero(c, z) for c in cs)
    ok(reg == support_below_diagonal(P, alpha, beta), f'Theorem A (random) {alpha,beta,p}')
    ok(not reg, f'random full-rectangle P has a pole {alpha,beta,p}')
    # (b) below-diagonal pair: expect all regular
    P2 = random_pair_H_RAy(alpha, beta, p, keep_only_below=True, full=True)
    z, cs2 = chart_y_coeffs(P2, alpha, beta, p)
    ok(all(is_regular_at_zero(c, z) for c in cs2), f'Theorem A (below diagonal => regular) {alpha,beta,p}')
    ok(support_below_diagonal(P2, alpha, beta), f'construction below diagonal {alpha,beta,p}')
    # (c) Corollary A': below-diagonal P has P(0,y) constant
    ok(sp.Poly(P2.subs(x, 0), y).degree() <= 0, f"P(0,y) constant below diagonal {alpha,beta,p}")
    # (d) a single monomial above the diagonal already produces a pole
    for (i, l) in sp.Poly(P, x, y).monoms():
        if beta * i < alpha * l:
            P3 = sp.expand(P2 + sp.Rational(1, 2) * x ** i * y ** l)
            z, cs3 = chart_y_coeffs(P3, alpha, beta, p)
            ok(not all(is_regular_at_zero(c, z) for c in cs3), f'one monomial above diagonal => pole {alpha,beta,p,i,l}')
            break

# ---------- corner identity (B2): [x^(ap)y^(bp), kappa x^(1-ap) y^(1-bp)] ----------
al, be, pp, kap = sp.symbols('alpha beta p kappa')
X, Y = sp.symbols('X Y', positive=True)
Pc = X ** (al * pp) * Y ** (be * pp); Fc = kap * X ** (1 - al * pp) * Y ** (1 - be * pp)
br = sp.simplify(sp.diff(Pc, X) * sp.diff(Fc, Y) - sp.diff(Pc, Y) * sp.diff(Fc, X))
ok(sp.simplify(br - kap * pp * (al - be)) == 0, 'corner bracket identity (B2)')

# ---------- ring membership of R=P^(1/p): x-exponents of each y-row bounded by alpha ----------
alpha, beta, p, D = 1, 2, 2, 8
P = random_pair_H_RAy(alpha, beta, p, full=True)
R = frac_power(P, alpha, beta, p, 1, D)
for (i, l), v in ser_to_dict(R).items():
    ok(i <= alpha and l <= beta, 'R monomials have exponents <= (alpha,beta)')
# consistency: R^p equals P to depth D
Rp = R
for _ in range(p - 1):
    Rp = ser_mul(Rp, R)
Pd = ser_to_dict(ser_from_poly(P, alpha * p, beta * p, D))
ok(ser_to_dict(Rp) == Pd, 'R^p = P to depth D')

# ---------- bracket-zero control: U=x^2y^4+2xy, P=U^2, Q=U^3, p=4,q=6, (alpha,beta)=(1,2) ----------
U = x ** 2 * y ** 4 + 2 * x * y
P0, Q0 = sp.expand(U ** 2), sp.expand(U ** 3)
alpha, beta, p, q, D = 1, 2, 4, 6, 10
R0 = frac_power(P0, alpha, beta, p, q, D)          # P^(q/p) = U^3 exactly
Qd = ser_to_dict(ser_from_poly(Q0, alpha * q, beta * q, D))
ok(ser_to_dict(R0) == Qd, 'control: P^(6/4) equals Q to depth D, F=0, kappa=0')
ok(sp.expand(sp.diff(P0, x) * sp.diff(Q0, y) - sp.diff(P0, y) * sp.diff(Q0, x)) == 0, 'control bracket zero')

# ---------- Theorem B' mechanics on a generic truncated S ----------
alpha, beta, p, q, D = 1, 2, 2, 3, 14
P = random_pair_H_RAy(alpha, beta, p, full=True)
lams = {ell: rnd() for ell in range(1 - p, q)}
S = frac_power(P, alpha, beta, p, q, D)
for ell, lam in lams.items():
    if lam != 0:
        S = ser_add(S, ser_scale(frac_power(P, alpha, beta, p, ell, S[2] + (alpha * (q - ell)) + (beta * (q - ell))), lam))
Sd = ser_to_dict(S)
Splus = sum(v * x ** i * y ** l for (i, l), v in Sd.items() if i >= 0 and l >= 0)
Sminus = {k: v for k, v in Sd.items() if not (k[0] >= 0 and k[1] >= 0)}
Qpoly = sp.expand(Splus)
ok(all(0 <= i <= alpha * q and 0 <= l <= beta * q for (i, l) in sp.Poly(Qpoly, x, y).monoms()), "S_+ inside Q's rectangle")
# [P, S_+] = -[P, S_-] because [P,S]=0.  Compare on all monomials with i+l >= -2 (well inside truncation).
lhs = sp.expand(sp.diff(P, x) * sp.diff(Qpoly, y) - sp.diff(P, y) * sp.diff(Qpoly, x))
lhs_d = {m: c for m, c in sp.Poly(lhs, x, y).terms()}
Pd = {m: sp.Rational(c) for m, c in sp.Poly(P, x, y).terms()}
rhs = {}
for (i, l), u in Pd.items():
    for (i2, l2), v in Sminus.items():
        c = u * v * (i * l2 - l * i2)
        if c != 0:
            m = (i + i2 - 1, l + l2 - 1)
            rhs[m] = rhs.get(m, 0) - c
# S_- is exact for i2+l2 >= (alpha+beta)q - D; a bracket monomial m receives S_- terms with
# i2+l2 = m1+m2+2-(i+l) >= m1+m2+2-(alpha+beta)p, so m is exact when m1+m2 >= floor below.
depth_floor = (alpha + beta) * p - 2 + ((alpha + beta) * q - D)
ok(depth_floor <= 0, 'truncation deep enough to test the constant term')
for m in set(lhs_d) | set(rhs):
    if m[0] + m[1] >= depth_floor:
        ok(lhs_d.get(m, 0) == rhs.get(m, 0), f'[P,S_+] = -[P,S_-] at {m}')
# Constant term = kappa p (alpha-beta) + strip contributions; verify decomposition.
kappa = Sd.get((1 - alpha * p, 1 - beta * p), 0)
strip = {k: v for k, v in Sminus.items() if not (k[0] <= 1 - alpha * p and k[1] <= 1 - beta * p)}
strip_const = 0
for (i, l), u in Pd.items():
    for (i2, l2), v in strip.items():
        if (i + i2, l + l2) == (1, 1):
            strip_const -= u * v * (i * l2 - l * i2)
ok(lhs_d.get((0, 0), 0) == -kappa * p * (alpha - beta) + strip_const, "constant term of [P,S_+] = -kappa_S p (alpha-beta) + strip part (F=Q-S has corner -kappa_S)")
ok(len(strip) > 0, 'generic lambda leaves strip monomials (so (STRIP) is a genuine condition)')

print('assertions passed:', ASSERTS)
ev = {'assertions': ASSERTS, 'sympy': sp.__version__,
      'source_sha256': hashlib.sha256(open(__file__, 'rb').read()).hexdigest()}
print(json.dumps(ev, indent=1))
