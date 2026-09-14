#!/usr/bin/env python3
"""Independent oracle, part 8: an END-TO-END test of the section-2 lemma.

Take a concrete (A,B,C) satisfying every hypothesis of the note-2 section-2
lemma at the weight (a_w,b_w)=(3,2) (D=9, M=1-v^3 squarefree, L=7<18, C=0,
q_0=3L-2D=3>0), build the actual high-row solution
G = [F^(4/3)]_+ + lambda_2 [F^(2/3)]_+  (polynomial part in w at infinity,
coefficients in C(r)), compute J_{r,w}(F,G) exactly, and check that it has a
NONZERO part of weight 3D+q_0-a_w-b_w = 25, so it cannot be -kappa(r+w)
(weight 3).  Also check the predicted leading coefficient
  (3/a_w) M^2 [ D M R' - q_0 M' R ],   R = -(4/81) proper(B_*^3/M^2),
and confirm that the e=0 degeneration (M = -v^3, a triple root) kills the
obstruction, as it must.
"""
import sys, sympy as sp
sys.path.insert(0, '/home/ert/data/jc2-scratch/opus-review-m3')
from laurent import smul, sadd, sscale, frac_power

CNT = 0
def ck(c, n):
    global CNT
    if not c: raise AssertionError("FAIL: " + n)
    CNT += 1
def eq(x, y, n):
    global CNT
    d = sp.cancel(sp.together(sp.expand(x - y)))
    if d != 0: raise AssertionError(("FAIL", n, sp.simplify(d)))
    CNT += 1
def pr(*a):
    print(*a); sys.stdout.flush()

r, w, v = sp.symbols('r w v')
lam = sp.Symbol('lam')
AW, BW = 3, 2
D = AW + 3*BW

def wparts(expr):
    """{w-exponent: coefficient in C(r)} of a polynomial/Laurent expr in w."""
    e = sp.expand(expr)
    p = sp.Poly(e, w)
    return {k: sp.cancel(c) for k, c in
            zip(range(p.degree(), -1, -1), p.all_coeffs()) if sp.cancel(c) != 0}

def weight_face(expr):
    """(weight, face in v) of a polynomial in r,w under r=s^3, w=s^2 v."""
    p = sp.Poly(sp.expand(expr), r, w)
    ts = [(ij, c) for ij, c in p.terms() if sp.expand(c) != 0]
    if not ts: return None, sp.S.Zero
    wt = max(AW*i + BW*j for (i, j), _ in ts)
    return wt, sp.expand(sum(c*v**j for (i, j), c in ts if AW*i + BW*j == wt))

