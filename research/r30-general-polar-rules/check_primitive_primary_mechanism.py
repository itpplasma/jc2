#!/usr/bin/env python3
"""Exact controls for the primitive-primary mechanism (not a universal proof).

Independent construction of the canonical jet kernel by weight bands, comparison
with a direct binomial jet matrix, fresh full-kernel specializations, and the
nonprimitive missing-cluster control. Only exact SymPy/rational arithmetic.
"""
from __future__ import annotations
import argparse
import json
import math
import time
from collections import defaultdict
import sympy as S

x, y, t, w, z, sig, X, Y, U = S.symbols('x y t w z sigma X Y U')

def require(test, msg):
    if not test:
        raise AssertionError(msg)

def val(p, var):
    p = S.Poly(S.expand(p), var)
    require(not p.is_zero, 'valuation requested for zero polynomial')
    return min(m[0] for m, _ in p.terms())

def weight_groups(a,b,k,r):
    groups = defaultdict(list)
    for i in range(a*r+1):
        for j in range((k+b)*r+1):
            groups[b*i-a*j].append((i,j))
    return {d: sorted(v) for d,v in sorted(groups.items())}

def kernel_basis(a,b,k,r,all_components=False):
    """Construct K without Gaussian elimination; all_components enforces all g factors."""
    g=math.gcd(a,b)
    ab,bb=a//g,b//g
    Z=x**ab*y**bb
    out=[]
    for d,pairs in weight_groups(a,b,k,r).items():
        i0,j0=pairs[0]
        L=len(pairs)-1
        require(pairs==[(i0+ab*q,j0+bb*q) for q in range(L+1)],'weight-band progression')
        h=max(0,(b-d)//(a*k)+1)
        need=g*h if all_components else h
        factor=(Z**g-1)**h if all_components else (Z-1)**h
        for q in range(L-need+1):
            out.append(S.expand(x**i0*y**j0*factor*Z**q))
    return out

def jet_rows(poly,a,b,k,r):
    """Native rows directly from source monomials (no branch or chart assumptions)."""
    rows=defaultdict(lambda:S.Integer(0))
    for (i,j),c in S.Poly(poly,x,y).terms():
        for h in range(j+1):
            e=b*i-a*j+a*k*h
            if e<=b:
                rows[(e,h)]+=c*S.binomial(j,h)
    return {key:S.expand(c) for key,c in rows.items() if c!=0}

def direct_jet_matrix(a,b,k,r):
    mon=[(i,j) for i in range(a*r+1) for j in range((k+b)*r+1)]
    keys=sorted({(b*i-a*j+a*k*h,h) for i,j in mon for h in range(j+1)
                 if b*i-a*j+a*k*h<=b})
    A=S.Matrix([[S.binomial(j,h) if b*i-a*j+a*k*h==e else 0 for i,j in mon]
                for e,h in keys])
    return mon,A

def primary(poly,M,N):
    D=M+N
    phi=S.expand(sig**D*poly.subs({x:X/sig,y:1/sig},simultaneous=True))
    F=S.diff(phi,X)
    G=S.expand(D*phi-sig*S.diff(phi,sig)-X*F)
    require(S.Poly(F,X).degree()==M-1,'primary degree F')
    require(S.Poly(G,X).degree()==M,'primary degree G')
    require(S.Poly(F,X).LC().subs(sig,0)==M,'primary unit leading F')
    require(S.Poly(G,X).LC().subs(sig,0)==N,'primary unit leading G')
    R=S.resultant(F,G,X)
    return val(R,sig), S.factor(R),F,G

def sample(a,b,k,r,seed=0,all_components=False,lam=1):
    H=y**k*(x**a*y**b-1)
    basis=kernel_basis(a,b,k,r,all_components)
    # Every basis coefficient is nonzero. Alternating signs probe cancellation.
    delta=S.expand(sum(((-1)**(j+seed)*(1+(3*j+seed)%7))*v for j,v in enumerate(basis)))
    require(not jet_rows(delta,a,b,k,r),'literal kernel membership')
    P=S.expand(H**r+S.Rational(lam)*x+delta)
    require(S.Poly(P,x,y).coeff_monomial(x**(a*r)*y**((k+b)*r))==1,'corner')
    M,N=a*r,(k+b)*r
    got,R,F,G=primary(P,M,N)
    expected=M*(M+N-k-1)-b
    require(got==expected,f'primary mismatch {a,b,k,r}: {got}!={expected}')
    leading=(-1)**(M-1)*M**M*(k*r)**(a-1)*S.Rational(b,a)**(a*(r-1))*S.Rational(lam)**(a*(r-1))
    require(S.Poly(R,sig).nth(got)==leading,'universal leading coefficient')
    return {'parameters':[a,b,k,r],'seed':seed,'kernel_dimension':len(basis),
            'delta_terms':len(S.Poly(delta,x,y).terms()),'order':got,
            'expected':expected,'leading_coefficient':str(leading),'lambda':lam,'all_components':all_components}

def check_basis():
    results=[]
    for pars in [(2,1,2,2),(3,2,2,2),(2,2,2,2),(1,3,1,2)]:
        a,b,k,r=pars
        basis=kernel_basis(*pars)
        mon,A=direct_jet_matrix(*pars)
        B=S.Matrix([[S.Poly(f,x,y).coeff_monomial(x**i*y**j) for f in basis] for i,j in mon])
        require(A*B==S.zeros(A.rows,len(basis)),'kernel matrix identity')
        require(B.rank()==len(basis),'basis independence')
        require(len(basis)==len(mon)-A.rank(),'kernel basis completeness')
        results.append({'parameters':list(pars),'dimension':len(basis),'rows':A.rows})
    return results

def simple_lift(f,g,root,n):
    """t-adic lift, r=2 nonprimitive control only; rational exact coefficients."""
    coeff=[S.Rational(root)]
    pivot=S.diff(f,U).subs({t:0,U:root})
    require(pivot!=0,'simple pivot')
    for q in range(1,n+1):
        cur=sum(c*t**j for j,c in enumerate(coeff))
        known=S.Poly(S.expand(f.subs(U,cur)),t).nth(q)
        coeff.append(S.cancel(-known/pivot))
    cur=sum(c*t**j for j,c in enumerate(coeff))
    fr=S.Poly(S.expand(f.subs(U,cur)),t)
    gr=S.Poly(S.expand(g.subs(U,cur)),t)
    require(all(fr.nth(q)==0 for q in range(n+1)),'Hensel residual')
    nn=next(q for q in range(n+1) if gr.nth(q)!=0)
    return nn,gr.nth(nn)

def missing_cluster():
    a=b=k=r=2
    H=y**2*(x**2*y**2-1)
    delta=(x*y-1)*(x*y**2-y-1)
    P=S.expand(H**2+x+delta)
    require(not jet_rows(delta,a,b,k,r),'known plus-component kernel')
    # At the other edge component x=-t^2, y=t^-2+t^2*w, a pole remains.
    other=S.expand(delta.subs({x:-t**2,y:t**-2+t**2*w},simultaneous=True))
    require(other.coeff(t,-2)==4,'uncontrolled component pole 4/t^2')
    got,R,F,G=primary(P,4,8)
    require(got==32,'known projective order')
    f=S.expand(F.subs({sig:t**2,X:t**4*U},simultaneous=True)/t**12)
    g=S.expand(G.subs({sig:t**2,X:t**4*U},simultaneous=True)/t**16)
    pieces={str(eps):simple_lift(f,g,eps,10) for eps in (0,1,-1)}
    require(pieces['0'][0]==0,'zero cluster unit')
    require(pieces['1'][0]==10,'controlled plus cluster')
    require(pieces['-1'][0]==6,'uncontrolled minus cluster')
    require((48+sum(p[0] for p in pieces.values()))//2==32,'cluster sum 32')
    return {'primary_order':got,'naive_formula':34,
            'cluster_orders_and_coefficients':{s:[v,str(c)] for s,(v,c) in pieces.items()},
            'other_component_delta':str(other),
            'meaning':'one kernel controls one monodromy orbit, not both'}

def rectangular_budget():
    controls=[(3,3,x**3*(y**3+y+1)+x**2*(y**2+2)+x*(3*y+1)+y**2+y),
              (4,6,(y**2*(x**2*y-1))**2+x),
              (2,4,x**2*(y-1)**2*(y+1)**2+x+y)]
    results=[]
    for M,N,P in controls:
        P=S.expand(P); D=M+N
        psi=S.expand(t**M*P.subs(x,1/t))
        A=S.expand(M*psi-t*S.diff(psi,t))
        B=S.diff(psi,y)
        F=S.expand(t**(D-1)*S.diff(P,x).subs({x:1/t,y:Y/t},simultaneous=True))
        G=S.expand(t**(D-1)*S.diff(P,y).subs({x:1/t,y:Y/t},simultaneous=True))
        require(S.expand(F.subs(Y,t*y)-t**N*A)==0,'opposite Px blowup')
        require(S.expand(G.subs(Y,t*y)-t**(N-1)*B)==0,'opposite Py blowup')
        left=S.resultant(F,G,Y); right=t**(N*(N-1))*S.resultant(A,B,y)
        require(S.expand(left-right)==0,'exact opposite resultant scaling')
        results.append({'rectangle':[M,N],'opposite_order':val(left,t),
                        'fixed_term':N*(N-1),'excess':val(S.resultant(A,B,y),t)})
    aa,bb,kk,rr=S.symbols('a b k r',integer=True,positive=True)
    MM=aa*rr; NN=(kk+bb)*rr; DD=MM+NN
    ip=MM*(DD-kk-1)-bb
    require(S.expand((DD-1)**2-ip-NN*(NN-1)-((MM-1)*(NN-1)+MM*kk+bb))==0,
            'budget simplification')
    return results

def derivative_mechanisms():
    # Use generic polynomial data: SymPy leaves equivalent dummy-variable Subs
    # forms unequal for an unspecified function of two variables.
    v=S.symbols('v'); h1,h2,c,d,e,f=S.symbols('h1 h2 c d e f')
    h=h1*t+h2*t**2
    BB=v**3+c*t**2+d*t*v+e*t*v**2+f*t**3
    for E,L,K in [(8,4,8),(12,4,12),(6,2,4)]:
        vv=(U-h)/t**L
        AA=t**E*BB.subs(v,vv)
        got=K*AA-t*S.diff(AA,t)+U*S.diff(AA,U)
        expected=t**E*((K-E)*BB.subs(v,vv)-t*S.diff(BB,t).subs(v,vv)
          +(L*vv+t**(1-L)*S.diff(h,t)+U*t**(-L))*S.diff(BB,v).subs(v,vv))
        require(S.expand(got-expected)==0,'moving-center Euler cancellation')
    return {'moving_center_chain_rule':'PASS on three symbolic polynomial controls',
            'scope':'identity only; normal-form existence is separate'}

def mate_matrix():
    # Genuine tame pair; no fabricated polynomial mate for an RNS control.
    P=x+(y+x**2)**2; Q=y+x**2
    D=4; E=2
    def hp(R,degree):
        return S.expand(sig**degree*R.subs({x:X/sig,y:1/sig},simultaneous=True))
    F=hp(S.diff(P,x),D-1); G=hp(S.diff(P,y),D-1)
    FQ=hp(S.diff(Q,x),E-1); GQ=hp(S.diff(Q,y),E-1)
    power=D+E-2
    require(S.expand(F*GQ-G*FQ-sig**power)==0,'homogeneous actual Keller identity')
    f=S.Poly(F,X).monic().as_expr(); n=int(S.degree(f,X))
    def mult(A):
        columns=[]
        for j in range(n):
            rem=S.rem(A*X**j,f,X)
            columns.append(S.Matrix([S.expand(rem).coeff(X,i) for i in range(n)]))
        return S.Matrix.hstack(*columns)
    MG=mult(G); MQ=mult(FQ)
    require((MG*MQ+sig**power*S.eye(n)).applyfunc(S.expand)==S.zeros(n),'mate matrix factorization')
    require(S.expand(MG.det()*MQ.det()-(-sig**power)**n)==0,'mate norm identity')
    from sympy.matrices.normalforms import smith_normal_form
    DG=smith_normal_form(MG,domain=S.QQ[sig]); DQ=smith_normal_form(MQ,domain=S.QQ[sig])
    eg=sorted(val(DG[i,i],sig) for i in range(n)); eq=sorted(val(DQ[i,i],sig) for i in range(n))
    require(eq==[power-e for e in reversed(eg)],'Smith exponents complement')
    badQ=Q**2
    badFQ=hp(S.diff(badQ,x),3); badGQ=hp(S.diff(badQ,y),3)
    require(S.expand(F*badGQ-G*badFQ-sig**6)!=0,'non-Keller negative control')
    return {'rank':n,'power':power,'G_Smith_orders':eg,'Qx_Smith_orders':eq,
            'scope':'actual automorphism control; native restricted-image obstruction not established'}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--suite',choices=['all','kernel','samples','cluster','budget','chain','mate'],default='all')
    args=ap.parse_args(); start=time.monotonic(); out={}
    if args.suite in ('all','kernel'):out['kernel']=check_basis()
    if args.suite in ('all','samples'):
        pars=[(2,1,2,2),(2,1,2,3),(3,2,2,2),(1,3,1,2),(2,5,1,2),(3,1,1,2),
              (1,1,1,3),(2,9,10,2)]
        out['primitive']=[sample(*p,seed=i) for i,p in enumerate(pars)]
        out['all_component_nonprimitive']=[sample(2,2,2,2,seed=3,all_components=True),
             sample(3,3,1,2,seed=2,all_components=True)]
        out['other_leakage']=[sample(2,1,2,2,seed=8,lam=-3),sample(1,3,1,2,seed=9,lam=2)]
    if args.suite in ('all','cluster'):out['missing_cluster']=missing_cluster()
    if args.suite in ('all','budget'):out['rectangular_budget']=rectangular_budget()
    if args.suite in ('all','chain'):out['derivative']=derivative_mechanisms()
    if args.suite in ('all','mate'):out['mate_matrix']=mate_matrix()
    out['seconds']=round(time.monotonic()-start,3)
    print(json.dumps(out,indent=2)); print('PASS primitive-primary mechanism exact controls')
    print('Universal proofs and source applicability require independent mathematical review.')

if __name__=='__main__':main()
