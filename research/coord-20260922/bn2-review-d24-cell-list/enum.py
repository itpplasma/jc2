# Independent reviewer enumeration of common-chart cells (written without reading bn1 cells.py).
# Source: pinned text extraction of GGHV arXiv:1708.07936v1 sec.5 (p.25) and sec.6 (pp.27-28),
# research/coord-20260922/bm2-r8c-b2-d10-corner-transfer/alg-sec{5,6}-*.txt (sha256 in sha256.txt).
from fractions import Fraction as Fr
import sys
# --- sec.5 families: (name, A0, m(j), n(j)) with m,n = alpha*j+beta ---
FAM = [("F1",(4,12),(2,3),(3,4)),("F2",(5,20),(1,2),(2,3)),("F3",(5,20),(4,3),(3,2)),
 ("F4",(5,20),(2,3),(12,16)),("F5",(5,20),(7,9),(4,5)),("F6",(5,20),(3,4),(8,10)),
 ("F7",(6,15),(1,2),(4,7)),("F8",(6,15),(2,3),(5,7)),("F9",(7,21),(1,2),(2,3)),
 ("F10",(7,21),(5,7),(3,4)),("F11",(7,21),(1,2),(3,5)),("F12",(8,24),(2,3),(5,7)),
 ("F13",(9,21),(1,2),(7,13)),("F14",(9,24),(1,2),(4,7)),("F15",(9,24),(2,3),(5,7)),
 ("F16",(9,24),(4,3),(7,5)),("F17",(9,24),(5,2),(8,3)),("F18",(6,18),(1,2),(4,7)),
 ("F19",(6,18),(2,3),(5,7)),("F20",(6,24),(1,2),(4,7)),("F21",(6,24),(2,3),(5,7)),
 ("F22",(8,24),(1,2),(2,3)),("F23",(8,24),(1,2),(4,7)),("F24",(8,24),(2,3),(3,4))]
# --- sec.6 tables, all 34 rows: (A0, (m,n), printed maxdeg) ---
T1 = [("F1",(3,4),64),("F1",(5,7),112),("F2",(2,3),75),("F2",(3,5),125),("F3",(3,2),75),
 ("F7",(2,7),147),("F8",(3,7),147),("F9",(2,3),84),("F9",(3,5),140),("F11",(2,5),140),
 ("F17",(2,3),99),("F22",(2,3),96),("F24",(3,4),128)]
T2 = [((7,35),(2,3),126),((7,42),(3,2),147),((7,42),(2,3),147),((8,28),(3,4),144),
 ((8,28),(3,2),108),((9,36),(3,2),135),((9,36),(2,3),135),((11,33),(2,3),132),((12,33),(2,3),135)]
T3 = [((8,32),(3,2),120),((8,40),(3,2),144),((9,27),(2,3),108),((9,36),(2,3),135),
 ((10,40),(3,2),150),((10,40),(3,2),150),((12,30),(3,2),126),((12,36),(2,3),144),
 ((12,36),(2,3),144),((12,36),(2,3),144),((12,36),(2,3),144)]
T4 = [((12,36),(3,2),144)]
fam = {f[0]:f for f in FAM}
rows = []
for name,mn,deg in T1:
    A0 = fam[name][1]; al,be = fam[name][2]; ga,de = fam[name][3]
    js = [j for j in range(0,50) if (al*j+be, ga*j+de) == mn]
    assert len(js)==1, (name,mn,js)
    rows.append((A0,mn,deg,name+"_j%d"%js[0]))
rows += [(A0,mn,deg,"T2") for A0,mn,deg in T2]+[(A0,mn,deg,"T3") for A0,mn,deg in T3]
rows += [(A0,mn,deg,"T4") for A0,mn,deg in T4]
assert len(rows)==34, len(rows)                   # "34 possible counterexamples", p.27
for A0,mn,deg,src in rows:                         # printed max degree = max(m,n)*v11(A0)
    assert deg == max(mn)*sum(A0), (A0,mn,deg,src)
# ratio-2:3 members of every sec.5 family, any j (not only those printed in sec.6)
fam23 = [(f[0],j) for f in FAM for j in range(0,200)
         if sorted((f[2][0]*j+f[2][1], f[3][0]*j+f[3][1])) == [2,3]]
T1names = {(r[3]) for r in rows if r[3].startswith("F")}
for nm,j in fam23:
    assert (nm+"_j%d"%j) in T1names or nm in ("F18","F19","F20","F21"), (nm,j)
corners = sorted({r[0] for r in rows if sorted(r[1])==[2,3]})
def cells(d, zero_clause=True):
    g = d//2; out=[]
    for G in range(16, 4*g+2):
        for (a,b) in corners:
            assert a<b
            for M in range(1,60):
                for N in range(1,60):
                    if a*M+b*N!=G: continue
                    for p in range(0,M+1):
                        for q in range(0,N+1):
                            if (p,q)==(0,0) or a*p+b*q!=g: continue
                            ok = (p>0 and q>0) or (p,q) in ((1,0),(0,1))
                            if ok or not zero_clause:
                                out.append((G,(a,b),M,N,p,q,ok))
    return out
print("ratio-2:3 family members (j):", fam23)
print("ratio-2:3 corners:", corners)
for d in range(8,28,2):
    g=d//2; Gmax=4*g+1
    c = cells(d); s = cells(d, zero_clause=False)
    flag = "" if 3*Gmax<=150 else "  [G0>50 part of range OUTSIDE table scope: G=%d..%d]"%(51,Gmax)
    print("d=%d g=%d G<=%d cells=%s superset_extra=%s%s"%(d,g,Gmax,
        sorted({(x[0],x[1],x[2],x[3],x[4],x[5]) for x in c}),
        sorted({(x[0],x[1],x[4],x[5]) for x in s if not x[6]}),flag))
# corner-rule second route at even d: 2d-2<=G<=2d+1 -> A0=(d/2,G-d/2) must be a listed corner
for d in (10,22,24):
    print("corner-rule d=%d:"%d, [(G,(d//2,G-d//2),(d//2,G-d//2) in corners) for G in range(2*d-2,2*d+2)])
# chains at the d=24 corners, printed; first direction and den(A1)
CH = {(12,30):[[(Fr(16,3),10),(Fr(11,6),3)]],(12,33):[[(Fr(11,3),8)]],
      (12,36):[[(12,33),(Fr(11,3),8)],[(9,24),(Fr(11,3),8)],[(Fr(21,4),9),(Fr(19,4),8)],
               [(Fr(21,4),9),(Fr(12,4),5)],[(12,30),(Fr(16,3),10),(Fr(11,6),3)]]}
from math import gcd
for A0,chs in CH.items():
    for ch in chs:
        A1=ch[0]; dx=Fr(A0[0])-Fr(A1[0]); dy=Fr(A0[1])-Fr(A1[1])
        # weight (rho,sigma) with rho*dx+sigma*dy=0, rho>0, integers coprime
        L = dx.denominator*dy.denominator//gcd(dx.denominator,dy.denominator)
        X,Y = int(dx*L),int(dy*L); h=gcd(X,Y); X//=h; Y//=h
        rho,sig = (Y,-X) if Y>0 else (-Y,X)
        print("A0=%s chain=%s len=%d dir=(%d,%d) den(A1)=%d"%(A0,[(str(x),str(y)) for x,y in ch],
              len(ch),rho,sig,Fr(A1[0]).denominator))
# chart-side consistency t_24 = 2G-4d and bracket coefficient
print("t_24:", [(G,2*G-4*24) for G in (42,45,48)], " 72*35-24*108 =", 72*35-24*108)
