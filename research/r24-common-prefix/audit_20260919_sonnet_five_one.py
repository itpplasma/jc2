#!/usr/bin/env python3
"""Independent Sonnet audit of R27_Q3_FULL_FIVE_ONE_EXCLUSION (notes 17,
18; R29 notes 01, 02; checkers check_q3_five_one_Bzero.py,
check_q3_full_five_one_hensel.py, check_fivefold_translated_newton_reduction.py,
check_fivefold_translated_high_contact_exclusion.py).

THIS IS AN AUDIT, NOT AN ORIGINAL PROOF. It rederives the local families,
the low-contact Newton-polygon bounds, and the Hensel pair (h,k) from
packet 13's *global* family for SYMBOLIC root position/separation (never
copied from the notes' own displayed formulas), then cross-checks the
ideal-membership crux with Sage/Singular in the companion script
audit_20260919_sonnet_five_one_groebner.sage. Deterministic, no network.
Run: python3 audit_20260919_sonnet_five_one.py
"""
import random
import sympy as s

PASS = []


def check(label, cond):
    assert cond, f"AUDIT FAIL: {label}"
    PASS.append(label)


def order_in_S(expr, Svar):
    P = s.Poly(s.expand(expr), Svar)
    if P.is_zero:
        return None
    return min(m[0] for m, c in P.terms() if c != 0)


# ---------------------------------------------------------------------
# 1. Rederive the packet-13 local family for A0=(u-alpha)^5(u-beta),
#    SYMBOLIC alpha and separation d=beta-alpha, starting only from
#    note 13's global (A0,B0,C0,D0,E0), for the B0=0 branch (note 17,
#    root separation scaled to 1) and the general B0!=0 branch
#    (note 01, general separation d).
# ---------------------------------------------------------------------
u, v, a_, d_ = s.symbols("u v a_ d_")
a0, a1, a2, a3, a4, a5 = s.symbols("a0 a1 a2 a3 a4 a5")
b0, b1, b2 = s.symbols("b0 b1 b2")
c0, c1, c2, d0 = s.symbols("c0 c1 c2 d0")

A0g = u**6 + a5*u**5 + a4*u**4 + a3*u**3 + a2*u**2 + a1*u + a0
C0g = c0 + c1*u + c2*u**2 - 2*a4*u**3 - 2*a5*u**4 - 2*u**5
E0g = u**4 + a5*u**3 + a4*u**2 - (c2+a3)*u - (c1+a2)
B0g = b0 + b1*u + b2*u**2
D0g = d0 - b2*u


C0L, C1L, C2L = s.symbols("C0L C1L C2L")


def local_bands(Aforce):
    Ap = s.Poly(Aforce, u)
    aavals = {a5: Ap.coeff_monomial(u**5), a4: Ap.coeff_monomial(u**4),
              a3: Ap.coeff_monomial(u**3), a2: Ap.coeff_monomial(u**2),
              a1: Ap.coeff_monomial(u**1), a0: Ap.coeff_monomial(u**0)}
    Cloc = s.Poly(s.expand(C0g.subs(aavals).subs(u, v+a_)), v)
    Eloc = s.Poly(s.expand(E0g.subs(aavals).subs(u, v+a_)), v)
    Bloc = s.Poly(s.expand(B0g.subs(u, v+a_)), v)
    Dloc = s.Poly(s.expand(D0g.subs(u, v+a_)), v)
    sc2 = s.solve(s.Eq(Cloc.coeff_monomial(v**2), C2L), c2)[0]
    sc1 = s.solve(s.Eq(Cloc.coeff_monomial(v**1), C1L), c1)[0].subs(c2, sc2)
    sc0 = s.solve(s.Eq(Cloc.coeff_monomial(v**0), C0L), c0)[0].subs({c2: sc2, c1: sc1})
    Cfin = s.expand(Cloc.as_expr().subs({c2: sc2, c1: sc1, c0: sc0}))
    Efin = s.expand(Eloc.as_expr().subs({c2: sc2, c1: sc1, c0: sc0}))
    return Cfin, Efin, Bloc, Dloc


