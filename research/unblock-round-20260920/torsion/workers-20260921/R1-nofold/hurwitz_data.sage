# nofold_bm.sage NAME "p(t)" "q(t)"  -> NAME_data.g (GAP input) + stdout summary
# Extracts the Zariski-van Kampen braid monodromy of the x-projection of the
# parametrized curve t -> (p(t), q(t)), the local free factors X_i of each
# singular fibre piece (Sage conjugate_positive_form), the cluster sheets S_i,
# the conjugators v_j (X_i contains v_j g_j v_j^-1), and the monodromy
# conjugator cocycle g_j * beta_i = c_{ij} g_{pi_i(j)} c_{ij}^-1.
import sys
from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form
name = sys.argv[1]
moves = [int(m) for m in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[4] else []
S.<t> = QQ[]
p = S(sys.argv[2]); q = S(sys.argv[3])
T.<tt,x,y> = QQ[]
Fxy = (p(tt) - x).resultant(q(tt) - y, tt)
R.<X,Y> = QQ[]
F = R(Fxy(0, X, Y))
n = p.degree(); s = q.degree()
print(f"== {name}: deg p={n}, deg q={s}, gcd={gcd(n,s)}, deg_y F={F.degree(Y)}, F factors: {len(F.factor())}, squarefree: {F.is_squarefree()}")
# no-fold check: every root of p' is a root of q'
pp = p.derivative(); qp = q.derivative()
print("   no-fold (p' | q'):", (qp % pp) == 0, "  p' =", pp.factor(), " q'/p' =", (qp // pp) if (qp % pp)==0 else None)
bm, dic, dv, d = braid_monodromy(F)
bm = list(bm)
for mv in moves:
    i = abs(mv) - 1
    a, b = bm[i], bm[i+1]
    if mv > 0: bm[i], bm[i+1] = b, b^-1 * a * b
    else:      bm[i], bm[i+1] = a * b * a^-1, a
print("   Hurwitz moves applied:", moves)
assert d == n, (d, n)
B = BraidGroup(n); FG = FreeGroup(n)
print(f"   strands={d}, braids={len(bm)}")

def tz(w):  # Tietze tuple of a free group element
    return list(w.Tietze())

def conj_split(w):
    """w must be v * x_k * v^-1 (k>0). Return (k, v_tietze)."""
    L = tz(w)
    i, j = 0, len(L) - 1
    while i < j and L[i] == -L[j]:
        i += 1; j -= 1
    assert i == j and L[i] > 0, ("not a positive-meridian conjugate", L)
    return L[i], L[:i]

def perm_and_conj(b):
    perm = []; cj = []
    for j in range(n):
        k, v = conj_split(FG.gen(j) * b)
        perm.append(k); cj.append(v)
    return perm, cj

out = []
out.append(f"n := {n};;")
rels = []
braids_info = []
for i, b in enumerate(bm):
    perm, cj = perm_and_conj(b)
    braids_info.append((perm, cj))
    for j in range(n):
        rels.append(tz((FG.gen(j))^-1 * (FG.gen(j) * b)))
out.append("rels := " + str(rels).replace("[]", "[ ]") + ";;")
out.append("braid_perm := " + str([bi[0] for bi in braids_info]) + ";;")
out.append("braid_conj := " + str([bi[1] for bi in braids_info]) + ";;")
# local pieces
pieces = []
for i, b in enumerate(bm):
    cpf = conjugate_positive_form(b)
    for alpha, glist in cpf:
        gam = prod(glist) if glist else B.one()
        assert gam * alpha * gam^-1 == b or len(cpf) > 1
        atz = alpha.Tietze()
        strands = sorted(set([abs(a) for a in atz] + [abs(a) + 1 for a in atz]))
        expsum = sum(1 if a > 0 else -1 for a in atz)
        aperm = alpha.permutation()
        Xg = [FG.gen(a - 1) * gam^-1 for a in strands]
        Sinfo = []
        for xg in Xg:
            k, v = conj_split(xg)
            Sinfo.append((k, v))
        pieces.append(dict(braid=i, strands=strands, expsum=expsum, alpha=str(alpha), gamma=str(gam),
                           X=[tz(xg) for xg in Xg], S=[k for k, v in Sinfo], v=[v for k, v in Sinfo]))
print("   pieces (braid index, strands of local braid, exponent sum, local braid, cluster sheets):")
for pc in pieces:
    print("     ", pc['braid'], pc['strands'], pc['expsum'], pc['alpha'], "S=", pc['S'])
out.append("pieces := [")
for pc in pieces:
    out.append(f"  rec(braid:={pc['braid']+1}, m:={len(pc['strands'])}, expsum:={pc['expsum']}, X:={pc['X']}, S:={pc['S']}, v:={pc['v']}),")
out.append("];;")
open(f"{name}_data.g", "w").write("\n".join(out).replace("[]", "[ ]") + "\n")
print(f"   wrote {name}_data.g")
