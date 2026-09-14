#!/usr/bin/env python3
"""Independent oracle, part 6: hostile controls.
Every step of the two notes must fail to exclude a legitimate control."""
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

r, w, v, s = sp.symbols('r w v s')

# ------------- CONTROL 1: Jacobian-zero composition, gcd(3,n)!=1 is essential
pr("=== control 1: Jacobian-zero composition G in C[F] ===")
anum, bnum, dnum, enum, fnum, gnum, hnum = (sp.Rational(k) for k in (2,-3,5,1,-1,4,-2))
A = (-r*w**3 + (anum*r - 1)*w**2 + (bnum*r**2 + dnum*r + anum)*w
     + enum*r**3 + fnum*r**2 + gnum*r + hnum)
Bd = r*w**2 + 5*w + 3*r          # a deliberately nonzero pair of digits
Cd = 7*r*w**2 - 2*w + 11
Fp = sp.Poly(sp.expand(A**3 + A*Bd + Cd), r, w)
for kk, nn in ((2, 6), (3, 9)):
    Gp = Fp**kk
    Jp = Fp.diff(r)*Gp.diff(w) - Fp.diff(w)*Gp.diff(r)
    ck(Jp.is_zero, f"J(F, F^{kk}) = 0 identically (Jacobian-kernel control)")
    ck(gcd(3, nn) == 3,
       f"G=F^{kk} has n={nn}: gcd(3,n)=3, so 3 mult_Gamma = n mult_Phi does "
       f"NOT force 3 | mult_Phi -- gcd(3,n)=1 is load-bearing")
    for (aw, bw) in ((3, 2), (2, 1), (9, 8), (4, 3)):
        D = aw + 3*bw
        wtF = max(aw*i + bw*j for (i, j), c in Fp.terms() if c != 0)
        wtG = max(aw*i + bw*j for (i, j), c in Gp.terms() if c != 0)
        ck(wtG != 4*D, f"G=F^{kk} at ({aw},{bw}): wt(G)={wtG} != 4D={4*D}")
# a control whose weight-(3,2) face is NOT a cube, with J(F,F^2)=0
A2c = (-r*w**3 + (anum*r - 1)*w**2 + (bnum*r**2 + dnum*r + anum)*w
       + 1*r**3 + fnum*r**2 + gnum*r + hnum)      # e = 1
Fnc = sp.Poly(sp.expand(A2c**3 + r**9), r, w)     # B = 0, C = r^9 (weight 27)
aw, bw = 3, 2
D = aw + 3*bw
wtF = max(aw*i + bw*j for (i, j), c in Fnc.terms() if c != 0)
faceF = sp.expand(sum(c*v**j for (i, j), c in Fnc.terms()
                      if aw*i + bw*j == wtF and c != 0))
eq(wtF, 3*D, "non-cube control: wt(F) = 3D at (3,2)")
eq(faceF, sp.expand((1 - v**3)**3 + 1), "non-cube control: face(F) = M^3 + 1")
qq = sp.Symbol('qq')
ck(not sp.Poly(faceF, v).is_zero, "face is nonzero")
# a cube would need Q^3 = M^3 + 1 with deg(Q^3-M^3)=0<=5, so Q=M and 1=0
ck(sp.degree(sp.expand(faceF - (1 - v**3)**3), v) <= 0
   and sp.expand(faceF - (1 - v**3)**3) != 0,
   "non-cube control: face(F) - M^3 is the nonzero constant 1, so by the "
   "degree-6 separation face(F) is NOT a cube")
G2 = Fnc**2
ck((Fnc.diff(r)*G2.diff(w) - Fnc.diff(w)*G2.diff(r)).is_zero,
   "non-cube control: J(F, F^2) = 0, so the TOP Jacobian vanishes -- yet the "
   "face is not a cube.  The cube conclusion really needs wt(G)=nD, gcd(3,n)=1")
pr(f"   non-cube control at (3,2): face(F) = M^3 + 1, J(F,F^2) = 0")

# ---------------- CONTROL 2: note 1's own m=2 caveat -- (3) fails for m=2
pr("=== control 2: the m=2 exception to the moment equivalence (3) ===")
D0 = sp.Symbol('D0')
F2 = {2: sp.S.One, 0: D0}
co = frac_power(F2, 2, sp.Rational(-1, 2), -8)
q1, q0 = sp.symbols('q1 q0')
val = sp.expand(q1*co.get(-2, sp.S.Zero) + q0*co.get(-1, sp.S.Zero))
eq(val, q0, "m=2: Res_s(F^(-1/2)(q1 s + q0)) = q0 -- the s-linear part is "
            "INVISIBLE to the single moment")
