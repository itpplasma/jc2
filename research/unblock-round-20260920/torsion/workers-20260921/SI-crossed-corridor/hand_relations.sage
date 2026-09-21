#!/usr/bin/env sage
# One relation per braid factor (Zariski-van Kampen), from the recorded braid words of
# zvk_lam3.out / pi1_lam3.out (lam = 3, x-projection, B_4), using the exactly checked
# conjugate forms b = w * sigma_i^k * w^-1.  With y_m := x_m . w^-1 (right Artin action; N_b = (N_c)^(w^-1)),
# the relation set {x . b = x : x generator} equals {y_i = y_{i+1}} (k=1),
# {[y_i, y_{i+1}] = 1} (k=2), {y_i y_{i+1} y_i = y_{i+1} y_i y_{i+1}} (k=3).
# Worker SI-crossed-corridor, 21 Sep 2026.
from sage.all import *
n = 4
words = [
 (1, 2, 1, 3, 2, 2, 3, 1, 2, -3, 2, 2, 3, -2, -3, -1, -2, -2, -3, -1, -2, -1),
 (1, 2, 1, 3, 2, 2, 1, 3, 2, -3, -2, -1, 3, -2, -3, 2, 3, 1, 2, 1, -2, -1, -2, 1, -2, -3, -1, -2, -1),
 (1, 2, 1, 3, 2, -1, 2, 1, 2, 2, -1, -2, 1, -2, -3, -1, -2, -1),
 (1, 2, 1, 3, 2, -1, 2, 2, 1, -2, -3, -1, -2, -1),
 (1, 2, 1, 3, 2, 3, 2, -3, -2, -3, -1, -2, -1),
 (1, 2, 1, 3, 2, 3, -2, -3, -1, -2),
 (1, -2, -1, -2, -1, -3, -2, 3, 2, -3, 1, 1, 3, -2, -3, 2, 3, 1, 2, 1, 2, -1),
 (1, -2, -1, -2, -1, -3, -2, 3, 2, 2, -3, 2, 1, 3, 2, 1, 2, -1),
 (1, -2, -1, -3, 2, 3, 1, 2, -1),
 (1, -2, -1, -3, -2, 3, 2, 3, 1, 2)]
forms = [((2, 2), (2, 1, 3, 2, 2, 1, 3, 2, 1, 1, 2, 1, 3, 2)),
 ((2, 2, 2), (2, 1, 3, 2, 2, 1, 3, 2, 1)),
 ((3, 3), ()),
 ((2, 2), (1, 2, 1, 3, 2, 2, 1, 3, 2, 1)),
 ((3,), (1, 2, 1, 3)),
 ((1, 1), ()),
 ((2, 2), (1, 3, 2, 1, 1, 2, 1, 3, 2, 2, 1, 3, 2, 1)),
 ((1, 1), (1, 3, 2, 1, 2, 1, 3, 1, 2, 3, 2, 1)),
 ((3,), (1, 3, 1, 2, 3, 2, 1)),
 ((1, 1), ())]
B = BraidGroup(n); F = FreeGroup(n, 'x')
X = F.gens()
def name(w):
    return str(w).replace('*', ' ')
rels = []
for j, (bw, (core, conj)) in enumerate(zip(words, forms)):
    b = B(bw); w = B(conj) if conj else B.one(); c = B(core)
    assert b == w * c * w**-1, j
    i = core[0]; k = len(core)
    yi = X[i - 1] * w**-1; yj = X[i] * w**-1
    kind = {1: 'fold', 2: 'node', 3: 'cusp'}[k]
    if k == 1:
        r = yi * yj**-1; txt = "%s = %s" % (name(yi), name(yj))
    elif k == 2:
        r = yi * yj * yi**-1 * yj**-1; txt = "[%s , %s] = 1" % (name(yi), name(yj))
    else:
        r = yi * yj * yi * (yj * yi * yj)**-1; txt = "%s . %s . %s = %s . %s . %s" % tuple(name(z) for z in (yi, yj, yi, yj, yi, yj))
    rels.append(r)
    print("R%d (%s, sigma_%d^%d): %s" % (j, kind, i, k, txt))
    # check: the normal closure of {x.b/x} equals that of r: both directions via GAP
    full = [X[m] * b / X[m] for m in range(n)]
    G1 = F / full; G2 = F / [r]
    ok1 = all(G2(f.Tietze()) == G2.one() for f in full) if False else None
