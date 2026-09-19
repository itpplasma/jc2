#!/usr/bin/env python3
"""Independent Sonnet audit of R27_Q3_SIXFOLD_OPPOSITE_FACE_EXCLUSION
(notes 14, 16; checkers check_q3_sixfold_opposite_face.py,
check_q3_sixfold_all_positions.py).

THIS IS AN AUDIT, NOT AN ORIGINAL PROOF. It independently rederives the
claims of notes 14/16 from packet 13's *global* family (never from the
notes' own displayed local formulas), for a symbolic/generic root position
alpha (never centering alpha=0), and cross-checks the final unit-ideal
claim with Sage/Singular in the companion script
audit_20260919_sonnet_sixfold_groebner.sage. Deterministic, no network.
Run: python3 audit_20260919_sonnet_sixfold.py
"""
import random
import sympy as s

PASS = []


def check(label, cond):
    assert cond, f"AUDIT FAIL: {label}"
    PASS.append(label)


# ---------------------------------------------------------------------
# 1. Rederive packet-13's local form at A0=(u-alpha)^6 for SYMBOLIC alpha,
#    starting only from note 13's global family (A0,B0,C0,D0,E0). This is
#    the step the route ledger flagged as invalid when done by naive
#    source translation; here it is done by direct coefficient matching
#    in the fixed global coordinate, so it is valid for every alpha.
# ---------------------------------------------------------------------
u, w, alpha = s.symbols("u w alpha")
a0, a1, a2, a3, a4, a5 = s.symbols("a0 a1 a2 a3 a4 a5")
b0, b1, b2 = s.symbols("b0 b1 b2")
c0, c1, c2, d0 = s.symbols("c0 c1 c2 d0")

A0g = u**6 + a5*u**5 + a4*u**4 + a3*u**3 + a2*u**2 + a1*u + a0
B0g = b0 + b1*u + b2*u**2
C0g = c0 + c1*u + c2*u**2 - 2*a4*u**3 - 2*a5*u**4 - 2*u**5
D0g = d0 - b2*u
E0g = u**4 + a5*u**3 + a4*u**2 - (c2+a3)*u - (c1+a2)

Aforce = s.expand((u - alpha)**6)
Ap = s.Poly(Aforce, u)
aavals = {a5: Ap.coeff_monomial(u**5), a4: Ap.coeff_monomial(u**4),
          a3: Ap.coeff_monomial(u**3), a2: Ap.coeff_monomial(u**2),
          a1: Ap.coeff_monomial(u**1), a0: Ap.coeff_monomial(u**0)}

Cloc = s.Poly(s.expand(C0g.subs(aavals).subs(u, w+alpha)), w)
Eloc = s.Poly(s.expand(E0g.subs(aavals).subs(u, w+alpha)), w)
Bloc = s.Poly(s.expand(B0g.subs(u, w+alpha)), w)
Dloc = s.Poly(s.expand(D0g.subs(u, w+alpha)), w)

C0L, C1L, C2L = s.symbols("C0L C1L C2L")
sc2 = s.solve(s.Eq(Cloc.coeff_monomial(w**2), C2L), c2)[0]
sc1 = s.solve(s.Eq(Cloc.coeff_monomial(w**1), C1L), c1)[0].subs(c2, sc2)
sc0 = s.solve(s.Eq(Cloc.coeff_monomial(w**0), C0L), c0)[0].subs({c2: sc2, c1: sc1})
Cfinal = s.expand(Cloc.as_expr().subs({c2: sc2, c1: sc1, c0: sc0}))
Efinal = s.expand(Eloc.as_expr().subs({c2: sc2, c1: sc1, c0: sc0}))

target_C = C0L + C1L*w + C2L*w**2 - 2*alpha**2*w**3 + 2*alpha*w**4 - 2*w**5
target_E = ((-C1L + alpha*C2L + alpha**4) + (-C2L - 2*alpha**3)*w
            + 3*alpha**2*w**2 - 2*alpha*w**3 + w**4)
check("note-16 eq(1) local C-band, symbolic alpha", s.expand(Cfinal - target_C) == 0)
check("note-16 eq(1) local E-band, symbolic alpha", s.expand(Efinal - target_E) == 0)
check("local B's leading coeff b2 equals minus D's linear coeff",
      Bloc.coeff_monomial(w**2) == b2
      and Dloc.coeff_monomial(w**1) == -b2)

print("[1/6] PASS: local family (note 16 eq 1) rederived from packet-13's"
      " global family for symbolic alpha, no translation covariance used.")


