#!/usr/bin/env python3
"""Checker for h2ii-general-m-endgame-opus-20260914.md (packet H2(ii), Opus escalation).
SymPy only, standalone, no repository imports, no file writes, under one minute.

Independent oracle: every moment I_j = Res_s(G F_s F^{-j/m}) is computed FROM THE DEFINITION
(G = sum_k c_k [F^{k/m}]_+ as a polynomial in s, F_s F^{-j/m} as a series in u = 1/s, then the
coefficient of s^{-1}); the depressed coefficients D_j are computed by direct substitution
r = (s - T_0)/M into F; the local tails t_l^{loc} by direct series expansion of F_loc^{n/m}.
The note's closed formulas are only compared against these.

Predictions (stated before running; every block prints PASS/FAIL):

(P1) Depression in E-form (note section 2). For F = (rM+N)^m + sum_{k<=m-1} E_k r^k with
     T_0 = F_{m-1}/(m M^{m-1}) = N + theta, theta = E_{m-1}/(m M^{m-1}), and s = M r + T_0:
     [s^{m-1}]F = 0 and, for j <= m-2,
        D_j = C(m,j)(-theta)^{m-j} + sum_{k=j}^{m-1} C(k,j) (E_k/M^k) (-T_0)^{k-j};
     F_0 = T_0^m + sum_j D_j T_0^j;  and when theta = 0: E_k/M^k = sum_{j>=k} C(j,k) N^{j-k} D_j.
     Checked symbolically at m = 4, 5 (generic symbols M, N, theta, E_k).

(P2) Valuation lemma (note section 4). For Laurent D_j in v, lambda = max_j ord(D_j)/(m-j) > 0,
     J* the tied set, delta_j the tied leading coefficients: for every j, ord(I_j) <= (n+m-j) lambda,
     and when (n+m-j) lambda is an integer the coefficient of v^{-(n+m-j)lambda} in the FULL I_j
     (all modes) equals I_j^{loc} := I_j computed for F_loc = z^m + sum_{J*} delta_j z^j with the top
     mode alone; the triangular identity I_j = -m t_{m-j} - sum_{l<=m-j-2} t_l psi_{j,m-j-l} holds
     exactly; and not all I_j^{loc} vanish (Key Lemma).  Random instances at (4,5),(4,7),(5,6),(5,7).

(P3) T_0-dominant instance built from the definitions (N, theta of pole order k, E_k polynomials,
     deg_w E_k <= 3m-4) at (m,n,k) = (4,5,4), (5,6,5): ord(E_k/M^k) <= 3k, ord T_0 = ord theta = k,
     lambda = k, and ord(I_j) = (n+m-j) k EXACTLY with leading coefficient I_j^{loc} of
     F_loc = (z - tau)^{m-1}(z + (m-1) tau), tau the leading coefficient of theta.
     Also lambda >= k whenever theta != 0 (polynomiality of F_0).

(P4) Exact right-hand-side orders (note section 3): I_2 = kappa/(5 v^5) + const, ord = 5;
     ord I_1 = 5 + k when ord theta = k >= 1; when theta = 0, ord I_1 = 5 (H != 0), 4 (H = 0 != alpha),
     3 (H = alpha = 0); the residue [v^{-1}] b vanishes automatically.

(P5) Case-split arithmetic (note section 5): for every 4 <= m <= 12, m < n <= 40, gcd = 1:
     (B) with theta = 0 contradicts 5/(n+m-1) < 5/(n+m-2); (B) with theta != 0 needs 5 >= k(n+m-2);
     (A) with theta != 0 needs n+m <= 7; all impossible.  At m = 3 the same arithmetic leaves exactly
     n = 4, k = 1 (agrees with the audited m=3 note).

(P6) Residual enumeration (note section 6), brute force from the definition of the local tails for
     3 <= m <= 13, m < n <= 60, gcd = 1, theta = 0: the set of (m,n) admitting a tied configuration
     with pattern P (t_l^{loc} = 0 for l != m-2, t_{m-2}^{loc} != 0, all tied delta nonzero, 0 not tied)
     equals exactly the union of the four closed-form families
        (S1) (m, 4m-3), 3 does not divide m;   (S2) (m, 4m-8), m odd;
        (D1) (2j+1, 3j+1), j >= 2;              (D2) (4i, 6i-3), 3 does not divide i;
     restricted to m >= 4, and is EMPTY at m = 3. In particular (4,5), (4,7), (5,6) are not residual
     and (5,7), (7,10) are.

(P7) Res_x(c_4,c_5) = -nu^4 (nu-3)(nu-2)^2 (nu-1)^4 (2nu-3)^2 (2nu-1)/43200,
     Res_x(c_3,c_4) = -nu^3 (nu-2)(nu-1)^3 (2nu-1)/72,  disc_x c_4 = nu^2 (nu-2)(nu-1)^2 (2nu-3)/12,
     where c_i = [t^i](1 + t + x t^2)^nu; none vanishes at nu = n/m with n > m >= 4 coprime.

(P8) No-gap lemma mechanism: W = m f p' - n f' p (p = [f^{n/m}]_+) is a polynomial of z-degree
     <= m-2 whose coefficients are linear in t_1..t_{m-1}; checked symbolically at (4,5), (5,7).

(P9) Controls: Abhyankar J(C,D) = C; completion control (J = -(3/2)alpha^2 w, deg_w F = 1, top
     form r^8 not (r w^3)^2); max's finite-row family (J != -kappa w, [r^7 w]F = 0); near-Keller
     (J_11 = 486 r^4 != 0); extreme-row (deg_w F = 3, row-2 defect 36(9 tau - 5)); Jacobian-zero
     composition F = A^3 + b, G = A^4 + (4/3) b A (kappa = 0, all D_j regular, lambda not forced > 0);
     automorphisms P = x + y^n, Q = y + P^k (J = 1, top forms pure powers of y).
"""
import random
import sympy as S
from math import gcd

