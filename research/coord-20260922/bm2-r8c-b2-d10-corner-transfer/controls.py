"""Controls at d=10: non-Keller pairs with the same chart envelope and leading
forms. Engine A: sympy. Engine B: hand-rolled dict polynomials over Q (no sympy).
Each control must fail exactly at [P,Q] in K^x (GGV17 Def 4.3 hypothesis)."""
from fractions import Fraction as Fr
import sympy as sp
f,u=sp.symbols('f u')
b4=sp.Rational(-7,3)            # random nonzero beta4 (rational specialization)

def cases(G):
    L0=f**3*u; L1=f**3*u+b4*f**2   # beta=0 ; beta=beta4 f^4 (L=f^3u+f^-2 beta)
    A=(sp.expand(f**(2*G-40)*L0**10+f**2), sp.expand(f**(3*G-60)*L0**15))
    B=(sp.expand(f**(2*G-40)*L1**10), sp.expand(f**(3*G-60)*L1**15))
    return {"C1(beta=0,+f^2)":A,"C2(beta4!=0,P^3=Q^2)":B}

# engine B: dict polys {(i_f,i_u):Fr}
def dmul(a,b):
    r={}
    for (i,j),c in a.items():
        for (k,l),e in b.items(): r[(i+k,j+l)]=r.get((i+k,j+l),0)+c*e
    return {k:v for k,v in r.items() if v!=0}
def dadd(a,b):
    r=dict(a)
    for k,v in b.items(): r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v!=0}
def dpow(a,n):
    r={(0,0):Fr(1)}
    for _ in range(n): r=dmul(r,a)
    return r
def dder(a,var):
    r={}
    for (i,j),c in a.items():
        e=i if var==0 else j
        if e: r[(i-(var==0),j-(var==1))]=c*e
    return r
def dJ(P,Q):
    return dadd(dmul(dder(P,0),dder(Q,1)), {k:-v for k,v in dmul(dder(P,1),dder(Q,0)).items()})
def casesB(G):
    L0={(3,1):Fr(1)}; L1={(3,1):Fr(1),(2,0):Fr(-7,3)}
    A=(dadd(dmul({(2*G-40,0):Fr(1)},dpow(L0,10)),{(2,0):Fr(1)}), dmul({(3*G-60,0):Fr(1)},dpow(L0,15)))
    B=(dmul({(2*G-40,0):Fr(1)},dpow(L1,10)), dmul({(3*G-60,0):Fr(1)},dpow(L1,15)))
    return {"C1(beta=0,+f^2)":A,"C2(beta4!=0,P^3=Q^2)":B}

for G in (18,20,21):
    for (name,(P,Q)),(nb,(PB,QB)) in zip(cases(G).items(),casesB(G).items()):
        Pp=sp.Poly(P,f,u); Qp=sp.Poly(Q,f,u)
        assert all(e>=0 for m in Pp.monoms()+Qp.monoms() for e in m)   # polynomial
        dP,dQ=Pp.total_degree(),Qp.total_degree()
        topP=[m for m in Pp.monoms() if sum(m)==dP]; topQ=[m for m in Qp.monoms() if sum(m)==dQ]
        J=sp.expand(sp.diff(P,f)*sp.diff(Q,u)-sp.diff(P,u)*sp.diff(Q,f))
        JB=dJ(PB,QB)
        JA={m:Fr(int(c.p),int(c.q)) for m,c in sp.Poly(J,f,u).terms()} if J!=0 else {}
        assert JA==JB, (G,name)
        print(f"G={G} {name}: deg=({dP},{dQ}) deg_u=({sp.degree(P,u)},{sp.degree(Q,u)}) "
              f"top(f,u)={topP},{topQ} J={sp.factor(J)} [engines agree]")
