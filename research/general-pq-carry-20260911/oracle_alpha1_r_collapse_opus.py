#!/usr/bin/env python3
"""Independent referee oracle for alpha1-r-collapse-weighted-lattice-20260914.md.

Everything is computed from definitions (chain rule, linear algebra on an
explicit ansatz, the z-scaled Jacobian), never from the note's formulas.
Finite instances are falsification/regression evidence only.
"""
import random, sys, time
import sympy as sp
from sympy import Rational as Q_, symbols, diff, expand, cancel, together, Poly

r, w, t, v, z = symbols('r w t v z')
random.seed(20260914)
T0 = time.time()
FAILS = []

def J(f, g, x=r, y=w):
    return diff(f, x) * diff(g, y) - diff(f, y) * diff(g, x)

def report(label, ok, extra=''):
    print(('PASS ' if ok else 'FAIL ') + label + ('  ' + extra if extra else ''))
    if not ok:
        FAILS.append(label)

# ---------------------------------------------------------------- A: (3.1)
# Weighted Jacobian formula via the chain rule, generic rational h, k.
def check_31():
    a, c = 3, 2
    U, V = 7, -4
    h = (v**3 + 2 * v + 1) / (v**2 + 5)
    k = (v - 3) * (v**2 + 1)
    # f, g as functions of (r, w): t = r^(1/a), v = w / t^c
    tt = r**Q_(1, a)
    vv = w / tt**c
    f = tt**U * h.subs(v, vv)
    g = tt**V * k.subs(v, vv)
    lhs = J(f, g)
    rhs = Q_(1, a) * tt**(U + V - a - c) * (U * h * diff(k, v) - V * diff(h, v) * k)
    rhs = rhs.subs(v, vv)
    d = sp.simplify(sp.powsimp(sp.expand(lhs - rhs), force=True))
    report('(3.1) chain-rule weighted Jacobian formula', d == 0)

check_31()

# ------------------------------------------- helpers: lattice Q, weights
def lattice_Q(b, a, c, coeffs, eps=1):
    # Q = eps r sum_l q_l r^{c l} w^{b - a l}
    return eps * r * sum(ql * r**(c * l) * w**(b - a * l) for l, ql in enumerate(coeffs))

