# bm_k38_direct.sage : braid monodromy + local pieces of the normalized (3,8) member, minimal driver
# (same computation as bm_curve.sage; the generic driver did not terminate on this curve within 600 s
#  while this direct form, identical to the torsion lane's call, takes seconds).
import time
from sage.schemes.curves.zariski_vankampen import conjugate_positive_form
import sys
name = sys.argv[1] if len(sys.argv) > 1 else "K38n"
S.<xi> = QQ[]
p = 4*xi^3 - 3*xi; q = 16*xi^8 - 32*xi^7 + 8*xi^5 + 14*xi^4 - 8*xi^2 + xi
if name == "A6p":   # cross-check of the pieces-derived presentation on the A_6 curve (must give Z again)
    p = xi^4 + xi^3 + xi^2; q = xi^5 + xi^4/2
Rr.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]
F = Rr((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
n = p.degree(); s = q.degree()
C = Curve(F); t0 = time.time(); bm = C.braid_monodromy(); print(f"C.braid_monodromy(): {len(bm)} braids, {time.time()-t0:.1f}s")
d = bm[0].parent().strands(); assert d == n
B = BraidGroup(n); FG = FreeGroup(n)
tot = prod(bm)
print("   exponent sum", sum(1 if a > 0 else -1 for a in tot.Tietze()), "vs", s*(n-1))
def tz(w): return list(w.Tietze())
def conj_split(w):
    L = tz(w); i, j = 0, len(L) - 1
    while i < j and L[i] == -L[j]: i += 1; j -= 1
    assert i == j and L[i] > 0, ("not a positive-meridian conjugate", L)
    return L[i], L[:i]
# The relators of a piece b = gamma alpha gamma^-1 are the LOCAL relation of alpha in the transported
# meridians X_k = g_k . gamma^-1 (x = x.b for x in the basis g_k.gamma^-1; the Artin action of the full
# braid word on generators, used by bm_curve.sage, does not terminate in Sage for the s^9 piece here):
#   m = 2h+1: X_2 = (X_1 X_2)^h X_1 (X_1 X_2)^-h ;  m = 2: [X_1, X_2] = 1 ;  m = 1: X_1 = X_2.
def local_relator(Xg, m):
    X1, X2 = Xg[0], Xg[1]; W = X1 * X2
    if m % 2 == 1:
        h = (m - 1) // 2
        return X2^-1 * W^h * X1 * W^-h
    elif m == 2:
        return X1^-1 * X2^-1 * X1 * X2
    else:
        h = m // 2
        return X1^-1 * W^h * X1 * W^-h
out = [f"n := {n};;"]; rels = []
braid_perm = []; braid_conj = []   # cocycle not computed in this driver (not needed for the chain configuration)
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
        assert len(strands) == 2
        rels.append(tz(local_relator(Xg, expsum)))
        pieces.append(dict(braid=i, strands=strands, expsum=expsum, alpha=str(alpha), X=[tz(xg) for xg in Xg],
                           S=[k for k, v in Sinfo], v=[v for k, v in Sinfo], multi=(len(cpf) > 1)))
print("   pieces (braid, strands, expsum, local braid, cluster S, multi?):")
for pc in pieces: print("     ", pc['braid'], pc['strands'], pc['expsum'], pc['alpha'], "S=", pc['S'], "MULTI" if pc['multi'] else "")
out.append("rels := " + str(rels).replace("[]", "[ ]") + ";;")
out.append("braid_perm := [ ];;"); out.append("braid_conj := [ ];;")
out.append("pieces := [")
for pc in pieces:
    out.append(f"  rec(braid:={pc['braid']+1}, m:={len(pc['strands'])}, expsum:={pc['expsum']}, X:={pc['X']}, S:={pc['S']}, v:={pc['v']}),")
out.append("];;")
open(f"{name}_data.g", "w").write("\n".join(out).replace("[]", "[ ]") + "\n")
print(f"   wrote {name}_data.g")
