#!/usr/bin/env python3
"""R8-6 contact-cover audits (not an A/B emptiness certificate).
Predictions fixed before the run:
* direct source contacts at (2,7),(3,7); every cubic B root is retained;
* inverse degrees 8,15; passports (7,1)/(2^4)/(5,1^3) and
  (7,7,1)/(3^5)/(7,1^8); generic groups A_8,A_15 by the proved argument;
* disc(X P^n-w Q^m) is a nonzero constant times w^(k(n-1))(1-w)^(E+k-1);
* the degree-15 discriminant ratios agree EXACTLY in the cubic field.
The checker computes derivatives and discriminants from definitions.
No Groebner basis. Jordan's theorem is a cited theorem, not a computation.
"""
from __future__ import annotations
import math
import signal
import time
import sympy as s

START = time.monotonic()
COUNT = 0
if hasattr(signal, 'SIGALRM'):
    def stop(*_):
        raise TimeoutError('55-second checker cap')
    signal.signal(signal.SIGALRM, stop)
    signal.alarm(55)
X,w,q,m = s.symbols('X w q m')

def check(condition, name):
    global COUNT
    if not bool(condition):
        raise AssertionError(name)
    COUNT += 1

def eq(a,b,name):
    check(s.cancel(a-b)==0, name)

def A_contact(M):
    P=X-1
    Q=sum((-1)**j*s.prod(4-s.Rational(1,M)-i for i in range(j))/s.factorial(j)*X**(4-j) for j in range(5))
    return P,s.expand(Q)

def B_contact(M,root=q):
    P=X**2+X+root
    cs=s.symbols('c0:5')
    Q=X**5+sum(cs[j]*X**j for j in range(5))
    N=s.Rational(5*M-1,2)
    R=s.Poly(s.expand(X*(M*P*s.diff(Q,X)-N*s.diff(P,X)*Q)-P*Q),X)
    sol={}
    for exponent,index in zip(range(6,1,-1),range(4,-1,-1)):
        row=s.cancel(R.nth(exponent).subs(sol))
        sol[cs[index]]=s.cancel(-row.subs(cs[index],0)/s.diff(row,cs[index]))
    return P,s.Poly(Q.subs(sol),X).as_expr()

def B_cubic(M):
    return (-960*M**3*q**3+720*M**2*(M+1)*q**2
            -60*M*(3*M+1)*(M+1)*q+(M+1)*(3*M+1)*(5*M+1))

def red(a,T):
    return s.rem(s.Poly(s.expand(a),q),s.Poly(T,q)).as_expr()

def identity_audits(P,Q,M,N,T=None):
    """Differentiate H(U,V),K(U,V), not the note's reduced Jacobian."""
    U,V=s.symbols('U V')
    a,b=N-M,N
    Z=U**b*V**a
    H=U*V*P.subs(X,Z)
    K=V*Q.subs(X,Z)
    J=s.Poly(s.expand(s.diff(H,U)*s.diff(K,V)-s.diff(H,V)*s.diff(K,U)),U,V)
    c=-P.subs(X,0)*Q.subs(X,0)
    for mon,coef in J.terms():
        target=-c if mon==(0,1) else 0
        val=s.expand(coef-target)
        if T is not None: val=red(val,T)
        eq(val,0,'literal contact source')
    hh=s.expand(X*P**N-w*Q**M)
    rhs=s.expand(P*Q*s.diff(hh,X)-M*P*s.diff(Q,X)*hh+c*P**N)
    if T is None:
        eq(rhs,0,'inverse-polynomial derivative identity')
    else:
        for coef in s.Poly(rhs,X,w).coeffs():
            eq(red(coef,T),0,'inverse derivative, all cubic roots')
    return c