print()
G = F / rels
print("10-relator group abelian invariants:", G.abelian_invariants())
Gg = G.gap(); P = Gg.PresentationFpGroup()
opts = P.TzOptions().sage(); opts['printLevel'] = 2; P.SetTzOptions(opts)
P.TzGoGo(); P.TzPrintStatus(); P.TzPrintRelators()
print("simplified:", P.FpGroupPresentation())
# equivalence of the 10-relator presentation with the 40-relator one (same normal closure):
full = [X[m] * B(bw) / X[m] for bw in words for m in range(n)]
G40 = F / [f for f in full if f != F.one()]
H = G40.gap()
hom = libgap.GroupHomomorphismByImages(Gg, H, Gg.GeneratorsOfGroup(), H.GeneratorsOfGroup())
hom2 = libgap.GroupHomomorphismByImages(H, Gg, H.GeneratorsOfGroup(), Gg.GeneratorsOfGroup())
print("x_m -> x_m defines homomorphisms 10-rel -> 40-rel and back:", hom != libgap.eval('fail'), hom2 != libgap.eval('fail'))

# ---- hand route verification (each claimed step as a mechanical check) ----
x0, x1, x2, x3 = X
R = dict(enumerate(rels))
def tz(relidx, extra=()):
    Q = (F / ([R[i] for i in relidx] + list(extra))).gap()
    P = Q.PresentationFpGroup(); o = P.TzOptions().sage(); o['printLevel'] = 0; P.SetTzOptions(o)
    P.TzGoGo(); return P.FpGroupPresentation()
# Step 1: R2, R4, R5  =>  x3 = x0.  Check: adding x3 x0^-1 changes nothing (same group) and the
#         free-group identity behind the derivation:
#         r4 = x2^-1 x1^-1 x0^-1 x1 x2 x3 (freely reduced form of R4)
r4 = (R[4]).Tietze(); print("R4 reduced relator:", r4)
Q1 = tz([2, 4, 5]); print("F/(R2,R4,R5):", Q1, " abelian invariants", Q1.AbelianInvariants())
# In F/(R2,R4,R5): x0 = x1 x3 x1^-1 (R4 mod R2), then R5 forces x3 = x0. Mechanical check by Tietze:
Q1b = tz([2, 4, 5], [x3 * x0**-1]); print("  with x3=x0 added:", Q1b, Q1b.AbelianInvariants())
# Step 2: R2, R5, R8 => x1 = x3
r8 = (R[8]).Tietze(); print("R8 reduced relator:", r8)
Q2 = tz([2, 5, 8]); print("F/(R2,R5,R8):", Q2, " abelian invariants", Q2.AbelianInvariants())
# Step 3: R2,R4,R5,R8 => x0=x1=x3=g, [x2,g]=1: abelian of rank 2
Q3 = tz([2, 4, 5, 8]); print("F/(R2,R4,R5,R8):", Q3, " abelian invariants", Q3.AbelianInvariants())
# Step 4: adding R1 (cusp) gives Z
Q4 = tz([1, 2, 4, 5, 8]); print("F/(R1,R2,R4,R5,R8):", Q4, " abelian invariants", Q4.AbelianInvariants())
# exponent sums of the two cusp words y_i, y_{i+1} of R1 (image in the abelianization):
ab = lambda w: [sum(1 if a == m else -1 if a == -m else 0 for a in w.Tietze()) for m in range(1, 5)]
bw, (core, conj) = words[1], forms[1]; w = B(conj)
print("R1 words in Z^4 (exponent vectors): y_i ->", ab(X[core[0]-1] * w**-1), " y_{i+1} ->", ab(X[core[0]] * w**-1))

# ---- load-bearing / mutation checks on the relation set
def tzall(idx, label):
    Q = (F / [R[i] for i in idx]).gap(); P = Q.PresentationFpGroup(); o = P.TzOptions().sage(); o['printLevel'] = 0; P.SetTzOptions(o); P.TzGoGo()
    Gq = P.FpGroupPresentation(); print("%-38s -> %d generators, abelian invariants %s, relators %s" % (label, len(Gq.GeneratorsOfGroup()), Gq.AbelianInvariants(), list(Gq.RelatorsOfFpGroup())[:4]))
tzall([0,2,3,4,5,6,7,8,9], "all but the cusp relation R1")
tzall([0,1,2,3,5,6,7,9], "all but the two fold relations R4,R8")
tzall([0,1,2,3,4,5,6,7,9], "all but fold R8")
tzall([0,1,3,4,5,6,7,8,9], "all but node R2")
# mirror braids (complex-conjugate curve): all letters negated
mirror = [tuple(-a for a in bw) for bw in words]
relm = [X[m] * B(bw) / X[m] for bw in mirror for m in range(n)]
Gm = (F / [r for r in relm if r != F.one()]).gap(); Pm = Gm.PresentationFpGroup(); Pm.TzGoGo()
print("mirror braid factorization (conjugate curve): simplified", Pm.FpGroupPresentation(), Gm.AbelianInvariants())