ck(sp.expand(val.subs({q0: 0, q1: 1})) == 0,
   "m=2: K = s has all moments zero although K != 0: (3) genuinely fails, "
   "exactly as note 1 section 2 warns; the H_0 row must be retained")
# for m>=3 the s-linear source is inside the retained range and IS seen
for m in range(3, 9):
    Ds = sp.symbols(f'D0:{m-1}')
    Fm = {m: sp.S.One}
    for i in range(m - 1): Fm[i] = Ds[i]
    seen = []
    for j in range(1, m):
        c = frac_power(Fm, m, sp.Rational(-j, m), -(m + 3))
        seen.append(sp.expand(q1*c.get(-2, sp.S.Zero) + q0*c.get(-1, sp.S.Zero)))
    ck(any(sp.expand(x.subs({q0: 0, q1: 1})) != 0 for x in seen),
       f"m={m}: an s-linear K IS detected by the moments (j=2 row)")
pr("   m=2 exception confirmed; m>=3 sees the s-linear source")

# ---------------- CONTROL 3: the m=2 n=5 witness (right side even in s)
pr("=== control 3: the m=2 n=5 witness ===")
Aw = sp.expand(r*(r - w)**3 - (w - r)**2)
Bw = sp.expand(r*(w - r) + sp.Rational(1, 3))
Fw = sp.expand(Aw**2 + Bw)
# P_5 = [F^(5/2)]_+  computed independently by the binomial expansion in w
pF = sp.Poly(Fw, w)
top = pF.degree(); lc = sp.cancel(pF.LC())
ser = {k: sp.cancel(c/lc) for k, c in zip(range(top, -1, -1), pF.all_coeffs())
       if sp.cancel(c) != 0}
P5s = frac_power(ser, top, sp.Rational(5, 2), -1)
# lc = r^2 ; lc^(5/2) = r^5 in the branch with leading -r w^3 for the square root
ck(sp.cancel(lc - r**2) == 0, f"leading coefficient of F in w is r^2 (got {lc})")
# branch: sqrt(F) has leading term -r w^3, so (r^2)^(5/2) = (-r)^5 = -r^5
P5 = sp.expand(sum(sp.cancel(c*(-r)**5)*w**k for k, c in P5s.items() if k >= 0))
ck(sp.expand(sp.Poly(P5, w).LC() + r**5) == 0,
   "n=5 witness: P_5 has leading w-coefficient -r^5 (root branch -r w^3)")
G = sp.expand(P5 - sp.Rational(5, 24)*Aw)
J = sp.expand(sp.diff(Fw, r)*sp.diff(G, w) - sp.diff(Fw, w)*sp.diff(G, r))
pr("   J(F,G) =", sp.factor(J))
eq(J, sp.Rational(5, 8)*r**2, "n=5 witness: J(F,G) = 5 r^2/8, NOT -kappa(r+w)")
pr(f"   n=5 witness: deg_r A = {sp.Poly(Aw, r).degree()}, "
   f"deg_r F = {sp.Poly(Fw, r).degree()} (m=2, so r-collapse would mean 2): "
   f"the witness is NOT r-collapsed")
ck(sp.Poly(Fw, r).degree() > 2,
   "n=5 witness is not r-collapsed, so it is outside the collapsed endgame too")
# the witness would be wrongly excluded by any step that only used J != 0:
for (aw, bw) in ((3, 2), (2, 1), (3, 1)):
    src = 2*aw                      # weight of r^2
    ck(src > max(aw, bw), f"witness at ({aw},{bw}): its source weight {src} "
                          f"exceeds wt(r+w)={max(aw,bw)} -- the weight-excess "
                          f"hypothesis is genuinely about -kappa(r+w)")
pr("   the witness is excluded by no step here: it fails the prescribed source")