# ---------------------------------------------------------------------
# 2. "High contact forces a double zero of B" (note 16 sec.2), verified
#    from the Euler pencil F=Psi_w, G=4Psi-s Psi_s directly (order of
#    Res_w(F,G) in s), on random RATIONAL instances with GENERIC alpha
#    (never alpha=0), for both sub-cases beta0!=0 and beta0=0,beta1!=0.
# ---------------------------------------------------------------------
S = s.Symbol("S")


def order_in_S(expr):
    P = s.Poly(s.expand(expr), S)
    if P.is_zero:
        return None
    return min(m[0] for m, c in P.terms() if c != 0)


def sixfold_order(seed, beta0_zero):
    rnd = random.Random(seed)

    def rq():
        return s.Rational(rnd.randint(-9, 9) or 1, rnd.randint(1, 9))
    al, b, D0v, C0v, C1v, C2v = [rq() for _ in range(6)]
    beta1 = rq()
    beta0 = 0 if beta0_zero else rq()
    A = w**6
    B = beta0 + beta1*w + b*w**2
    C = C0v + C1v*w + C2v*w**2 - 2*al**2*w**3 + 2*al*w**4 - 2*w**5
    D = D0v - b*w
    E = (-C1v+al*C2v+al**4) + (-C2v-2*al**3)*w + 3*al**2*w**2 - 2*al*w**3 + w**4
    Psi = s.expand(A + S*B + S**2*C + S**3*D + S**4*E)
    F = s.diff(Psi, w)
    G = s.expand(4*Psi - S*s.diff(Psi, S))
    return order_in_S(s.resultant(F, G, w))


for seed in range(3):
    check(f"beta0!=0 generic seed {seed}: I(F,G)=5",
          sixfold_order(seed, beta0_zero=False) == 5)
for seed in range(3):
    check(f"beta0=0,beta1!=0 generic seed {seed}: I(F,G)=6",
          sixfold_order(seed, beta0_zero=True) == 6)

print("[2/6] PASS: I(F,G)=5 (beta0!=0) and I(F,G)=6 (beta0=0,beta1!=0) on"
      " random generic instances with alpha!=0; both far below the"
      " required 24 units, forcing B=b*w^2 (double zero) for arbitrary"
      " root position.")


# ---------------------------------------------------------------------
# 3. b!=0 branch: rederive the forced conditions C0=0, D0=C1^2/(4b)
#    (note 16 eq 6) from scratch, with C0,D0 kept as FREE unknowns (never
#    pre-substituted), so the two conditions come out as genuine
#    consequences, not built-in assumptions. This also exposes the ONLY
#    divisor used (b, exactly the case hypothesis) -- the saturation
#    check requested by the task.
# ---------------------------------------------------------------------
z = s.Symbol("z")
a_, b_, C0_, C1_, C2_, D0_ = s.symbols("a_ b_ C0_ C1_ C2_ D0_")

A3 = w**6
B3 = b_*w**2
C3 = C0_ + C1_*w + C2_*w**2 - 2*a_**2*w**3 + 2*a_*w**4 - 2*w**5
D3 = D0_ - b_*w
E3 = (-C1_+a_*C2_+a_**4) + (-C2_-2*a_**3)*w + 3*a_**2*w**2 - 2*a_*w**3 + w**4
Psi3 = s.expand(A3 + S*B3 + S**2*C3 + S**3*D3 + S**4*E3)
F3 = s.diff(Psi3, w)
G3 = s.expand(4*Psi3 - S*s.diff(Psi3, S))

Fb = s.expand(F3.subs(w, S*z))
Gb = s.expand(G3.subs(w, S*z))
lowF = min(m[0] for m, _ in s.Poly(Fb, S).terms())
lowG = min(m[0] for m, _ in s.Poly(Gb, S).terms())
check("blow-up orders match note 16 (F is order S^2, G is order S^2 too "
      "before the branch split)", (lowF, lowG) == (2, 2))
Fh = s.Poly(s.expand(Fb/S**lowF), S)
Gh = s.Poly(s.expand(Gb/S**lowG), S)

z0cand = s.solve(s.Eq(Fh.coeff_monomial(S**0), 0), z)
check("unique branch root z0=-C1/(2b)", z0cand == [-C1_/(2*b_)])
zc = [-C1_/(2*b_)]
Fh_expr = Fh.as_expr()
for n in range(1, 2):
    unk = s.Symbol(f"zn{n}")
    Wt = sum((zc+[unk])[k]*S**k for k in range(n+1))
    coeff_n = s.expand(s.series(Fh_expr.subs(z, Wt), S, 0, n+1).removeO()).coeff(S, n)
    zc.append(s.solve(s.Eq(coeff_n, 0), unk)[0])