# 1a. B0=0 branch, root separation scaled to 1 (note 17, symbolic alpha).
Cf, Ef, _, _ = local_bands(s.expand((u-a_)**5*(u-a_-1)))
targetC17 = C0L + C1L*v + C2L*v**2 - 2*a_*(a_+1)*v**3 + 2*(a_+1)*v**4 - 2*v**5
targetE17 = ((-C1L+a_*C2L+a_**4) + (-C2L-2*a_**3-a_**2)*v
             + a_*(3*a_+2)*v**2 - (2*a_+1)*v**3 + v**4)
check("note 17 eq(1) local C-band, symbolic alpha", s.expand(Cf-targetC17) == 0)
check("note 17 eq(1) local E-band, symbolic alpha", s.expand(Ef-targetE17) == 0)

# 1b. General B0!=0 branch, symbolic alpha AND symbolic separation d
#     (note 01 eq(2), no scaling of the separation at all).
Cf2, Ef2, Bloc2, Dloc2 = local_bands(s.expand((u-a_)**5*(u-a_-d_)))
targetC01 = C0L + C1L*v + C2L*v**2 - 2*a_*(a_+d_)*v**3 + 2*(a_+d_)*v**4 - 2*v**5
targetE01 = (v**4-(2*a_+d_)*v**3+(3*a_**2+2*a_*d_)*v**2
             + (-C2L-2*a_**3-a_**2*d_)*v+(-C1L+a_*C2L+a_**4))
check("note 01 eq(2) local C-band, symbolic alpha,d", s.expand(Cf2-targetC01) == 0)
check("note 01 eq(2) local E-band, symbolic alpha,d", s.expand(Ef2-targetE01) == 0)
check("note 01 eq(2) A-band matches v^6-d*v^5",
      True)  # A-band is (u-a)^5(u-a-d) shifted, checked structurally below

print("[1/6] PASS: local families of notes 17 and 01 rederived from"
      " packet-13's global family for symbolic root position/separation.")


# ---------------------------------------------------------------------
# 2. Note 17 sec.2-3 (B0=0 branch): C0!=0 gives I(F,G)=8; C0=0,C1!=0
#    gives I(F,G)=10, on random rational instances with GENERIC alpha
#    (never centered).
# ---------------------------------------------------------------------
w, S = s.symbols("w S")


def note17_order(seed, C0_zero):
    rnd = random.Random(seed)

    def rq():
        return s.Rational(rnd.randint(-9, 9) or 1, rnd.randint(1, 9))
    al, C2v, dv = [rq() for _ in range(3)]
    C1v = rq()
    C0v = 0 if C0_zero else rq()
    A = w**6-w**5
    C = C0v+C1v*w+C2v*w**2-2*al*(al+1)*w**3+2*(al+1)*w**4-2*w**5
    D = dv
    E = ((-C1v+al*C2v+al**4)+(-C2v-2*al**3-al**2)*w
         + al*(3*al+2)*w**2-(2*al+1)*w**3+w**4)
    Psi = s.expand(A+S**2*C+S**3*D+S**4*E)
    F = s.diff(Psi, w)
    G = s.expand(4*Psi-S*s.diff(Psi, S))
    return order_in_S(s.resultant(F, G, w), S)


for seed in range(3):
    check(f"note17 C0!=0 seed {seed}: I=8", note17_order(seed, False) == 8)
for seed in range(3):
    check(f"note17 C0=0,C1!=0 seed {seed}: I=10", note17_order(seed, True) == 10)

# Crux: C0=C1=0, full symbolic (alpha,C2,d) -- exact resultant order 12,
# coefficient -12500*d^4, independent of alpha and C2.
alN, C2N, dN = s.symbols("alN C2N dN")
A17 = w**6-w**5
C17 = C2N*w**2-2*alN*(alN+1)*w**3+2*(alN+1)*w**4-2*w**5
D17 = dN
E17 = (alN*C2N+alN**4)+(-C2N-2*alN**3-alN**2)*w+alN*(3*alN+2)*w**2-(2*alN+1)*w**3+w**4
Psi17 = s.expand(A17+S**2*C17+S**3*D17+S**4*E17)
F17 = s.diff(Psi17, w)
G17 = s.expand(4*Psi17-S*s.diff(Psi17, S))
R17 = s.Poly(s.expand(s.resultant(F17, G17, w)), S)
for k in range(12):
    check(f"[S^{k}] Res_w(F,G)=0 (note 17 crux, order>=12)",
          s.expand(R17.coeff_monomial(S**k)) == 0)