def structural_audits():
    for family in ('A','B'):
        for M in range(2,75):
            if family=='B' and M%2==0: continue
            k,E,N=(1,4,4*M-1) if family=='A' else (2,5,(5*M-1)//2)
            D=E*M; r=E+k
            check(math.gcd(M,N)==1,'coprime indices')
            check(D==1+k*N,'degree identity')
            check(r in (5,7) and D-r>=3,'Jordan hypotheses')
            check(k*(N-1)+E*(M-1)+(r-1)==2*D-2,'Riemann-Hurwitz')
            check(k*(N-1)%2==E*(M-1)%2==(r-1)%2==0,'even branch cycles')
            for size in range(2,D):
                if D%size==0:
                    check(size<N+1,'fixed-point block cannot contain a long orbit')
    # Both PRIMARY family-A H roots remain; they are not contact parameters.
    b=s.symbols('b'); B=2*b*b-5*b+5
    check(s.discriminant(B,b)!=0,'two distinct primary A roots')
    for v in (0,1): check(B.subs(b,v)!=0,'primary-root zero stratum')


def run():
    structural_audits()
    P,Q=A_contact(2)
    c=identity_audits(P,Q,2,7)
    eq(c,s.Rational(35,128),'A source')
    disc=s.factor(s.discriminant(X*P**7-w*Q**2,X))
    predicted=-c**12/s.Integer(7)**5*w**6*(1-w)**4
    eq(disc,predicted,'A full discriminant from definition')
    h1=s.Poly(X*P**7-Q**2,X)
    check(h1.degree()==3,'A infinity ramification 8-3=5')
    check(s.gcd(h1,h1.diff()).degree()==0,'A remaining value-one sheets simple')
    print('PASS A (2,7): degree 8, ramification 5, full discriminant')

    P,Q=B_contact(s.Integer(3))
    T=162*q**3-162*q**2+45*q-4
    c=identity_audits(P,Q,3,7,T)
    check(s.gcd(s.Poly(T,q),s.Poly(c,q)).degree()==0,'B source nonzero on every root')
    check(s.gcd(s.Poly(T,q),s.Poly(1-4*q,q)).degree()==0,'both P roots simple for every B root')
    for rr in s.Poly(s.expand(X*P**7-Q**3),X).terms():
        power=rr[0][0]; coef=red(rr[1],T)
        if power>8: eq(coef,0,'B ramification top cancellations')
        if power==8: check(s.gcd(s.Poly(T,q),s.Poly(coef,q)).degree()==0,'B exact order seven, all roots')

    # Symbolic all-m cubic audit, including p=0 and q=0 boundaries in the note.
    cubic=B_cubic(m)
    eq(s.discriminant(cubic,q),
       -265420800*m**6*(m+1)**2*(2*m-1)*(3*m+1),'uniform B cubic discriminant')
    eq(cubic.subs(q,0),(m+1)*(3*m+1)*(5*m+1),'B q=0 excluded')
    eq(cubic.subs(q,s.Rational(1,4)),(2*m-1)*(4*m-1),'B repeated-root boundary excluded')
    B0=(3*m+1)*(m+1)-40*m*(m+1)*q+240*m*m*q*q
    check(s.factor(s.resultant(cubic,B0,q))!=0,'B source resultant nonzero polynomial')
    eq(s.factor(s.resultant(cubic,B0,q)),
       9830400*m**6*(m+1)**2*(2*m-1)**2*(3*m+1)*(4*m-1),
       'B source resultant factored, positive m>=3')

    # An irreducible quotient is an exact simultaneous audit of its conjugate roots.
    check(s.Poly(T,q).is_irreducible,'B cubic irreducible over Q')
    alpha=s.CRootOf(T,0)
    field=s.QQ.algebraic_field(alpha)
    PB=P.subs(q,alpha); QB=Q.subs(q,alpha)
    d2=s.Poly(X*PB**7-2*QB**3,X,domain=field).rep.discriminant()
    d3=s.Poly(X*PB**7-3*QB**3,X,domain=field).rep.discriminant()
    check(d2!=field.zero,'B degree-15 discriminant nonzero')
    check(d3*field.convert(2**12)==d2*field.convert(3**12*2**6),'B full discriminants have predicted ratio')
    R=s.Poly(PB,X,domain=field).rep.resultant(s.Poly(QB,X,domain=field).rep)
    C=field.from_sympy(c.subs(q,alpha)); Q0=field.from_sympy(QB.subs(X,0))
    constant=C**15*R**11/Q0
    check(d2==constant*field.convert(2**12),'B absolute discriminant constant')
    print('PASS B (3,7): degree 15, ramification 7, all three coefficient conjugates')

    # A zero source must NOT pass the passport or nonzero-constant conclusions.
    U,V=s.symbols('U V'); S=U*V
    eq(s.diff(S**2,U)*s.diff(S**7,V)-s.diff(S**2,V)*s.diff(S**7,U),0,'zero-source composition control')
    print(f'PASS: {COUNT} exact audits in {time.monotonic()-START:.3f} s')
    print('NOT a numerical monodromy computation or a marked H5 emptiness proof.')
    if hasattr(signal,'SIGALRM'): signal.alarm(0)

if __name__=='__main__': run()