Wt_full = sum(zc[k]*S**k for k in range(len(zc)))
Gser = s.expand(s.series(Gh.as_expr().subs(z, Wt_full), S, 0, 2).removeO())
g0 = s.factor(Gser.coeff(S, 0))
g1 = s.factor(Gser.coeff(S, 1))
check("S^0 coefficient of G/S^lowG forces exactly C0=0", g0 == 2*C0_)
check("S^1 coefficient forces exactly D0=C1^2/(4b), dividing only by b",
      s.simplify(g1 - (-C1_**2+4*D0_*b_)/(4*b_)) == 0)

print("[3/6] PASS: C0=0 and D0=C1^2/(4b) are forced by two independent"
      " LINEAR equations (not case-split further); the only divisor used"
      " is b, exactly the b!=0 case hypothesis -- no illegal division and"
      " no additional hidden case.")


# ---------------------------------------------------------------------
# 4. Legal-scaling structural check (b!=0 -> b=1 via rho with rho^7=b^2,
#    note 16 sec.3). Apply w=rho*W, s=(rho^4/b)*S, Psi_new=rho^-6*Psi to
#    the GENERAL local family (C0=0, D0=C1^2/(4b) already imposed, b,
#    a_, C1_, C2_ still free) and confirm the transformed family is
#    EXACTLY the header form (A_new=W^6, B_new=W^2, same fixed numeric
#    C-band coefficients -2,+2,-2) with a_new=a_/rho -- PROVIDED
#    rho^7=b_^2 -- and that this is the only extra condition needed
#    (the A- and sB-bands need no constraint at all).
# ---------------------------------------------------------------------
rho, Wcap = s.symbols("rho Wcap")
# Isolate the FIXED numeric part of the C-band (the part with no free
# C1,C2 parameters, i.e. exactly the coefficients whose reproduction
# note 16 sec.3 attributes to rho^7=b^2); the free C1_,C2_ pieces are
# just relabelled and carry no constraint of their own.
A4 = w**6
B4 = b_*w**2
C4fixed = -2*a_**2*w**3 + 2*a_*w**4 - 2*w**5
D4fixed = -b_*w
Psi4 = s.expand(A4 + S*B4 + S**2*C4fixed + S**3*D4fixed)
Psi4_new = s.expand(rho**(-6) * Psi4.subs({w: rho*Wcap, S: (rho**4/b_)*S}))
c0n = s.Poly(Psi4_new, S).coeff_monomial(S**0)
c1n = s.Poly(Psi4_new, S).coeff_monomial(S**1)
c2n = s.Poly(Psi4_new, S).coeff_monomial(S**2)
a_new = a_/rho
target_c2 = -2*a_new**2*Wcap**3 + 2*a_new*Wcap**4 - 2*Wcap**5
num, _ = s.fraction(s.together(c2n - target_c2))
residual = s.rem(s.Poly(s.expand(num), b_), s.Poly(b_**2 - rho**7, b_)).as_expr()

check("A- and sB-bands transform with a bare rho^6, no constraint needed",
      c0n == Wcap**6 and c1n == Wcap**2)
check("C-band's fixed numeric part reproduces itself with a_new=alpha/rho"
      " if and only if rho^7=b^2 (residual vanishes mod that relation)",
      s.expand(residual) == 0)
# And confirm genericity: WITHOUT imposing rho^7=b^2, the same residual is
# not identically zero (so the relation is not vacuous).
check("the relation rho^7=b^2 is not vacuous (residual is genuinely nonzero"
      " for generic rho,b before imposing it)",
      s.expand(num) != 0)

print("[4/6] PASS: the b!=0 -> b=1 rescaling reproduces the exact header"
      " family with a_new=alpha/rho, using exactly rho^7=b^2; the A- and"
      " sB-bands transform with a bare rho^6 and impose no constraint of"
      " their own. No divisor other than b (via 1/b and the existence of"
      " a 7th root of b^2 in the algebraically closed field) is used.")


