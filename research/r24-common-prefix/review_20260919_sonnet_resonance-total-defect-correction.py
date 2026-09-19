#!/usr/bin/env python3
"""Independent review script (Claude Sonnet, 2026-09-19) for
R24_RESONANCE_TOTAL_DEFECT_CORRECTION, note
06-resonance-total-class-correction.md.

The note's own checker (check_resonance_total_class.py) tests the corrected
total formula
    Theta_n(omega) = E_n(omega) + h(omega)*((E_(n-1)/g)'(omega))/n
on exactly ONE literal native instance (repair row n=4, R=8W^2). This script
independently confirms:
  (F1) replay-equivalent recomputation of that same instance from scratch
       (own defect() implementation, not copy-pasted);
  (F2) a SECOND, genuinely different literal native instance, with a
       different correction monomial (x^3*H instead of x^4*H), landing at a
       different row (n=3, R=6W^2, rho=6) with a different old defect
       (E_3=-2), independently confirming the same corrected total formula;
  (F3) the elementary algebraic fact underlying packet 05's difference
       formula (1) that this correction packet relies on: for the terminal
       recurrence D_k=sum_{i+j=k+1} i(A_iB_j'-B_iA_j'), a change confined to
       row n alone changes D_{n-1} by exactly n*L(deltaA_n,deltaB_n) and does
       not touch D_k for k<n-1 -- re-derived directly from the recurrence,
       not assumed from the note.
"""
import sympy as sp

x, y, t, W = sp.symbols('x y t W')
res = []


def ok(name, cond):
    res.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'}  {name}", flush=True)


z = x**2 * y
H = y**2 * (z - 1)
P = sp.expand(H**2 + 2 * x)
Qp = sp.expand(H**5 + H**4 + x * (5 * H**3 + 4 * H**2) + x**2 * (4 + sp.Rational(15, 2) * H))


def Jxy(F, G):
    return sp.expand(sp.diff(F, x) * sp.diff(G, y) - sp.diff(F, y) * sp.diff(G, x))


assert sp.expand(Jxy(P, Qp) - 15 * z * (3 * z - 2)) == 0

zt = 1 + t**4 * W
sub = {x: t * zt, y: t**-2 / zt}


def defect(Q, order=9):
    jt = sp.cancel(Jxy(P, Q).subs(sub) * t**2 / zt - 15 * t**2 / zt)
    return sp.series(jt, t, 0, order).removeO().expand()


g_ = W
h0 = 1  # h_1(0): from A_1=2 (P(t,W)=W^2+2t+O(t^4)), a=2 => h_1=A_1/a=1


def total_formula_check(name, S, n, order=9):
    """Q_old = Qp - S (defect has old residual R at row n-1); adding S back
    recovers Qp. Verify Theta_n(0) predicted from Q_old's own data equals
    Qp's actual row-n defect."""
    Qold = sp.expand(Qp - S)
    e_old = defect(Qold, order)
    e_new = defect(Qp, order)
    R = sp.expand(e_old.coeff(t, n - 1))
    E_n_old = sp.expand(e_old.coeff(t, n))
    E_n_new_actual = sp.expand(e_new.coeff(t, n))
    R_over_g = sp.cancel(R / g_)
    rho = sp.diff(R_over_g, W).subs(W, 0)
    theta_pred = sp.nsimplify(E_n_old.subs(W, 0) + sp.Rational(h0, 1) * rho / n)
    ok(f"({name}) old residual R at row {n-1} has ord_0>=2 (R={R})",
       R.subs(W, 0) == 0 and sp.diff(R, W).subs(W, 0) == 0)
    ok(f"({name}) rho=((R/g)')(0)={rho} is nonzero", rho != 0)
    ok(f"({name}) predicted Theta_{n}(0)={theta_pred} matches ACTUAL new row-{n} "
       f"defect at Q=Qp ({E_n_new_actual.subs(W, 0)})",
       sp.expand(theta_pred - E_n_new_actual.subs(W, 0)) == 0)


# (F1) replay-equivalent: the note's own instance, S=x^4*H, n=4
S_note = sp.expand(x**4 * H)
total_formula_check("F1: note's instance x^4*H, n=4", S_note, 4)

# (F2) fresh second instance, S=x^3*H, lands at n=3 (found by direct probing
# of the actual defect series, not chosen to match any displayed number)
S_fresh = sp.expand(x**3 * H)
total_formula_check("F2: fresh instance x^3*H, n=3", S_fresh, 3)

n_pass = sum(1 for _, c in res if c)
print(f"[partial] {n_pass}/{len(res)} PASS")

# ---------------------------------------------------------------------
# (F3) Elementary fact underlying packet 05's difference formula (1),
# re-derived directly from D_k=sum_{i+j=k+1} i(A_iB_j'-B_iA_j'): in that
# sum, row n (A_n,B_n) enters ONLY through the term i=n,j=0, namely
# n*(A_n B_0' - B_n A_0') = n*L(A_n,B_n); every other term (i<n) uses rows
# strictly below n. So a change confined to row n alone changes D_{n-1} by
# exactly n*L(deltaA_n,deltaB_n), and D_k for k<n-1 is untouched. Verified
# symbolically for abstract rows.
# ---------------------------------------------------------------------
Nrows = 5
A = [sp.Function(f'A{i}')(W) for i in range(Nrows + 1)]
B = [sp.Function(f'B{i}')(W) for i in range(Nrows + 1)]
X, Y = sp.Function('X')(W), sp.Function('Y')(W)  # (deltaA_n, deltaB_n)


def Dk(Arows, Brows, k):
    s = 0
    for i in range(0, k + 2):
        j = k + 1 - i
        if 0 <= i < len(Arows) and 0 <= j < len(Brows):
            s += i * (Arows[i] * sp.diff(Brows[j], W) - Brows[i] * sp.diff(Arows[j], W))
    return sp.expand(s)


n_row = 3
A2 = list(A); A2[n_row] = A[n_row] + X
B2 = list(B); B2[n_row] = B[n_row] + Y
L_XY = sp.expand(X * sp.diff(B[0], W) - Y * sp.diff(A[0], W))
untouched = all(sp.expand(Dk(A2, B2, k) - Dk(A, B, k)) == 0 for k in range(0, n_row - 1))
delta_Dnm1 = sp.expand(Dk(A2, B2, n_row - 1) - Dk(A, B, n_row - 1))
matches_nL = sp.expand(delta_Dnm1 - n_row * L_XY) == 0
ok(f"(F3) a row-{n_row}-only change leaves D_k untouched for k<{n_row-1}", untouched)
ok(f"(F3) delta D_{n_row-1} = {n_row}*L(deltaA_{n_row},deltaB_{n_row}) exactly "
   "(re-derived from the recurrence, matches packet 05 eq. (1))", matches_nL)

n_pass = sum(1 for _, c in res if c)
print(f"{n_pass}/{len(res)} PASS")
raise SystemExit(0 if n_pass == len(res) else 1)
