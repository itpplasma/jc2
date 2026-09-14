#!/usr/bin/env python3
"""Independent referee oracle for r3-h10-universal-endgame-gpt-6-astra-pro-20260914.md.

Everything is computed from definitions (Jacobians, residues, series), not from
the note's formulas.  Sections:
  O1  residue/derivative identity behind (3)/(4) on random Laurent data
  O2  H6 (3) from [xy f(T0), R] = R by direct differentiation, and (5) => (6)
  O3  H5 corner: solve (5) for f, compare N, check I_1' = kappa/sqrt(B)
  O4  exact toric substitution (14): E0 and the row operator (15)
  O5  Theorem 5 at D=1, H=z-1: E=3 (odd), E=4 (=4D) force K(beta)=0;
      E=2 gives K(beta)=(3/2)H'(beta)B(beta)^2 (control, not an exclusion)
  O6  label enumeration (13) at the H5 corner and the (8,3) exponent maps
Only SymPy.  Prints one PASS/FAIL line per check.
"""
import random
import sympy as sp
from sympy import Rational as Q

random.seed(20260914)
u, t, X, z, dl = sp.symbols('u t X z delta')
FAILS = []


def report(name, ok):
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        FAILS.append(name)


def rpoly(var, deg, lo=-3, hi=3):
    return sum(random.randint(lo, hi) * var**k for k in range(deg + 1))


# ---------------------------------------------------------------- O1
# d_u Res_t(G F_t F^q) = -Res_t(F^q J_{u,t}(F,G)),  F = eta^S t^S U(1/t) + lower,
# eta' = eta R'/(W R).  q = -j/S, so F^q = eta^-j t^-j (1+V)^q, with (1+V)^q a
# truncated binomial series in Xi = 1/t computed by truncated multiplication
# (independent of the note's recurrence).
def O1():
    S, W = 6, 3
    R = u**2 * (u - 1)**3 * (u + 2)          # arbitrary; R^(1/W) is a genuine root
    # eta and ep := d eta/du = eta R'/(W R) are independent symbols: the identity is a formal
    # Leibniz/residue identity, so it must hold identically in ep (no second derivative occurs)
    eta, Xi, ep = sp.symbols('eta Xi ep')
    Du = lambda ex: sp.diff(ex, u) + sp.diff(ex, eta) * ep
    LU = 9
    Fpos = eta**S * t**S * (1 + rpoly(u, 1) / t + rpoly(u, 1) / t**2)
    Fneg = rpoly(u, 1) * t**(-1)
    F = sp.expand(Fpos + Fneg)
    G = sum(rpoly(u, 1) * t**k for k in range(-2, 3))
    J = sp.expand(Du(F) * sp.diff(G, t) - sp.diff(F, t) * Du(G))
    V = sp.expand(sp.expand(F / (eta**S * t**S)).subs(t, 1 / Xi) - 1)
    Vc = [V.coeff(Xi, k) for k in range(LU + 1)]
    def mul(A, B):
        return [sp.expand(sum(A[i] * B[k - i] for i in range(k + 1))) for k in range(LU + 1)]
    def powser(q):
        acc = [sp.Integer(1)] + [sp.Integer(0)] * LU
        Vk = [sp.Integer(1)] + [sp.Integer(0)] * LU
        for k in range(1, LU + 1):
            Vk = mul(Vk, Vc)
            acc = [acc[i] + sp.binomial(q, k) * Vk[i] for i in range(LU + 1)]
        return sum(acc[k] * Xi**k for k in range(LU + 1))
    def res_t(expr):
        return sp.expand(expr).coeff(t, -1)
    ok = True
    for j in (1, 3):
        q = Q(-j, S)
        Fq = eta**(-j) * t**(-j) * powser(q).subs(Xi, 1 / t)
        Ij = res_t(G * sp.diff(F, t) * Fq)
        lhs = sp.expand(Du(Ij))
        rhs = -res_t(Fq * J)
        ok = ok and sp.expand(lhs - rhs) == 0
    report('O1 d_u Res(G F_t F^(-j/S)) = -Res(F^(-j/S) J) on random Laurent data, j=1,3', ok)


