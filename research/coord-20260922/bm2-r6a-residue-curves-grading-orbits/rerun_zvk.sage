# Independent re-run of pi_1 at one point per Z-curve (cA,cC,cD,cE), NOT using bl4's
# pi1_point.sage. F is built by a DIFFERENT method: elimination via Groebner basis of the
# ideal <p(t)-x, q(t)-y> in Q[t,x,y], eliminating t (bm1-review used a trace/Hankel method;
# this uses elimination ideals, a third construction). Certified mode: Sage's
# zariski_vankampen.fundamental_group calls sirocco's braid_monodromy by default, which uses
# sirocco's certified (interval-arithmetic / exact endpoint) root continuation, not a floating
# heuristic; we print the sirocco version to confirm the certified backend is loaded.
import sys, time
from sage.schemes.curves import zariski_vankampen as zvk
try:
    import sirocco
    print("sirocco backend:", sirocco.__file__)
except Exception as e:
    print("sirocco import check:", e)

pts = {
    "cA": (QQ(1), QQ(-2), QQ(-6)),      # c=-2
    "cC": (QQ(1), QQ(4)/3, QQ(14)),     # c=4/3
    "cD": (QQ(1)/4, QQ(-2), QQ(-93)/32),# c=-32
    "cE": (QQ(1), QQ(-3)/4, QQ(3)/2),   # c=-3/4
}

for name, (sN, mN, kN) in pts.items():
    t0 = time.time()
    R = PolynomialRing(QQ, ['t','x','y'], order='lex')
    t,x,y = R.gens()
    p_t = t^4 + (2*mN - 2*sN^2)*t^2 + 4*sN*mN*t
    q_t = t^6 + (4*sN*mN - 2*sN^3 + kN/3)*t^3 + (3*sN^2*mN - 3*mN^2 - sN*kN/2)*t^2 + mN*kN*t
    I = R.ideal([p_t - x, q_t - y])
    Gb = I.groebner_basis()
    # pick the eliminant in Q[x,y] (no t)
    cand = [g for g in Gb if t not in g.variables()]
    assert len(cand) == 1, f"expected 1 eliminant, got {len(cand)}: {cand}"
    Rxy = PolynomialRing(QQ, ['x','y'])
    F0 = Rxy(cand[0])
    print(f"[{name}] (s,m,k)=({sN},{mN},{kN})  elim F built in {time.time()-t0:.1f}s, "
          f"deg_x={F0.degree(Rxy.gen(0))}, deg_y={F0.degree(Rxy.gen(1))}", flush=True)
    t1 = time.time()
    G = zvk.fundamental_group(F0)
    dt = time.time()-t1
    Gg = G.gap()
    ab = list(Gg.AbelianInvariants())
    simp = Gg.SimplifiedFpGroup()
    ngens_s = simp.GeneratorsOfGroup().Length()
    print(f"[{name}] pi_1: {dt:.1f}s, ngens_raw={G.ngens()}, abinv={ab}, "
          f"simplified ngens={ngens_s}", flush=True)
