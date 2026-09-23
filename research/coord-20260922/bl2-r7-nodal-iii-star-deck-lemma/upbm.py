# Independent upstairs oracle: 4-strand braid monodromy of C1 u C2 (no quotient, no RS), nodal III*, al=1:
# C1: y^2=x(x+1)^2,  C2: (y-e0)^2=(x-b)(x-b+c1)^2, c1=1+3b/2.  Ordering by Re(exp(i th) y) (rotated), new base point.
# Usage: python3 upbm.py b e0 > file.g   (writes GAP relators on free gens x1..x4 = strands by position at base)
import numpy as np, cmath, sys
from fractions import Fraction as Q
b=float(Q(sys.argv[1])); e0=float(Q(sys.argv[2])); c1=1+1.5*b
th=0.37; ROT=cmath.exp(1j*th); XB=complex(sys.argv[3]) if len(sys.argv)>3 else -0.43-2.7j
F1=lambda x:x*(x+1)**2; F2=lambda x:(x-b)*(x-b+c1)**2
def roots(x):
    a=cmath.sqrt(F1(x)); d=cmath.sqrt(F2(x)); return [a,-a,e0+d,e0-d]
# bad x: vertical tangents, nodes, mutual points (y linear in x when e0!=0 since F1-F2 is linear)
bad=[0.0,-1.0,b,b-c1]
if e0!=0:
    # y=(F1-F2+e0^2)/(2e0); F1-F2 = A x + B
    A=b*(4+3*b)/4; Bc=b*(1+b/2)**2
    # (A x+B+e0^2)^2/(4e0^2) - x(x+1)^2 = 0  -> cubic
    p=np.polysub(np.polymul([A,Bc+e0**2],[A,Bc+e0**2])/(4*e0**2),[1,2,1,0])
    bad+= [complex(r) for r in np.roots(p)]
else:
    bad+= [-4*(1+b/2)**2/(4+3*b)]
bad=[complex(z) for z in bad]
def track(P):
    cur=roots(P[0]); hist=[cur]
    for x in P[1:]:
        new=roots(x); out=[None]*4; used=set()
        for i in range(4):
            j=min((k for k in range(4) if k not in used), key=lambda k:abs(new[k]-cur[i])); used.add(j); out[i]=new[j]
        sep=min(abs(out[i]-out[j]) for i in range(4) for j in range(i+1,4)); mv=max(abs(out[i]-cur[i]) for i in range(4))
        assert mv<0.3*sep+1e-12,("step",x,mv,sep)
        cur=out; hist.append(cur)
    return hist
def braid(hist):
    key=lambda z:(z*ROT).real; im=lambda z:(z*ROT).imag
    order=sorted(range(4),key=lambda i:key(hist[0][i])); word=[]
    for cur in hist[1:]:
        while True:
            sw=False
            for k in range(3):
                i,j=order[k],order[k+1]
                if key(cur[i])>key(cur[j]):
                    word.append((k+1) if im(cur[i])<im(cur[j]) else -(k+1)); order[k],order[k+1]=j,i; sw=True; break
            if not sw: break
    return word,order
def seg(a,z,n): return [a+(z-a)*k/n for k in range(n+1)]
mind=min(abs(p-q) for i,p in enumerate(bad) for q in bad[i+1:])
r=min(0.02,mind/4)
print("# b=%s e0=%s bad=%s r=%g"%(sys.argv[1],sys.argv[2],[complex(round(z.real,5),round(z.imag,5)) for z in bad],r))
o0=sorted(range(4),key=lambda i:(roots(XB)[i]*ROT).real)
print("# base order labels(0:C1+,1:C1-,2:C2+,3:C2-):",o0)
loops=[]
for c in bad:
    u=(c-XB)/abs(c-XB); s=c-r*u; th0=cmath.phase(-u); n=int(sys.argv[4]) if len(sys.argv)>4 else 20000
    P=seg(XB,s,n)[:-1]+[c+r*cmath.exp(1j*(th0+2*cmath.pi*k/n)) for k in range(n+1)]+seg(s,XB,n)[1:]
    w,o=braid(track(P)); loops.append(w); print("# c=",c,"loop",w)
print("LOOPS := %s;;"%loops)
print("LAB := %s;;"%o0)