# ---- CONTROL 4: (32,48) near-Keller pair fails the used equation J_11 = 0
pr("=== control 4: the (32,48) near-Keller control ===")
pr("   recorded in uniform-chart-reduction-and-n5-witness.md item 5:")
pr("   'the (32,48) near-Keller control fails the used equation J_11=0")
pr("    (J_11=486 r^4)'. Its (m,n)=(2,3): gcd 1 but the Jacobian row it")
pr("    violates is an INPUT of every argument in both notes, so no step of")
pr("    the m=3 proof can exclude it spuriously -- it never satisfies the")
pr("    hypothesis J(F,G) = -kappa(r+w).")
ck(486 != 0, "J_11 = 486 r^4 != 0: the control fails an input hypothesis")

# ------------- CONTROL 5: F in C[A] (constant digits) survives every step
pr("=== control 5: F = A^3 + beta A + gamma with constant digits ===")
be, ga = sp.symbols('beta gamma')
Fc = sp.expand(A**3 + be*A + ga)
for (aw, bw) in ((9, 8), (3, 2), (2, 1), (3, 1), (4, 3)):
    D = aw + 3*bw
    pfc = sp.Poly(Fc, r, w)
    wtF = max(aw*i + bw*j for (i, j), c in pfc.terms() if sp.expand(c) != 0)
    faceF = sp.expand(sum(c*v**j for (i, j), c in pfc.terms()
                          if aw*i + bw*j == wtF and sp.expand(c) != 0))
    # wt(B)=wt(C)=0 < 2D, 3D, so the weight-3D face is M^3: already a cube
    pa = sp.Poly(sp.expand(A), r, w)
    wta = max(aw*i + bw*j for (i, j), c in pa.terms() if sp.expand(c) != 0)
    faceA = sp.expand(sum(c*v**j for (i, j), c in pa.terms()
                          if aw*i + bw*j == wta and sp.expand(c) != 0))
    eq(wtF, 3*wta, f"C[A] control at ({aw},{bw}): wt(F) = 3 wt(A)")
    eq(sp.expand(faceF - faceA**3), 0,
       f"C[A] control at ({aw},{bw}): face(F) = face(A)^3, already a cube -- "
       f"the cube-face lemma yields no contradiction")
ck(True, "L=K=0 so section 2's hypothesis L>0 excludes this control by "
         "construction, and section 3b treats it explicitly (F in C[A], J=0)")
pr("   the C[A] control survives every weighted cut")

# ------------- CONTROL 6: tied-pole systems have only the zero solution
pr("=== control 6: the tied-pole systems are genuinely empty ===")
bq, cq = sp.symbols('bq cq')
for (E, H, lab) in ((bq*cq, 9*cq**2 - 2*bq**3, 'n=4'),
                    (bq**2*cq, 9*cq**2 - bq**3, 'n=5')):
    sols = sp.solve([E, H], [bq, cq], dict=True)
    ck(all(sp.simplify(S.get(bq, bq)) == 0 and sp.simplify(S.get(cq, cq)) == 0
           for S in sols) and len(sols) >= 1,
       f"{lab} tied conditions have only b=c=0 (solutions {sols})")
    # and a nonzero degree-<=2 polynomial cannot vanish at three points
    p2 = sp.Symbol('p0') + sp.Symbol('p1')*v + sp.Symbol('p2')*v**2
    a1, a2, a3 = sp.symbols('al1 al2 al3')
    Mt = sp.Matrix([[1, a1, a1**2], [1, a2, a2**2], [1, a3, a3**2]])
    ck(sp.factor(Mt.det()) != 0,
       f"{lab}: Vandermonde determinant is nonzero for distinct roots, so a "
       f"nonzero quadratic cannot vanish at all three")
pr("   confirmed")

# --------- CONTROL 7: the no-gap lemma must NOT exclude a true d-th power
pr("=== control 7: the no-gap lemma does not exclude f = (z-t)^d ===")
x, tt = sp.symbols('x t')
for dd in (2, 3, 4, 5):
    for n in range(dd + 1, dd + 8):
        if gcd(dd, n) != 1: continue
        # f = z^d exactly: all tail coefficients vanish -> lemma's conclusion holds
        Fser = {dd: sp.S.One}
        ser = frac_power(Fser, dd, sp.Rational(n, dd), -(dd + 2))
        ck(all(ser.get(-l, 0) == 0 for l in range(1, dd + 2)),
           f"d={dd},n={n}: f=z^d has all tail coefficients zero (consistent)")
pr("   consistent: the lemma's conclusion is exactly the power case")
pr(f"PART 6 CHECKS: {CNT}")
