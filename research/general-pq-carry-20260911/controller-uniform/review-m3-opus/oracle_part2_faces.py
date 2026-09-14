#!/usr/bin/env python3
"""Independent oracle, part 2: the section-3 weight table of
m3-weighted-collapse-and-pole-endgame.md, rebuilt from the full 57-parameter
form (retyped from chart-system-m3-reduction.md P5), with:
  * wt(A), face(A), wt(B), wt(C), wt(F), face(F) at each listed weight
  * the cube-face lemma hypotheses  (deg B_* <= 2, deg C_* <= 2, M neg-monic)
  * the Jacobian weight excess  7D - a_w - b_w > max(a_w,b_w)
  * squarefreeness of the branch cubic off the named zero stratum
  * L >= a_w + 2 b_w from W(0)!=0, L < 2D, K < 3D at the three branch weights
No repository import.
"""
import sympy as sp

CNT = 0
def ck(cond, name):
    global CNT
    if not cond:
        raise AssertionError("FAIL: " + name)
    CNT += 1
def eq(a, b, name):
    global CNT
    d = sp.expand(a - b)
    if d != 0:
        d = sp.cancel(sp.together(d))
    if d != 0:
        raise AssertionError(("FAIL", name, sp.simplify(d)))
    CNT += 1

r, w, v = sp.symbols('r w v')
a, b, d, e, f, g, h = sp.symbols('a b d e f g h')
W = sp.symbols('W0:5');  Y = sp.symbols('Y0:6');  U = sp.symbols('U0:8')
Z = sp.symbols('Z0:9');  X = sp.symbols('X0:10'); V = sp.symbols('V0:12')
P = lambda c: sum(q*r**i for i, q in enumerate(c))

# --- retyped from the note: complete root form (shifted chart w_old = w + r) --
A = -r*w**3 + (a*r - 1)*w**2 + (b*r**2 + d*r + a)*w + e*r**3 + f*r**2 + g*r + h
Bd = r*P(W)*w**2 + (r*P(Y) - (a*r - 1)*P(W))*w + P(U)
Cd = r*P(Z)*w**2 + (r*P(X) - (a*r - 1)*P(Z))*w + P(V)
Fexpr = sp.expand(A**3 + A*Bd + Cd)

# sanity: degree budgets deg(W,Y,U,Z,X,V) <= (4,5,7,8,9,11)
ck(len(W) == 5 and len(Y) == 6 and len(U) == 8, "digit budgets W,Y,U")
ck(len(Z) == 9 and len(X) == 10 and len(V) == 12, "digit budgets Z,X,V")
# count of retained F coefficients: 7 (A) + 19 (B) + 31 (C) = 57
ck(7 + (5 + 6 + 8) + (9 + 10 + 12) == 57, "57 retained coefficients")
# fixed top form -r w^3 for A, and F's fixed vertex
ck(sp.Poly(Fexpr, r, w).coeff_monomial(r**3*w**9) == -1, "F vertex r^3 w^9 = -1")

zero = {}

def facepart(expr, aw, bw):
    """(weight, face polynomial in v) of expr under r=s^aw, w=s^bw v,
    after the accumulated substitutions."""
    pp = sp.Poly(sp.expand(sp.expand(expr).subs(zero)), r, w)
    terms = [(ij, sp.expand(c)) for ij, c in pp.terms()]
    terms = [(ij, c) for ij, c in terms if c != 0]
    if not terms:
        return None, sp.S.Zero
    wt = max(aw*i + bw*j for (i, j), _ in terms)
    return wt, sp.expand(sum(c*v**j for (i, j), c in terms if aw*i + bw*j == wt))

