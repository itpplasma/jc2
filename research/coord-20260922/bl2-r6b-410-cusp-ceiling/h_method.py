#!/usr/bin/env python3
"""Oracle 2 (formal H(p) method, cf. (4,6) proof eq. (1)): a degree<=10 q with
ord(q-H(p))>=N exists iff coefficients t^11..t^(N-1) of H(p) vanish.
p=t^2+a t^3+b t^4. Unknowns h_3..h_K (K=(N-1)/2); h_1,h_2 give span(p,p^2)."""
import sympy as sp, sys
t,a,b=sp.symbols('t a b')
def coeff_matrix(N,aval):
    K=(N-1)//2
    p=sp.Poly(t**2+aval*t**3+b*t**4,t)
    P=[None,p]
    for k in range(2,K+1): P.append(P[-1]*p)
    rows=[[P[k].coeff_monomial(t**m) for k in range(3,K+1)] for m in range(11,N)]
    return sp.Matrix(rows)
if __name__=='__main__':
    for aval in (sp.Integer(1),sp.Integer(0)):
        for N in (13,15,17,19,21):
            A=coeff_matrix(N,aval)
            r=A.rank(); u=A.shape[1]
            line=f'a={aval} N={N} eqs={A.shape[0]} unknowns={u} generic rank={r}'
            if A.shape[0]>=u and u>0:
                # gcd of maximal minors in b
                if A.shape[0]==u:
                    g=sp.factor(A.det())
                else:
                    g=sp.factor(A[:u,:].det())
                    for i in range(u,A.shape[0]):
                        rr=list(range(u-1))+[i]
                        g=sp.gcd(g,A.extract(rr,list(range(u))).det())
                    g=sp.factor(g)
                line+=f' | minor gcd/det: {g}'
            print(line)
