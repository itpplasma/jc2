# Braid monodromy of the Z/2-quotient curve Y*(Y-f)*(Y-g)=0, f=x^3, g=(x+1)^2(x-2)
# (image of C={y^2=x^3} u D_L={y^2=(x+1)^2(x-2)} under (x,y)->(x,Y=y^2); a=2 normalisation).
# Output: GAP presentation of Gamma=pi_1(C^2 - L0 u Gf u Gg), generators ordered by real part at base.
import cmath
f=lambda x:x**3
g=lambda x:(x+1)**2*(x-2)
pts=lambda x:[0j,f(x),g(x)]           # labels 0:L0, 1:Gf (C), 2:Gg (D)
B=0.3-3j                               # base point
bad=[0,-1,2,-2/3]
def path(c,r=0.05,n=4000):
    d=(c-B); u=d/abs(d); s=c-r*u
    P=[B+(s-B)*k/n for k in range(n)]
    th0=cmath.phase(-u)
    P+=[c+r*cmath.exp(1j*(th0+2*cmath.pi*k/n)) for k in range(n+1)]   # counterclockwise
    P+=[s+(B-s)*k/n for k in range(n+1)]
    return P
def braid(P):
    # track labelled points, record Artin generators when real-order adjacent pair swaps
    cur=pts(P[0]); order=sorted(range(3),key=lambda i:cur[i].real); word=[]
    for x in P[1:]:
        new=pts(x)
        # match continuity: labels are sections, so identity matching
        norder=sorted(range(3),key=lambda i:new[i].real)
        while norder!=order:
            for k in range(2):
                i,j=order[k],order[k+1]
                if new[i].real>new[j].real:
                    # i,j swap; sign by imaginary parts at crossing: i passes in front(below) of j?
                    sgn = 1 if new[i].imag < new[j].imag else -1
                    word.append(sgn*(k+1)); order[k],order[k+1]=j,i; break
        cur=new
    return word,order
w0=sorted(range(3),key=lambda i:pts(B)[i].real)
print("# base order (labels by real part):",w0)
res={}
for c in bad:
    w,o=braid(path(c)); assert o==w0; res[c]=w; print("# c=",c," braid",w)
