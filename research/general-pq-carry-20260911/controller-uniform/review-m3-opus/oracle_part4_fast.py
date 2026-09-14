#!/usr/bin/env python3
"""Independent oracle, part 4 (fast): note 1 all-m moment coordinates, the
triple root, and note 2 section 4 (completion, (7), no-gap lemma, pole cases)."""
import sys, sympy as sp
from math import gcd
sys.path.insert(0, '/home/ert/data/jc2-scratch/opus-review-m3')
from laurent import smul, sadd, sscale, frac_power

CNT = 0
def ck(c, n):
    global CNT
    if not c: raise AssertionError("FAIL: " + n)
    CNT += 1
def eq(x, y, n):
    global CNT
    d = sp.expand(x - y)
    if d != 0: d = sp.cancel(sp.together(d))
    if d != 0: raise AssertionError(("FAIL", n, d))
    CNT += 1
def pr(*a):
    print(*a); sys.stdout.flush()

s, w, v, r = sp.symbols('s w v r')

# ------------------------------------------------- note 1 (1): product rule
Ff = sp.Function('F')(s, w); Gf = sp.Function('G')(s, w); q = sp.Symbol('q')
lhs = sp.diff(Gf*sp.diff(Ff, s)*Ff**q, w) - sp.diff(Gf*sp.diff(Ff, w)*Ff**q, s)
rhs = Ff**q*(sp.diff(Ff, s)*sp.diff(Gf, w) - sp.diff(Ff, w)*sp.diff(Gf, s))
eq(sp.expand(lhs - rhs), 0, "(1) d_w(G F_s F^q) - d_s(G F_w F^q) = F^q J(F,G)")
pr("note 1 (1): product-rule identity OK")

# ----------------------------- note 1 (3): unit-diagonal pairing, all m=2..12
pr("note 1 (3): pairing matrix Res_s(F^(-j/m) s^k)")
for m in range(2, 13):
    D = sp.symbols(f'D0:{max(m-1,1)}')
    Fser = {m: sp.S.One}
    for i in range(m - 1):
        Fser[i] = D[i]
    lo = -(m + 4)
    Mat = sp.zeros(m - 1, m - 1)
    for j in range(1, m):
        co = frac_power(Fser, m, sp.Rational(-j, m), lo)
        for k in range(0, m - 1):
            Mat[j - 1, k] = co.get(-1 - k, sp.S.Zero)
    for j in range(1, m):
        eq(Mat[j - 1, j - 1], 1, f"m={m}: diagonal (j={j}) = 1")
        for k in range(0, j - 1):
            eq(Mat[j - 1, k], 0, f"m={m}: entry (j={j},k={k}) = 0")
    eq(sp.expand(sp.det(Mat)), 1, f"m={m}: pairing determinant 1")
    # (4): the a*s+b right side
    aa, bb = sp.symbols('a_ b_')
    for j in range(1, m):
        co = frac_power(Fser, m, sp.Rational(-j, m), lo)
        val = sp.expand(aa*co.get(-2, sp.S.Zero) + bb*co.get(-1, sp.S.Zero))
        want = bb if j == 1 else (aa if j == 2 else sp.S.Zero)
        eq(val, want, f"m={m}: Res_s(F^(-{j}/m)(as+b)) = {want}")
pr("   verified for m=2..12: unit lower-triangular pairing, det 1, and (4)")