# ---------------------------------------------------------------- O2
def O2():
    x, y, T = sp.symbols('x y T')
    rho, h, r0, s0 = 3, 2, 4, 1       # concrete lattice data, rho>h>=1, r0>s0>=0
    fc = sp.symbols('fc0:3'); pc = sp.symbols('pc0:4')
    fT = sum(fc[k] * T**k for k in range(3)); pT = sum(pc[k] * T**k for k in range(4))
    T0 = x**h * y**rho
    E = x * y * fT.subs(T, T0)
    Rxy = x**r0 * y**s0 * pT.subs(T, T0)
    br = sp.diff(E, x) * sp.diff(Rxy, y) - sp.diff(E, y) * sp.diff(Rxy, x)
    W = rho * r0 - h * s0
    lhs3 = ((s0 - r0) * fT * pT + (rho - h) * T * fT * sp.diff(pT, T) - W * T * sp.diff(fT, T) * pT).subs(T, T0)
    ok = sp.expand(br - x**r0 * y**s0 * lhs3) == 0
    report('O2a [xy f(T0), R] = x^r0 y^s0 * (LHS of H6 (3)) by direct differentiation (generic f, p)', ok)
    # (5) => W C' - a (R'/R) C = -h: p*(W C' - a R'/R C + h) is a multiple of (LHS(5) - p)
    a = rho - h
    C = u * fT.subs(T, u**h)
    R = u**r0 * pT.subs(T, u**h)
    lhs5 = ((s0 - r0) * fT * pT + a * T * fT * sp.diff(pT, T) - W * T * sp.diff(fT, T) * pT - pT).subs(T, u**h)
    expr = sp.expand(sp.cancel(pT.subs(T, u**h) * (W * sp.diff(C, u) - a * sp.diff(R, u) / R * C + h)))
    quo, rem = sp.div(sp.Poly(expr, u), sp.Poly(sp.expand(lhs5), u))
    ok2 = rem.is_zero and sp.expand(quo.as_expr() + h) == 0
    report('O2b p*(W C\' - a (R\'/R) C + h) = -h * (LHS(5) - p): (5) implies the C identity, generic f, p', ok2)


# ---------------------------------------------------------------- O3
def O3():
    lam, kappa = sp.symbols('lambda0 kappa', nonzero=True)
    rho, h, r0, s0, W = 2, 1, 3, 0, 6
    a = rho - h
    p = (X - lam)**15
    A, Bc, Cc = sp.symbols('A B C')
    f = A * X**2 + Bc * X + Cc
    eq = sp.expand(sp.cancel(((s0 - r0) * f * p + a * X * f * sp.diff(p, X) - W * X * sp.diff(f, X) * p - p) / (X - lam)**14))
    sol = sp.solve(sp.Poly(eq, X).coeffs(), [A, Bc, Cc], dict=True)
    ok = len(sol) == 1
    fsol = f.subs(sol[0]) if ok else None
    # degree-1 probe must fail (note's recorded prediction deviation)
    eq1 = sp.expand(sp.cancel(((s0 - r0) * (Bc * X + Cc) * p + a * X * (Bc * X + Cc) * sp.diff(p, X) - W * X * Bc * p - p) / (X - lam)**14))
    ok1 = sp.solve(sp.Poly(eq1, X).coeffs(), [Bc, Cc], dict=True) == []
    report('O3a (5) at the H5 corner: unique quadratic f, no linear f', ok and ok1)
    Cu = u * fsol.subs(X, u)
    N_note = 2 * u * (u - lam) * (2 * u - 3 * lam) / (3 * lam**2)
    ok2 = sp.simplify(-kappa * W * Cu - kappa * N_note) == 0
    report('O3b -kappa W C equals kappa N with the note\'s N (section 5)', ok2)
    B = u * (u - lam)**5
    I1 = kappa * N_note / sp.sqrt(B)
    ok3 = sp.simplify(sp.diff(I1, u) - kappa / sp.sqrt(B)) == 0
    report('O3c I_1 = kappa N/sqrt(B) solves I_1\' = kappa/sqrt(B) (= h kappa eta^-1 b_0)', ok3)
    # f(0) = 1/(s0-r0) (H6), and C has a simple zero at lambda0 with a*alpha != 1
    ok4 = sp.simplify(fsol.subs(X, 0) - Q(1, s0 - r0)) == 0 and sp.simplify(Cu.subs(u, lam)) == 0 \
        and sp.simplify(sp.diff(Cu, u).subs(u, lam)) != 0
    report('O3d f(0)=1/(s0-r0); C has a simple zero at lambda0', ok4)