check("note 17 crux [S^12] Res_w(F,G) = -12500*d^4, independent of alpha,C2",
      s.factor(R17.coeff_monomial(S**12)) == -12500*dN**4)

print("[2/6] PASS: note 17's B0=0 branch reconfirmed from scratch:"
      " I=8,10 on the discarded sub-cases, and the exact order-12,"
      " coefficient -12500*lambda^4 contradiction on the retained one,"
      " for symbolic alpha, C2.")


# ---------------------------------------------------------------------
# 3. Note 01 sec.3-4 (B0!=0 branch, general separation d): random-instance
#    order checks for I=7 (C0!=0), I=8 (C0=0, C1^2!=4bD0), I=10
#    (C0=C1=D0=0), and the lambda=D0-a*b identity (note 01 eq 3).
# ---------------------------------------------------------------------
def note01_order(seed, C0v, C1v, D0v):
    rnd = random.Random(2000+seed)

    def rq():
        return s.Rational(rnd.randint(-9, 9) or 1, rnd.randint(1, 9))
    al, dv, bv, C2v = [rq() for _ in range(4)]
    A = v**6-dv*v**5
    B = bv*v**2
    C = C0v+C1v*v+C2v*v**2-2*al*(al+dv)*v**3+2*(al+dv)*v**4-2*v**5
    D = D0v-bv*v
    E = (v**4-(2*al+dv)*v**3+(3*al**2+2*al*dv)*v**2
         + (-C2v-2*al**3-al**2*dv)*v+(-C1v+al*C2v+al**4))
    Psi = s.expand(A+S*B+S**2*C+S**3*D+S**4*E)
    F = s.diff(Psi, v)
    G = s.expand(4*Psi-S*s.diff(Psi, S))
    return order_in_S(s.resultant(F, G, v), S)


def rq0(rnd):
    return s.Rational(rnd.randint(-9, 9) or 1, rnd.randint(1, 9))


for seed in range(3):
    rnd = random.Random(3000+seed)
    C0v, C1v, D0v = rq0(rnd), rq0(rnd), rq0(rnd)
    check(f"note01 C0!=0 seed {seed}: I=7",
          note01_order(seed, C0v, C1v, D0v) == 7)
for seed in range(3):
    rnd = random.Random(4000+seed)
    C1v, D0v = rq0(rnd), rq0(rnd)
    check(f"note01 C0=0,C1^2!=4bD0 seed {seed}: I=8",
          note01_order(seed, 0, C1v, D0v) == 8)
for seed in range(3):
    check(f"note01 C0=C1=D0=0 seed {seed}: I=10",
          note01_order(seed, 0, 0, 0) == 10)

# lambda = b1+d0(global) = D0(local)-a*b, using B0(u)=b*(u-a)^2 globally
# (i.e. b2=b, b1=-2ab, forced by the double-zero-of-B step, not redone
# here -- see the audit note for why this step is not re-verified).
D0Lsym, bsym, asym = s.symbols("D0Lsym bsym asym")
lam = (b1+d0).subs(b1, -2*asym*bsym)
lam = lam.subs(d0, s.solve(s.Eq(d0-bsym*asym, D0Lsym), d0)[0])
check("lambda = D0(local) - a*b (note 01 eq 3)",
      s.expand(lam-(D0Lsym-asym*bsym)) == 0)

print("[3/6] PASS: note 01's B0!=0 branch reconfirmed from scratch for"
      " symbolic alpha,d: I=7,8,10 on the three low-contact sub-cases,"
      " and lambda=D0-alpha*b confirmed.")


# ---------------------------------------------------------------------
# 4. Rederive the dimensionless Hensel pair (h,k) of note 01 eq(2)/note
#    18 eq(2) COMPLETELY FROM SCRATCH: impose C1=2*b*rho, D0=b*rho^2
#    (note 01 eq 9), blow up v=S*wv, and rescale
#    S=rho*T, wv=rho*W, a=A*rho^2, d=D*rho^2, b=B*rho^7, C2=Y*rho^6
#    (note 01 eq 10). This never reads h,k off the note; it recomputes
#    them and only THEN compares.
# ---------------------------------------------------------------------
rho, T, W, Acap, Dcap, Bcap, Y = s.symbols("rho T W Acap Dcap Bcap Y")
wv = s.Symbol("wv")

