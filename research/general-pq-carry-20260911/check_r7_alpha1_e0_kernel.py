#!/usr/bin/env python3
"""Predictions fixed before execution (R7-6 checkpoint 2).
P1 the direct two-bracket divisibility kernel modulo r^c for e=0 is
   span(1, [F^(a/a)]_<c, ..., [F^((c-1)/a)]_<c).
P2 monomial H=r^u bounded directions have exactly the support threshold
   p=a+c-u <= a (e=1), or <=min(c,a+j_F*Q) (e=0).
P3 solving the polynomial closed one-form gives delta J=0 when J=chi*r^s.
Finite regressions only; no Groebner bases, intended runtime <60 seconds.
"""
from time import perf_counter
import sympy as S
from check_r7_alpha1_graded_source import labels
r,v=S.symbols('r v')
checks=0

def check(condition,label):
    global checks
    if not bool(condition):
        raise AssertionError('FAIL: '+label)
    checks+=1

def J(f,g):
    return S.expand(S.diff(f,r)*S.diff(g,v)-S.diff(f,v)*S.diff(g,r))

def low(f,c):
    return S.Add(*(coef*r**i*v**j for (i,j),coef in S.Poly(S.expand(f),r,v).terms() if i<c))

def independent_kernel(a,c,Q,R,zero_middle):
    z=r**Q*v**R
    U=1+(0 if zero_middle else 2)*z+3*z**2
    V=2-z+z**3
    f=r**a*U
    g=r**c*v*V
    s=a+c-1
    vmax=max(2,R*((c-1-a)//Q))
    basis=[r**i*v**h for i in range(c) for h in range(vmax+1)]
    columns=[]
    rowkeys=set()
    for H in basis:
        col={}
        for side,br in enumerate((J(f,H),J(g,H))):
            for (i,h),coef in S.Poly(br,r,v).terms():
                if i<s and coef:
                    col[side,i,h]=coef
        columns.append(col)
        rowkeys.update(col)
    rowkeys=sorted(rowkeys)
    M=S.Matrix([[col.get(key,0) for col in columns] for key in rowkeys])
    # Candidate basis is computed independently of the direct matrix.
    Ts=[S.Integer(1)]
    for u in range(a,c):
        cutoff=(c-1-u)//Q
        Ts.append(low(r**u*sum(S.binomial(S.Rational(u,a),k)*(U-1)**k
                               for k in range(cutoff+1)),c))
    coeffs=[]
    for T in Ts:
        P=S.Poly(T,r,v)
        coeffs.append(S.Matrix([P.coeff_monomial(mon) for mon in basis]))
    C=S.Matrix.hstack(*coeffs)
    check(M*C==S.zeros(M.rows,C.cols),'candidate annihilated by direct brackets')
    check(C.rank()==c-a+1,'candidate basis independence')
    check(len(basis)-M.rank()==c-a+1,'entire truncated kernel dimension')
    if a>1:
        check(low(J(g,r),s)!=0,'forbidden low root power detected')


def main():
    start=perf_counter()
    for args in ((2,5,1,3,False),(2,5,1,3,True),(1,4,1,2,False),
                 (2,4,2,4,False),(3,5,1,2,False),(3,6,2,3,True)):
        independent_kernel(*args)
    print('PASS P1: independent exact matrix kernels, including zero middle coefficients')
    count=0
    for b,a,c,e,P,Q,K,L,m,n in labels():
        R=b*Q+P
        for sparse in (False,True):
            # Ascending support from the lowest tied coefficient.
            jf=K if sparse else 1
            Fs=[(a+j*Q,e+j*R) for j in range(K+1) if not sparse or j in (0,K)]
            Gs=[(c+j*Q,1-e+j*R) for j in range(L+1) if not sparse or j in (0,L)]
            for p in range(1,b-1):
                allowed= p<= (a if e else min(c,a+jf*Q))
                actual=all(i>=p for i,h in Fs+Gs if h)
                check(actual==allowed,'exact support threshold')
                if not allowed:
                    continue
                count+=1
                for d,mons in ((m,Fs),(n,Gs)):
                    for i,h in mons:
                        if not h:
                            continue
                        I,H=i-p,h-1
                        check(0<=I<d and 0<=H<=b*d-1,'upper/lower polynomial support')
                        check(P*d-R*I+Q*H==p*R-Q>0,'strict completion deficit')
    print('PASS P2:',count,'bounded modes across all retained test strata')
    # A direct chain/closed-form identity, not using a computed profile.
    a,c=2,5
    s=a+c-1
    f=r**a*(1+r*v**3+2*r**2*v**6)
    g=r**c*v*(2+3*r*v**3)
    H=r**s
    dF=S.cancel(J(f,H)/r**s)
    dG=S.cancel(J(g,H)/r**s)
    check(J(dF,g)+J(f,dG)==J(S.cancel(J(f,g)/r**s),H),
          'direct closed-form differentiation identity')
    f=r**a
    g=3*r**c*v/a
    chi=S.Integer(3)
    for H in (r**a,r**(c-1),r**c*v**2,r**s):
        dF=S.cancel(J(f,H)/(chi*r**s))
        dG=S.cancel(J(g,H)/(chi*r**s))
        check(J(dF,g)+J(f,dG)==0,'actual monomial-Jacobian tangent')
    print('PASS P3: exact linearized-Jacobian identities')
    print('PASS',checks,'exact checks in',round(perf_counter()-start,3),'seconds')

if __name__=='__main__':
    main()
