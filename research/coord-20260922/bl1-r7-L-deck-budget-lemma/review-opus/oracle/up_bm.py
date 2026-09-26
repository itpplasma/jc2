# Independent oracle: upstairs 4-strand braid monodromy of C u D, C: y^2=x^3, D: y^2=(x+1)^2(x-2),
# projection to x, no quotient, no Reidemeister-Schreier. Ordering by Re(exp(i th) y), generic th.
import numpy as np, cmath, sys
th=0.37; ROT=cmath.exp(1j*th)
g=lambda x:(x+1)**2*(x-2)
def roots(x):
    a=cmath.sqrt(x**3); b=cmath.sqrt(g(x)); return [a,-a,b,-b]   # labels 0:C+,1:C-,2:D+,3:D-
XB=-0.43-2.7j   # base point (different from the author's 0.3-3i)
def track(P):
    cur=roots(P[0]); hist=[cur]
    for x in P[1:]:
        new=roots(x); out=[None]*4; used=set()
        for i in range(4):
            j=min((k for k in range(4) if k not in used), key=lambda k:abs(new[k]-cur[i])); used.add(j); out[i]=new[j]
        # guard: step must be small relative to separation
        sep=min(abs(out[i]-out[j]) for i in range(4) for j in range(i+1,4))
        mv=max(abs(out[i]-cur[i]) for i in range(4))
        assert mv<0.3*sep+1e-12, ("step too big",x,mv,sep)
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
def seg(a,b,n): return [a+(b-a)*k/n for k in range(n+1)]
def loop(c,r,n=20000):
    u=(c-XB)/abs(c-XB); s=c-r*u; th0=cmath.phase(-u)
    P=seg(XB,s,n)[:-1]+[c+r*cmath.exp(1j*(th0+2*cmath.pi*k/n)) for k in range(n+1)]+seg(s,XB,n)[1:]
    pre=seg(XB,s,n)
    return P,pre
crit=[0,-1,2,-2/3]; r={0:0.02,-1:0.02,2:0.02,-2/3:0.01}
o0=sorted(range(4),key=lambda i:(roots(XB)[i]*ROT).real)
print("# base order (labels 0:C+,1:C-,2:D+,3:D-):",o0)
for c in crit:
    P,pre=loop(c,r[c]); w,o=braid(track(P)); wp,op=braid(track(pre))
    ye=track(pre)[-1]
    print("# c=",c,"loop",w,"prefix",wp,"order_at_end",op,"yend",[complex(round(z.real,4),round(z.imag,4)) for z in ye])
