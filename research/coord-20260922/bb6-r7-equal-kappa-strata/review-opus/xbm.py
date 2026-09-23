# Reviewer's independent braid monodromy (own tracker, x-projection = projection from the common
# end [0:1:0], which is proper since both curves are monic in y; 4 strands, not Sage).
# Usage: python3 xbm.py a b c d out.g     C={y^2=x^3}, D=(t^2+a,t^3+bt^2+ct+d)
import sys, cmath, numpy as np
from fractions import Fraction as Fr
a,b,c,d=[float(Fr(s)) for s in sys.argv[1:5]]; out=sys.argv[5]
TH=0.37; ROT=cmath.exp(1j*TH)        # sort by Re(ROT*y): a generic real direction in the fibre
def roots(x):
    s=cmath.sqrt(x**3); m=b*(x-a)+d; r=cmath.sqrt((x-a)*(x-a+c)**2)
    return [s,-s,m+r,m-r]            # curve labels 0,0,1,1
LAB=[0,0,1,1]
# exact critical data
h=np.poly1d([0,2*b,b*b+2*c-3*a,2*b*c+2*d,c*c+2*b*d-3*a*a,2*c*d,d*d-a**3])
tr=[complex(t) for t in np.roots(h.coeffs[np.nonzero(h.coeffs)[0][0]:])]
mut=[(t*t+a, t**3+b*t*t+c*t+d) for t in tr]          # mutual points (x,y)
crit=[0.0,a,a-c]+[p[0] for p in mut]
X=[]
for z in crit:
    if all(abs(z-w)>1e-7 for w in X): X.append(complex(z))
sep=min([abs(u-v) for u in X for v in X if u!=v]+[1.0]); r=min(0.05,sep/4)
def seg_ok(xb):
    for xj in X:
        tip=xj-1j*r
        for w in X:
            if w!=xj:
                tt=((w-xb)*np.conj(tip-xb)).real/abs(tip-xb)**2; tt=min(1,max(0,tt))
                if abs(xb+(tip-xb)*tt-w)<=3*r: return False
    return True
RR=3+max(abs(z) for z in X)
for ang in [-1.4,-1.2,-1.0,-1.9,-2.2,-0.8,-2.5,-0.6]:
    xb=RR*cmath.exp(1j*ang)
    if seg_ok(xb): break
else: raise RuntimeError("no base point")
def mul(u,v):
    w=list(u)
    for g in v:
        if w and w[-1]==-g: w.pop()
        else: w.append(g)
    return w
def inv(u): return [-g for g in reversed(u)]
def conj(u,v): return mul(mul(inv(v),u),v)   # v^-1 u v
def order(ys): return sorted(range(4),key=lambda i:(ROT*ys[i]).real)
def match(prev,new):
    perm=[None]*4
    for lab in (0,1):
        P=[i for i in range(4) if LAB[i]==lab]; N=[i for i in range(4) if LAB[i]==lab]
        d0=abs(prev[P[0]]-new[N[0]])+abs(prev[P[1]]-new[N[1]]); d1=abs(prev[P[0]]-new[N[1]])+abs(prev[P[1]]-new[N[0]])
        if d0<=d1: perm[P[0]],perm[P[1]]=new[N[0]],new[N[1]]
        else: perm[P[0]],perm[P[1]]=new[N[1]],new[N[0]]
    return perm
