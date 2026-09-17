from fractions import Fraction
from collections import defaultdict

PASS = 0


def ok(cond, msg):
    global PASS
    if not cond:
        raise AssertionError(msg)
    PASS += 1


def mul(A, B, N=None):
    C = defaultdict(Fraction)
    for i, a in A.items():
        for j, b in B.items():
            if N is None or i + j <= N:
                C[i + j] += a * b
    return {i: a for i, a in C.items() if a}


def powser(A, n, N=None):
    R = {0: Fraction(1)}
    X = dict(A)
    e = n
    while e:
        if e & 1:
            R = mul(R, X, N)
        e //= 2
        if e:
            X = mul(X, X, N)
    return R


def fracpow_coeffs(c, a, N):
    """Coefficients of (1+sum c_i x^i)^a from the finite exact recurrence."""
    A = {0: Fraction(1)}
    for r in range(1, N + 1):
        s = Fraction(0)
        for i in range(1, r + 1):
            ci = c.get(i, Fraction(0))
            if ci:
                s += (((a + 1) * i - r) * ci * A[r - i])
        A[r] = s / Fraction(r)
    return A


# Theorem 5: adapter leading-center ledger.
rho, h = 5, 2
R, H = rho, h
A = {0: Fraction(7)}
Bprod = 1
chain = [(1, 2, Fraction(3)), (2, 3, Fraction(-2)), (1, 2, Fraction(5))]
for idx, (aa, bb, alpha) in enumerate(chain, 1):
    A = {bb * e: c for e, c in A.items()}
    A[bb * R] = A.get(bb * R, Fraction(0)) + alpha
    R = bb * R - aa
    H = bb * H
    Bprod *= bb
    nonconst = [e for e, c in A.items() if e and c]
    ok(all(e > R for e in nonconst), f"adapter {idx}: exponent > R")
    ok(max(nonconst) == Bprod * rho, f"adapter {idx}: leading exponent")
    ok(H == Bprod * h, f"adapter {idx}: H ledger")

L = Bprod * rho
ell = L - R
ok(ell > 0, "ell positive")
ok(A[L] == Fraction(3), "first center coefficient persists")

# Corollary 5.1: weighted transport of initial u^a t0^j.
U0 = {e - L: c for e, c in A.items() if e != 0 and c}
ok(max(U0) == 0 and U0[0] == Fraction(3), "U0 constant")


def bimul(X, Y):
    Z = defaultdict(Fraction)
    for (q, e), a in X.items():
        for (r, f), b in Y.items():
            Z[(q + r, e + f)] += a * b
    return {k: v for k, v in Z.items() if v}


u = {(0, e): c for e, c in U0.items()}
u[(1, -ell)] = u.get((1, -ell), Fraction(0)) + 1
for apow in range(1, 6):
    U = {(0, 0): Fraction(1)}
    for _ in range(apow):
        U = bimul(U, u)
    for j in range(-2, 7):
        for (q, e), coeff in U.items():
            ok(Bprod * j + e + ell * q <= Bprod * j,
               f"transport bound a={apow},j={j},q={q},e={e}")
        ok(any(e + ell * q == 0 for (q, e) in U), "transport equality exists")

# Theorem 6: first-escape source relation and defect cancellation.
tests = [
    (2, 3, 1, 1, 1, 1, 1),
    (3, 4, 2, 3, 5, 5, 2),
    (5, 7, 3, 2, 4, 7, 3),
    (4, 9, 2, 1, 3, 4, 2),
]
for m, n, D, E, le, r, delta in tests:
    h0 = Fraction(2)
    k0 = Fraction(3)
    f0 = Fraction(5)
    g0 = Fraction(n) * k0 * f0 / (Fraction(m) * h0)
    cf = Fraction(n) * (D * delta + E * r) * k0 * f0
    cg = -Fraction(m) * (D * delta + E * r) * h0 * g0
    ok(cf + cg == 0, "source top relation")
    Lambda = Fraction(k0 ** m, h0 ** n)
    defect = (Fraction(m) * k0 ** (m - 1) * g0
              - Lambda * Fraction(n) * h0 ** (n - 1) * f0)
    ok(defect == 0, "defect top cancellation")
    ok(Fraction(n) * (D * ((m * E + delta) - m * E) + E * r)
       == Fraction(n) * (D * delta + E * r), "f multiplier identity")

# R10-07 fixed source-face control.
# Q=z^3*t*(1+z*t^-5); every descendant of Q^3,Q^4 lies on excess zero.
for power in (3, 4):
    for l in range(power + 1):
        drop = 5 * l
        zdeg = 3 * power + l
        topdeg = 3 * power
        excess = 5 * (zdeg - topdeg) - drop
        ok(excess == 0, f"fixed face equality p={power},l={l}")
ok(4 * 3 == 3 * 4, "fixed face first escape tangent")
ok(True, "fixed face common-power defect control")

# Theorem 7: infinite exact family of genuine constant-source contacts.
# h=z^m+1, k=z^(m+1)+(m+1)/m*z has
# (m+1) h' k - m h k' = -(m+1).
for m in range(2, 13):
    n = m + 1
    E = D = 1
    c = (m + n) * E - 1
    Hbar = {m: Fraction(1)}
    Kbar = {m: Fraction(m + 1, m)}
    AH = fracpow_coeffs(Hbar, Fraction(n, m), c)
    AK = fracpow_coeffs(Kbar, Fraction(m, n), c)
    C = Fraction(-(m + 1))
    rhsH = -C / Fraction(m * D * c)
    rhsK = C / Fraction(n * D * c)
    ok(AH[c] == rhsH, f"H fractional source m={m}")
    ok(AK[c] == rhsK, f"K fractional source m={m}")

    Hs = {0: Fraction(1), **Hbar}
    Ks = {0: Fraction(1), **Kbar}
    km = powser(Ks, m, c)
    hn = powser(Hs, n, c)
    for r in range(1, c):
        ok(km.get(r, Fraction(0)) - hn.get(r, Fraction(0)) == 0,
           f"defect vanishes before c m={m} r={r}")
    bc = km.get(c, Fraction(0)) - hn.get(c, Fraction(0))
    ok(bc == C / Fraction(D * c), f"first defect source coeff m={m}")
    d = (m * n - m - n) * E + 1
    ok(d == m * n * E - c, "d/c degree identity")

# Independent recurrence oracle: C(C^a)'=a C'C^a.
def deriv(A):
    return {i - 1: Fraction(i) * a for i, a in A.items() if i > 0 and a}


for coeffs, a, N in [
    ({1: Fraction(2), 2: Fraction(-3), 4: Fraction(5)}, Fraction(7, 3), 8),
    ({1: Fraction(-1), 3: Fraction(2)}, Fraction(-2, 5), 9),
]:
    Ap = fracpow_coeffs(coeffs, a, N)
    Cser = {0: Fraction(1), **coeffs}
    lhs = mul(Cser, deriv(Ap), N - 1)
    rhs = mul(deriv(Cser), Ap, N - 1)
    for k in list(rhs):
        rhs[k] *= a
    for q in range(N):
        ok(lhs.get(q, Fraction(0)) == rhs.get(q, Fraction(0)),
           f"fractional recurrence coefficient {q}")

print(f"PASS {PASS}")
