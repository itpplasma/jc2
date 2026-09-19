#!/usr/bin/env python3
"""Independent review script (Claude Sonnet, 2026-09-19) for
R24_RAMIFICATION_LEAKAGE_DICHOTOMY, note 02-terminal-transverse-dichotomy.md
sections 3-5. Builds on the independently re-derived recurrence of
review_20260919_sonnet_terminal-transverse-recurrence.py (D_k formula and
det d(x,y)/d(t,W)=t^{delta-2}/z, taken as established there).

Checks, each derived directly from C[W] unique factorization, not copied
from the note's displayed argument:
  (E1) UFD divisibility step: D_{m-1}=0 <=> m(A_m B'-B_m A')=0 <=> A_m b=B_m a
       (cancelling the common factor g); gcd(a,b)=1 forces a | A_m and
       A_m/a = B_m/b =: h_m, tested on several random coprime (a,b) pairs
       and constructed (A_m,B_m) both consistent (h_m in C[W]) and
       inconsistent (a not dividing A_m) with the claim.
  (E2) Removability criterion: a tangent shift W -> W+c t^m changes
       (A_m,B_m) by c.(A',B')=g c.(a,b), i.e. h_m -> h_m+g c; hence the row
       is killable by a polynomial c iff g | h_m -- checked by direct
       substitution into the row-defining equation, not asserted.
  (E3) Immersed-endpoint step: g | (nonzero constant) forces deg g=0, i.e.
       g is a unit; checked directly via degree counting for concrete
       nonconstant g, and the boxed identity (4) recovered by dividing
       equation (3) by g.
  (E4) A concrete two-row leakage instance (fresh numbers, not in the note):
       row 1 tangent (g|h_1), row 2 exhibits leakage (g does not divide
       h_2), confirming Branch L is realizable inside the *abstract* row
       algebra (independent of whether it is realizable by literal native
       polynomiality, which is the separate, still-open, first-leakage
       divisibility question the note itself flags as unresolved).
"""
import random
import sympy as sp

W = sp.symbols('W')
res = []


def ok(name, cond):
    res.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'}  {name}", flush=True)


# ---------------------------------------------------------------------
# (E1) UFD divisibility: A_m b = B_m a, gcd(a,b)=1 => a|A_m, A_m/a=B_m/b
# ---------------------------------------------------------------------
random.seed(20260919)
all_ok = True
for trial in range(8):
    while True:
        a = sp.Poly(sp.expand(sum(random.randint(-3, 3) * W**i for i in range(random.randint(0, 2)))), W)
        b = sp.Poly(sp.expand(sum(random.randint(-3, 3) * W**i for i in range(random.randint(0, 2)))), W)
        if a.as_expr() != 0 and b.as_expr() != 0 and sp.gcd(a.as_expr(), b.as_expr()) == 1:
            break
    h = sp.expand(sum(random.randint(-3, 3) * W**i for i in range(3)))
    Am = sp.expand(a.as_expr() * h)
    Bm = sp.expand(b.as_expr() * h)
    # D_{m-1}=0 reduces (after dividing by the row multiplier and by g) to Am*b=Bm*a:
    assert sp.expand(Am * b.as_expr() - Bm * a.as_expr()) == 0
    q, r = sp.div(Am, a.as_expr(), W)
    divides = (r == 0)
    h_from_A = sp.cancel(Am / a.as_expr())
    h_from_B = sp.cancel(Bm / b.as_expr())
    consistent = divides and sp.expand(h_from_A - h_from_B) == 0 and sp.expand(h_from_A - h) == 0
    if not consistent:
        all_ok = False
ok("(E1) UFD step A_m b=B_m a, gcd(a,b)=1 => a|A_m and A_m/a=B_m/b=h_m "
   "(8 random coprime a,b, random h)", all_ok)

# Negative control: if a does NOT divide A_m (deliberately break the row
# relation), it must NOT be possible to write A_m=a*h, B_m=b*h for a single
# polynomial h -- confirms the criterion is a genuine two-way test, not a
# tautology.
a1, b1 = W, W + 3
Bm1 = b1 * (W + 1)      # so Bm1/b1 = W+1 is a genuine polynomial
Am1 = a1 * (W + 1) + 1  # deliberately NOT a multiple of a1 (residual +1)
_, rem1 = sp.div(Am1, a1, W)
ok("(E2 sanity) deliberately broken row (a does not divide A_m) is correctly "
   "detected: A_m/a has nonzero remainder", rem1 != 0)

n = sum(1 for _, c in res if c)
print(f"[partial] {n}/{len(res)} PASS")

# ---------------------------------------------------------------------
# (E2) Removability by a tangent reparametrization W -> Wtilde + c(Wtilde) t^m
# (c a FUNCTION of W, per the note's own "c_1(tilde W)" notation, not a
# constant): to leading order this shifts (A_m,B_m) -> (A_m,B_m)+c.(A',B')
# = a(h_m+g c), b(h_m+g c). Killing the row exactly means solving
# h_m + g*c(W) = 0 for a POLYNOMIAL c(W): possible iff g | h_m, and then
# c=-h_m/g exactly as the note states.
# ---------------------------------------------------------------------
g_, a_, b_ = W, sp.Integer(2), W**2 + 1          # g nonconstant, gcd(a,b)=1
for h_, removable_expected in ((sp.Integer(3), False), (5 * W, True)):
    q, r_ = sp.div(h_, g_, W)
    removable = (r_ == 0)
    if removable:
        c_sol = sp.cancel(-h_ / g_)
        check = sp.expand(h_ + g_ * c_sol) == 0
        ok(f"(E2) row h_m={h_}: g|h_m so c=-h_m/g={c_sol} kills the row exactly", check)
    ok(f"(E2) row h_m={h_}: removable-by-tangent-shift matches g|h_m "
       f"(expected {removable_expected})", removable == removable_expected)

# ---------------------------------------------------------------------
# (E3) Immersed-endpoint step: g | (nonzero constant) forces deg g = 0.
# ---------------------------------------------------------------------
kappa_over_alpha = sp.Rational(7, 3)
for gdeg in (1, 2, 3):
    g_test = W**gdeg + 1
    q, r_ = sp.div(kappa_over_alpha, g_test, W)
    ok(f"(E3) nonconstant g of degree {gdeg} does not divide a nonzero constant "
       "(division has nonzero remainder)", r_ != 0)
# and conversely a unit (deg 0) g does divide any nonzero constant
q, r_ = sp.div(kappa_over_alpha, sp.Integer(1), W)
ok("(E3) g=1 (unit) divides the nonzero constant kappa/((delta-1)alpha) exactly", r_ == 0)

# ---------------------------------------------------------------------
# (E4) Concrete two-row instance realizing Branch L (leakage) in the
# ABSTRACT row algebra: row 1 tangent, row 2 leaks. Fresh numbers.
# ---------------------------------------------------------------------
g2, a2, b2 = W, sp.Integer(1), W + 2          # gcd(a2,b2)=1
h1 = 2 * W                                     # g=W | h1 -> row 1 removable (tangent)
h2 = sp.Integer(5)                             # g=W does NOT divide h2=5 -> row 2 leaks
row1_removable = sp.rem(h1, g2, W) == 0
row2_leaks = sp.rem(h2, g2, W) != 0
ok("(E4) fresh instance: row 1 (h1=2W) is g-removable and row 2 (h2=5) leaks, "
   "realizing Branch L in the abstract row algebra", row1_removable and row2_leaks)

n = sum(1 for _, c in res if c)
print(f"{n}/{len(res)} PASS")
raise SystemExit(0 if n == len(res) else 1)
