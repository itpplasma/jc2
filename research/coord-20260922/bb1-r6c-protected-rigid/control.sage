# Positive control for the pipeline: the r=1 wall pair (t^2, t^4+t^3), whose complement group is B_3
# (registry line 172, C/146).  Same sirocco braid monodromy + own Artin action + GAP.
from sage.all import *
from sage.schemes.curves.zariski_vankampen import braid_monodromy
R = PolynomialRing(QQ,'t'); t = R.gen()
p = t**2; q = t**4 + t**3
S = PolynomialRing(QQ,['x','y']); x, y = S.gens(); Rt = PolynomialRing(S,'T'); T = Rt.gen()
F = S((p(T)-x).resultant(q(T)-y)); F = S(F/F.polynomial(y).leading_coefficient())
bm = braid_monodromy(F)[0]; save(bm, "bm_control.sobj")
print("F =", F, " braids", [b.Tietze() for b in bm])