v, u, s, r, w, z, x, nu = S.symbols('v u s r w z x nu')
COUNT = 0
FAILS = 0


def report(ok, msg):
    global COUNT, FAILS
    COUNT += 1
    if not ok:
        FAILS += 1
    print(('PASS ' if ok else 'FAIL ') + msg)


def lowexp(P):
    """exponent of the lowest power of v in a Laurent polynomial (None for 0)."""
    P = S.expand(P)
    if P == 0:
        return None
    return min(t.as_coeff_exponent(v)[1] for t in S.Add.make_args(P))


def ordp(P):
    lo = lowexp(P)
    return None if lo is None else -lo


def coeffv(P, e):
    return S.expand(P).coeff(v, e) if e != 0 else S.expand(P).subs(v, 0) if False else S.Poly(S.expand(P * v ** 50), v).coeff_monomial(v ** (e + 50))


def series_pow(coeffs, expo, cap):
    """(sum_i coeffs[i] u^i)^expo with coeffs[0] = 1, as a list of u-coefficients to order cap."""
    eps = [S.S.Zero] + [S.expand(c) for c in coeffs[1:cap + 1]]
    eps += [S.S.Zero] * (cap + 1 - len(eps))
    out = [S.S.One] + [S.S.Zero] * cap
    powr = [S.S.One] + [S.S.Zero] * cap
    for k in range(1, cap + 1):
        new = [S.S.Zero] * (cap + 1)
        for i, a in enumerate(powr):
            if a == 0:
                continue
            for j in range(1, cap + 1 - i):
                if eps[j] != 0:
                    new[i + j] += a * eps[j]
        powr = [S.expand(t) for t in new]
        if all(t == 0 for t in powr):
            break
        bk = S.binomial(expo, k)
        out = [S.expand(o + bk * p) for o, p in zip(out, powr)]
    return out