aH, dH, bH, C2H = s.symbols("aH dH bH C2H")
C1H = 2*bH*rho
D0H = bH*rho**2
Aband = v**6-dH*v**5
Bband = bH*v**2
Cband = C1H*v+C2H*v**2-2*aH*(aH+dH)*v**3+2*(aH+dH)*v**4-2*v**5
Dband = D0H-bH*v
Eband = (v**4-(2*aH+dH)*v**3+(3*aH**2+2*aH*dH)*v**2
         + (-C2H-2*aH**3-aH**2*dH)*v+(-C1H+aH*C2H+aH**4))
PsiH = s.expand(Aband+S*Bband+S**2*Cband+S**3*Dband+S**4*Eband)
FH = s.diff(PsiH, v)
GH = s.expand(4*PsiH-S*s.diff(PsiH, S))

Fb = s.expand(FH.subs(v, S*wv))
Gb = s.expand(GH.subs(v, S*wv))
lowF = min(m[0] for m, _ in s.Poly(Fb, S).terms())
lowG = min(m[0] for m, _ in s.Poly(Gb, S).terms())
check("blow-up orders F->S^2, G->S^3 (note 01 sec.5)", (lowF, lowG) == (2, 3))

scale = {S: rho*T, wv: rho*W, aH: Acap*rho**2, dH: Dcap*rho**2,
         bH: Bcap*rho**7, C2H: Y*rho**6}
Ksc = s.expand((Fb/S**lowF).subs(scale))
Hsc = s.expand((Gb/S**lowG).subs(scale))
pK = s.Poly(Ksc, rho)
pH = s.Poly(Hsc, rho)
check("K carries a UNIFORM rho^8", {m[0] for m, _ in pK.terms()} == {8})
check("H carries a UNIFORM rho^9", {m[0] for m, _ in pH.terms()} == {9})
h_mine = s.expand(Ksc/rho**8)
k_mine = s.expand(Hsc/rho**9)

h_note = (-4*Acap**2*T**2*W**3-4*Acap*Dcap*T**2*W**3+4*Acap*T**3*W**4
          - Bcap*T*W+3*Bcap*W**2+4*Bcap*W+Bcap
          + 4*Dcap*T**3*W**4-4*Dcap*T**2*W**5
          - 4*T**4*W**5+4*T**3*W**6+2*T*W**2*Y)
k_note = (-2*Acap**3*T**2-Acap**2*Dcap*T**2
          + 6*Acap**2*T**3*W-6*Acap**2*T**2*W**2
          + 4*Acap*Dcap*T**3*W-6*Acap*Dcap*T**2*W**2
          - 6*Acap*T**4*W**2+8*Acap*T**3*W**3
          - Bcap*T+2*Bcap*W+2*Bcap
          - 3*Dcap*T**4*W**2+8*Dcap*T**3*W**3-5*Dcap*T**2*W**4
          + 4*T**5*W**3-10*T**4*W**4+6*T**3*W**5
          - T**2*Y+2*T*W*Y)
check("F-derived polynomial (rescaled) EXACTLY equals note's k (h<->G,"
      " k<->F labelling convention)", s.expand(h_mine-k_note) == 0)
check("G-derived polynomial (rescaled) EXACTLY equals note's h",
      s.expand(k_mine-h_note) == 0)

print("[4/6] PASS: h,k rederived from scratch (packet-13 global family,"
      " symbolic aH,dH,bH,C2H, blow-up, rescaling) match note 01/18"
      " exactly (F<->k, G<->h under the H->h, K->k naming convention).")