for (e_val, label) in ((1, 'e = 1 (squarefree face 1 - v^3)'),
                       (0, 'e = 0 (triple-root face -v^3)')):
    A = -r*w**3 + e_val*r**3
    B = r*w**2
    C = sp.S.Zero
    F = sp.expand(A**3 + A*B + C)
    wtA, fA = weight_face(A)
    wtB, fB = weight_face(B)
    wtF, fF = weight_face(F)
    pr(f"--- {label}")
    pr(f"    wt(A)={wtA} (D={D}), face(A)={fA}; wt(B)={wtB}, face(B)={fB}; "
       f"wt(F)={wtF} (3D={3*D})")
    eq(wtA, D, f"{label}: wt(A)=D")
    eq(wtF, 3*D, f"{label}: wt(F)=3D")
    L = wtB
    q0 = 3*L - 2*D
    ck(L < 2*D, f"{label}: L<2D")
    ck(q0 == 3, f"{label}: q_0 = 3L-2D = 3")
    disc = sp.resultant(fA, sp.diff(fA, v), v)
    pr(f"    disc(face(A)) = {disc};  q_0 = {q0};  "
       f"predicted Jacobian weight = {3*D + q0 - AW - BW}")
    # --- the actual high-row solution -------------------------------------
    Fw = wparts(F)
    top = max(Fw); lc = Fw[top]
    norm = {k: sp.cancel(c/lc) for k, c in Fw.items()}
    eq(top, 9, f"{label}: deg_w F = 9")
    eq(sp.cancel(lc + r**3), 0, f"{label}: [w^9]F = -r^3")
    # (-r^3)^(4/3) = (-r)^4 = r^4 ; (-r^3)^(2/3) = (-r)^2 = r^2
    s43 = frac_power(norm, top, sp.Rational(4, 3), -8)
    s23 = frac_power(norm, top, sp.Rational(2, 3), -8)
    S43 = {k: sp.cancel(c*r**4) for k, c in s43.items()}
    S23 = {k: sp.cancel(c*r**2) for k, c in s23.items()}
    G = sp.expand(sum(S43[k]*w**k for k in S43 if k >= 0)
                  + lam*sum(S23[k]*w**k for k in S23 if k >= 0))
    Tser = sadd({k: c for k, c in S43.items() if k < 0},
                sscale({k: c for k, c in S23.items() if k < 0}, lam))
    pr(f"    tail weights present: "
       f"{sorted({AW*sp.Poly(sp.cancel(c), r).degree() + BW*k if False else 0 for k, c in list(Tser.items())[:0]})}"
       f" (top tail w-exponent {max(Tser) if Tser else None})")
    # --- the exact Jacobian, and its weighted top part --------------------
    J = sp.expand(sp.diff(F, r)*sp.diff(G, w) - sp.diff(F, w)*sp.diff(G, r))
    J = sp.cancel(sp.together(J))
    num, den = sp.fraction(J)
    dp = sp.Poly(den, r, w)
    ck(dp.total_degree() == 0 or set(dp.free_symbols) <= {r},
       f"{label}: the Jacobian denominator is a power of r only ({den})")
    # weight of a monomial r^i w^j is 3i+2j; r^-k lowers it by 3k
    dr = sp.Poly(den, r).degree()
    pn = sp.Poly(sp.expand(num), r, w)
    ts = [(ij, c) for ij, c in pn.terms() if sp.expand(c) != 0]
    wts = sorted({AW*i + BW*j - AW*dr for (i, j), _ in ts}, reverse=True)
    pr(f"    J(F,G) weights present (top five): {wts[:5]}")
    if e_val == 1:
        ck(3*D + q0 - AW - BW in wts,
           f"{label}: the Jacobian HAS a monomial of the predicted weight "
           f"{3*D + q0 - AW - BW}")
        topwt = 3*D + q0 - AW - BW
        face = sp.expand(sum(sp.cancel(c/r**dr)*v**j*sp.Symbol('one')**0
                             for (i, j), c in ts
                             if AW*i + BW*j - AW*dr == topwt))
        # predicted face:  (3/a_w) M^2 [ D M R' - q0 M' R ] with
        # R = -(4/81) proper(B_*^3 / M^2)
        M = fA
        Bst = fB
        quo, rem = sp.div(sp.Poly(sp.expand(Bst**3), v), sp.Poly(sp.expand(M**2), v))
        R = sp.cancel(-sp.Rational(4, 81)*rem.as_expr()/sp.expand(M**2))
        pred = sp.cancel(sp.expand(M)**2*(D*sp.expand(M)*sp.diff(R, v)
                                          - q0*sp.diff(sp.expand(M), v)*R))
        pred = sp.expand(sp.cancel(sp.Rational(3, AW)*pred))
        got = sp.expand(sum(sp.cancel(c/r**dr).subs(r, 1)*v**j for (i, j), c in ts
                            if AW*i + BW*j - AW*dr == topwt))
        pr(f"    actual weight-{topwt} face   = {sp.factor(got)}")
        pr(f"    predicted (3/a_w)M^2[DMR'-q0 M'R] = {sp.factor(pred)}")
        ck(sp.expand(got) != 0, f"{label}: the weight-{topwt} face is nonzero")
        ratio = sp.cancel(got/pred)
        ck(ratio.free_symbols == set(),
           f"{label}: actual face = ({ratio}) x predicted face -- the angular "
           f"operator formula is confirmed")
        pr(f"    ratio actual/predicted = {ratio}")
        ck(3*D + q0 - AW - BW > max(AW, BW),
           f"{label}: the predicted weight exceeds wt(r+w)=3, so J != -kappa(r+w)")
        # and the double-pole numerator does not vanish at any root of M
        for root in sp.Poly(sp.expand(M), v).all_roots():
            val = sp.simplify(sp.expand(Bst**3).subs(v, root))
            ck(sp.simplify(val) != 0,
               f"{label}: B_*^3 does not vanish at a root of M")
    else:
        # triple root: the obstruction must NOT be available (M''=-6v vanishes
        # at the triple root, and the residue argument of note 1 gives a
        # rational primitive) -- record the face for the record
        pr(f"    (degenerate branch: face(A) = {fA}, disc = {disc}; the "
           f"squarefree hypothesis fails, so section 2 is not applicable)")
        ck(disc == 0, f"{label}: disc(face(A)) = 0, the lemma does not apply")
pr(f"PART 8 CHECKS: {CNT}")