def moments(m, n, D, modes):
    """From the definitions. D: dict j -> coefficient (j = 0..m-2); modes: dict k -> c_k.
    Returns tails t[l] (l = 1..m-1) of S = sum_k c_k F^{k/m}, moments I[j] = Res_s(G F_s F^{-j/m})
    with G = [S]_+, and the series Psi_j used for the triangular identity."""
    Phi = [S.S.One] + [S.S.Zero] * m
    for j in range(m - 1):
        Phi[m - j] = D[j]
    cap = n + m
    g = {}
    t = {l: S.S.Zero for l in range(1, m)}
    for k, ck in modes.items():
        ser = series_pow(Phi, S.Rational(k, m), cap)
        for i in range(0, k + 1):
            g[k - i] = S.expand(g.get(k - i, 0) + ck * ser[i])
        for l in range(1, m):
            t[l] = S.expand(t[l] + ck * ser[k + l])
    I, PSI = {}, {}
    for j in range(1, m):
        dF = [S.S.Zero] * (cap + 1)
        dF[0] = S.Integer(m)
        for i in range(1, m - 1):
            dF[m - i] = i * D[i]
        Pj = series_pow(Phi, -S.Rational(j, m), cap)
        Psi = [S.S.Zero] * (cap + 1)
        for a in range(cap + 1):
            if dF[a] == 0:
                continue
            for b in range(cap + 1 - a):
                Psi[a + b] += dF[a] * Pj[b]
        Psi = [S.expand(t_) for t_ in Psi]
        val = S.S.Zero
        for i, gi in g.items():
            idx = 1 + i + (m - 1 - j)
            if 0 <= idx <= cap:
                val += gi * Psi[idx]
        I[j] = S.expand(val)
        PSI[j] = Psi
    return t, I, PSI


def tied_data(m, D):
    """lambda, tied set, leading coefficients delta (0 for untied), from the D's."""
    lam = None
    ords = {}
    for j in range(m - 1):
        o = ordp(D[j])
        if o is None:
            continue
        ords[j] = S.Rational(o, m - j)
        if lam is None or ords[j] > lam:
            lam = ords[j]
    Jstar = [j for j in ords if ords[j] == lam]
    delta = {j: S.S.Zero for j in range(m - 1)}
    for j in Jstar:
        delta[j] = S.expand(D[j]).coeff(v, -(m - j) * lam)
    return lam, Jstar, delta


# ---------------------------------------------------------------- P1
print('== P1: depression identity in E-form, F_0 identity, inverse relation ==')
for m in (4, 5):
    M, N, th = S.symbols('M N theta')
    E = {k: S.Symbol(f'E{k}') for k in range(m - 1)}
    E[m - 1] = m * M ** (m - 1) * th
    Fpoly = S.expand((r * M + N) ** m + sum(E[k] * r ** k for k in range(m)))
    T0 = S.cancel(Fpoly.coeff(r, m - 1) / (m * M ** (m - 1)))
    report(S.simplify(T0 - (N + th)) == 0, f'm={m}: T_0 = N + theta')
    Fs = S.expand(Fpoly.subs(r, (s - T0) / M))
    Dj = {j: S.cancel(Fs.coeff(s, j)) for j in range(m + 1)}
    ok = S.cancel(Dj[m] - 1) == 0 and S.cancel(Dj[m - 1]) == 0
    for j in range(m - 1):
        pred = S.binomial(m, j) * (-th) ** (m - j) + sum(
            S.binomial(k, j) * (E[k] / M ** k) * (-T0) ** (k - j) for k in range(j, m))
        ok = ok and S.cancel(Dj[j] - pred) == 0
    report(ok, f'm={m}: [s^(m-1)]F = 0 and D_j = C(m,j)(-theta)^(m-j) + sum_k C(k,j)(E_k/M^k)(-T_0)^(k-j)')
    F0 = Fpoly.coeff(r, 0)
    report(S.cancel(F0 - (T0 ** m + sum(Dj[j] * T0 ** j for j in range(m - 1)))) == 0,
           f'm={m}: F_0 = T_0^m + sum_j D_j T_0^j')
    ok = True
    for k in range(m - 1):
        lhs = (E[k] / M ** k).subs(th, 0)
        rhs = sum(S.binomial(j, k) * N ** (j - k) * Dj[j].subs(th, 0) for j in range(k, m - 1))
        ok = ok and S.cancel(lhs - rhs) == 0
    report(ok, f'm={m}: theta = 0 gives E_k/M^k = sum_(j>=k) C(j,k) N^(j-k) D_j')

# ---------------------------------------------------------------- P2
print('== P2: valuation lemma and Key Lemma on random Laurent D (all modes retained) ==')
random.seed(20260914)


def random_laurent(pole, top=1):
    while True:
        P = sum(S.Integer(random.randint(-3, 3)) * v ** e for e in range(-pole, top + 1))
        if pole <= 0 or S.expand(P).coeff(v, -pole) != 0:
            return S.expand(P)


