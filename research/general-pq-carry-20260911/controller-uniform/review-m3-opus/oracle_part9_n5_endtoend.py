#!/usr/bin/env python3
"""Independent oracle, part 9: END-TO-END test of the note-2 section-3b (n=5)
pole lemma, on a concrete (A,B,C) at (a_w,b_w)=(3,2).

A = -r w^3 + e r^3, B = r w^2, C = 0.  For e=1 the face of A is 1-v^3
(squarefree), L=7, K=-inf, so 3L != 2K and the unique highest proper term of
(N5) is -(5/81) B^3/A at weight 3L-D = 12 > -D = -9.  The predicted leading
Jacobian weight is 3D + 12 - a_w - b_w = 34, with face
(3/a_w) M^2 [D M R' - q M' R],  R = -(5/81) rem(B_*^3, M)/M.
For e=0 (triple root) the obstruction must disappear.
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
l4, l1 = sp.symbols('lam4 lam1')
AW, BW = 3, 2
D = AW + 3*BW

def weight_face(expr):
    p = sp.Poly(sp.expand(expr), r, w)
    ts = [(ij, c) for ij, c in p.terms() if sp.expand(c) != 0]
    if not ts: return None, sp.S.Zero
    wt = max(AW*i + BW*j for (i, j), _ in ts)
    return wt, sp.expand(sum(c*v**j for (i, j), c in ts if AW*i + BW*j == wt))

for e_val, label in ((1, 'e = 1 (squarefree face 1 - v^3)'),
                     (0, 'e = 0 (triple-root face -v^3)')):
    A = -r*w**3 + e_val*r**3
    B = r*w**2
    F = sp.expand(A**3 + A*B)
    wtA, fA = weight_face(A); wtB, fB = weight_face(B)
    L = wtB; q = 3*L - D
    pr(f"--- {label}: wt(A)={wtA}, face(A)={fA}, L={L}, q=3L-D={q}, -D={-D}")
    eq(wtA, D, f"{label}: wt(A)=D"); ck(L < 2*D, f"{label}: L<2D")
    ck(q > -D, f"{label}: q = 3L-D > -D")
    p = sp.Poly(sp.expand(F), w)
    Fw = {k: sp.cancel(c) for k, c in
          zip(range(p.degree(), -1, -1), p.all_coeffs()) if sp.cancel(c) != 0}
    top = max(Fw); lc = Fw[top]
    eq(top, 9, f"{label}: deg_w F = 9"); eq(sp.cancel(lc + r**3), 0,
                                            f"{label}: [w^9]F = -r^3")
    norm = {k: sp.cancel(c/lc) for k, c in Fw.items()}
    # (-r^3)^(n/3) = (-r)^n
    Smodes = {}
    for n, pref in ((5, (-r)**5), (4, (-r)**4), (1, (-r)**1)):
        ser = frac_power(norm, top, sp.Rational(n, 3), -8)
        Smodes[n] = {k: sp.cancel(c*pref) for k, c in ser.items()}
    G = sp.expand(sum(Smodes[5][k]*w**k for k in Smodes[5] if k >= 0)
                  + l4*sum(Smodes[4][k]*w**k for k in Smodes[4] if k >= 0)
                  + l1*sum(Smodes[1][k]*w**k for k in Smodes[1] if k >= 0))
    J = sp.cancel(sp.together(sp.expand(sp.diff(F, r)*sp.diff(G, w)
                                        - sp.diff(F, w)*sp.diff(G, r))))
    num, den = sp.fraction(J)
    dr = sp.Poly(den, r).degree()
    ck(sp.Poly(den, r, w).total_degree() == dr,
       f"{label}: Jacobian denominator is a power of r ({den})")
    pn = sp.Poly(sp.expand(num), r, w)
    ts = [(ij, c) for ij, c in pn.terms() if sp.expand(c) != 0]
    wts = sorted({AW*i + BW*j - AW*dr for (i, j), _ in ts}, reverse=True)
    predw = 3*D + q - AW - BW
    pr(f"    J(F,G) weights present (top five): {wts[:5]}; predicted {predw}")
    if e_val == 1:
        ck(predw in wts, f"{label}: the Jacobian has the predicted weight {predw}")
        got = sp.expand(sum(sp.cancel(c/r**dr).subs(r, 1)*v**j
                            for (i, j), c in ts
                            if AW*i + BW*j - AW*dr == predw))
        M = sp.expand(fA); Bst = fB
        rem = sp.rem(sp.Poly(sp.expand(Bst**3), v), sp.Poly(M, v)).as_expr()
        R = sp.cancel(-sp.Rational(5, 81)*rem/M)
        pred = sp.expand(sp.cancel(sp.Rational(3, AW)*M**2
                                   *(D*M*sp.diff(R, v) - q*sp.diff(M, v)*R)))
        pr(f"    actual weight-{predw} face = {sp.factor(got)}")
        pr(f"    predicted face            = {sp.factor(pred)}")
        ck(sp.expand(got) != 0, f"{label}: the predicted-weight face is nonzero")
        ratio = sp.cancel(got/pred)
        ck(ratio.free_symbols == set(),
           f"{label}: actual = ({ratio}) x predicted; the (N5) simple-pole "
           f"angular formula is confirmed")
        pr(f"    ratio actual/predicted = {ratio}")
        ck(predw > max(AW, BW),
           f"{label}: {predw} > wt(r+w) = {max(AW,BW)}, so J != -kappa(r+w)")
        ck(sp.rem(sp.Poly(sp.expand(Bst**3), v), sp.Poly(M, v)).as_expr() != 0,
           f"{label}: rem(B_*^3, M) != 0 because M is squarefree and deg B_* < 3")
    else:
        ck(predw not in wts,
           f"{label}: on the triple root the predicted weight {predw} is ABSENT "
           f"-- squarefreeness is load-bearing")
        M = sp.expand(fA)
        ck(sp.rem(sp.Poly(sp.expand(fB**3), v), sp.Poly(M, v)).as_expr() == 0,
           f"{label}: rem(B_*^3, M) = 0 for M = -v^3, so there is no obstruction")
pr(f"PART 9 CHECKS: {CNT}")
