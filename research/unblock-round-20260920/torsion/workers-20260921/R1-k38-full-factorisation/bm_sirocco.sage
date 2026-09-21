# bm_sirocco.sage NAME "p(t)" "q(t)" [OUTDIR]
# Step 1 of the full-factorisation pipeline: certified braid monodromy (Sage 10.9 / sirocco) of the
# x-projection of the curve t -> (p(t), q(t)), F = Res_t(p - x, q - y) monic of degree deg p in y,
# and Sage's conjugate_positive_form decomposition of every geometric-basis braid beta_i into commuting
# conjugates gamma alpha gamma^-1 of positive braids alpha on consecutive strands.  Only braid-group
# data is written (Tietze words, JSON); every free-group (Artin) computation is done afterwards in
# artin.py, independently of Sage's slow FreeGroup action.  The equality beta_i == gamma alpha gamma^-1
# is checked EXACTLY in the braid group (Sage word problem) and recorded.
import sys, json, time
from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form
name = sys.argv[1]; outdir = sys.argv[4] if len(sys.argv) > 4 else "."
S.<t> = QQ[]
p = S(sys.argv[2]); q = S(sys.argv[3])
T.<tt,x,y> = QQ[]
Fxy = (p(tt) - x).resultant(q(tt) - y, tt)
R.<X,Y> = QQ[]
F = R(Fxy(0, X, Y))
n = p.degree(); s = q.degree()
pp = p.derivative(); qp = q.derivative()
nofold = (gcd(pp, qp).degree() == pp.degree())
print(f"== {name}: p={p} q={q}")
print(f"   deg p={n}, deg q={s}, deg_y F={F.degree(Y)}, monic in y: {F.coefficient({Y: F.degree(Y)}) in QQ}, irreducible={len(F.factor()) == 1 and F.factor()[0][1] == 1}, squarefree={F.is_squarefree()}")
print(f"   p'={pp.factor()}   q'={qp.factor()}   gcd(p',q')={gcd(pp,qp).factor()}   no-fold={nofold}")
t0 = time.time()
bm, dic, dv, d = braid_monodromy(F)
print(f"   braid_monodromy (sirocco): {time.time()-t0:.1f}s, strands={d}, braids={len(bm)}, vertical={dv}")
assert d == n, (d, n)
B = BraidGroup(n)
tot = prod(bm)
totexp = sum(1 if a > 0 else -1 for a in tot.Tietze())
print(f"   total braid exponent sum {totexp} (expected s(n-1) = {s*(n-1)}), total permutation {tot.permutation().cycle_string()}")
out = dict(name=name, p=str(p), q=str(q), n=int(n), s=int(s), nofold=bool(nofold), braids=[], pieces=[])
for i, b in enumerate(bm):
    out["braids"].append([int(a) for a in b.Tietze()])
    cpf = conjugate_positive_form(b)
    for alpha, glist in cpf:
        gam = prod(glist) if glist else B.one()
        exact = bool(gam * alpha * gam^-1 == b)      # exact braid-group word problem
        atz = [int(a) for a in alpha.Tietze()]
        strands = sorted(set([int(abs(a)) for a in atz] + [int(abs(a)) + 1 for a in atz]))
        expsum = int(sum(1 if a > 0 else -1 for a in atz))
        out["pieces"].append(dict(braid=int(i) + 1, alpha=atz, gamma=[int(a) for a in gam.Tietze()], strands=strands,
                                  expsum=expsum, multi=(len(cpf) > 1), exact_conjugation=exact))
        print(f"   braid {i+1}: |beta|={len(b.Tietze())} perm={b.permutation().cycle_string()} piece alpha={alpha} strands={strands} expsum={expsum} |gamma|={len(gam.Tietze())} beta==gamma.alpha.gamma^-1: {exact}" + (" MULTI" if len(cpf) > 1 else ""))
json.dump(out, open(f"{outdir}/{name}_bm.json", "w"), default=int)
print(f"   wrote {outdir}/{name}_bm.json")