for (m, n) in ((4, 5), (4, 7), (5, 6), (5, 7)):
    for trial in range(2):
        D = {j: random_laurent(random.randint(0, 2)) for j in range(m - 1)}
        if trial == 1:  # force a tie between two indices
            D[m - 2] = random_laurent(1)
            D[m - 4] = random_laurent(2)
        modes = {n: S.S.One}
        for k in range(1, n):
            if k % m:
                modes[k] = S.Integer(random.randint(-2, 2))
        t, I, PSI = moments(m, n, D, modes)
        lam, Jstar, delta = tied_data(m, D)
        # triangular identity, exact (all modes)
        ok_tri = True
        for j in range(1, m):
            pred = -m * t[m - j] - sum(t[l] * PSI[j][m - j - l] for l in range(1, m - j - 1))
            ok_tri = ok_tri and S.expand(I[j] - pred) == 0
        report(ok_tri, f'({m},{n}) trial {trial}: I_j = -m t_(m-j) - sum t_l psi exactly')
        tl, Il, _ = moments(m, n, delta, {n: S.S.One})
        ok_bound = ok_lead = True
        for j in range(1, m):
            o = ordp(I[j])
            W = n + m - j
            if o is not None:
                ok_bound = ok_bound and (o <= W * lam)
            if (W * lam).is_integer:
                lead = S.expand(I[j]).coeff(v, -int(W * lam))
                ok_lead = ok_lead and S.expand(lead - Il[j]) == 0
        report(ok_bound, f'({m},{n}) trial {trial}: ord I_j <= (n+m-j) lambda, lambda={lam}, J*={Jstar}')
        report(ok_lead, f'({m},{n}) trial {trial}: leading coefficient of I_j equals I_j^loc(F_loc)')
        report(any(S.expand(Il[j]) != 0 for j in range(1, m)),
               f'({m},{n}) trial {trial}: Key Lemma, not all I_j^loc vanish')

# ---------------------------------------------------------------- P3
print('== P3: T_0-dominant instance from the definitions (N, theta, E_k) ==')
for (m, n, k) in ((4, 5, 4), (5, 6, 5)):
    alpha, H = S.Integer(2), S.Integer(3)
    Mv = -v ** 3
    Nv = -v ** 2 + alpha * v + H
    th = sum(S.Integer(random.randint(1, 3)) * v ** (-e) for e in range(1, k + 1))
    E = {}
    for kk in range(m - 1):
        E[kk] = sum(S.Integer(random.randint(-2, 2)) * v ** e for e in range(0, 3))  # deg <= 2 <= 3m-4
    E[m - 1] = S.expand(m * Mv ** (m - 1) * th)
    report(S.Poly(E[m - 1], v).degree() <= 3 * m - 4 and lowexp(E[m - 1]) >= 0,
           f'({m},{n}) k={k}: E_(m-1) = m M^(m-1) theta is a polynomial of degree <= 3m-4')
    Fpoly = S.expand((r * Mv + Nv) ** m + sum(E[kk] * r ** kk for kk in range(m)))
    T0 = S.cancel(Fpoly.coeff(r, m - 1) / (m * Mv ** (m - 1)))
    report(S.expand(T0 - Nv - th) == 0 and ordp(T0) == k, f'({m},{n}): T_0 = N + theta, ord T_0 = k = {k}')
    ok = all(ordp(S.expand(S.cancel(E[kk] / Mv ** kk))) is None or ordp(S.expand(S.cancel(E[kk] / Mv ** kk))) <= 3 * kk
             for kk in range(m - 1))
    report(ok, f'({m},{n}): ord(E_k/M^k) <= 3k for k <= m-2')
    Fs = S.expand(Fpoly.subs(r, (s - T0) / Mv))
    D = {j: S.expand(S.cancel(Fs.coeff(s, j))) for j in range(m - 1)}
    report(S.expand(S.cancel(Fs.coeff(s, m - 1))) == 0, f'({m},{n}): s^(m-1) coefficient vanishes')
    lam, Jstar, delta = tied_data(m, D)
    report(lam == k and sorted(Jstar) == list(range(m - 1)),
           f'({m},{n}): lambda = k = {k}, every D_j tied (lambda >= k from F_0 polynomial holds)')
    tau = S.expand(th).coeff(v, -k)
    Floc_coeffs = S.Poly(S.expand((z - tau) ** (m - 1) * (z + (m - 1) * tau)), z)
    ok = all(S.expand(delta[j] - Floc_coeffs.coeff_monomial(z ** j)) == 0 for j in range(m - 1))
    report(ok, f'({m},{n}): tied leading part is (z - tau)^(m-1)(z + (m-1) tau), tau = {tau}')
    modes = {n: S.S.One}
    for kk in range(1, n):
        if kk % m:
            modes[kk] = S.Integer(random.randint(-2, 2))
    t, I, PSI = moments(m, n, D, modes)
    tl, Il, _ = moments(m, n, delta, {n: S.S.One})
    ok = all(ordp(I[j]) == (n + m - j) * k and S.expand(S.expand(I[j]).coeff(v, -(n + m - j) * k) - Il[j]) == 0
             and Il[j] != 0 for j in range(1, m))
    report(ok, f'({m},{n}): ord I_j = (n+m-j) k exactly, leading coefficient I_j^loc != 0, for all j')

