# Reviewer oracle 2: pi_1 at a DIFFERENT orbit point of each curve than bl4/author used,
# after a generic linear change of plane coordinates (different braid monodromy input).
# F built by Sage resultant over Q[x,y] from p,q at the numeric point.
import sys, time
from sage.schemes.curves import zariski_vankampen as zvk
name=sys.argv[1]; sN,mN,kN=[QQ(a) for a in sys.argv[2:5]]
A.<t> = QQ[]
R.<x,y> = QQ[]
p = t^4+(2*mN-2*sN^2)*t^2+4*sN*mN*t
q = t^6+(4*sN*mN-2*sN^3+kN/3)*t^3+(3*sN^2*mN-3*mN^2-sN*kN/2)*t^2+mN*kN*t
S.<T> = R[]
F = (p.change_ring(R)(T)-x).resultant(q.change_ring(R)(T)-y)
F = R(F)
G = F(y, x) if len(sys.argv)<6 else F(x+y/5, y)   # default: swap projection (6 strands over y); optional shear
c = kN - 6*sN*(sN^2+mN)
t0=time.time(); H = zvk.fundamental_group(G); Hg=H.gap(); Sg=Hg.SimplifiedFpGroup()
print(f"[{name}] (s,m,k)=({sN},{mN},{kN}) id12-defect={c} m/s^2={mN/sN^2 if sN!=0 else 'inf'} "
      f"sqfree={F.is_squarefree()} degx,degy={F.degree(x)},{F.degree(y)} "
      f"ngens_simpl={Sg.GeneratorsOfGroup().Length()} nrels={Sg.RelatorsOfFpGroup().Length()} "
      f"abinv={list(Hg.AbelianInvariants())} {time.time()-t0:.1f}s", flush=True)
