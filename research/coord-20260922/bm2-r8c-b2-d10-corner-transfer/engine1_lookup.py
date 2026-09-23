"""Engine 1: hand transcription of arXiv:1708.07936v1 sec.5 (p.24-25) and sec.6
(p.27-28) tables; corner lookup for the exact E1 chart cells.
Exact integer/Fraction arithmetic only."""
from fractions import Fraction as Fr
from math import ceil

# sec.5: all admissible complete chains with v11(A0)<=35 (Algorithm 8, M=35):
# (name, A0, (m(j), n(j)) as functions of j>=0); cases (3.17); (3.18) = swap m,n
SEC5 = [
 ("F1",(4,12),lambda j:(2*j+3,3*j+4)), ("F2",(5,20),lambda j:(j+2,2*j+3)),
 ("F3",(5,20),lambda j:(4*j+3,3*j+2)), ("F4",(5,20),lambda j:(2*j+3,12*j+16)),
 ("F5",(5,20),lambda j:(7*j+9,4*j+5)), ("F6",(5,20),lambda j:(3*j+4,8*j+10)),
 ("F7",(6,15),lambda j:(j+2,4*j+7)), ("F8",(6,15),lambda j:(2*j+3,5*j+7)),
 ("F9",(7,21),lambda j:(j+2,2*j+3)), ("F10",(7,21),lambda j:(5*j+7,3*j+4)),
 ("F11",(7,21),lambda j:(j+2,3*j+5)), ("F12",(8,24),lambda j:(2*j+3,5*j+7)),
 ("F13",(9,21),lambda j:(j+2,7*j+13)), ("F14",(9,24),lambda j:(j+2,4*j+7)),
 ("F15",(9,24),lambda j:(2*j+3,5*j+7)), ("F16",(9,24),lambda j:(4*j+3,7*j+5)),
 ("F17",(9,24),lambda j:(5*j+2,8*j+3)), ("F18",(6,18),lambda j:(j+2,4*j+7)),
 ("F19",(6,18),lambda j:(2*j+3,5*j+7)), ("F20",(6,24),lambda j:(j+2,4*j+7)),
 ("F21",(6,24),lambda j:(2*j+3,5*j+7)), ("F22",(8,24),lambda j:(j+2,2*j+3)),
 ("F23",(8,24),lambda j:(j+2,4*j+7)), ("F24",(8,24),lambda j:(2*j+3,3*j+4)),
]
# sec.6 non-family rows (length 1,2,3): (A0, (m,n), maxdeg)
SEC6 = [((7,35),(2,3),126),((7,42),(3,2),147),((7,42),(2,3),147),((8,28),(3,4),144),
 ((8,28),(3,2),108),((9,36),(3,2),135),((9,36),(2,3),135),((11,33),(2,3),132),
 ((12,33),(2,3),135),
 ((8,32),(3,2),120),((8,40),(3,2),144),((9,27),(2,3),108),((9,36),(2,3),135),
 ((10,40),(3,2),150),((10,40),(3,2),150),((12,30),(3,2),126),((12,36),(2,3),144),
 ((12,36),(2,3),144),((12,36),(2,3),144),((12,36),(2,3),144),
 ((12,36),(3,2),144)]
# sec.6 family instances (13 rows): (family,(m,n),maxdeg)
SEC6F = [("F1",(3,4),64),("F1",(5,7),112),("F2",(2,3),75),("F2",(3,5),125),
 ("F3",(3,2),75),("F7",(2,7),147),("F8",(3,7),147),("F9",(2,3),84),("F9",(3,5),140),
 ("F11",(2,5),140),("F17",(2,3),99),("F22",(2,3),96),("F24",(3,4),128)]
assert len(SEC6)+len(SEC6F) == 34   # printed count "34 possible counterexamples"

def a0(d,G): return (d//2, G-d//2)

def top_u_range(d,G):   # d22 lemma (1): top-form u-exponents j with 4j+2>=2G, j<=d
    return [j for j in range(0,d+1) if 4*j+2 >= 2*G]

def hits(A, mn={2,3}):
    out=[]
    for nm,A5,fam in SEC5:
        if A5==A:
            for j in range(0,60):
                if set(fam(j))==mn: out.append(("sec5",nm,j))
    for A6,m6,M in SEC6:
        if A6==A and set(m6)==mn: out.append(("sec6",A6,m6,M))
    return out

sec5A = sorted(set(A for _,A,_ in SEC5))
print("sec5 A0 set:", sec5A, "sums", sorted(set(a+b for a,b in sec5A)))
# every sec6 family row must come from a sec5 A0 with that (m,n): consistency check
famA = {nm:A for nm,A,_ in SEC5}
for nm,mn,M in SEC6F:
    A=famA[nm]; assert max(mn)*(A[0]+A[1])==M, (nm,mn,M)
for A,mn,M in SEC6: assert max(mn)*(A[0]+A[1])==M, (A,mn,M)
print("sec6 maxdeg = max(m,n)*v11(A0): consistent on all 34 rows")

print("\n== d=10 cells ==")
for G in (18,20,21):
    d=10; A=a0(d,G); J=top_u_range(d,G)
    print(f"G={G} deg=({2*G},{3*G}) deg_u=(10,15) top-u-range={J} A0={A} v11={sum(A)}"
          f" sec5 A0 present={A in sec5A} hits(2,3)={hits(A)}")

print("\n== uniform scan: even d, max(16,2d-2)<=G<=2d+1, 3G<=150 ==")
for d in range(4,60,2):
    for G in range(2*d-2, 2*d+2):
        if 3*G>150: continue
        A=a0(d,G)
        if G<16: status="v11(A0)<16: GGV17 Prop 6.5"
        else:
            h=hits(A); status = "LISTED "+str(h) if h else "absent"
        if status!="absent": print(f"d={d} G={G} A0={A}: {status}")
print("all other (d,G) in scan: A0 absent from both tables")