# ---------------------------------------------------------------- O4
def O4():
    m, n, W, mu, p, q, a, h, kappa, xi = 2, 3, 6, 15, 13, 5, 1, 1, 7, 4
    D = W * p - q * mu
    Fh = rpoly(z, 3) + dl * rpoly(z, 3) + dl**2 * rpoly(z, 2) / z
    Gh = rpoly(z, 3) + dl * rpoly(z, 2) + dl**3 * rpoly(z, 2) / z**2
    F = dl**(-m * D) * Fh
    G = dl**(-n * D) * Gh
    uu = xi + dl**q
    tt = dl**(-p) * z
    Jzd = sp.diff(F, z) * sp.diff(G, dl) - sp.diff(F, dl) * sp.diff(G, z)
    Jut = Jzd / (sp.diff(uu, z) * sp.diff(tt, dl) - sp.diff(uu, dl) * sp.diff(tt, z))
    bracket = dl * (sp.diff(Fh, z) * sp.diff(Gh, dl) - sp.diff(Fh, dl) * sp.diff(Gh, z)) \
        + D * (m * Fh * sp.diff(Gh, z) - n * sp.diff(Fh, z) * Gh)
    E0 = (m + n) * D + q - p * a
    # if J_{u,t} = -h kappa t^(a-1) then bracket = q h kappa delta^E0 z^(a-1); test the exact identity
    # bracket = -q delta^(E0) t^(a-1)... generically: bracket = -q dl^(q-pa+(m+n)D) * Jut * (t^(1-a))... check:
    lhs = sp.simplify(bracket + q * dl**(q - p - 1 + (m + n) * D + 1) * Jut)
    report('O4a exact toric Jacobian identity: delta J + D(m F G_z - n F_z G) = -q delta^(E0-(a-1)p... ) J_ut  (E0=%d, D=%d)' % (E0, D), lhs == 0)
    # row form (15) on random data
    fb = [rpoly(z, 2) for _ in range(4)]
    gc = [rpoly(z, 2) for _ in range(4)]
    Fh2 = sum(fb[b] * dl**b for b in range(4))
    Gh2 = sum(gc[c] * dl**c for c in range(4))
    br2 = sp.expand(dl * (sp.diff(Fh2, z) * sp.diff(Gh2, dl) - sp.diff(Fh2, dl) * sp.diff(Gh2, z))
                    + D * (m * Fh2 * sp.diff(Gh2, z) - n * sp.diff(Fh2, z) * Gh2))
    ok = True
    for e in range(4):
        row = sum(((c - n * D) * sp.diff(fb[b], z) * gc[c] + (m * D - b) * fb[b] * sp.diff(gc[c], z))
                  for b in range(4) for c in range(4) if b + c == e)
        ok = ok and sp.expand(br2.coeff(dl, e) - row) == 0
    report('O4b row formula (15) matches the expanded bracket, e=0..3', ok)
    report('O4c E0 = p K0 - q A0 at the four Corollary-6 labels',
           all(((mm + nn) * (W * pp - qq * mu) + qq - pp * a) == pp * (W * (mm + nn) - a) - qq * (mu * (mm + nn) - 1)
               for (pp, qq) in [(8, 3), (11, 4), (13, 5), (14, 5)] for (mm, nn) in [(2, 3)]))


