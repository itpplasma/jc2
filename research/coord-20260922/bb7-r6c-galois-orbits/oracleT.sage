# Independent segment tracking (no sirocco, no resultant F): fibre over x = {q_a(T): T^4+4T=x}.
# T-roots by mpmath polyroots + nearest-neighbour continuation with adaptive steps; braid words via
# Sage's braid_from_piecewise (shared combinatorics only).  Compares every segment braid.
import sys, numpy as np
name=sys.argv[1]; ri=int(sys.argv[2]); coeffs=[QQ(c) for c in sys.argv[5:]]
A.<z> = QQ[]; mp=A(coeffs); r0=mp.roots(ComplexField(200))[ri][0]
K.<a> = NumberField(mp, embedding=r0)
from sage.schemes.curves.zariski_vankampen import braid_from_piecewise
glist, segs, geombasis, segkeys, d = load("st1_%s.sobj"%name)
am = complex(r0)
def q(T):
    return (T**14+14*T**11+70*T**8+140*T**5+70*T**2) + (-3*am/10)*(T**10+10*T**7+30*T**4+20*T) + am*(T**6+6*T**3+6) + (70-6*am)*T**2
def troots(x): return list(np.roots([1,0,0,4,-x]))
def track(x0,x1):
    x0=complex(CC(x0)); x1=complex(CC(x1))
    s=0.0; Ts=troots(x0)
    pts=[[ (0.0, float(q(T).real), float(q(T).imag)) ] for T in Ts]
    h=1/200.
    while s<1:
        hh=min(h,1-s); new=troots(x0+(s+hh)*(x1-x0))
        # match by nearest neighbour, require unambiguous and small y-motion
        ok=True; perm=[]
        for T in Ts:
            dists=sorted((abs(T-U),j) for j,U in enumerate(new))
            if dists[0][0]*4 > dists[1][0]: ok=False; break
            perm.append(dists[0][1])
        ys_old=[q(T) for T in Ts]; ys_new=[q(new[j]) for j in perm] if ok else None
        if ok and len(set(perm))==len(Ts):
            sepy=min(abs(ys_old[i]-ys_old[j]) for i in range(4) for j in range(i))
            if max(abs(ys_new[i]-ys_old[i]) for i in range(4))*4 > sepy: ok=False
        else: ok=False
        if not ok:
            h=h/2; assert h>1e-12; continue
        s=s+hh; Ts=[new[j] for j in perm]
        for i in range(4): pts[i].append((float(s), float(ys_new[i].real), float(ys_new[i].imag)))
        h=min(h*1.5, 1/50.)
    return [[(QQ(u[0]),QQ(u[1]),QQ(u[2])) for u in st] for st in pts]
bad=0
i0=int(sys.argv[3]); i1=int(sys.argv[4])
for i,(u,v) in list(enumerate(segs))[i0:i1]:
    b0=load("seg_%s_%d.sobj"%(name,i))
    b1=braid_from_piecewise(track(u,v))
    same = (b0.left_normal_form()==b1.left_normal_form()) if b0.parent()==b1.parent() else False
    # strand labelling at the ends is by real-part order in both, so braids are directly comparable
    print("seg",i,"same" if same else "DIFF",b0,"|",b1, flush=True); bad+= (not same)
print(name,"segments",len(segs),"mismatches",bad)
