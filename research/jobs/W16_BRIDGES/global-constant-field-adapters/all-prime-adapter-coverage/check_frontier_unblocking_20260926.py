#!/usr/bin/env python3
"""Exact finite corroborations; NOT an independent proof of the universal claims.

Requires Python 3 and SymPy. No network, randomness, floating point or hidden cutoffs.
Normal-form and bracket identities are checked separately from resultants for
curve branches and an algebra-versus-module matrix-factorization countercontrol.
"""
from __future__ import annotations
import json
from math import gcd
from pathlib import Path
import sympy as s
X,Y,z,u,c,Xp,v,w,a,b=s.symbols('X Y z u c Xp v w a b')
checks=[]
def check(name: str, ok: bool) -> None:
    if not bool(ok):
        raise AssertionError(name)
    checks.append(name)
def jac(F,G):
    return s.expand(s.diff(F,X)*s.diff(G,Y)-s.diff(F,Y)*s.diff(G,X))
def support(F):
    return [mon for mon,coef in s.Poly(s.expand(F),X,Y).terms() if coef!=0]
def ends(F,n):
    weights=[n*i-j for i,j in support(F)]
    return min(weights),max(weights)
def normal_form(n,nu,f):
    aa=max(0,-((-nu)//n)); bb=n*aa-nu
    return s.expand(X**aa*Y**bb*(z-1)**aa*f).subs(z,X*Y**n).expand()
def members_by_transition(F,n):
    return s.cancel(F.subs(X,Xp+Y**(-n))).is_polynomial(Xp,Y)
# Independent representation: expand the literal birational transition.
for n in (2,3,4,5):
    for nu in (-3,-1,0,1,n,n+1,2*n):
        F=normal_form(n,nu,1+2*z)
        check(f'nf-transition-n{n}-nu{nu}',members_by_transition(F,n))
        check(f'nf-weight-n{n}-nu{nu}',ends(F,n)==(nu,nu))
        aa=max(0,-((-nu)//n));bb=n*aa-nu
        # The actual pure-beta source/cover adapter uses X=(-1)^n*x.
        pull=s.cancel(F.subs({X:(-1)**n*u**(-n),Y:-u+u**(n+1)*c},simultaneous=True))
        check(f'nf-kummer-n{n}-nu{nu}',pull.is_polynomial(u,c))
    check(f'excluded-source-X-n{n}',not members_by_transition(X,n))
    B=X*(X*Y**n-1)
    check(f'inside-nonconstant-jacobian-n{n}',jac(Y,B)==1-2*X*Y**n)
    check(f'positive-keller-outside-n{n}',jac(X,Y)==1 and not members_by_transition(X,n))
    H=Y+B
    check(f'zero-j-common-power-n{n}',jac(H**2,H**3)==0)
    check(f'two-end-power-ratio-n{n}',ends(H**2,n)==(-2,2*n) and ends(H**3,n)==(-3,3*n))
    # Membership alone does not protect the other endpoint of a shear.
    Q=B**2; Qnew=s.expand(Q-H**2)
    check(f'hostile-other-end-n{n}',ends(Qnew,n)[0]<ends(Q,n)[0] and ends(Qnew,n)[1]<ends(Q,n)[1])
    for mm,nn in ((0,0),(1,0),(0,2),(2,1)):
        f=1+z**mm if mm else s.Integer(2)
        g=1+2*z**nn if nn else s.Integer(3)
        L=(1-2*z)*f*g-z*(z-1)*(f*s.diff(g,z)+n*s.diff(f,z)*g)
        check(f'homogeneous-bracket-n{n}-a{mm}-b{nn}',s.expand(jac(Y*f.subs(z,X*Y**n),B*g.subs(z,X*Y**n))-L.subs(z,X*Y**n))==0)
        check(f'homogeneous-leading-n{n}-a{mm}-b{nn}',s.degree(L,z)==mm+nn+1)
    for nu,mu in ((-3,2),(-1,n),(n,n+1),(0,-1)):
        aa=max(0,-((-nu)//n));bb=n*aa-nu
        cc=max(0,-((-mu)//n));dd=n*cc-mu
        phi=(z-1)**aa*(z+2);psi=(z-1)**cc*(z*z+3)
        F=X**aa*Y**bb*phi.subs(z,X*Y**n)
        G=X**cc*Y**dd*psi.subs(z,X*Y**n)
        rhs=X**(aa+cc-1)*Y**(bb+dd-1)*((aa*dd-bb*cc)*phi*psi+z*(nu*phi*s.diff(psi,z)-mu*s.diff(phi,z)*psi)).subs(z,X*Y**n)
        check(f'full-bracket-n{n}-nu{nu}-mu{mu}',s.cancel(jac(F,G)-rhs)==0)
# Verify positive outer-face margin directly on membership monomials with X-linear term.
for n in (2,3,5):
    F=X*(z-1)*(1+z+z*z)
    FF=F.subs(z,X*Y**n)
    for r,ss in ((1,0),(0,1),(n,-s.Rational(1,2)),(-n+1,1)):
        dv=max(r*i+ss*j for i,j in support(FF))
        check(f'outer-margin-n{n}-{r}-{ss}',r+n*ss>0 and dv>r)
# Ramified pure-beta all-row adapter (q,e coprime), without normalizing roots of -1.
for qq,ee in ((1,2),(1,3),(2,3),(3,2),(2,5),(3,4),(4,3)):
    eps=(-1)**qq
    zz=X**ee*Y**qq
    BB=X*(zz-eps)
    for nu in (-ee-1,-ee,-1,0,1,qq,qq+1):
        kk=max(0,-((-nu)//qq))
        aa=kk
        while (qq*aa-nu)%ee:
            aa+=1
        bb=(qq*aa-nu)//ee
        FF=s.expand(X**aa*Y**bb*(z-eps)**kk*(1+2*z)).subs(z,zz).expand()
        pull=s.cancel(FF.subs({X:u**(-qq),Y:-u**ee+u**(qq+ee)*c},simultaneous=True))
        check(f'ramified-nf-q{qq}-e{ee}-nu{nu}',pull.is_polynomial(u,c))
        check(f'ramified-weight-q{qq}-e{ee}-nu{nu}',all(qq*i-ee*j==nu for i,j in support(FF)))
    for dd1,dd2 in ((0,0),(1,0),(0,2),(2,1)):
        ff=1+z**dd1 if dd1 else s.Integer(2)
        gg=1+2*z**dd2 if dd2 else s.Integer(3)
        HH=(eps-(ee+1)*z)*ff*gg-z*(z-eps)*(ee*ff*s.diff(gg,z)+qq*s.diff(ff,z)*gg)
        check(f'ramified-homogeneous-q{qq}-e{ee}-{dd1}-{dd2}',s.expand(jac(Y*ff.subs(z,zz),BB*gg.subs(z,zz))-HH.subs(z,zz))==0)
        check(f'ramified-leading-q{qq}-e{ee}-{dd1}-{dd2}',s.degree(HH,z)==dd1+dd2+1)
# Conductor/contact algorithm: exact root-of-unity combinatorics versus gcd tower.
def conductor_contact(q:int,r:int,exponents:list[int]):
    exponents=sorted(set(exponents))
    if q<1 or any(t<=0 or t>=r for t in exponents) or gcd(q,gcd(*exponents,r) if exponents else r)!=1:
        raise ValueError('Primitive positive branch data required')
    d=q; fixed=0
    for t in exponents:
        dn=gcd(d,t);fixed+=(d-dn)*t;d=dn
    self_c=fixed+(d-1)*r-q+1
    contact=fixed+d*r
    return self_c,contact
for q in range(1,10):
    r=2*q+1
    for exps in ([q+1],[q+2],[q+1,q+2],[]):
        if any(t>=r for t in exps) or gcd(q,gcd(*exps,r) if exps else r)!=1:
            continue
        C,I=conductor_contact(q,r,exps)
        orders=[next(t for t in sorted(set(exps+[r])) if (j*t)%q) for j in range(1,q)]
        other=[next((t for t in sorted(set(exps)) if (j*t)%q),r) for j in range(q)]
        check(f'conductor-root-orbit-q{q}-{exps}',C==sum(orders)-q+1)
        check(f'contact-root-orbit-q{q}-{exps}',I==sum(other))
        check(f'contact-conductor-q{q}-{exps}',I==C+q-1+r and C>=0 and C%2==0)
for qq,ee in ((1,2),(1,3),(2,3),(3,2),(2,5),(3,4),(4,3)):
    C,I=conductor_contact(qq,2*qq+ee,[qq+ee])
    check(f'ramified-conductor-q{qq}-e{ee}',C==(qq-1)*(qq+ee-1))
    check(f'ramified-contact-q{qq}-e{ee}',I==qq*(qq+ee+1))
# Resultants are a separate polynomial-elimination oracle, not the gcd computation.
for q,r,chi,expected in ((2,5,-u**3,(2,8)),(3,7,-u**4,(6,15)),(3,7,-u**5,(8,17)),(4,9,u**6+u**7,(16,28))):
    Wa=chi+a*u**r; Wb=chi+b*u**r
    Fa=s.resultant(u**q-v,Wa-w,u)
    Fb=s.resultant(u**q-v,Wb-w,u)
    deriv=s.Poly(s.expand(s.diff(Fa,w).subs({v:u**q,w:Wa},simultaneous=True)),u)
    inter=s.Poly(s.expand(Fb.subs({v:u**q,w:Wa},simultaneous=True)),u)
    val_der=min(m[0] for m,co in deriv.terms() if co!=0)
    val_inter=min(m[0] for m,co in inter.terms() if co!=0)
    check(f'resultant-self-q{q}',val_der-q+1==expected[0])
    check(f'resultant-contact-q{q}',val_inter==expected[1])
# Matrix module countercontrol: every derivative identity may hold with no
# second algebra character. Algebra = S x S[T]/(T^4-X), source S=C[X,Y].
M=s.diag(1,X,1,1,1);N=s.diag(X,1,X,X,X)
check('mf-product',M*N==X*s.eye(5) and N*M==X*s.eye(5))
check('mf-X-derivative',M.diff(X)*N+M*N.diff(X)==s.eye(5))
check('mf-Y-derivative',M.diff(Y)*N+M*N.diff(Y)==s.zeros(5))
# T^4-X is Eisenstein at X; the proof rules out polynomial roots by valuation.
T=s.Symbol('T')
TM=s.Matrix([[0,0,0,X],[1,0,0,0],[0,1,0,0],[0,0,1,0]])
check('residual-algebra-characteristic-polynomial',TM.charpoly(T).as_expr()==T**4-X)
check('residual-algebra-multiplication',TM**4==X*s.eye(4))
check('ramification-connection-pole',s.cancel(4*T**3/(4*T**3))==1 and not (1/(4*T**3)).is_polynomial(T))
# Four module unit blocks in M do not define a second rank-one algebra factor.
report={'status':'PASS','checks_passed':len(checks),'sympy':s.__version__,
        'scope':'finite identity and hostile-control checks only; universal proofs require independent review',
        'checks':checks}
Path(__file__).with_name('frontier-unblocking-20260926.checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='checks'},indent=2))
