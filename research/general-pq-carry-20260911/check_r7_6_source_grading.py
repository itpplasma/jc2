#!/usr/bin/env python3
"""Predictions: exact bracket/grading identities; source resonances 5,10
for b=4 and none through k=3 for b=8; raw gauge directions persist.
Independent Laurent differentiation; no Groebner bases or degree extrapolation.
"""
import sympy as S
from time import perf_counter


def main():
    start=perf_counter();r,v,u=S.symbols('r v u');count=0
    labels=[(4,2,1,7,18),(8,1,5,5,13),(8,2,5,8,21),(3,2,1,5,7)]
    A=1+2*u+3*u**2+u**3;B=1-u+2*u**2+u**4
    for b,Q,P,m,n in labels:
        R=b*Q+P;D=R+Q;t=r*v**b;uu=r**(-Q)*v**(-R);z=v/r
        assert P*(m+n)-(R-Q)==R*(b-2)
        for i,j in [(0,0),(1,2),(2,1)]:
            f=t**m*z**i*A.subs(u,uu);g=t**n*z**j*B.subs(u,uu)
            actual=S.expand(S.diff(f,r)*S.diff(g,v)-S.diff(f,v)*S.diff(g,r))
            profile=(b+1)*(m*j-n*i)*A*B+u*(P*n-D*j)*S.diff(A,u)*B+u*(D*i-P*m)*A*S.diff(B,u)
            expected=S.expand(t**(m+n)*z**(i+j)/(r*v)*profile.subs(u,uu))
            assert S.expand(actual-expected)==0
            count+=1
        for j in range(b-1):
            for k in range(b-1-j):
                assert R*(b-2)-R*(b-2-j-k)+Q*j == D*j+R*k
    print(f'PASS: {count} independent Laurent brackets and full source grading')
    for b,P,expected in [(4,1,[5,10,None]),(8,5,[None,None,None])]:
        N=11
        actual=[]
        for k in (1,2,3):
            zeros=[h for h in range(N+1) if (b+1)*k-P*h==0]
            actual.append(zeros[0] if zeros else None)
        assert actual==expected
    print('PASS: all K=3 resonance diagonals through k=3')
    nu,x1,x2,x3=S.symbols('nu x1 x2 x3');a=1+x1*u+x2*u**2+x3*u**3
    theta=3-nu;T=u**10*(1+theta*x1*u)
    numerator=S.expand(10*a*T+theta*u*S.diff(a,u)*T-u*a*S.diff(T,u))
    assert all(numerator.coeff(u,j)==0 for j in range(12))
    ker=S.expand(numerator/u**11)
    assert S.expand(ker.coeff(u,3)-(8-3*nu)*theta*x1*x3)==0
    print('PASS: second-order resonant numerator and central coefficient')
    f=r**3*v**12+2*r*v;g=r**8*v**32+3*r**2
    J=lambda f,g:S.expand(S.diff(f,r)*S.diff(g,v)-S.diff(f,v)*S.diff(g,r))
    assert J(f+7,g+3+2*f+f**2)==J(f,g)
    print('PASS: independent target-gauge identity (not a source completion)')
    print(f'PASS: all checks in {perf_counter()-start:.3f}s')

if __name__=='__main__':main()