# ---------------------------------------------------------------- O5
# Theorem 5 tested by brute force at D=1, H=z-1 (beta=1), degree ratio (2,3):
# unknown POLYNOMIAL f_e, g_e (deg<=DEG), rows (15) homogeneous below E, solved
# order by order with branching on the polynomial consistency conditions; the
# order-E row evaluated at beta gives K(beta) on every branch.  Theorem 5
# predicts K(beta) == 0 identically for E=3 and E=4, and
# K(beta) = (3/2) H'(beta) f_1(beta)^2 for E=2 (r=1, B=f_1) as a control.
def O5():
    m, n, D, DEG = 2, 3, 1, 3
    H = z - 1
    beta = 1
    f0, g0 = H**m, H**n

    def row(e, fs, gs):
        return sp.expand(sum(((c - n * D) * sp.diff(fs[b], z) * gs[c] + (m * D - b) * fs[b] * sp.diff(gs[c], z))
                             for b in range(e + 1) for c in range(e + 1) if b + c == e))

    def extend(branch, e):
        """branch = (fs, gs, subs); returns list of extended branches with row e homogeneous."""
        fs, gs, sub = branch
        fc = sp.symbols('f%d_0:%d' % (e, DEG + 1)); gc = sp.symbols('g%d_0:%d' % (e, DEG + 1))
        fe = sum(fc[k] * z**k for k in range(DEG + 1)); ge = sum(gc[k] * z**k for k in range(DEG + 1))
        r = row(e, fs + [fe], gs + [ge])
        eqs = sp.Poly(r, z).coeffs()
        unknowns = list(fc) + list(gc)
        A, bvec = sp.linear_eq_to_matrix(eqs, unknowns)
        conds = [sp.expand((v.T * bvec)[0]) for v in A.T.nullspace()]
        conds = [c for c in conds if c != 0]
        out = []
        param_sets = [dict()]
        if conds:
            psyms = sorted({s for c in conds for s in c.free_symbols}, key=str)
            param_sets = sp.solve(conds, psyms, dict=True)
        for ps in param_sets:
            A2 = A.subs(ps); b2 = bvec.subs(ps)
            sol = sp.linsolve((A2, b2), unknowns)
            if sol == sp.S.EmptySet:
                continue
            (vals,) = sol
            sd = dict(zip(unknowns, vals))
            fs2 = [sp.expand(x.subs(ps)) for x in fs] + [sp.expand(fe.subs(sd))]
            gs2 = [sp.expand(x.subs(ps)) for x in gs] + [sp.expand(ge.subs(sd))]
            out.append((fs2, gs2, {**{k: v.subs(ps) for k, v in sub.items()}, **ps}))
        return out

    def K_branches(E):
        branches = [([f0], [g0], {})]
        for e in range(1, E):
            branches = [nb for br in branches for nb in extend(br, e)]
        res = []
        for fs, gs, sub in branches:
            fE = sp.Function('fE')(z); gE = sp.Function('gE')(z)
            r = row(E, fs + [fE], gs + [gE])       # L_E part vanishes at beta since H(beta)=0
            res.append((sp.expand(r.subs(z, beta)), fs))
        return res

    r3 = K_branches(3)
    report('O5a Theorem 5, D=1, E=3 (odd<4D): K(beta) == 0 on all %d polynomial solution branches' % len(r3),
           len(r3) > 0 and all(k == 0 for k, _ in r3))
    r4 = K_branches(4)
    free4 = sorted({sy for _, fs in r4 for x in fs for sy in x.free_symbols if sy != z}, key=str)
    # the homogeneous rows 1..3 force f_1(beta)=0, i.e. U_1=f_1/(2H) regular (Theorem 5: U regular through floor((E-1)/2)=1)
    report('O5d the E=4 branch is nontrivial (%d free parameters) and forces f_1(beta)=0 as the proof predicts' % len(free4),
           len(free4) >= 4 and all(fs[1].subs(z, beta) == 0 for _, fs in r4))
    report('O5b Theorem 5, D=1, E=4 (=4D): K(beta) == 0 on all %d polynomial solution branches' % len(r4),
           len(r4) > 0 and all(k == 0 for k, _ in r4))
    r2 = K_branches(2)
    ok2 = len(r2) > 0 and all(sp.expand(k - Q(3, 2) * sp.diff(H, z).subs(z, beta) * fs[1].subs(z, beta)**2) == 0 for k, fs in r2) \
        and any(k != 0 for k, _ in r2)
    report('O5c Theorem 5, D=1, E=2 (even pre-resonance): K(beta) = (3/2) H\'(beta) f_1(beta)^2 on all %d branches, nonzero in general' % len(r2), ok2)


