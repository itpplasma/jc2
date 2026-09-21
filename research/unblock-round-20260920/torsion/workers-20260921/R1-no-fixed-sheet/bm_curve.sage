# bm_curve.sage NAME "p(t)" "q(t)"  -> NAME_data.g (GAP input) + stdout summary
# Zariski-van Kampen braid monodromy of the x-projection of t -> (p(t), q(t)),
# local free factors X_i of every singular-fibre piece (Sage's
# conjugate_positive_form), cluster sheets S_i, conjugators v_j with
# X_i containing v_j g_j v_j^-1, and the monodromy cocycle
# g_j * beta_i = c_{ij} g_{pi_i(j)} c_{ij}^-1.  Same exact model as the
# R1-nofold packet (blob 90e3ed95), rewritten here; folds (expsum 1) allowed.
import sys, time
from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form
name = sys.argv[1]
S.<t> = QQ[]
p = S(sys.argv[2]); q = S(sys.argv[3])
T.<tt,x,y> = QQ[]
Fxy = (p(tt) - x).resultant(q(tt) - y, tt)
R.<X,Y> = QQ[]
F = R(Fxy(0, X, Y))
n = p.degree(); s = q.degree()
pp = p.derivative(); qp = q.derivative()
print(f"== {name}: deg p={n}, deg q={s}, gcd(n,s)={gcd(n,s)}, deg_y F={F.degree(Y)}, F factors={len(F.factor())}, squarefree={F.is_squarefree()}")
print("   gcd(p',q') =", gcd(pp, qp).factor(), "  p' =", pp.factor(), "  q' =", qp.factor())
t0 = time.time()
bm, dic, dv, d = braid_monodromy(F)
print(f"   braid_monodromy: {time.time()-t0:.1f}s, strands={d}, braids={len(bm)}")
assert d == n, (d, n)
B = BraidGroup(n); FG = FreeGroup(n)
delta_s = prod([B.gen(i) for i in range(n-1)])^s
tot = prod(bm)
print("   total braid == (s_1..s_{n-1})^s :", tot == delta_s, "  exponent sum", sum(1 if a > 0 else -1 for a in tot.Tietze()), "vs", s*(n-1))

def tz(w):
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

out = [f"n := {n};;"]
rels = []; braids_info = []
for i, b in enumerate(bm):
    perm, cj = perm_and_conj(b)
    braids_info.append((perm, cj))
    for j in range(n):
        rels.append(tz((FG.gen(j))^-1 * (FG.gen(j) * b)))
out.append("rels := " + str(rels).replace("[]", "[ ]") + ";;")
out.append("braid_perm := " + str([bi[0] for bi in braids_info]) + ";;")
out.append("braid_conj := " + str([bi[1] for bi in braids_info]).replace("[]", "[ ]") + ";;")
pieces = []
for i, b in enumerate(bm):
    cpf = conjugate_positive_form(b)
    for alpha, glist in cpf:
        gam = prod(glist) if glist else B.one()
        assert gam * alpha * gam^-1 == b or len(cpf) > 1
        atz = alpha.Tietze()
        strands = sorted(set([abs(a) for a in atz] + [abs(a) + 1 for a in atz]))
        expsum = sum(1 if a > 0 else -1 for a in atz)
        Xg = [FG.gen(a - 1) * gam^-1 for a in strands]
        Sinfo = [conj_split(xg) for xg in Xg]
        pieces.append(dict(braid=i, strands=strands, expsum=expsum, alpha=str(alpha), gamma=str(gam),
                           X=[tz(xg) for xg in Xg], S=[k for k, v in Sinfo], v=[v for k, v in Sinfo],
                           multi=(len(cpf) > 1)))
print("   pieces (braid, strands, expsum, local braid, cluster S, multi?):")
for pc in pieces:
    print("     ", pc['braid'], pc['strands'], pc['expsum'], pc['alpha'], "S=", pc['S'], "MULTI" if pc['multi'] else "")
out.append("pieces := [")
for pc in pieces:
    out.append(f"  rec(braid:={pc['braid']+1}, m:={len(pc['strands'])}, expsum:={pc['expsum']}, X:={pc['X']}, S:={pc['S']}, v:={pc['v']}),")
out.append("];;")
open(f"{name}_data.g", "w").write("\n".join(out).replace("[]", "[ ]") + "\n")
print(f"   wrote {name}_data.g")