# ------------------------- note 1 (5): triangularity of I_j in the self-tail
pr("note 1 (5): I_j = -m t_(m-j) + poly(D_i, t_1..t_(m-j-1))")
for m in range(3, 10):
    D = sp.symbols(f'D0:{m-1}')
    Fser = {m: sp.S.One}
    for i in range(m - 1):
        Fser[i] = D[i]
    ts = sp.symbols(f't1:{m+4}')
    Tser = {-l: ts[l - 1] for l in range(1, m + 4)}
    Fsser = {m - 1: sp.Integer(m)}
    for i in range(1, m - 1):
        Fsser[i - 1] = sp.expand(i*D[i])
    for j in range(1, m):
        Fq = frac_power(Fser, m, sp.Rational(-j, m), -(m + 6))
        X = smul(Fsser, Fq, -(m + 4))
        prodc = smul(Tser, X, -2).get(-1, sp.S.Zero)
        Ij = sp.expand(-prodc)
        eq(sp.diff(Ij, ts[m - j - 1]), -m, f"m={m},j={j}: [t_{m-j}]I_j = -m")
        for l in range(m - j + 1, m + 4):
            eq(sp.diff(Ij, ts[l - 1]), 0, f"m={m},j={j}: I_j free of t_{l}")
        # and the remaining dependence is only on t_1..t_(m-j-1) and the D_i
        rest = sp.expand(Ij + m*ts[m - j - 1])
        for l in range(m - j, m + 4):
            eq(sp.diff(rest, ts[l - 1]), 0, f"m={m},j={j}: remainder free of t_{l}")
pr("   verified for m=3..9 with symbolic D_i and t_l")

# --------------------------- note 1 (5): Res_s(S F_s F^(-j/m)) = 0 for j<m
pr("note 1 (5): Res_s(S F_s F^(-j/m)) = 0 for every mode k>=0 and j<m")
for m in range(3, 8):
    D = sp.symbols(f'D0:{m-1}')
    Fser = {m: sp.S.One}
    for i in range(m - 1):
        Fser[i] = D[i]
    Fsser = {m - 1: sp.Integer(m)}
    for i in range(1, m - 1):
        Fsser[i - 1] = sp.expand(i*D[i])
    for k in range(0, 3*m + 2):
        for j in range(1, m):
            Fq = frac_power(Fser, m, sp.Rational(k - j, m), -(m + 2))
            val = smul(Fsser, Fq, -2).get(-1, sp.S.Zero)
            eq(sp.expand(val), 0, f"m={m},k={k},j={j}: Res_s(F_s F^((k-j)/m)) = 0")
pr("   verified: every such residue vanishes (no k=j-m exception since k>=0)")

# ----------------------------- note 1 (6): r-adic moments and the triple root
pr("note 1 (6): r-adic moments")
Msym = sp.Function('M')(w); T0f = sp.Function('T0')(w)
for m in range(2, 9):
    lo_rows = sp.symbols(f'q0:{m-1}')
    Fr = {m: Msym**m, m - 1: m*Msym**(m-1)*T0f}
    for i in range(m - 1):
        Fr[i] = lo_rows[i]
    # normalise the leading coefficient to 1 for frac_power
    scale = Msym**m
    Frn = {k: sp.cancel(c/scale) for k, c in Fr.items()}
    for j in (1, 2):
        co = frac_power(Frn, m, sp.Rational(-j, m), -(m + 2))
        co = {k: sp.cancel(c*Msym**(-j)) for k, c in co.items()}
        c1 = sp.cancel(co.get(-1, sp.S.Zero)); c2 = sp.cancel(co.get(-2, sp.S.Zero))
        if j == 1:
            eq(c1, 1/Msym, f"m={m}: [r^-1]F^(-1/m) = 1/M")
            eq(c2, -T0f/Msym**2, f"m={m}: [r^-2]F^(-1/m) = -T0/M^2")
        else:
            eq(c1, 0, f"m={m}: [r^-1]F^(-2/m) = 0")
            eq(c2, 1/Msym**2, f"m={m}: [r^-2]F^(-2/m) = 1/M^2")
pr("   (6) A_1' = b/M - a T0/M^2 and A_2' = a/M^2 verified for m=2..8")
al, be, ga, c_ = sp.symbols('alpha beta gamma c')
for M in (c_*(w - al)*(w - be)*(w - ga), c_*(w - al)**2*(w - be)):
    root = be
    res = sp.cancel(sp.residue(1/sp.expand(M)**2, w, root))
    want = -sp.diff(M, w, 2).subs(w, root)/sp.diff(M, w).subs(w, root)**3
    eq(sp.cancel(res - want), 0, "residue of 1/M^2 at a simple root = -M''/(M')^3")