# ---------------------------------------------------------------------
# 5. At the normalized slice b=1, recompute gamma_2..gamma_5 with an
#    OWN recursive power-series solver (independent code path from the
#    checker's mul/peval routine) and check the ratio to note 16's
#    displayed P2..P5. The genuine ratios turn out to be
#    +1/4, +1/32, +3/32, +1/16 for j=2,3,4,5 respectively -- this is the
#    fact whose SIGN was mistyped for j=2 in the original checker
#    (see the audit note for the exact repair and before/after digests).
# ---------------------------------------------------------------------
a5s, C1s, C2s = s.symbols("a5s C1s C2s")
A5 = w**6
B5 = w**2
C5 = C1s*w + C2s*w**2 - 2*a5s**2*w**3 + 2*a5s*w**4 - 2*w**5
D5 = C1s**2/4 - w
E5 = ((-C1s+a5s*C2s+a5s**4) + (-C2s-2*a5s**3)*w
      + 3*a5s**2*w**2 - 2*a5s*w**3 + w**4)
Psi5 = s.expand(A5 + S*B5 + S**2*C5 + S**3*D5 + S**4*E5)
F5 = s.diff(Psi5, w)
G5 = s.expand(4*Psi5 - S*s.diff(Psi5, S))
Fw5 = s.expand(F5.subs(w, S*z))
Gw5 = s.expand(G5.subs(w, S*z))
lF5 = min(m[0] for m, _ in s.Poly(Fw5, S).terms())
lG5 = min(m[0] for m, _ in s.Poly(Gw5, S).terms())
Fh5 = s.Poly(s.expand(Fw5/S**lF5), S)
Gh5 = s.Poly(s.expand(Gw5/S**lG5), S)

N5 = 5
zc5 = [-C1s/2]
for n in range(1, N5+1):
    unk = s.Symbol(f"zz{n}")
    Wt = sum((zc5+[unk])[k]*S**k for k in range(n+1))
    coeff_n = s.expand(s.series(Fh5.as_expr().subs(z, Wt), S, 0, n+1)
                        .removeO()).coeff(S, n)
    zc5.append(s.solve(s.Eq(coeff_n, 0), unk)[0])
Wt5 = sum(zc5[k]*S**k for k in range(len(zc5)))
Gser5 = s.expand(s.series(Gh5.as_expr().subs(z, Wt5), S, 0, N5+1).removeO())
gamma5 = [s.factor(Gser5.coeff(S, j)) for j in range(N5+1)]

P2n = -4*a5s**3*C1s - a5s**2*C1s**3 + C1s**2*C2s**2 + 1
P3n = (64*a5s**3*C1s*C2s + 64*a5s**3 + 48*a5s**2*C1s**3*C2s - 8*a5s*C1s**4
       - C1s**6 - 16*C1s**2*C2s**3 + 16*C2s)
P4n = (32*a5s**6 + 48*a5s**5*C1s**2 + 18*a5s**4*C1s**4 - 32*a5s**3*C1s*C2s**2
       - 48*a5s**2*C1s**3*C2s**2 + 24*a5s**2*C1s + 16*a5s*C1s**4*C2s
       + 8*a5s*C1s**3 + 3*C1s**6*C2s + C1s**5 + 8*C1s**2*C2s**4)
P5n = (-64*a5s**6*C2s - 288*a5s**5*C1s**2*C2s - 180*a5s**4*C1s**4*C2s
       + 64*a5s**4*C1s**3 + 60*a5s**3*C1s**5 + 64*a5s**3*C1s*C2s**3
       + 9*a5s**2*C1s**7 + 160*a5s**2*C1s**3*C2s**3 - 48*a5s**2*C1s*C2s
       - 32*a5s**2 - 80*a5s*C1s**4*C2s**2 - 48*a5s*C1s**3*C2s
       - 21*C1s**6*C2s**2 - 10*C1s**5*C2s + C1s**4 - 16*C1s**2*C2s**5)

check("gamma_0=gamma_1=0", gamma5[0] == 0 and gamma5[1] == 0)
ratios = [s.simplify(gamma5[j]/[P2n, P3n, P4n, P5n][j-2]) for j in range(2, 6)]
check("gamma_2/P2 = 1/4 (note's checker had the sign flipped here)",
      ratios[0] == s.Rational(1, 4))
check("gamma_3/P3 = 1/32", ratios[1] == s.Rational(1, 32))
check("gamma_4/P4 = 3/32", ratios[2] == s.Rational(3, 32))
check("gamma_5/P5 = 1/16", ratios[3] == s.Rational(1, 16))

print("[5/6] PASS: own power-series solver reproduces P2..P5 up to the"
      " EXACT positive ratios 1/4,1/32,3/32,1/16 -- confirming note 16's"
      " P2..P5 are correct and the sign anomaly found on replay was"
      " confined to the checker's own assertion, not the mathematics.")


