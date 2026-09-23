#!/usr/bin/env python3
"""C45 lower (3,-1) face per GGHV Thm 2.20 clause (8): ell(P)=x^2 q(t), t=x y^3, q=(t-1)^16 s1(t)^2,
s1=t^3+a t^2+b t+c (c!=0, s1(1)!=0).  GGV Thm 2.6(1): F in L=K[x^{+-1},y], (3,-1)-homog of weight 2,
so F=x y h(t), h polynomial.  [F,x^2 q]=x^2 q  <=>  2t q' h - 2 q h - 6 t q h' = q  (sign absorbed in h).
Triangular solve from the top (coefficient of h_j at t^(j+4) is 42-6j), leaving h7 free; the 4 low
equations are affine in h7.  Prints the conditions on (a,b,c) as polynomials (to a file for Singular).
Oracle: s1=(t-1)^3 must give the bn1 packet's h (aux.log)."""
import sympy as sp, sys
t,a,b,c,h7=sp.symbols('t a b c h7')
def system(s1):
    hs=sp.symbols('h0:7'); h=sum(hs[j]*t**j for j in range(7))+h7*t**7
    E=sp.expand(2*t*(16*s1+2*(t-1)*sp.diff(s1,t))*h-(t-1)*s1*(2*h+6*t*sp.diff(h,t)+1))
    P=sp.Poly(E,t); co=[P.coeff_monomial(t**k) for k in range(12)]
    assert sp.expand(co[11])==0
    sol={}
    for k in range(10,3,-1):              # eq t^k determines h_(k-4)
        eq=sp.expand(co[k].subs(sol)); j=k-4
        cj=eq.coeff(hs[j]); assert cj==42-6*j, (k,cj)
        sol[hs[j]]=sp.expand(sp.solve(eq,hs[j])[0])
    low=[sp.expand(co[k].subs(sol)) for k in range(4)]
    return sol,hs,low,h
if __name__=="__main__":
    # oracle
    sol,hs,low,h=system((t-1)**3)
    s=sp.solve(low,h7,dict=True); print("oracle s1=(t-1)^3 solutions:",len(s))
    hh=sp.factor(h.subs(sol).subs(s[0])); print("oracle h =",hh)
    sol,hs,low,h=system(t**3+a*t**2+b*t+c)
    A=[sp.expand(e.coeff(h7)) for e in low]; B=[sp.expand(e-A[i]*h7) for i,e in enumerate(low)]
    assert all(sp.expand(A[i]*h7+B[i]-low[i])==0 for i in range(4))
    conds=[sp.expand(A[i]*B[j]-A[j]*B[i]) for i in range(4) for j in range(i+1,4)]
    with open('aux45_conds.txt','w') as fh:
        fh.write(','.join(str(x).replace('**','^') for x in conds)+'\n')
        fh.write(','.join(str(x).replace('**','^') for x in A)+'\n')
        fh.write(','.join(str(x).replace('**','^') for x in B)+'\n')
    print("degrees A:",[sp.Poly(x,a,b,c).total_degree() for x in A],"B:",[sp.Poly(x,a,b,c).total_degree() for x in B])
def singular_ints(exprs):
    out=[]
    for e in exprs:
        p=sp.Poly(e,a,b,c); _,p=p.clear_denoms(); p=p.primitive()[1]
        out.append(str(p.as_expr()).replace('**','^'))
    return ','.join(out)
if __name__=="__main__":
    with open('aux45_conds.txt','w') as fh:
        for grp in (conds,A,B): fh.write(singular_ints(grp)+'\n')
