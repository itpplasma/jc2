#!/usr/bin/env python3
"""Independent oracle, part 7 (fast): the upstream W(0)!=0 scalar input of
chart-system-m3-reduction.md P11, used by note 2 section 1.

Method: build A,B,C from the FULL 57-parameter literal form with random exact
rational parameters; for many exact rational values of r compute the tail T of
S = F^(4/3) + lambda2 F^(2/3) in w at infinity and N_i = [w^(6-i)] A^2 T by
exact rational Laurent arithmetic; Lagrange-interpolate N_i(r) (verified on
extra points) and read off N_i(0).  Then test
    N_1(0) = const * E,  E = 18UZ+18VW+2W^3+18aWZ+27 lambda2 Z
    81(3 N_7(0) + N_4(0) W) = W(W^2(4U+2aW+3 lambda2)-18Z^2) + (2U+4aW) E
with W,U,Z,V the r=0 values of the digit polynomials.
"""
import sys, random, sympy as sp
sys.path.insert(0, '/home/ert/data/jc2-scratch/opus-review-m3')
from laurent import smul, sadd, sscale, frac_power

CNT = 0
def ck(c, n):
    global CNT
    if not c: raise AssertionError("FAIL: " + n)
    CNT += 1
def pr(*a):
    print(*a); sys.stdout.flush()

w = sp.Symbol('w')

def params(seed):
    rnd = random.Random(seed)
    R = lambda: sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 5))
    P = dict(a=R(), b=R(), d=R(), e=R(), f=R(), g=R(), h=R(), lam=R())
    P['W'] = [R() for _ in range(5)]
    P['Y'] = [R() for _ in range(6)]
    P['U'] = [R() for _ in range(8)]
    P['Z'] = [R() for _ in range(9)]
    P['X'] = [R() for _ in range(10)]
    P['V'] = [R() for _ in range(12)]
    return P

def ABC(P, rv, literal=True):
    ev = lambda c: sum(q*rv**i for i, q in enumerate(c))
    a = P['a']
    if literal:
        A2 = 3*rv**2 + a*rv - 1
        A1 = -3*rv**3 + P['b']*rv**2 + P['d']*rv + a
        A0 = rv**4 + P['e']*rv**3 + P['f']*rv**2 + P['g']*rv + P['h']
    else:
        A2 = a*rv - 1
        A1 = P['b']*rv**2 + P['d']*rv + a
        A0 = P['e']*rv**3 + P['f']*rv**2 + P['g']*rv + P['h']
    Wv, Yv, Uv = ev(P['W']), ev(P['Y']), ev(P['U'])
    Zv, Xv, Vv = ev(P['Z']), ev(P['X']), ev(P['V'])
    A = {3: -rv, 2: A2, 1: A1, 0: A0}
    B = {2: rv*Wv, 1: rv*Yv - A2*Wv, 0: Uv}
    C = {2: rv*Zv, 1: rv*Xv - A2*Zv, 0: Vv}
    return ({k: v for k, v in A.items() if v != 0},
            {k: v for k, v in B.items() if v != 0},
            {k: v for k, v in C.items() if v != 0})

def Ns(P, rv, literal=True, LO=-9):
    A, B, C = ABC(P, rv, literal)
    A2s = smul(A, A, LO); A3s = smul(A2s, A, LO); A4s = smul(A3s, A, LO)
    top = 3; lc = A[3]
    norm = {k: v/lc for k, v in A.items()}
    inv2 = {k: v*lc**-2 for k, v in frac_power(norm, top, -2, LO - 16).items()}
    inv3 = {k: v*lc**-3 for k, v in frac_power(norm, top, -3, LO - 16).items()}
    u = sadd(smul(B, inv2, LO - 15), smul(C, inv3, LO - 15))
    assert max(u) <= -4
    o43 = {0: sp.S.One}; o23 = {0: sp.S.One}; up = {0: sp.S.One}
    for k in range(1, 7):
        up = smul(up, u, LO - 15)
        if not up: break
        o43 = sadd(o43, sscale(up, sp.binomial(sp.Rational(4, 3), k)))
        o23 = sadd(o23, sscale(up, sp.binomial(sp.Rational(2, 3), k)))
    S = sadd(smul(A4s, o43, LO), sscale(smul(A2s, o23, LO), P['lam']))
    T = {k: v for k, v in S.items() if k < 0}
    A2T = smul(A2s, T, -3)
    return {i: A2T.get(6 - i, sp.S.Zero) for i in range(1, 9)}

rsym = sp.Symbol('r')

def Nzero(P, literal):
    """N_1(0), N_4(0), N_7(0) with r symbolic and all parameters numeric."""
    N = Ns(P, rsym, literal)
    out = {}
    for i in (1, 4, 7):
        e = sp.cancel(sp.together(N[i]))
        num, den = sp.fraction(e)
        dp = sp.Poly(den, rsym)
        assert dp.degree() == 0, ("N_i not polynomial in r", i, den)
        out[i] = sp.expand(num/dp.LC()).subs(rsym, 0)
    return out

for literal in (True, False):
    chart = 'literal' if literal else 'sheared'
    ratios = []
    for seed in (11, 12, 13, 14, 15):
        P = params(seed)
        W, U, Z, V, a, lam = (P['W'][0], P['U'][0], P['Z'][0], P['V'][0],
                              P['a'], P['lam'])
        N = Nzero(P, literal)
        N1, N4, N7 = N[1], N[4], N[7]
        E = 18*U*Z + 18*V*W + 2*W**3 + 18*a*W*Z + 27*lam*Z
        ck(E != 0, f"{chart} seed {seed}: the random E is nonzero")
        # N_1 = r^2 t_1 vanishes at r=0 for EVERY parameter choice; the content
        # of N_1 = 0 sits in [r^2] N_1 = t_1(0) = -(2/81) E (see part 7b).
        ck(N1 == 0, f"{chart} seed {seed}: N_1(0) = 0 identically "
                    f"(so 'E=0 at r=0' is a misstatement; see part 7b)")
        ratios.append(sp.Rational(N1/E))
        lhs = 81*(3*N7 + N4*W)
        rhs = W*(W**2*(4*U + 2*a*W + 3*lam) - 18*Z**2) + (2*U + 4*a*W)*E
        ck(sp.Rational(lhs - rhs) == 0,
           f"{chart} seed {seed}: P11 identity holds  [lhs-rhs={lhs-rhs}]")
        pr(f"   {chart} seed {seed}: N_1(0) = 0 (identically); "
           f"P11 scalar identity OK")
    ck(set(ratios) == {sp.Integer(0)},
       f"{chart}: N_1(0) = 0 for every seed ({set(ratios)})")

# consequence
WS, US, ZS, VS, aS, lamS = sp.symbols('W U Z V a lam')
E = 18*US*ZS + 18*VS*WS + 2*WS**3 + 18*aS*WS*ZS + 27*lamS*ZS
rhs = WS*(WS**2*(4*US + 2*aS*WS + 3*lamS) - 18*ZS**2) + (2*US + 4*aS*WS)*E
onE = sp.expand(rhs.subs(VS, sp.solve(E, VS)[0]))
quo, rem = sp.div(sp.Poly(onE, WS), sp.Poly(WS, WS))
ck(rem.is_zero, "on E=0 the right side is divisible by W: 81 kappa = W*[...]")
pr("   => kappa != 0 forces W(0) != 0  (the n=4-only scalar input)")
pr(f"PART 7 CHECKS: {CNT}")
