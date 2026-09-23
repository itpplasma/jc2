import sys, time
from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
a3val = QQ(sys.argv[1])
a5val = -3*a3val/10
a1val = 70-6*a3val
R = PolynomialRing(QQ,'t'); t = R.gen()
p = t**4+4*t
q = t**14+14*t**11+70*t**8+140*t**5+70*t**2 \
    + a5val*(t**10+10*t**7+30*t**4+20*t) \
    + a3val*(t**6+6*t**3+6) \
    + a1val*t**2
S2 = PolynomialRing(QQ,['x','y']); x,y = S2.gens()
Rt = PolynomialRing(S2,'Tt'); Tt = Rt.gen()
F = S2((p(Tt)-x).resultant(q(Tt)-y))
Fs = F(y,x)  # swap: project onto x-axis with fibre in y-var name but poly swapped => B_10 fibre... actually swap as in template
lc = Fs.polynomial(y).leading_coefficient(); Fn = S2(Fs*QQ(1)/lc)
t0=time.time()
bm = braid_monodromy(Fn)[0]
print("y-proj(swap) braid_monodromy time %.1f s, %d braids, sum expsum=%s" % (time.time()-t0, len(bm), sum(b.exponent_sum() for b in bm)))
G = fundamental_group_from_braid_mon(bm)
G2 = G.simplified()
print("y-proj G simplified:", G2, " abelian_invariants:", G2.abelian_invariants())
