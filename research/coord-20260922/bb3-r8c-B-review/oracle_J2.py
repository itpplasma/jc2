# Reviewer oracle for (J2). Independent of check_j2.py: partitions by recursion, intrinsic Z-basis of Lambda by
# extended Euclid (no box), core-order residues derived analytically as {+-(v.h) + 13k}, and an H_1-order test of the
# genus-one splitting V~_1 u X' in intrinsic coordinates.
from math import gcd
def parts(n,allowed,k,mx=None):   # multisets of k parts from allowed summing to n, nonincreasing
    mx=max(allowed) if mx is None else mx
    if k==0: return [()] if n==0 else []
    return [(p,)+r for p in sorted(allowed,reverse=True) if p<=mx and p<=n for r in parts(n-p,allowed,k-1,p)]
menu={"R9":(1,1),"M9":(1,4),"M18":(2,2),"M36":(4,1)}
BASE=6; HOLES=2-BASE*(0-(1-1/3))   # chi(B') = 6*chi^orb(annulus, cone 3) = -4 -> genus 0 sphere with 6 holes
HOLES=int(round(HOLES)); print("base degree",BASE,"holes",HOLES)
degp=[];assign=[]
for b in range(1,HOLES):
    a=HOLES-b
    outs=[o for o in parts(BASE,range(1,BASE+1),a) if 1 in o]
    ins=parts(BASE,[1,2,4],b)
    for o in outs:
        for i in ins:
            degp.append((a,o,i))
            # menu labels: degree 1 -> R9 or M9 ; 2 -> M18 ; 4 -> M36
            n1=i.count(1)
            for m9 in range(n1+1): assign.append((a,o,i,m9))
print("degree patterns",len(degp),"assignments",len(assign))
# lattice: Lambda={(x,y): y=3x mod 9}; intrinsic Z-basis starting at muV=(2,-3)
det=lambda u,v:u[0]*v[1]-u[1]*v[0]
muV=(2,-3); h=(27,18)
assert (muV[1]-3*muV[0])%9==0 and (h[1]-3*h[0])%9==0
# basis of Lambda: (1,3),(0,9); write muV=(1,3)*p+(0,9)*s with p=2, s=(-3-6)/9=-1 ; complete (p,s)=(2,-1) to SL2 via ext. Euclid
p,s=2,(-3-6)//9
def eg(a,b):
    if b==0: return (a,1,0)
    g,x,y=eg(b,a%b); return (g,y,x-(a//b)*y)
g,x,y=eg(p,s); assert g in (1,-1)
# (p,s) and (-y*g, x*g) have det 1 in coefficient space -> v = (1,3)*(-y*g)+(0,9)*(x*g)
cy,cx=-y*g,x*g; v=(cy,3*cy+9*cx); assert (v[1]-3*v[0])%9==0
I=lambda u,w: det(u,w)//9     # intersection form on H_1(T~) (F_* scales it by deg 9)
assert I(muV,v) in (1,-1), I(muV,v)
A=I(h,v)//I(muV,v); B=I(muV,h)//I(muV,v)   # h = A muV + B v
assert (A*muV[0]+B*v[0],A*muV[1]+B*v[1])==h
print("muV.h~2 =",I(muV,h)," h~2 = %d muV + %d v, so h~2 = %d muV mod %d"%(A,B,A%abs(B),abs(B)))
alpha=abs(B)
# every meridian muX with |muX.muV|=1 is +-v + k muV ; so muX.h = +-(v.h) + k(muV.h)
vh=I(v,h); res=sorted({(sg*vh)%alpha for sg in (1,-1)})
print("allowed core orders mod 13:",res)
# H_1-order check: for q in 1..30 does there exist muX with |muX.muV|=1 (splitting of S3) and |muX.h|=q ?
ok=[q for q in range(1,31) if any(abs(sg*vh+k*I(muV,h))==q for sg in (1,-1) for k in range(-10,11))]
print("q<=30 realising a Heegaard complement:",ok)
cone=lambda lab: menu[lab][1]
alive=[]
for a,o,i,m9 in assign:
    labs=[]; n1=0
    for d in i:
        if d==1: labs.append("M9" if n1<m9 else "R9"); n1+=1
        else: labs.append({2:"M18",4:"M36"}[d])
    cones=[cone(l) for l in labs if cone(l)>1]
    if len(cones)>=2: why="dead(>=3 exc)"
    elif len(cones)==1: why="dead(q=%d)"%cones[0] if cones[0]%alpha not in res else "alive(inner q)"
    else: why="alive: one of %d outer cores q=+-6 mod 13"%(a-1) if a>=2 else "dead"
    if why.startswith("alive"): alive.append((a,o,tuple(labs)))
    print(" ",a,o,tuple(labs),why)
print("survivors",len(alive),alive)
print("outer torus lattice: |det(h1,h2)| =",abs(det((2,3),(3,2))),"-> index of <9h2,o h1> = 45o, so 9d | 45o")