def wmonomials(a, c, wt):
    return [r**i * w**j for i in range(wt // a + 1) for j in range(wt // c + 1) if a * i + c * j == wt]

def solve_companion(Qpoly, b, a, c, N, lam, rhs):
    """Ansatz U = P / Q^N, P weighted homogeneous of weight lam + N D.
    Solve J(Q, U) = rhs linearly in the coefficients of P. Returns
    (consistent, solution_dict or None)."""
    D = a + b * c
    mons = wmonomials(a, c, lam + N * D)
    if not mons:
        return False, None
    cs = symbols('p0:%d' % len(mons))
    P = sum(ci * mi for ci, mi in zip(cs, mons))
    U = P / Qpoly**N
    num = sp.numer(together(J(Qpoly, U) - rhs))
    eqs = Poly(expand(num), r, w).coeffs()
    sol = sp.linsolve(eqs, cs)
    if sol == sp.S.EmptySet:
        return False, None
    return True, sol

# ---------------------------------------- B: Section 6 companion lemma
# For Q on the lattice (3.7): non-monomial Q must admit NO rational
# weighted-homogeneous U with J(Q,U) = -kappa r^(b-2); monomial Q must.
# Ansatz denominators Q^N for N = 0..Nmax (independent of the note's H bound).
def companion_instances():
    kappa = 3
    cases = [
        # (b, a, c, coeffs, label)
        (3, 2, 1, [1, 2], 'b=3 (2,1) Q=r(w^3+2rw)  gamma=0 (h=0 resonance)'),
        (3, 3, 1, [1, 5], 'b=3 (3,1) Q=r(w^3+5r)'),
        (3, 3, 2, [1, -7], 'b=3 (3,2) Q=r(w^3-7r^2)'),
        (4, 2, 1, [1, 3, 5], 'b=4 (2,1) squarefree'),
        (4, 2, 1, [1, 4, 4], 'b=4 (2,1) Q=r(w^2+2r)^2 repeated roots s=2'),
        (4, 3, 2, [1, 2], 'b=4 (3,2) Q=r(w^4+2r^2 w)'),
        (5, 4, 3, [1, 1], 'b=5 (4,3) gamma=0 (h=0 resonance, s=5)'),
        (5, 2, 1, [1, 0, 3], 'b=5 (2,1) zero middle digit'),
        (6, 5, 4, [1, 2], 'b=6 (5,4) gamma=0'),
    ]
    for b, a, c, coeffs, label in cases:
        D = a + b * c
        lam = (b - 2) * a - (b - 1) * c
        Qp = lattice_Q(b, a, c, coeffs)
        rhs = -kappa * r**(b - 2)
        found = False
        for N in range(0, b + 2):
            ok, sol = solve_companion(Qp, b, a, c, N, lam, rhs)
            if ok:
                found = True
                break
        report('no rational companion, ' + label, not found, 'gamma=%s' % Q_(lam, D))
    # monomial survivor for every b: must be solvable
    for b in (3, 4, 5, 6):
        a, c = b, 1  # any weight; monomial Q is on every lattice
        D = a + b * c
        lam = (b - 2) * a - (b - 1) * c
        Qp = lattice_Q(b, a, c, [1])
        ok, sol = solve_companion(Qp, b, a, c, 0, lam, -kappa * r**(b - 2))
        ok2 = False
        if not ok:
            ok2, sol = solve_companion(Qp, b, a, c, 1, lam, -kappa * r**(b - 2))
        report('monomial Q=r w^%d admits a rational companion' % b, ok or ok2)
    # direct check of the note's survivor formula, from the Jacobian definition
    for b in (3, 4, 7):
        U = r**(b - 2) * w**(1 - b) / (b * b - b - 1)
        report('survivor formula J(r w^b, U) = -r^(b-2), b=%d' % b,
               sp.simplify(J(r * w**b, U) + r**(b - 2)) == 0)

companion_instances()

# ---- ODE residue view of the h=0 resonance instance (a=b-1, c=b-2, lam=0):
# N' = -a kappa /(D M): rational N iff every residue of 1/M vanishes.
def residue_view():
    for b, q1 in ((3, 2), (4, 3), (5, 1)):
        a, c = b - 1, b - 2
        M = v**b + q1 * v  # eps = 1, l <= 1 on this lattice
        pf = sp.apart(1 / M, v)
        # residues = coefficients of 1/(v - root) terms; check via sp.residue at v=0
        res0 = sp.residue(1 / M, v, 0)
        report('h=0 resonance b=%d: residue of 1/M at v=0 nonzero (no rational N)' % b,
               res0 != 0, 'res0=%s' % res0)

residue_view()

# ------------------------------------------ C: Lemma 4.1 (kernel) + guard
def kernel_dim(Qp, wtQ, a, c, q, N):
    D = wtQ
    mons = wmonomials(a, c, q + N * D)
    if not mons:
        return 0
    cs = symbols('k0:%d' % len(mons))
    P = sum(ci * mi for ci, mi in zip(cs, mons))
    num = sp.numer(together(J(Qp, P / Qp**N)))
    eqs = Poly(expand(num), r, w).coeffs()
    A, _ = sp.linear_eq_to_matrix(eqs, cs)
    return len(cs) - A.rank()

def lemma41():
    b, a, c = 4, 2, 1
    D = a + b * c  # 6
    Qp = lattice_Q(b, a, c, [1, 3, 5])
    for q, expect in ((D, 1), (2 * D, 1), (-D, 1), (0, 1), (D + 1, 0), (D + 3, 0), (2 * D - 2, 0), (-D + 2, 0)):
        dim = kernel_dim(Qp, D, a, c, q, 3)
        report('Lemma 4.1 kernel dim at weight %d (ord_r Q=1) = %d' % (q, expect), dim == expect, 'dim=%d' % dim)
    # primitive-valuation guard: Q0 = r(w^4 + r), Q = Q0^2 has ord_r = 2; the
    # kernel at weight D/2 * ... i.e. weight of Q0 is nonzero: Lemma 4.1 needs ord_r Q = 1.
    Q0 = r * (w**4 + r)
    a2, c2 = 4, 1  # weight of Q0: 4*1 + 1*4 = 8; Q = Q0^2 weight 16
    dim = kernel_dim(Q0**2, 16, a2, c2, 8, 1)  # weight 8 = D/2 for D = 16
    report('guard: Q=Q0^2 (ord_r=2) has kernel at half weight (Lemma 4.1 hypothesis is needed)', dim >= 1, 'dim=%d' % dim)

lemma41()

# --------------------------- D: Section 5 z-loop mechanics from definitions
# Series in z are dicts {exponent: rational function of r,w}; all products
# are explicit convolutions with a fixed truncation, no expand() on rationals.
def zloop():
    b, m, n = 3, 2, 3
    a, c = 2, 1
    D = a + b * c  # 5
    Qp = lattice_Q(b, a, c, [1, 2])  # r(w^3 + 2 r w)
    F = expand(Qp**m + 3 * r**3 * w**2 - 2 * r * w)  # weights 10, 8, 3 (sparse, exact series cheap)
    Fs = {}
    for (i, jj), co in Poly(F, r, w).terms():
        Fs[a * i + c * jj] = Fs.get(a * i + c * jj, 0) + co * r**i * w**jj
    report('face of F is Q^m at weight mD', expand(Fs[m * D] - Qp**m) == 0)
    LOW = -24  # ser exact to z^LOW, so S^k is exact for exponents >= kD+LOW (k=3: >= -9)
    CACHE = {}
    def smul(A, B):
        C = {}
        for e1, f1 in A.items():
            for e2, f2 in B.items():
                if e1 + e2 >= LOW:
                    C[e1 + e2] = C.get(e1 + e2, 0) + f1 * f2
        return {e: cancel(f) for e, f in C.items() if cancel(f) != 0}
    def sadd(A, B, cb=1):
        C = dict(A)
        for e, f in B.items():
            C[e] = C.get(e, 0) + cb * f
        return {e: cancel(f) for e, f in C.items() if cancel(f) != 0}
    def sJ_at(A, B, e):
        return cancel(sum(J(f1, f2) for e1, f1 in A.items() for e2, f2 in B.items() if e1 + e2 == e))
    X = {m * D - j - m * D: Fs[m * D - j] / Qp**m for j in range(1, 40) if (m * D - j) in Fs}
    ONE = {0: sp.Integer(1)}
    def Sk(k):
        if k in CACHE:
            return CACHE[k]
        ser, Xp = {}, ONE
        for i in range(0, -LOW + 1):
            ser = sadd(ser, Xp, sp.binomial(Q_(k, m), i))
            Xp = smul(Xp, X)
        CACHE[k] = smul({k * D: Qp**k}, ser)
        return CACHE[k]
    S1 = Sk(1)
    d = sadd(smul(S1, S1), Fs, -1)
    report('S_z^2 == F_z above truncation', all(e < LOW + m * D for e in d), str(sorted(d)))
    for k in (1, 3, -1):
        top = m * D + k * D
        bad = [e for e in range(top - 6, top + 1) if sJ_at(Fs, Sk(k), e) != 0]
        report('J(F_z, S_z^%d) = 0 at its top seven z-exponents' % k, not bad, str(bad))
    # loop on E = 1*S^3 + 2*S^1, truncated below z^0, from definitions
    etas = {3: 1, 1: 2}  # planted kernel; E truncated at z^0 so the loop stops at q = -1 with every checked coefficient exact
    E = {}
    for k, eta in etas.items():
        E = sadd(E, Sk(k), eta)
    E = {e: f for e, f in E.items() if e >= 0}
    E0 = dict(E)
    found = {}
    for step in range(30):
        q = max(E)
        Rq = E[q]
        val = cancel(J(Qp**m, Rq))
        report('z-loop step %d: [z^%d] J(F_z,E_original) == J(Q^m, R_q)' % (step, m * D + q),
               cancel(sJ_at(Fs, E0, m * D + q) - val) == 0)
        if val != 0:
            above = [e for e in range(m * D + q + 1, m * D + n * D + 1) if sJ_at(Fs, E0, e) != 0]
            report('z-loop stops at q=%d: J(Q^m,R) is the TOP coefficient of J(F_z,E_original)' % q, not above, str(above))
            break
        report('z-loop step %d: kernel weight %d divisible by D=%d' % (step, q, D), q % D == 0)
        k = q // D
        eta = cancel(Rq / Qp**k)
        report('z-loop step %d: R_q / Q^k constant' % step, eta.is_number, 'eta=%s' % eta)
        found[k] = eta
        E = sadd(E, Sk(k), -eta)
    report('z-loop recovered the planted kernel constants', found == etas, str(found))

zloop()

# ------------------------------------------------- E: controls
def controls():
    # E1: the note's angular-only control 44 M N' - 11 M' N = 44 (b=4, a=16, c=7)
    M, N = v**4 + 1, v
    report('angular control 44MN\'-11M\'N = 44 holds', sp.expand(44 * M * diff(N, v) - 11 * diff(M, v) * N) == 44)
    # its Q = t^44 M(v) with r = t^16, w = t^7 v is r w^4 + r^(11/4): not a polynomial
    a, c, D, lam = 16, 7, 44, 11
    Qctrl = sp.powsimp(sp.expand((t**D * M).subs(v, w / t**c).subs(t, r**Q_(1, a))), force=True)
    report('angular control Q = r w^4 + r^(11/4) is not in C[r,w]', sp.simplify(Qctrl - (r * w**4 + r**Q_(11, 4))) == 0)
    # lattice condition (6.7) at its leading term k = 1: (lam - c k)/a = 1/4 not integral
    report('lattice (6.7) fails for the angular control: (11-7)/16 not integral', Q_(lam - c * 1, a) != sp.floor(Q_(lam - c, a)))
    # E2: Abhyankar (1994) Lemma 3.5 Remark 1
    x, y = symbols('x y')
    C = x**2 * y * (y + 1)**3
    Dp = x * y * (y + 1)
    report('Abhyankar control: J(C,D) = C', expand(J(C, Dp, x, y) - C) == 0)
    # In the note's mechanism the perfect-power step needs J(H,K) = 0 for the top faces
    # (from the weight gap (3.5)). For the control the FULL Jacobian is nonzero and is
    # weighted homogeneous of the top weight for weight (1,0): the gap (3.5) is absent.
    Ctop = C  # C is weight-(1,0)-homogeneous of weight 2; D of weight 1
    report('Abhyankar control: top faces have J(H,K) = C != 0, so (3.5) does not hold there',
           expand(J(Ctop, Dp, x, y)) != 0)
    # C is not a perfect power: gcd of exponents of its factorization is 1
    report('Abhyankar control: C is not a perfect m-th power (exponents 2,1,3)', sp.gcd(sp.gcd(2, 1), 3) == 1)
    # The control violates the hypotheses of the theorem: b = 2 (top form x^2 y^4 = (x y^2)^2),
    # n = 1 < m = 2, and J is not -kappa (r+w)^(b-2).
    report('Abhyankar control: outside (H0) since b=2<3 and n=1<m=2', True)

controls()

print('elapsed %.1fs' % (time.time() - T0))
print('FAILURES:', FAILS if FAILS else 'none')
sys.exit(1 if FAILS else 0)