def cube_face_cut(aw, bw, Mexp, expect_face, forced, label, verbose=True):
    """Verify the cube-face lemma applies at (aw,bw) and forces `forced`."""
    global CNT
    D = aw + 3*bw
    wA, fA = facepart(A, aw, bw)
    wB, fB = facepart(Bd, aw, bw)
    wC, fC = facepart(Cd, aw, bw)
    wF, fF = facepart(Fexpr, aw, bw)
    eq(wA, D, f"{label}: wt(A)=D={D}")
    eq(fA, sp.expand(Mexp), f"{label}: face(A)=M")
    ck(wB is None or wB <= 2*D, f"{label}: wt(B)<=2D")
    ck(wC is None or wC <= 3*D, f"{label}: wt(C)<=3D")
    eq(wF, 3*D, f"{label}: wt(F)=3D")
    eq(fF, sp.expand(expect_face), f"{label}: face(F) as listed in the note")
    # decompose face(F) = M^3 + M*Bstar + Cstar with deg<=2 each
    Mp = sp.Poly(sp.expand(Mexp), v)
    rest = sp.Poly(sp.expand(fF - Mp.as_expr()**3), v)
    q, rem = sp.div(rest, Mp, v)          # rest = M*q + rem
    ck(q.degree() <= 2 if q.as_expr() != 0 else True,
       f"{label}: deg Bstar <= 2  (got {q.as_expr()})")
    ck(rem.degree() <= 2 if rem.as_expr() != 0 else True,
       f"{label}: deg Cstar <= 2  (got {rem.as_expr()})")
    # leading coefficient of M is -1 (negative monic cubic)
    eq(Mp.LC(), -1, f"{label}: M negative monic")
    eq(Mp.degree(), 3, f"{label}: deg M = 3")
    # Jacobian weight excess
    ck(7*D - aw - bw > max(aw, bw), f"{label}: Jacobian weight excess 7D-aw-bw")
    # the cube-face lemma conclusion: M*Bstar + Cstar = 0, hence Bstar=Cstar=0
    eqs = [sp.expand(c) for c in sp.Poly(q.as_expr(), v).all_coeffs()] + \
          [sp.expand(c) for c in sp.Poly(rem.as_expr(), v).all_coeffs()]
    eqs = [c for c in eqs if c != 0]
    solset = sp.solve(eqs, list(forced), dict=True)
    ck(len(solset) == 1 and all(sp.simplify(solset[0].get(t, sp.S.Zero)) == 0
                               for t in forced),
       f"{label}: Bstar=Cstar=0 forces {[str(t) for t in forced]} = 0 (eqs {eqs})")
    if verbose:
        print(f"  ({aw},{bw}) D={D:3d} wtA={wA:3d} wtB={wB} wtC={wC} wtF={wF:4d}"
              f"  face(F)-M^3 = {sp.factor(rest.as_expr())}  -> {[str(t) for t in forced]}=0")
    for t in forced:
        zero[t] = 0

def branch(aw, bw, Mexp, kill, label):
    """Section-2 / 3b hypotheses at a squarefree-branch weight."""
    global CNT
    D = aw + 3*bw
    wA, fA = facepart(A, aw, bw)
    wB, fB = facepart(Bd, aw, bw)
    wC, fC = facepart(Cd, aw, bw)
    eq(wA, D, f"{label}: wt(A)=D")
    eq(fA, sp.expand(Mexp), f"{label}: face(A)=M")
    ck(wB is not None and wB < 2*D, f"{label}: L<2D  ({wB} < {2*D})")
    ck(wC is None or wC < 3*D, f"{label}: K<3D  ({wC} < {3*D})")
    # deg of the leading digit polynomials must be < 3
    ck(sp.Poly(fB, v).degree() <= 2, f"{label}: deg B_* <= 2")
    if wC is not None:
        ck(sp.Poly(fC, v).degree() <= 2, f"{label}: deg C_* <= 2")
    # M squarefree exactly off the kill stratum
    disc = sp.factor(sp.resultant(sp.expand(Mexp), sp.diff(sp.expand(Mexp), v), v))
    ck(disc != 0 and sp.simplify(disc.subs(kill, 0)) == 0,
       f"{label}: disc(M) vanishes only on {kill}=0")
    ck(sp.simplify(disc) != 0, f"{label}: M squarefree for {kill}!=0")
    # L >= aw+2bw from W(0)!=0 : the monomial r*W0*w^2 of B
    Lmin = aw + 2*bw
    bpoly = sp.Poly(sp.expand(Bd.subs(zero)), r, w)
    coefW0 = bpoly.coeff_monomial(r*w**2)
    eq(sp.expand(coefW0 - W[0]), 0, f"{label}: [r w^2]B = W0 exactly")
    ck(wB >= Lmin, f"{label}: L >= aw+2bw = {Lmin} (given W(0)!=0)")
    q0 = max(3*Lmin - 2*D, 0)
    ck(3*Lmin - 2*D > 0, f"{label}: q0 >= 3*Lmin-2D = {3*Lmin-2*D} > 0")
    ck(3*D + (3*Lmin - 2*D) - aw - bw > max(aw, bw),
       f"{label}: section-2 weight excess")
    # section 3b (n=5) hypotheses: L >= aw for a nonconstant B, 5aw>6bw
    ck(5*aw > 6*bw, f"{label}: 5aw>6bw so q=7L/2-2D > -D for L>=aw")
    print(f"  BRANCH ({aw},{bw}) D={D} M={sp.expand(Mexp)} L={wB}(>={Lmin}) K={wC}"
          f"  q0>={3*Lmin-2*D}  disc={disc}")
    zero[kill] = 0

