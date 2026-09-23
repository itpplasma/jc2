#!/usr/bin/env python3
"""Search rational sharpness examples: j=3,N=13 and j=5,N=11 (case a=1)."""
import sympy as sp
from inf_formulas import formulas, p2 as P2, p3 as P3, p4 as P4, c as C
t,b,h3,h4,h5=sp.symbols('t b h3 h4 h5')
F=formulas(5)
def data(bv):
    p=t**2+t**3+bv*t**4
    H=sp.expand(h3*p**3+h4*p**4+h5*p**5)
    qc=[sp.Poly(H,t).coeff_monomial(t**m) for m in range(12)]
    sub={P2:1,P3:1,P4:bv}; sub.update({C[k]:qc[k]/qc[10] for k in range(1,10)})
    A=[sp.factor(sp.cancel(F[i].subs(sub)*qc[10]**i)) if i in (1,) else sp.cancel(F[i].subs(sub)*qc[10]**i) for i in range(6)]
    return p,qc,A
found=[]
for bv in [sp.Rational(n,d) for n in range(-6,7) for d in (1,2,3,4,5) if n!=0]:
    p,qc,A=data(bv)
    # j=5: a1=0 (linear) -> solve h5 with h3=1; then a3=0 cubic in h4
    s5=sp.solve(A[1].subs(h3,1),h5)
    if not s5: continue
    e3=sp.factor(sp.numer(sp.together(A[3].subs(h3,1).subs(h5,s5[0]))))
    for r in sp.Poly(e3,h4).ground_roots() if sp.Poly(e3,h4).degree()>0 else []:
        vals={h3:1,h4:r,h5:s5[0].subs(h4,r)}
        c10=qc[10].subs(vals); c11=qc[11].subs(vals)
        a5=sp.cancel(A[5].subs(h3,1).subs(vals))
        if c10!=0 and c11!=0 and a5!=0:
            found.append((bv,vals)); print('j=5 N=11 candidate b=',bv,vals,'a5*c10^5=',a5)
    if len(found)>=2: break