# ---------------------------------------------------------------- P4
print('== P4: exact right-hand-side orders ==')
kappa, alpha, H = S.symbols('kappa alpha H', nonzero=True)


def laurent_primitive(P):
    """termwise primitive of a Laurent polynomial in v; requires no v^-1 term."""
    out = S.S.Zero
    for term in S.Add.make_args(S.expand(P)):
        c, e = term.as_coeff_exponent(v)
        assert e != -1, 'residue obstruction'
        out += c * v ** (e + 1) / (e + 1)
    return S.expand(out)


I2 = laurent_primitive(-kappa / v ** 6)
report(S.expand(I2 - kappa / (5 * v ** 5)) == 0, 'I_2 = kappa/(5 v^5) + const, ord 5')
th = S.Symbol('tau1') / v ** 3 + S.Symbol('tau2') / v ** 2 + S.Symbol('tau3') / v
for T0, k_, expect in ((-v ** 2 + alpha * v + H, 0, 5), (-v ** 2 + alpha * v, 0, 4), (-v ** 2, 0, 3),
                       (-v ** 2 + alpha * v + H + th, 3, 8)):
    b = S.expand(kappa * ((v + alpha) / v ** 3 + T0 / v ** 6))
    res = S.expand(b).coeff(v, -1)
    I1 = laurent_primitive(b)
    report(res == 0 and ordp(I1) == expect, f'ord theta = {k_}: [v^-1] b = 0, ord I_1 = {expect}')

# ---------------------------------------------------------------- P5
print('== P5: case-split arithmetic ==')
ok = True
for m in range(4, 13):
    for n in range(m + 1, 41):
        if gcd(m, n) != 1:
            continue
        # (B), theta = 0
        ok = ok and S.Rational(5, n + m - 1) < S.Rational(5, n + m - 2)
        for k in range(1, 3 * (m - 1) + 1):
            ok = ok and not (5 >= k * (n + m - 2))       # (B), theta != 0
            ok = ok and not (S.Rational(5, n + m - 2) >= k)  # (A), theta != 0
report(ok, 'm=4..12, n<=40: (B) impossible, (A) with theta != 0 impossible')
left = set()
for n in range(4, 41):
    if n % 3 == 0:
        continue
    for k in range(1, 7):
        if 5 >= k * (n + 1) or S.Rational(5, n + 1) >= k:
            left.add((n, k))
report(left == {(4, 1)}, f'm=3: the same arithmetic leaves exactly (n,k) = (4,1): {sorted(left)}')

# ---------------------------------------------------------------- P6
print('== P6: residual enumeration from the local tails (theta = 0) ==')


def pattern_P_possible(m, n, Jst):
    """Is there delta (all nonzero on Jst) with t_l^loc = 0 for l != m-2 and t_(m-2)^loc != 0,
    computed from the definition (series of F_loc^{n/m})?"""
    dl = {j: S.Symbol(f'd{j}') for j in Jst}
    D = {j: dl.get(j, S.S.Zero) for j in range(m - 1)}
    Phi = [S.S.One] + [S.S.Zero] * m
    for j in range(m - 1):
        Phi[m - j] = D[j]
    ser = series_pow(Phi, S.Rational(n, m), n + m)
    tl = {l: S.expand(ser[n + l]) for l in range(1, m)}
    if tl[m - 2] == 0:
        return False
    zero_needed = [tl[l] for l in range(1, m) if l != m - 2 and tl[l] != 0]
    if len(Jst) == 1:
        return len(zero_needed) == 0  # a nonzero monomial in one delta cannot vanish
    j1, j2 = sorted(Jst, reverse=True)  # j1 has the smaller weight
    a = m - j1
    assert m - j2 == 2 * a
    sub = {dl[j1]: S.S.One, dl[j2]: x}
    eqs = [S.expand(e.subs(sub)) for e in zero_needed]
    if not eqs:
        return True
    g = eqs[0]
    for e in eqs[1:]:
        g = S.gcd(g, e)
    g = S.Poly(g, x)
    if g.degree() <= 0:
        return False
    rts = S.roots(g)
    t5 = S.expand(tl[m - 2].subs(sub))
    return any(rt != 0 and S.simplify(t5.subs(x, rt)) != 0 for rt in rts)


