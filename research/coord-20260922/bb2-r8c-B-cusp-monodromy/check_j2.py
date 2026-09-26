# bb2 row 8c (N)/(1,9) j=2 checkpoint. Inputs (IPWS, w10r3 review-opus / bb1 Q27 review):
# F(mu_V)=(2,-3), F(h~_2)=(27,18)=9*h_2, h_1=(2,3), Lambda(T~)={y=3x mod 9}; inner menu name:(base deg, cone).
from itertools import combinations_with_replacement as cwr
from fractions import Fraction
from math import gcd
det=lambda a,b:a[0]*b[1]-a[1]*b[0]
menu={"R9":(1,1),"M9":(1,4),"M18":(2,2),"M36":(4,1)}
j=2; D=3*j; holes=int(2-D*Fraction(-2,3))
pats=[]
for a in range(1,holes):
    b=holes-a
    for outer in cwr(range(1,D+1),a-1):
        if 1+sum(outer)!=D: continue
        for inner in cwr(sorted(menu),b):
            if sum(menu[x][0] for x in inner)==D: pats.append((a,(1,)+outer,inner))
degpats=sorted({(a,o,tuple(sorted(menu[x][0] for x in i))) for a,o,i in pats})
print("j=2 degree patterns:",len(degpats)); [print("  ",p) for p in degpats]
# Path 1 (congruence): Seifert invariant of V~_1 in the h~_2 fibration from lattice coordinates.
inL=lambda v:(v[1]-3*v[0])%9==0
e1=(2,-3); e2=next((x,y) for x in range(-9,10) for y in range(-40,41) if inL((x,y)) and det(e1,(x,y))==9)
H=(27,18); A=Fraction(det(H,e2),9); B=Fraction(det(e1,H),9)   # H = A e1 + B e2
alpha=abs(int(B)); hmod=int(A)%alpha
okq=lambda q: gcd(q,alpha)==1 and q%alpha in (hmod,alpha-hmod)   # mu_X.mu_V=+-1 => mu_X.h = +-hmod mod alpha
# Path 2 (box search): exists mu_X in Lambda, |det(mu_X,F mu_V)|=9, |det(mu_X,H)|=9q ?
def box(q,R=300):
    return any(inL((x,y)) and abs(det((x,y),e1))==9 and abs(det((x,y),H))==9*q for x in range(-R,R+1) for y in range(-R,R+1))
print("alpha =",alpha,"; h~_2 = %d mu_V mod %d"%(hmod,alpha))
for q in (1,2,4,6,7,19,20):
    c,bx=okq(q),box(q); assert c==bx, q; print("  second core order q=%d: congruence %s, box %s"%(q,c,bx))
# Filter: S3 fibration (re-embedded) has exceptional fibres {13} u {inner cones>1} u {outer fill cores>1}, total <=2,
# and the second one q must satisfy okq(q). Inner cones are data; outer cores are free (q_k>=1).
surv=[]
for a,o,inner in pats:
    cones=[menu[x][1] for x in inner if menu[x][1]>1]
    if len(cones)>=2: verdict="dead: >=3 exceptional fibres"
    elif len(cones)==1: verdict="dead: second fibre q=%d fails mod 13"%cones[0] if not okq(cones[0]) else "alive(inner)"
    else: verdict="alive iff one outer core q_k=+-6 mod 13" if a>=2 else "dead"
    print("  ",(a,o,inner),"->",verdict)
    if verdict.startswith("alive"): surv.append((a,o,inner))
print("survivors:",len(surv))
# Outer tori: <9h_2, o_k h_1> <= Lambda_k of index 9 d_k  =>  d_k | 5 o_k ; |h~_1.h~_2| = 5 o_k/d_k
for d in (1,2,3,4):
    print("  outer base degree d=%d: allowed o_k (<=12):"%d,[o for o in range(1,13) if (45*o)%(9*d)==0])