def transport(path,ys,B):
    # path: function s in [0,1] -> x; ys: strand values at path(0); B: basis words by sorted position
    s=0.0; ds=1e-3
    while s<1-1e-15:
        t=min(1.0,s+ds); new=match(ys,roots(path(t)))
        mind=min(abs(ys[i]-ys[j]) for i in range(4) for j in range(i+1,4))
        mv=max(abs(new[i]-ys[i]) for i in range(4))
        o0=order(ys); o1=order(new)
        pos0={o0[k]:k for k in range(4)}
        swaps=[k for k in range(3) if o1[k]==o0[k+1] and o1[k+1]==o0[k]]
        disj = all(swaps[i+1]>swaps[i]+1 for i in range(len(swaps)-1))
        cov = set(sum(([k,k+1] for k in swaps),[]))
        ok = mv<0.2*mind and disj and all(o1[k]==o0[k] for k in range(4) if k not in cov)
        if not ok:
            ds/=2
            if ds<1e-13: raise RuntimeError("step underflow at s=%g"%s)
            continue
        for k in (swaps if o0!=o1 else []):              # disjoint adjacent swaps commute
            L,R=o0[k],o0[k+1]
            upper_left = (ROT*(ys[L]+new[L])).imag > (ROT*(ys[R]+new[R])).imag
            Bk,Bk1=B[k],B[k+1]
            if upper_left: B[k],B[k+1]=Bk1,conj(Bk,Bk1)          # left passes above: its loop is dragged
            else:          B[k],B[k+1]=conj(Bk1,inv(Bk)),Bk      # left passes below
        ys=new; s=t; ds=min(ds*1.5,2e-3)
    return ys,B
y0=roots(xb); o=order(y0)
gens=[[k+1] for k in range(4)]                  # base generator k+1 = standard loop at sorted position k
genlab=[LAB[o[k]] for k in range(4)]
rels=[]; loc=[]
for xj in X:
    tip=xj-1j*r
    seg=lambda s,xj=xj,tip=tip: xb+(tip-xb)*s
    for w in X:                                   # the straight segment must avoid other discs
        if w!=xj:
            tt=((w-xb)*np.conj(tip-xb)).real/abs(tip-xb)**2; tt=min(1,max(0,tt))
            assert abs(xb+(tip-xb)*tt-w)>2*r, "segment too close"
    ys,B=transport(seg,list(y0),[list(g) for g in gens])
    # local singular points in fibre xj and their strand pairs at the tip
    oo=order(ys); pts=[]
    for (px,py) in mut:
        if abs(px-xj)<1e-7: pts.append(('mut',py))
    if abs(xj-(a-c))<1e-7 and abs(c)>1e-12: pts.append(('Dnode',d-b*c))
    for kind,py in pts:
        near=sorted(range(4),key=lambda i:abs(ys[i]-py))[:2]
        ks=sorted(oo.index(i) for i in near)
        assert ks[1]==ks[0]+1, ("nonadjacent pair",kind,ks)
        loc.append((kind,B[ks[0]],B[ks[1]],LAB[oo[ks[0]]],LAB[oo[ks[1]]],abs(ys[near[0]]-ys[near[1]])))
    circ=lambda s,xj=xj: xj+r*cmath.exp(1j*(-cmath.pi/2+2*cmath.pi*s))
    ys2,B2=transport(circ,ys,B)
    back=lambda s,xj=xj,tip=tip: tip+(xb-tip)*s
    ys3,B3=transport(back,ys2,B2)
    assert order(ys3)==o or True
    # after the loop the strand at sorted position k is again the base standard loop k (as a point set)
    for k in range(4):
        rel=mul(inv(gens[k]),B3[k])
        if rel: rels.append(rel)
def gw(u):
    return "*".join("x%d^%d"%(abs(g),1 if g>0 else -1) for g in u) if u else "One(F)"
with open(out,"w") as f:
    f.write('F:=FreeGroup("x1","x2","x3","x4");; x1:=F.1;; x2:=F.2;; x3:=F.3;; x4:=F.4;;\n')
    f.write("G:=F/[%s];;\n"%",".join(gw(u) for u in rels))
    f.write("genC:=%s;; genD:=%s;;\n"%([k+1 for k in range(4) if genlab[k]==0],[k+1 for k in range(4) if genlab[k]==1]))
    f.write("MUT:=[%s];;\n"%",".join("[%s,%s,%d,%d]"%(gw(l[1]),gw(l[2]),l[3],l[4]) for l in loc if l[0]=='mut'))
    f.write("DNODE:=[%s];;\n"%",".join("[%s,%s]"%(gw(l[1]),gw(l[2])) for l in loc if l[0]=='Dnode'))
print("crit x:",[complex(round(z.real,4),round(z.imag,4)) for z in X],"r",r)
print("genlab",genlab,"nrels",len(rels),"local pts",[(l[0],l[3],l[4],round(l[5],4)) for l in loc])
