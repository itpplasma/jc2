#!/usr/bin/env sage
# Affine Zariski-van Kampen presentation of pi_1(A^2 \ C_lam) from the certified
# (sirocco) braid monodromy, with an independent Artin-action implementation,
# product-at-infinity check against the exact Puiseux data, and a GAP Tietze
# transcript.  Usage: sage zvk_presentation.sage [lam] [swap]
#   swap = 1 : use the y-projection (F(y,x), fibre coordinate x, B_10).
# Worker SI-crossed-corridor, 21 Sep 2026.  Evidence only (computation).
import sys, time
from sage.all import *
from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form

lam = QQ(sys.argv[1]) if len(sys.argv) > 1 else QQ(3)
swap = (len(sys.argv) > 2 and sys.argv[2] == '1')
R = PolynomialRing(QQ, 't'); t = R.gen()
p = t**4 + 4*t
q = t**10 + 10*t**7 + 30*t**4 + 20*t + lam*(t**6 + 6*t**3) + (6*lam - 20)*t**2
S = PolynomialRing(QQ, ['x', 'y'], order='lex'); x, y = S.gens()
Rt = PolynomialRing(S, 't'); tt = Rt.gen()
F = S((p(tt) - x).resultant(q(tt) - y))
if swap:
    F = F(y, x)          # projection onto the old y-axis; fibre coordinate = old x
if F.polynomial(y).leading_coefficient() != 1:
    F = -F
print("lam =", lam, " swap =", swap, " deg_y F =", F.degree(y), " lc_y =", F.polynomial(y).leading_coefficient())
print("F =", F)
n = F.degree(y)
D = PolynomialRing(QQ, 'x')(F.discriminant(y).univariate_polynomial())
print("disc degree", D.degree(), " factor pattern", [(f.degree(), e) for f, e in D.factor()])

t0 = time.time()
bm = braid_monodromy(F)[0]
print("braid_monodromy time %.1f s, %d braids in B_%d" % (time.time() - t0, len(bm), n))
words = [b.Tietze() for b in bm]
for i, b in enumerate(bm):
    print("braid", i, ":", words[i], " perm", b.permutation(), " expsum", b.exponent_sum())
print("sum of exponent sums =", sum(b.exponent_sum() for b in bm), " (disc degree", D.degree(), ")")

# --- independent Artin action on Tietze words (right action, Sage convention:
#     x_i . s_i = x_i x_{i+1} x_i^-1,  x_{i+1} . s_i = x_i ;  s_i^-1 inverse map)
def freereduce(w):
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)

def inv(w):
    return tuple(-a for a in reversed(w))

def act_gen(w, s):
    # image of the word w (tuple of nonzero ints, generators 1..n) under sigma_s (s>0) or sigma_{-s}^-1
    i = abs(s)
    out = []
    for a in w:
        g = abs(a)
        if s > 0:
            if g == i:
                img = (i, i + 1, -i)
            elif g == i + 1:
                img = (i,)
            else:
                img = (g,)
        else:
            if g == i:
                img = (i + 1,)
            elif g == i + 1:
                img = (-(i + 1), i, i + 1)
            else:
                img = (g,)
        out.extend(img if a > 0 else inv(img))
    return freereduce(tuple(out))

def act_word(w, braidword):
    for s in braidword:
        w = act_gen(w, s)
    return w

Fr = FreeGroup(n)
rels_mine = []
for j, bw in enumerate(words):
    for i in range(1, n + 1):
        img = act_word((i,), bw)
        rels_mine.append(freereduce(img + (-i,)))
rels_sage = [(Fr.gen(i) * bm[j] / Fr.gen(i)).Tietze() for j in range(len(bm)) for i in range(n)]
print("own Artin action agrees with Sage's x*b/x on all %d relations:" % len(rels_sage),
      all(freereduce(a) == freereduce(b) for a, b in zip(rels_mine, rels_sage)))

# --- conjugate-positive form: b = w * s_i^k * w^-1 exactly (braid-group equality)
B = bm[0].parent()
print("conjugate positive forms (b = w * sigma_i^k * w^-1, checked exactly in B_%d):" % n)
for j, b in enumerate(bm):
    cpf = conjugate_positive_form(b)
    desc = []
    for pos, conjlist in cpf:
        w = prod(conjlist, B.one())
        desc.append((tuple(pos.Tietze()), tuple(w.Tietze())))
    ok = (b == prod(prod(cl, B.one()) * a / prod(cl, B.one()) for a, cl in cpf))
    print("  braid", j, "-> [(core, conjugator)]", desc, " exact check b == w core w^-1:", ok)

# --- product at infinity
prod_lr = B.one()
for b in bm:
    prod_lr = prod_lr * b
print("product (left-to-right) perm", prod_lr.permutation(), " expsum", prod_lr.exponent_sum())
def crossing_matrix(b):
    # signed crossings between strands, labelled by initial position (1..n)
    pos = list(range(1, n + 1))  # pos[k] = label at position k
    M = {}
    for s in b.Tietze():
        i = abs(s) - 1
        a, c = pos[i], pos[i + 1]
        key = (min(a, c), max(a, c))
        M[key] = M.get(key, 0) + (1 if s > 0 else -1)
        pos[i], pos[i + 1] = c, a
    return M, pos
P4 = prod_lr**4
M, pos = crossing_matrix(P4)
print("4th power of product: permutation", P4.permutation(), " pairwise signed crossings", sorted(M.items()))

# --- GAP presentation and Tietze transcript
G = Fr / [Fr(list(r)) for r in rels_mine if r]
print("presentation: %d generators, %d nontrivial relators" % (n, len([r for r in rels_mine if r])))
Gg = G.gap()
print("abelian invariants:", Gg.AbelianInvariants())
Pgap = Gg.PresentationFpGroup()
libgap.eval('SetInfoLevel(InfoFpGroup, 0)')
opts = Pgap.TzOptions().sage(); opts['printLevel'] = 2; Pgap.SetTzOptions(opts)
Pgap.TzGoGo()
Pgap.TzPrintStatus()
Pgap.TzPrintRelators()
Gs = Pgap.FpGroupPresentation()
print("simplified group:", Gs, " abelian invariants", Gs.AbelianInvariants())
try:
    print("order:", Gs.Size())
except Exception as e:
    print("order: n/a", e)
