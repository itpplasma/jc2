#!/usr/bin/env python3
"""Exact high-tail Euler-current identities; no Groebner calculation.

Frozen prediction: in d > 3h, all original quartic
residuals belong to the coefficient ideal of the cubic current U*V.
This does NOT predict that every degree-four monomial belongs to it.
All arithmetic in the proof tests is Q(lambda) or characteristic zero.
The numeric oracle constructs ALL descending rows independently, then
reconstructs the original ascending-y square and the new current formula.
"""
from __future__ import annotations
import argparse
import signal
import time
from collections import defaultdict
import sympy as s
from sympy.polys.domains import QQ
from sympy.polys.rings import ring


def convolution(a, b, zero):
    out = [zero] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    out[i+j] += ai*bj
    return out


def residual(d: int, h: int, w):
    """Original descending miner, all rows, then an ascending-square oracle."""
    expr = s.sympify(w)
    K = QQ if expr.is_Rational else QQ.algebraic_field(expr)
    rw = K.from_sympy(expr)
    R, *X = ring(','.join([f'x{i}' for i in range(h, 1, -1)]+['c']), K)
    c = X[-1]; zero = R.zero
    rat = lambda n, m=1: K(n)/K(m)
    lam = rat(3,4)/(3-2*rw); k = 6-8*d
    mul = lambda a,b: convolution(a,b,zero)
    get = lambda a,j: a[j] if 0 <= j < len(a) else zero
    cv = lambda a,b,j: sum((a[i]*b[j-i] for i in range(max(0,j-len(b)+1), min(len(a)-1,j)+1)),zero)
    Q = [zero]*(d+1); Q[0] = R.one; Q[d] = c
    for i,x in zip(range(h,1,-1),X): Q[d-i] = x
    Q2=mul(Q,Q); Q3=mul(Q2,Q); Q4=mul(Q2,Q2)
    L=[R.ground_new(lam)]
    for r in range(1,2*d):
        H=(k+2*r)*cv(L,L,r)-3*cv(L,Q2,r)+3*c*cv(L,Q,r-d)+rat(3,8)*get(Q4,r)-rat(3,4)*c*get(Q3,r-d)
        delta=(2*k+4*r)*lam-3 if r<2*d-1 else k*lam-rat(3,2)
        assert delta != 0
        L.append(-H/delta)
    source_b=L[-1]; jet_a=L[-2]
    L.append(-c*c/4)
    mu1=-c*jet_a/3; mu0=source_b*jet_a/3
    L2=mul(L,L); LQ=mul(L,Q); LQ2=mul(L,Q2)
    E=[]
    for r in range(4*d+1):
        E.append((k+2*r)*get(L2,r)-3*get(LQ2,r)+3*c*get(LQ,r-d)-2*source_b*get(L,r-2*d+1)+rat(3,8)*get(Q4,r)-rat(3,4)*c*get(Q3,r-d)+rat(3,2)*source_b*get(Q2,r-2*d+1)-3*mu1*get(Q,r-3*d+2)+(6*mu0 if r==4*d-3 else zero))
    assert not any(E[:2*d]) and not any(E[4*d-3:])
    # An independent ring has y as a polynomial generator. Differentiate it,
    # rather than recycling the descending convolution residual formula.
    S,y=ring('y',R)
    A=S.from_dict({(2*d-r,):v for r,v in enumerate(L) if v})
    q=S.from_dict({(d-r,):v for r,v in enumerate(Q) if v})
    sq=6*(A-q*q/4+c*q/4-source_b*y/6)**2-4*y*A*A.diff(y)-6*(c*q/4-source_b*y/6)**2+source_b*y*q*q-3*mu1*y*y*q+6*mu0*y**3
    assert all(sq.get((4*d-r,),zero)==E[r] for r in range(4*d+1))
    return R,X,L,Q,E,source_b,lam,rw