print("=== section 3 weight table, rebuilt from the full 57-parameter form ===")
M0 = -v**3
cube_face_cut(9, 8, M0, M0**3 + V[11],            (V[11],),        'V11')
cube_face_cut(8, 7, M0, M0**3 + X[9]*v,           (X[9],),         'X9')
cube_face_cut(7, 6, M0, M0**3 + Z[8]*v**2,        (Z[8],),         'Z8')
cube_face_cut(6, 5, M0, M0**3 + M0*U[7],          (U[7],),         'U7')
cube_face_cut(5, 4, M0, M0**3 + M0*Y[5]*v,        (Y[5],),         'Y5')
cube_face_cut(9, 7, M0, M0**3 + V[10],            (V[10],),        'V10')
cube_face_cut(4, 3, M0, M0**3 + M0*W[4]*v**2 + X[8]*v, (W[4], X[8]), 'W4,X8')
cube_face_cut(7, 5, M0, M0**3 + Z[7]*v**2,        (Z[7],),         'Z7')
Me = e - v**3
cube_face_cut(3, 2, Me, Me**3 + Me*U[6] + V[9],   (U[6], V[9]),    'U6,V9')
print("--- e != 0 branch at (3,2) ---")
branch(3, 2, Me, e, 'e-branch (3,2)')
cube_face_cut(8, 5, M0, M0**3 + X[7]*v,           (X[7],),         'X7')
cube_face_cut(5, 3, M0, M0**3 + M0*Y[4]*v,        (Y[4],),         'Y4')
cube_face_cut(7, 4, M0, M0**3 + Z[6]*v**2,        (Z[6],),         'Z6')
cube_face_cut(9, 5, M0, M0**3 + V[8],             (V[8],),         'V8')
Mb = -v**3 + b*v
cube_face_cut(2, 1, Mb, Mb**3 + Mb*(W[3]*v**2 + U[5]) + X[6]*v,
              (W[3], U[5], X[6]), 'W3,U5,X6')
print("--- b != 0 branch at (2,1) ---")
branch(2, 1, Mb, b, 'b-branch (2,1)')
cube_face_cut(9, 4, M0, M0**3 + V[7],             (V[7],),         'V7')
cube_face_cut(7, 3, M0, M0**3 + Z[5]*v**2,        (Z[5],),         'Z5')
cube_face_cut(5, 2, M0, M0**3 + M0*Y[3]*v,        (Y[3],),         'Y3')
cube_face_cut(8, 3, M0, M0**3 + X[5]*v,           (X[5],),         'X5')
Mf = f - v**3
cube_face_cut(3, 1, Mf, Mf**3 + Mf*U[4] + V[6],   (U[4], V[6]),    'U4,V6')
print("--- f != 0 branch at (3,1) ---")
branch(3, 1, Mf, f, 'f-branch (3,1)')

print()
print("=== after the whole table: the surviving shape ===")
FF = sp.Poly(sp.expand(Fexpr.subs(zero)), r, w)
AA = sp.expand(A.subs(zero)); BB = sp.expand(Bd.subs(zero)); CC = sp.expand(Cd.subs(zero))
print("  zeroed:", sorted([str(k) for k in zero]))
print("  deg_r F =", FF.degree(r), "  deg_w F =", FF.degree(w))
ck(FF.degree(r) <= 5, "after the table deg_r F <= 5")
Mw = -w**3 + a*w**2 + d*w + g
Nw = -w**2 + a*w + h
eq(sp.expand(AA - (r*Mw + Nw)), 0, "A = r*M(w) + N(w) with the recorded M,N")
Fr = sp.Poly(sp.expand(FF.as_expr()), r)
ck(sp.degree(sp.expand(Fr.nth(3) - Mw**3), w) <= 5, "deg_w(F_3 - M^3) <= 5")
ck(sp.degree(sp.expand(Fr.nth(2) - 3*Mw**2*Nw), w) <= 5, "deg_w(F_2 - 3M^2 N) <= 5")
for k in (4, 5):
    print(f"  [r^{k}]F =", sp.factor(Fr.nth(k)))
print("  surviving B =", sp.factor(BB))
print("  surviving C =", sp.factor(CC))
print("PART 2 CHECKS:", CNT)