eq(sp.expand(sp.diff(c_*(w - al)**2*(w - be), w, 2).subs(w, be) - 4*c_*(be - al)),
   0, "double+simple: M''(beta) = 4c(beta-alpha)")
ck(sp.degree(sp.expand(sp.diff(c_*(w-al)*(w-be)*(w-ga), w, 2)), w) == 1,
   "M'' is linear: cannot vanish at three distinct roots")
eq(sp.cancel(sp.diff(-1/(5*c_**2*(w - al)**5), w) - 1/(c_*(w - al)**3)**2), 0,
   "triple root: rational primitive of 1/M^2 exists")
pr("   triple-root forcing verified")

# ---------------------------------------- note 2 section 4: completion and (7)
pr("note 2 section 4: completion and (7)")
F2, F1, F0, Mv, sS, kap = sp.symbols('F2 F1 F0 Mv sS kappa')
Tv = F2/(3*Mv**2); Rv = F1/Mv
Fexp = sp.expand(Mv**3*((sS - Tv)/Mv)**3 + F2*((sS - Tv)/Mv)**2
                 + F1*((sS - Tv)/Mv) + F0)
bq = sp.expand(Rv - 3*Tv**2); cq = sp.expand(F0 - Tv*Rv + 2*Tv**3)
eq(sp.expand(Fexp - (sS**3 + bq*sS + cq)), 0, "F = s^3+(R-3T^2)s+(F0-TR+2T^3)")
eq(sp.expand(F0 - (cq + Tv*bq + Tv**3)), 0, "F_0 = c + Tb + T^3")
Jsw = -kap*sS/Mv**2 - kap*(w/Mv - Tv/Mv**2)
eq(sp.expand(sp.expand(Mv*Jsw).subs(sS, Mv*r + Tv) + kap*(r + w)), 0,
   "M*J_{s,w} = -kappa(r+w)")
Tsym, H_, t_ = sp.symbols('Tsym H t')
eq(sp.cancel((-kap/(-v**3)**2)/(-3)), kap/(3*v**6), "(7) tau_1' = kappa/(3v^6)")
eq(sp.cancel(kap*(Tsym/(-v**3)**2 - (v + al)/(-v**3))/(-3)),
   sp.cancel(-(kap/3)*(Tsym/v**6 + (v + al)/v**3)), "(7) tau_2'")
eq(sp.cancel(sp.diff(-kap/(15*v**5), v) - kap/(3*v**6)), 0,
   "tau_1 = a_1 - kappa/(15v^5): pole order exactly five")

# ---------------------------------------------- finite no-gap lemma (all-m)
pr("note 2 section 4: finite no-gap lemma")
x = sp.Symbol('x')
tested = 0
for dd in (2, 3, 4, 5, 6, 7):
    for n in range(dd + 1, dd + 12):
        if gcd(dd, n) != 1: continue
        fpoly = x**dd + x + 1
        Fser = {dd: sp.S.One, 1: sp.S.One, 0: sp.S.One}
        ser = frac_power(Fser, dd, sp.Rational(n, dd), -(dd + 2))
        p = sum(ser.get(j, 0)*x**j for j in range(0, n + 1))
        taus = {l: ser.get(-l, sp.S.Zero) for l in range(1, dd + 2)}
        ell = min(l for l in taus if taus[l] != 0)
        Wp = sp.Poly(sp.expand(dd*fpoly*sp.diff(p, x) - n*sp.diff(fpoly, x)*p), x)
        eq(Wp.degree(), dd - ell - 1, f"no-gap d={dd},n={n}: deg W = d-ell-1")
        eq(Wp.LC(), dd*(n + ell)*taus[ell], f"no-gap d={dd},n={n}: LC(W)")
        tested += 1