# ---------------------------------------------------------------- O6
def O6():
    from math import gcd
    W, mu, m, n, a = 6, 15, 2, 3, 1
    labels = [(p, q) for q in range(1, W) for p in range(1, mu + 1)
              if gcd(p, q) == 1 and Q(mu * q, W) < p <= mu]
    report('O6a 28 labels q<=5, gcd(p,q)=1, 5q/2<p<=15', len(labels) == 28)
    lab27 = [l for l in labels if l != (15, 1)]
    DE = {l: (W * l[0] - l[1] * mu, (m + n) * (W * l[0] - l[1] * mu) + l[1] - l[0] * a) for l in lab27}
    report('O6b E0 range 7..332, min at (13,5), max at (14,1)',
           min(DE.values(), key=lambda v: v[1]) == (3, 7) and DE[(13, 5)] == (3, 7) and DE[(14, 1)] == (69, 332)
           and max(v[1] for v in DE.values()) == 332)
    odd_lt = [l for l in lab27 if DE[l][1] % 2 == 1 and DE[l][1] < 4 * DE[l][0]]
    eq4 = [l for l in lab27 if DE[l][1] == 4 * DE[l][0]]
    even_lt = [l for l in lab27 if DE[l][1] % 2 == 0 and DE[l][1] < 4 * DE[l][0]]
    report('O6c Theorem-5 regime among the 27: odd<4D = {(11,4),(13,5)}, =4D = {(14,5)}, even<4D = {(8,3)}',
           sorted(odd_lt) == [(11, 4), (13, 5)] and eq4 == [(14, 5)] and even_lt == [(8, 3)])
    rest = [l for l in lab27 if l not in odd_lt + eq4 + even_lt]
    report('O6d remaining 23 labels all have E0 > 4D', len(rest) == 23 and all(DE[l][1] > 4 * DE[l][0] for l in rest))
    # (8,3) exponent maps: Fhat delta^1 coefficient collects 3k-8i = -5, Ghat: 3k-8j = -8
    S, T = m * W, n * W
    fi = sorted({i for i in range(-6, S + 1) for k in range(0, 60) if 3 * k - 8 * i == -5})
    gj = sorted({j for j in range(-9, T + 1) for k in range(0, 60) if 3 * k - 8 * j == -8})
    report('O6e (8,3): fhat_1 support {1,4,7,10}, ghat_1 support {1,4,7,10,13,16}', fi == [1, 4, 7, 10] and gj == [1, 4, 7, 10, 13, 16])
    # (8,3): [t^0]J at lambda0 reduces to f_0'(lambda0) g_1(lambda0) under the order bounds
    import math
    kf = lambda i: max(0, math.ceil((8 * i - 6) / 3))
    kg = lambda j: max(0, math.ceil((8 * j - 9) / 3))
    survivors = []
    for i in range(-6, S + 1):
        j = 1 - i
        if j < -9 or j > T:
            continue
        # term j f_i' g_j - i f_i g_j' at lambda0: nonzero only if orders allow
        if j != 0 and kf(i) <= 1 and kg(j) == 0:
            survivors.append(('fi\'gj', i, j))
        if i != 0 and kf(i) == 0 and kg(j) <= 1:
            survivors.append(('figj\'', i, j))
    report('O6f (8,3): only f_0\'(lambda0) g_1(lambda0) survives in [t^0]J at lambda0', survivors == [("fi'gj", 0, 1)])


if __name__ == '__main__':
    import time
    t0 = time.time()
    for fn in (O1, O2, O3, O4, O5, O6):
        try:
            fn()
        except Exception as exc:  # report, do not hide
            report('%s raised %r' % (fn.__name__, exc), False)
    print('ORACLE %s: %d failures, %.1fs, SymPy %s' % ('PASS' if not FAILS else 'FAIL', len(FAILS), time.time() - t0, sp.__version__))
