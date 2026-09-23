# Quotient braid monodromy for nodal III* stratum e0=0 (nodal (L)): C1: y^2=x(x+1)^2, C2: y^2=(x-b)(x-b+c1)^2, c1=1+3b/2.
# tau:(x,y)->(x,-y); Y=y^2. Sections: 0:L0={Y=0}, 1:Gf={Y=F1}, 2:Gg={Y=F2}.  Usage: python3 bmq.py b BASE
import cmath, sys
from fractions import Fraction as Fr
b=float(Fr(sys.argv[1])); c1=1+1.5*b
F1=lambda x:x*(x+1)**2; F2=lambda x:(x-b)*(x-b+c1)**2
pts=lambda x:[0j,F1(x),F2(x)]
B=complex(sys.argv[2]) if len(sys.argv)>2 else 0.3-3j
xs=-4*(1+b/2)**2/(4+3*b)
bad={'n1':-1.0,'v1':0.0,'n2':b-c1,'v2':b,'mut':xs}
def seg(a,z,n): return [a+(z-a)*k/n for k in range(n+1)]
def loop(c,r=0.02,n=20000):
    u=(c-B)/abs(c-B); s=c-r*u; th0=cmath.phase(-u)
    pre=seg(B,s,n)
    return pre[:-1]+[c+r*cmath.exp(1j*(th0+2*cmath.pi*k/n)) for k in range(n+1)]+seg(s,B,n)[1:], pre
def braid(P):
    order=sorted(range(3),key=lambda i:pts(P[0])[i].real); word=[]
    for x in P[1:]:
        new=pts(x)
        while True:
            sw=False
            for k in range(2):
                i,j=order[k],order[k+1]
                if new[i].real>new[j].real:
                    word.append((k+1) if new[i].imag<new[j].imag else -(k+1)); order[k],order[k+1]=j,i; sw=True; break
            if not sw: break
    return word,order
o0=sorted(range(3),key=lambda i:pts(B)[i].real)
print("# b=",sys.argv[1],"c1=",c1,"base",B,"order(labels 0:e=L0,1:f=Gf,2:g=Gg by Re):",o0)
for k,c in bad.items():
    P,pre=loop(c); w,o=braid(P); assert o==o0,(k,o)
    wp,op=braid(pre)
    print("# %s c=%.6f loop %s prefix %s order_at_end %s"%(k,c,w,wp,op))
