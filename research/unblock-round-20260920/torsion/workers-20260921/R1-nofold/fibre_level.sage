# fibre_level.sage NAME "p" "q" j0 : FIBRE-LEVEL test.  For each bad piece i and each
# short monodromy word B (loops around critical values, length <= 2), form the transported
# local factor Y = X_i . B (Artin right action), keep it if it contains a conjugate of g_j0,
# normalize to the unique conjugate K containing g_j0 (tube frame at the fibre level), and
# then test for tuples whether <K_1..K_k> = F_n IN THE FREE GROUP (no curve relations used).
import sys, itertools
from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form
name, p_s, q_s, j0 = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
S.<t> = QQ[]; p = S(p_s); q = S(q_s)
T.<tt,x,y> = QQ[]; R.<X,Y> = QQ[]
F = R(((p(tt) - x).resultant(q(tt) - y, tt))(0, X, Y))
bm, dic, dv, n = braid_monodromy(F)
B = BraidGroup(n); FG = FreeGroup(n)
def tz(w): return list(w.Tietze())
def conj_split(w):
    L = tz(w); i, j = 0, len(L) - 1
    while i < j and L[i] == -L[j]: i += 1; j -= 1
    if i != j or L[i] < 0: return None
    return L[i], L[:i]
pieces = []
for i, b in enumerate(bm):
    for alpha, glist in conjugate_positive_form(b):
        gam = prod(glist) if glist else B.one()
        atz = alpha.Tietze(); strands = sorted(set([abs(a) for a in atz] + [abs(a) + 1 for a in atz]))
        expsum = sum(1 if a > 0 else -1 for a in atz)
        if len(strands) == 2 and expsum == 2: continue   # node
        pieces.append(dict(braid=i, X=[FG.gen(a - 1) * gam^-1 for a in strands]))
print(f"== {name} fibre-level: n={n}, bad pieces={len(pieces)}, j0={j0}")
words = [[]] + [[e] for e in range(1, len(bm)+1)] + [[-e] for e in range(1, len(bm)+1)]
words += [w1 + w2 for w1 in words[1:] for w2 in words[1:]]
def braid_of(word):
    b = B.one()
    for e in word: b = b * (bm[abs(e)-1] if e > 0 else bm[abs(e)-1]^-1)
    return b
cands = []
for pc in pieces:
    opts = {}
    for w in words:
        bw = braid_of(w)
        Ygens = [xg * bw for xg in pc['X']]
        hit = None
        for yg in Ygens:
            cs = conj_split(yg)
            if cs is not None and cs[0] == j0: hit = cs; break
        if hit is None: continue
        v = FG(hit[1]) if hit[1] else FG.one()
        K = tuple(sorted(str(v^-1 * yg * v) for yg in Ygens))
        # record sheet set of the disk
        sheets = tuple(sorted(conj_split(yg)[0] for yg in Ygens))
        if K not in opts: opts[K] = (w, sheets, [v^-1 * yg * v for yg in Ygens])
    cands.append(list(opts.values()))
print("   distinct fibre-level tube groups per bad piece:", [len(c) for c in cands])
G_gap = libgap.FreeGroup(n)
gens_gap = G_gap.GeneratorsOfGroup()
def to_gap(w):
    return libgap.AssocWordByLetterRep(libgap.FamilyObj(G_gap.One()), tz(w))
results = {}
for tup in itertools.product(*cands):
    sheets = [tp[1] for tp in tup]
    star = all(set(a) & set(b) == {j0} for a, b in itertools.combinations(sheets, 2)) and set().union(*[set(s) for s in sheets]) == set(range(1, n+1))
    H = G_gap.Subgroup([to_gap(g) for tp in tup for g in tp[2]])
    idx = libgap.eval("function(F,H) local ct; ct := CosetTableFromGensAndRels(FreeGeneratorsOfGroup(F), [], List(GeneratorsOfGroup(H), UnderlyingElement) : max := 20000, silent := true); if ct = fail then return -1; fi; return IndexCosetTab(ct); end")(G_gap, H)
    key = (star, int(idx))
    results[key] = results.get(key, 0) + 1
    if star and int(idx) != 1:
        print("   STAR but fibre index != 1:", [tp[0] for tp in tup], sheets, idx)
print("   (star?, fibre index [-1 = not finite within 20000]) -> count:", results)