brute = set()
for m in range(3, 14):
    for n in range(m + 1, 61):
        if gcd(m, n) != 1:
            continue
        W = n + m - 2
        cand = [j for j in range(1, m - 1) if (5 * (m - j)) % W == 0]  # j = 0 never tied
        subsets = [[j] for j in cand]
        if len(cand) == 2:
            subsets.append(cand)
        for Jst in subsets:
            if pattern_P_possible(m, n, Jst):
                brute.add((m, n))
                break
closed = set()
for m in range(4, 14):
    for n in range(m + 1, 61):
        if gcd(m, n) != 1:
            continue
        if n == 4 * m - 3 and m % 3 != 0:
            closed.add((m, n))
        if n == 4 * m - 8 and m % 2 == 1:
            closed.add((m, n))
        if m % 2 == 1 and 2 * n == 3 * m - 1 and m >= 5:
            closed.add((m, n))
        if m % 4 == 0 and 2 * n == 3 * m - 6 and (m // 4) % 3 != 0:
            closed.add((m, n))
report(brute == closed, f'brute-force residual set == (S1) u (S2) u (D1) u (D2); size {len(brute)}: {sorted(brute)}')
report(all((3, n) not in brute for n in range(4, 61)), 'm = 3: no theta = 0 residual case')
report(all(p not in brute for p in ((4, 5), (4, 7), (5, 6))) and all(p in brute for p in ((5, 7), (7, 10))),
       '(4,5),(4,7),(5,6) excluded; (5,7),(7,10) residual')

# ---------------------------------------------------------------- P7
print('== P7: resultants of the pair family ==')


def c_i(i):
    return S.expand(sum(S.binomial(nu, kk) * S.binomial(kk, i - kk) * x ** (i - kk) for kk in range((i + 1) // 2, i + 1)))


c3, c4, c5 = c_i(3), c_i(4), c_i(5)
R45 = S.factor(S.expand_func(S.resultant(c4, c5, x)))
R34 = S.factor(S.expand_func(S.resultant(c3, c4, x)))
dc4 = S.factor(S.expand_func(S.discriminant(c4, x)))
pred45 = -nu ** 4 * (nu - 3) * (nu - 2) ** 2 * (nu - 1) ** 4 * (2 * nu - 3) ** 2 * (2 * nu - 1) / 43200
pred34 = -nu ** 3 * (nu - 2) * (nu - 1) ** 3 * (2 * nu - 1) / 72
preddc = nu ** 2 * (nu - 2) * (nu - 1) ** 2 * (2 * nu - 3) / 12
report(S.expand(R45 - pred45) == 0 and S.expand(R34 - pred34) == 0 and S.expand(dc4 - preddc) == 0,
       'Res(c4,c5), Res(c3,c4), disc(c4) as predicted; zeros only at nu in {0,1/2,1,3/2,2,3}')
ok = True
for (m, n) in ((5, 7), (7, 10), (8, 9), (9, 13), (11, 16), (13, 19), (16, 21)):
    val = S.Rational(n, m)
    ok = ok and R45.subs(nu, val) != 0 and R34.subs(nu, val) != 0 and dc4.subs(nu, val) != 0
report(ok, 'nonvanishing at the (D1),(D2) members (5,7),(7,10),(8,9),(9,13),(11,16),(13,19),(16,21)')
r57 = S.roots(S.Poly(c4.subs(nu, S.Rational(7, 5)), x))
report(set(r57) == {S.Rational(1, 5), S.Rational(2, 5)}, f'(5,7): c_4 = 0 at x = delta_1/delta_3^2 in {sorted(r57)}')

# ---------------------------------------------------------------- P8
print('== P8: no-gap lemma mechanism ==')
for (m, n) in ((4, 5), (5, 7)):
    dl = {j: S.Symbol(f'd{j}') for j in range(m - 1)}
    f = z ** m + sum(dl[j] * z ** j for j in range(m - 1))
    Phi = [S.S.One] + [S.S.Zero] * m
    for j in range(m - 1):
        Phi[m - j] = dl[j]
    ser = series_pow(Phi, S.Rational(n, m), n + m)
    p = sum(ser[i] * z ** (n - i) for i in range(0, n + 1))
    T = sum(ser[n + l] * z ** (-l) for l in range(1, m))
    Wp = S.expand(m * f * S.diff(p, z) - n * S.diff(f, z) * p)
    Wt = S.expand(-(m * f * S.diff(T, z) - n * S.diff(f, z) * T))
    # the polynomial W equals the nonnegative part of Wt, which has degree <= m-2 and is linear in the t_l
    Wt_poly = sum(Wt.coeff(z, e) * z ** e for e in range(0, m))
    ok = S.expand(Wp - Wt_poly) == 0 and S.Poly(Wp, z).degree() <= m - 2
    tsyms = {ser[n + l]: S.Symbol(f't{l}') for l in range(1, m)}
    report(ok, f'({m},{n}): W = m f p\' - n f\' p has degree <= m-2 and equals -(m f T\' - n f\' T)_+')
    # regression: for f = z^m + d z^j every single tail vanishes only where the index formula says
    ok = True
    for j in range(m - 1):
        Dj = {i: (S.Symbol('d') if i == j else S.S.Zero) for i in range(m - 1)}
        Phi = [S.S.One] + [S.S.Zero] * m
        Phi[m - j] = S.Symbol('d')
        ser = series_pow(Phi, S.Rational(n, m), n + m)
        for l in range(1, m):
            nz = ser[n + l] != 0
            ok = ok and nz == ((n + l) % (m - j) == 0)
    report(ok, f'({m},{n}): tails of z^m + d z^j are nonzero exactly at l with (m-j) | (n+l)')

# ---------------------------------------------------------------- P9
print('== P9: hostile controls ==')


def jac(F, G, a, b):
    return S.expand(S.diff(F, a) * S.diff(G, b) - S.diff(F, b) * S.diff(G, a))


X, Y = S.symbols('X Y')
C = X ** 2 * Y * (Y + 1) ** 3
Dab = X * Y * (Y + 1)
report(S.expand(jac(C, Dab, X, Y) - C) == 0, 'Abhyankar (1,0): J(C,D) = C, not a nonzero constant')
al = S.Symbol('alpha', nonzero=True)
Fc = r ** 8 + al * w
Gc = S.Rational(4, 3) * r ** 9 + S.Rational(3, 2) * al * r * w
report(S.expand(jac(Fc, Gc, r, w) + S.Rational(3, 2) * al ** 2 * w) == 0 and S.degree(Fc, w) == 1
       and S.expand(Fc).coeff(r, 2).coeff(w, 6) == 0,
       'completion control f + alpha w: J = -(3/2) alpha^2 w but deg_w F = 1 and no r^2 w^6 term')
ok = True
for Nn in range(5):
    SN = w * (1 - (-r * w) ** (Nn + 1))
    F = r ** 8 + al * SN
    G = r ** 9 + S.Rational(9, 8) * al * r * SN
    J = jac(F, G, r, w)
    kv = S.Rational(9, 8) * al ** 2
    ok = ok and S.expand(J + kv * w) != 0 and S.expand(F).coeff(w, 1).coeff(r, 7) == 0
report(ok, "max's finite-row family N=0..4: J != -kappa w and [r^7 w]F = 0 (leading form H^2 fails)")
Hh = r ** 4 - 3 * r ** 3 * w + 3 * r ** 2 * w ** 2 - 3 * r ** 2 - r * w ** 3 + 6 * r * w - w ** 2 + 3
h = r ** 4 - 3 * r ** 2 + 3
f8 = h ** 2
g12 = h ** 3 + r ** 3
uu = S.cancel(S.diff(f8, r) / r)
vv = S.cancel(S.diff(g12, r) / r)
ac = S.expand((1 - S.Rational(3, 4) * r) * uu - S.expand(Hh ** 2).coeff(w, 1))
bc = S.expand((1 - S.Rational(3, 4) * r) * vv - S.expand(Hh ** 3).coeff(w, 1))
Ee = -(144 * r ** 5 - 115 * r ** 4 - 432 * r ** 3 + 276 * r ** 2 + 216 * r - 117) / 4
DD = -S.Rational(3, 32) * (960 * r ** 9 - 860 * r ** 8 - 5760 * r ** 7 + 4704 * r ** 6 + 13824 * r ** 5
                           - 9996 * r ** 4 - 15552 * r ** 3 + 9504 * r ** 2 + 5169 * r - 3108)


def lift1(q):
    return q * w + q.subs(r, 0) * r * w ** 2


def lift2(q):
    return q * w ** 2 + (q.subs(r, 0) * r + S.diff(q, r).subs(r, 0) * r ** 2) * w ** 3


Fnk = S.expand(Hh ** 2 + lift1(ac) + lift2(Ee))
Gnk = S.expand(Hh ** 3 + r ** 3 + lift1(bc) + lift2(DD))
Jnk = jac(Fnk, Gnk, r, w)
report(S.expand(Jnk.coeff(w, 11) - 486 * r ** 4) == 0 and Jnk.coeff(w, 1) == 108,
       'near-Keller (32,48): J_11 = 486 r^4 != 0, fails the high rows before any residual row')
tau = S.Symbol('tau')
relation = 6 * tau ** 2 - 5 * tau + 324
Cc = 20 * r ** 4 - 54 * r ** 2 + 30 + tau * uu
D2 = 9 * (r ** 2 - 1) * (6 * r ** 2 - 11) * h + tau * vv
A3 = (30 - 36 * tau) * r + 36 * r ** 2
B3 = (297 - 162 * tau) * r + (162 + 3 * tau) * r ** 2
Fx = S.expand(f8 + uu * w + Cc * w ** 2 + A3 * w ** 3)
Gx = S.expand(g12 + vv * w + D2 * w ** 2 + B3 * w ** 3)
Jx = jac(Fx, Gx, r, w)
report(S.degree(Fx, w) == 3 and S.expand(Jx.coeff(w, 5) - 54 * r ** 2 * relation) == 0
       and S.expand(Jx.coeff(w, 2).subs(r, 0) - 36 * (9 * tau - 5)) == 0 and S.gcd(relation, 9 * tau - 5) == 1,
       'extreme-row control: deg_w F = 3 != 6, row-2 defect 36(9 tau - 5) at both roots')
# Jacobian-zero composition in the collapsed chart, m = 3: F = A^3 + b, G = A^4 + (4/3) b A
b0 = S.Symbol('b0')
A = r * (-v ** 3) + (-v ** 2 + 2 * v + 3)
Fz = S.expand(A ** 3 + b0)
Gz = S.expand(A ** 4 + S.Rational(4, 3) * b0 * A)
report(jac(Fz, Gz, r, v) == 0, 'Jacobian-zero composition: J = 0, kappa = 0 (outside the hypothesis)')
T0z = S.cancel(Fz.coeff(r, 2) / (3 * (-v ** 3) ** 2))
Dz = {j: S.expand(S.cancel(S.expand(Fz.subs(r, (s - T0z) / (-v ** 3))).coeff(s, j))) for j in range(2)}
report(all(ordp(Dz[j]) is None or ordp(Dz[j]) <= 0 for j in range(2)),
       'Jacobian-zero composition: every D_j regular, so lambda > 0 is not forced (it needs kappa != 0)')
P = X + Y ** 3
Q = Y + P ** 2
report(jac(P, Q, X, Y) == 1 and S.Poly(P, X, Y).total_degree() == 3 and S.Poly(Q, X, Y).total_degree() == 6
       and S.LT(S.Poly(Q, X, Y).as_expr(), X, Y, order='grevlex') == Y ** 6,
       'automorphism P = x + y^3, Q = y + P^2: J = 1, top forms pure powers of y, not the chart top forms')

print(f'{"PASS" if FAILS == 0 else "FAIL"}: {COUNT} checks, {FAILS} failures.')
print('Scope: leading-order valuation lemma, case split and residual enumeration under r-collapse; '
      'no claim on r-collapse, on the residual set, or on JC2.')