def symbolic_identities():
    l,T,p,a,B,da,dB,du=s.symbols('l T p a B da dB du')
    d=3*(4*l-1)**2/(64*l*l)
    A=l*T*T+a*T+B; Q=T+p
    DA=2*d*l*T*T+(d*a+da)*T+dB
    E=s.Poly(s.expand(6*A*A-4*A*DA-3*A*Q*Q+s.Rational(3,8)*Q**4),T)
    assert s.factor(E.coeff_monomial(T**4))==0
    fa=s.factor(s.solve(E.coeff_monomial(T**3),da)[0])
    fB=s.factor(s.solve(E.coeff_monomial(T**2).subs(da,fa),dB)[0])
    G=s.factor(E.coeff_monomial(T).subs({da:fa,dB:fB}))
    H=s.factor(E.coeff_monomial(1).subs({da:fa,dB:fB}))
    U,V=s.symbols('U V'); subst={p:(a+U)/(2*l),B:(a*a+U*U-2*V)/(4*l)}
    kappa=s.Rational(3,2)-3/(32*l*l)
    nu=(48*l*l-24*l+15)/(64*l*l)
    delta=3*(4*l-1)/(16*l*l)
    assert s.factor(G.subs(subst)-3*U*V/(8*l**3))==0
    assert s.factor(H.subs(subst)-3*(V*V-U**4+2*U*(U+a)*V)/(32*l**4))==0
    fa1=s.factor(fa.subs(subst)); fB1=s.factor(fB.subs(subst))
    assert s.factor(fa1-(d*a-delta*U))==0
    dv=s.factor(a*fa1+U*du-2*l*fB1)
    assert s.factor(dv-(kappa*V+U*du-nu*U*U))==0
    # Derivation identities yielding actual coefficient-ideal certificates.
    dF=du*V+U*dv; F=U*V
    assert s.factor(2*V*dv-2*kappa*V*V-2*(du-nu*U)*F)==0
    assert s.factor(4*U**3*du-4*nu*U**4-4*U*dF+4*(du+kappa*U)*F)==0
    w=s.symbols('w'); ll=3/(4*(3-2*w)); dd=w*w/3
    for left,right in [(kappa,2*w-2*dd),(nu,5*dd-4*w+3),(delta,2*w-4*dd)]:
        assert s.factor(left.subs(l,ll)-right)==0
    eta=-(w-3)*(3*w**3-8*w*w+9)/(6*(w-2)**2*(2*w-3))
    al,c=s.symbols('al c'); AA=ll*T*T+al*c*T-c*c/4; qq=T+c
    EE=s.Poly(s.expand(6*(AA-qq*qq/4+c*qq/4)**2-4*AA*dd*T*s.diff(AA,T)-6*(c*qq/4)**2),T,c)
    al0=s.solve(EE.coeff_monomial(T**3*c),al)[0]
    assert s.factor(EE.coeff_monomial(T*T*c*c).subs(al,al0)-eta)==0
    # Positive-root and negative-root domains |w|>3; each shifted factor
    # has a nonzero constant and coefficients of just one sign.
    z=s.symbols('z')
    for sg in [1,-1]:
        cc=s.Poly((3*w**3-8*w*w+9).subs(w,sg*(z+3)),z).all_coeffs()
        assert len({s.sign(v) for v in cc if v})==1 and cc[-1]!=0
    print('PASS universal factorization, Euler resolvent, both quartic certificates, eta unit')


def current_oracle(d: int, h: int, w):
    assert d>3*h
    R,X,L,Q,E,b,lam,rw=residual(d,h,w)
    assert not b
    W=tuple(range(h,1,-1))+(0,)
    kill=lambda f:R.from_dict({m:v for m,v in f.items() if m[-1]<2})
    P=[R.zero]*(h+1);P[0]=X[-1]/2
    for i,x in zip(range(h,1,-1),X):P[i]=x
    U=[P[i]*(2*lam*(d-i)/(2*rw-R.domain(3*d+i))) for i in range(h+1)]
    acur=[u*(2*rw-4*d)/(d-i) for i,u in enumerate(U)]
    mul=lambda a,b:convolution(a,b,R.zero)
    U2=mul(U,U);kappa=2*rw-2*d;nu=5*d-4*rw+3
    V=[v*(R.domain(e)-2*nu)/(2*(R.domain(e)-kappa)) for e,v in enumerate(U2)]
    F=mul(U,V)
    H0=mul(V,V);U4=mul(U2,U2)
    term=mul([u+a for u,a in zip(U,acur)],F)
    H=[(H0[i]-U4[i]+2*term[i])*(R.domain(3)/(32*lam**4)) for i in range(4*h+1)]
    want=[R.zero]*(4*d+1)
    for e,f in enumerate(F):want[3*d-e]+=f*(R.domain(3)/(8*lam**3))
    for e,f in enumerate(H):want[4*d-e]+=f
    assert all(kill(v)==kill(z) for v,z in zip(E,want))
    # Recover cubic coefficients from the actual, possibly collided rows.
    # H_e is an explicit sum of u_i*F_(e-i); in the row 3d-j,
    # e=d+j and e-i>j. Descending j therefore gives a triangular inverse.
    recovered={}
    for j in range(3*h,3,-1):
        e=d+j
        correction=R.zero
        if e<=4*h:
            for i,u in enumerate(U):
                jj=e-i
                if not u or jj>3*h or jj<4:continue
                assert jj>j and jj in recovered
                co=2*(R.domain(i)-nu)/(R.domain(e)-2*kappa)-4*(R.domain(e-2*i)-kappa)/(R.domain(e)-4*nu)+2*(R.domain.one+(2*rw-4*d)/(d-i))
                correction+=u*recovered[jj]*co*(R.domain(3)/(32*lam**4))
        recovered[j]=kill((E[3*d-j]-correction)*(8*lam**3/R.domain(3)))
        assert recovered[j]==kill(F[j])
    for i,u in enumerate(acur):assert kill(L[d-i])==kill(u)
    for i,u in enumerate(U):
        assert kill(P[i]*(2*lam)-acur[i])==kill(u)
    print(f'PASS independent original square / descending miner / Euler current d={d} h={h} w={w}')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--symbolic-only',action='store_true')
    parser.add_argument('--d',type=int);parser.add_argument('--h',type=int)
    args=parser.parse_args()
    signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('55-second cap')))
    signal.alarm(55);start=time.monotonic()
    symbolic_identities()
    if not args.symbolic_only:
        pairs=[(args.d,args.h)] if args.d is not None else [(7,2),(10,3),(13,4),(16,5),(19,6),(22,7),(25,8)]
        for d,h in pairs:
            for sign in [1,-1]:current_oracle(d,h,sign*s.sqrt(3*d))
    print(f'PASS completed in {time.monotonic()-start:.3f}s')


if __name__=='__main__':main()