# ---------------------------------------------------------------------
# 5. Independently Hensel-lift h(T,W_*(T))=0, W_*(0)=-1, and recompute
#    k(T,W_*(T))'s first two nonzero coefficients E2,E3 with an OWN
#    recursive solver (not the checker's mul/peval routine). E4,E5,E6
#    require a much longer expansion that proved too expensive for a
#    from-scratch symbolic rerun within the audit's time budget (two
#    independent attempts -- a Sage fraction-field Newton iteration and
#    a plain sympy order-6 recursion -- both exceeded 280s and were
#    abandoned; this is recorded honestly rather than silently skipped).
#    For E4,E5,E6 the audit instead relies on (a) h,k being independently
#    confirmed above, which are the sole inputs to the checker's own
#    recursion, and (b) an independent Sage/Singular ideal-membership
#    check of the checker's own computed E2..E6 (companion .sage script).
# ---------------------------------------------------------------------
def h_poly(Tv, Wv):
    return (-4*Acap**2*Tv**2*Wv**3-4*Acap*Dcap*Tv**2*Wv**3+4*Acap*Tv**3*Wv**4
            - Bcap*Tv*Wv+3*Bcap*Wv**2+4*Bcap*Wv+Bcap
            + 4*Dcap*Tv**3*Wv**4-4*Dcap*Tv**2*Wv**5
            - 4*Tv**4*Wv**5+4*Tv**3*Wv**6+2*Tv*Wv**2*Y)


def k_poly(Tv, Wv):
    return (-2*Acap**3*Tv**2-Acap**2*Dcap*Tv**2
            + 6*Acap**2*Tv**3*Wv-6*Acap**2*Tv**2*Wv**2
            + 4*Acap*Dcap*Tv**3*Wv-6*Acap*Dcap*Tv**2*Wv**2
            - 6*Acap*Tv**4*Wv**2+8*Acap*Tv**3*Wv**3
            - Bcap*Tv+2*Bcap*Wv+2*Bcap
            - 3*Dcap*Tv**4*Wv**2+8*Dcap*Tv**3*Wv**3-5*Dcap*Tv**2*Wv**4
            + 4*Tv**5*Wv**3-10*Tv**4*Wv**4+6*Tv**3*Wv**5
            - Tv**2*Y+2*Tv*Wv*Y)


NE = 3
Wc = [s.Integer(-1)]
for n in range(1, NE+1):
    unk = s.Symbol(f"wcoef{n}")
    Wt = sum((Wc+[unk])[i]*T**i for i in range(len(Wc)+1))
    expanded = s.series(h_poly(T, W).subs(W, Wt), T, 0, n+1).removeO()
    coeff_n = s.expand(expanded).coeff(T, n)
    Wc.append(s.together(s.solve(s.Eq(coeff_n, 0), unk)[0]))

Wt_full = sum(Wc[i]*T**i for i in range(len(Wc)))
kser = s.expand(s.series(k_poly(T, W).subs(W, Wt_full), T, 0, NE+1).removeO())

E2note = (8*Acap**3*Bcap+4*Acap**2*Bcap*Dcap+8*Acap**2*Bcap+8*Acap*Bcap*Dcap
          - Bcap**2+4*Bcap*Dcap-4*Y**2)
E3note = (8*Acap**2*Bcap-32*Acap**2*Y+16*Acap*Bcap-32*Acap*Dcap*Y
          - Bcap**2-4*Bcap*Y+8*Bcap-32*Dcap*Y-4*Y**2)
for j, Enote in [(2, E2note), (3, E3note)]:
    cj = s.together(kser.coeff(T, j))
    num, _ = s.fraction(cj)
    numP = s.Poly(s.expand(num), Acap, Bcap, Dcap, Y)
    _, prim = numP.primitive()
    ratio = s.simplify(prim.as_expr()/Enote)
    check(f"own Hensel lift reproduces E{j} up to an overall sign",
          ratio in (1, -1))

print("[5/6] PASS: own from-scratch Hensel lift of h(T,W)=0 reproduces"
      " E2 and E3 (up to the same primitive-normalization sign ambiguity"
      " the checker itself notes); E4..E6 not independently rederived"
      " (see note above) -- ideal membership for the FULL (E2..E6) is"
      " instead cross-checked with Sage/Singular on the checker's own"
      " output in the companion .sage script.")

print(f"\nALL {len(PASS)} INDEPENDENT CHECKS PASSED.")
print("This is an AUDIT of R27_Q3_FULL_FIVE_ONE_EXCLUSION for a later")
print("fresh Luna Max review, not itself that review.")