pr(f"   Wronskian structure verified on {tested} (d,n) pairs (d up to 7)")
b2, c3 = sp.symbols('b2 c3')
for n in range(4, 40):
    if gcd(3, n) != 1: continue
    Fser = {3: sp.S.One, 1: b2, 0: c3}
    ser = frac_power(Fser, 3, sp.Rational(n, 3), -3)
    t1 = sp.expand(ser.get(-1, sp.S.Zero)); t2 = sp.expand(ser.get(-2, sp.S.Zero))
    sols = sp.solve([t1, t2], [b2, c3], dict=True)
    ck(len(sols) >= 1 and all(sp.simplify(S.get(b2, b2)) == 0
                              and sp.simplify(S.get(c3, c3)) == 0 for S in sols),
       f"no-gap n={n}: tau_1=tau_2=0 forces b2=c3=0 (got {sols})")
pr("   depressed-cubic conclusion verified for every n<40 coprime to 3")
sig, tt = sp.symbols('sigma t')
eq(sp.expand((sig - tt)**2*(sig + 2*tt)), sp.expand(sig**3 - 3*tt**2*sig + 2*tt**3),
   "k>=2 local cubic = (sigma-t)^2(sigma+2t)")
# and the leading tail coefficients of that cubic's n/3 power are t^(n+i)*g
for n in (4, 5, 7, 8, 10, 11):
    Fser = {3: sp.S.One, 1: -3*tt**2, 0: 2*tt**3}
    ser = frac_power(Fser, 3, sp.Rational(n, 3), -3)
    t1 = sp.expand(ser.get(-1, sp.S.Zero)); t2 = sp.expand(ser.get(-2, sp.S.Zero))
    ck(t1 != 0 or t2 != 0,
       f"k>=2 case n={n}: not both leading tail coefficients vanish for t!=0")
    pr(f"   n={n}: (sigma-t)^2(sigma+2t) tails  tau1={sp.factor(t1)}  tau2={sp.factor(t2)}")

# ------------------------------------------ uniform pole-order arithmetic
pr("note 2 section 4: pole-order arithmetic")
bad = []
for n in range(4, 6000):
    if gcd(3, n) != 1: continue
    for k in range(2, 8):
        if not (k*(n + 1) > 5 and k*(n + 2) > k + 5): bad.append(('k', n, k))
    for l in (1, 2, 3):
        if n % 2:
            if l*(n + 1) == 10: bad.append(('odd-eq5', n, l))
        else:
            if not (l*n//2 < 5 or l*(n + 2)//2 > 5): bad.append(('even', n, l))
    if n % 2:
        if not 3*(n + 1)//2 > 5: bad.append(('R3odd', n))
    else:
        if not 3*(n + 2)//2 > 6: bad.append(('R3even', n))
    if n >= 5 and not (n + 1 > 5 and n + 2 > 6): bad.append(('final', n))
ck(not bad, f"pole-order arithmetic for all 4<=n<6000 coprime to 3: {bad[:4]}")
ck(4 + 1 == 5 and 4 + 2 == 6, "n=4: the two orders TIE with the bounds -> endgame")
for N in range(4, 80):
    cand = [(a, bb) for a in range(0, N//2 + 1) for bb in range(0, N//3 + 1)
            if 2*a + 3*bb == N]
    for wfun, label in (((lambda a, bb: a + bb), 'a+b'),
                        ((lambda a, bb: 3*a + 4*bb), '3a+4b'),
                        ((lambda a, bb: 2*a + 3*bb), '2a+3b')):
        mx = max(wfun(a, bb) for a, bb in cand)
        arg = [(a, bb) for a, bb in cand if wfun(a, bb) == mx]
        if N % 2 == 0 and label != '2a+3b':
            ck(arg == [(N//2, 0)], f"N={N}: unique max of {label} is the pure-b term")
        elif N % 2 and label == 'a+b':
            ck(arg == [((N - 3)//2, 1)], f"N={N} odd: unique max of a+b")
pr("   pure-b uniqueness verified up to tail index 80")
pr(f"PART 4 CHECKS: {CNT}")