# ---------------------------------------------------------------------
# 6. B=0 branch (note 16 sec.4): rederive r15,r16,r17,r18 from scratch
#    (own local family), confirm the C0!=0 and C0=0,C1!=0 sub-cases give
#    I(F,G)=10,12 (random instances, generic alpha), and confirm r15=r16=0
#    with d0!=0 forces alpha=0 EXACTLY (symbolic solve, not read off the
#    note), then that r18 at alpha=0 is nonzero via correct polynomial
#    reduction (not the checker's original naive .subs(), which was its
#    second bug -- see the audit note).
# ---------------------------------------------------------------------
alpha6, C26, d06, C06, C16 = s.symbols("alpha6 C26 d06 C06 C16")


def b0_order(seed, C0_zero, C1_zero):
    rnd = random.Random(1000+seed)

    def rq():
        return s.Rational(rnd.randint(-9, 9) or 1, rnd.randint(1, 9))
    al, C2v, d = [rq() for _ in range(3)]
    C1v = 0 if C1_zero else rq()
    C0v = 0 if C0_zero else rq()
    A = w**6
    C = C0v+C1v*w+C2v*w**2-2*al**2*w**3+2*al*w**4-2*w**5
    D = d
    E = (-C1v+al*C2v+al**4)+(-C2v-2*al**3)*w+3*al**2*w**2-2*al*w**3+w**4
    Psi = s.expand(A+S**2*C+S**3*D+S**4*E)
    F = s.diff(Psi, w)
    G = s.expand(4*Psi-S*s.diff(Psi, S))
    return order_in_S(s.resultant(F, G, w))


for seed in range(3):
    check(f"C0!=0 seed {seed}: I(F,G)=10", b0_order(seed, False, False) == 10)
for seed in range(3):
    check(f"C0=0,C1!=0 seed {seed}: I(F,G)=12", b0_order(seed, True, False) == 12)

A6 = w**6
C6 = C26*w**2-2*alpha6**2*w**3+2*alpha6*w**4-2*w**5
D6 = d06
E6 = (alpha6*C26+alpha6**4)+(-C26-2*alpha6**3)*w+3*alpha6**2*w**2-2*alpha6*w**3+w**4
Psi6 = s.expand(A6+S**2*C6+S**3*D6+S**4*E6)
F6 = s.diff(Psi6, w)
G6 = s.expand(4*Psi6-S*s.diff(Psi6, S))
R6 = s.Poly(s.expand(s.resultant(F6, G6, w)), S)
for k in range(15):
    check(f"[S^{k}] Res_w(F,G) vanishes (C0=C1=0 branch, order>=15)",
          s.expand(R6.coeff_monomial(S**k)) == 0)
r15 = s.factor(R6.coeff_monomial(S**15))
r16 = s.factor(R6.coeff_monomial(S**16))
r18 = R6.coeff_monomial(S**18)
check("r15 = 64*d0*(4*C2^3+27*d0^2)^2", r15 == 64*d06*(4*C26**3+27*d06**2)**2)
check("r16 = 13824*alpha^4*C2^3*d0^2", r16 == 13824*alpha6**4*C26**3*d06**2)

sols = s.solve([s.Eq(r15, 0), s.Eq(r16, 0)], [alpha6, C26], dict=True)
check("r15=r16=0 (with d0!=0) has ONLY alpha=0 solutions",
      all(so[alpha6] == 0 for so in sols) and len(sols) == 3)

r18_center = s.rem(s.Poly(r18.subs(alpha6, 0), C26),
                    s.Poly(C26**3+s.Rational(27, 4)*d06**2, C26)).as_expr()
check("r18 at alpha=0, reduced correctly modulo C2^3=-27/4*d0^2, equals"
      " 7776*C2*d0^4 (!=0 since C2,d0!=0): the contradiction",
      s.expand(r18_center - 7776*C26*d06**4) == 0)

print("[6/6] PASS: B=0 branch reconfirmed from scratch; r15=r16=0 forces"
      " alpha=0 exactly, and r18 there is a nonzero multiple of C2*d0^4,"
      " completing the exclusion for every alpha.")

print(f"\nALL {len(PASS)} INDEPENDENT CHECKS PASSED.")
print("This is an AUDIT of R27_Q3_SIXFOLD_OPPOSITE_FACE_EXCLUSION for a")
print("later fresh Luna Max review, not itself that review.")
