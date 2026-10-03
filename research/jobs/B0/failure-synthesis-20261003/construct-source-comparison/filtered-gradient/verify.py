#!/usr/bin/env python3
"""Exact supporting controls for the written gradient-lift argument, not a JC2 proof."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import heapq
import json
from pathlib import Path
import sympy as s

x,y,X,Y,Z,t,u,v=s.symbols('x y X Y Z t u v')
counts=Counter()

def check(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group]+=1

def zero(expr):
    return s.cancel(expr)==0

def degree(f):
    return int(s.Poly(f,x,y).total_degree())

def homogenize(f,d=None):
    d=degree(f) if d is None else d
    return s.Poly(sum(c*X**i*Y**j*Z**(d-i-j) for (i,j),c in s.Poly(f,x,y).terms()),X,Y,Z).as_expr()

def order(f):
    f=s.cancel(f)
    if f==0: return s.oo
    num,den=s.fraction(f)
    def po(h): return min(m[0] for m,c in s.Poly(h,t).terms() if c)
    return po(num)-po(den)

def polynomial(f):
    return s.fraction(s.cancel(f))[1].free_symbols.isdisjoint({X,Y,Z})

def monomials(d):
    if d<0: return []
    return [X**i*Y**j*Z**(d-i-j) for i in range(d+1) for j in range(d-i+1)]

def coefficient_membership(M,g,p,q,d,k):
    """Independent finite homogeneous coefficient solve, not the inverse formula."""
    cols=[]
    for j,shift in enumerate((p,q)):
        for m in monomials(d-shift+k):
            cols.append([s.expand(M[i,j]*m) for i in range(2)])
    rhs=[s.expand(Z**k*g[i]) for i in range(2)]
    keys=sorted({(i,exp) for c in cols+[rhs] for i in range(2)
                 for exp,a in s.Poly(c[i],X,Y,Z).terms() if a})
    def encode(c):
        dd=[s.Poly(z,X,Y,Z).as_dict() for z in c]
        return s.Matrix([dd[i].get(exp,0) for i,exp in keys])
    target=encode(rhs)
    A=s.Matrix.hstack(*(encode(c) for c in cols)) if cols else s.zeros(len(keys),0)
    return A.rank()==A.row_join(target).rank()

def global_case(P,Q,r,ss,centre=(0,0),linear_oracle=False):
    kap=s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))
    check('actual_keller_guard',kap!=0 and not kap.free_symbols)
    p,q=degree(P),degree(Q); N=p+q-2
    Ph,Qh=homogenize(P),homogenize(Q)
    Ah,Ch=Ph-centre[0]*Z**p,Qh-centre[1]*Z**q
    T=s.expand((Q-centre[1])**r-(P-centre[0])**ss)
    D=max(r*q,ss*p); d=degree(T); nu=D-d
    Th=homogenize(T)
    M=s.Matrix([[s.diff(Ph,X),s.diff(Qh,X)],[s.diff(Ph,Y),s.diff(Qh,Y)]])
    g=s.Matrix([s.diff(Th,X),s.diff(Th,Y)])
    w=s.Matrix([-ss*Ah**(ss-1)*Z**(D-ss*p),r*Ch**(r-1)*Z**(D-r*q)])
    check('padded_degree',zero(Ch**r*Z**(D-r*q)-Ah**ss*Z**(D-ss*p)-Z**nu*Th))
    check('homogeneous_determinant',zero(M.det()-kap*Z**N))
    check('gradient_integrability',zero(s.diff(M[0,0],Y)-s.diff(M[1,0],X)) and
          zero(s.diff(M[0,1],Y)-s.diff(M[1,1],X)))
    check('exact_lift',all(zero(z) for z in M*w-Z**nu*g))
    check('adjugate_lift',all(zero(z) for z in M.adjugate()*g-kap*Z**(N-nu)*w))
    check('degree_bound',0<=nu<=N)
    check('primitive_coefficient',any(s.expand(z.subs(Z,0))!=0 for z in w))
    check('three_column_syzygy',all(zero(z) for z in M.row_join(g)*s.Matrix([w[0],w[1],-Z**nu])))
    for k in sorted({max(0,nu-1),nu,nu+1}):
        lift=M.inv()*g*Z**k
        check('annihilator_inverse',all(polynomial(z) for z in lift)==(k>=nu))
        if linear_oracle:
            check('annihilator_coefficient_oracle',coefficient_membership(M,g,p,q,d,k)==(k>=nu))
    return dict(p=p,q=q,N=N,D=D,d=d,nu=nu,M=M,g=g,w=w,Th=Th)

def truncated_vector(g,L):
    return s.Matrix([s.expand(g[i]).coeff(t,k) for i in range(2) for k in range(L)])

def dvr_controls():
    for a in range(1,4):
        for b in range(1,4):
            N=a+b; L=N+1
            U=s.Matrix([[1,t],[0,1]]); V=s.Matrix([[1,0],[t,1]])
            M=U*s.diag(t**a,t**b)*V
            columns=[]
            for i in range(2):
                for j in range(L): columns.append(truncated_vector(M[:,i]*t**j,L))
            A=s.Matrix.hstack(*columns); ar=A.rank()
            check('dvr_total_length',2*L-ar==N)
            for k in range(3):
                g=s.Matrix([t**k,1+t])
                lift=M.inv()*g
                amin=min(order(z*t**N) for z in lift)
                predicted=max(0,N-amin)
                cyclic=s.Matrix.hstack(*(truncated_vector(g*t**j,L) for j in range(N)))
                observed=A.row_join(cyclic).rank()-ar
                check('dvr_image_rank_oracle',observed==predicted)
                check('dvr_tor_kernel',N-observed==min(N,amin))
                for j in range(N+1):
                    check('dvr_annihilator_threshold',all(order(z*t**j)>=0 for z in lift)==(j>=observed))


def conductor_controls():
    for m in range(2,5):
        for n in range(m+1,m+5):
            if s.gcd(m,n)!=1: continue
            for extra in (None,1,2):
                f=v**m-u**n
                c=(m-1)*(n-1)
                if extra is not None:
                    f*=v-2*u**extra
                    c+=min(n,m*extra)
                f=s.expand(f)
                d=s.Poly(f,u,v).total_degree()
                F=sum(co*Z**i*Y**j*X**(d-i-j) for (i,j),co in s.Poly(f,u,v).terms())
                sub={X:1,Y:t**n,Z:t**m}
                gx=s.diff(F,X).subs(sub,simultaneous=True)
                gy=s.diff(F,Y).subs(sub,simultaneous=True)
                check('total_conductor_gradient',min(order(gx),order(gy))==c+m-1)
                fp=s.diff(f,v).subs({u:t**m,v:t**n},simultaneous=True)
                check('conductor_residue_order',order(m*t**(m-1)/fp)==-c)
                if extra is not None:
                    check('cross_factor_not_discarded',min(order(gx),order(gy))!=(m-1)*(n-1)+m-1)


def semigroup_conductor(gens):
    """Independent Apéry-set shortest paths for a numerical semigroup."""
    m=min(gens); dist=[10**20]*m; dist[0]=0; todo=[(0,0)]
    while todo:
        d,r=heapq.heappop(todo)
        if d!=dist[r]: continue
        for a in gens:
            nr=(r+a)%m; nd=d+a
            if nd<dist[nr]: dist[nr]=nd; heapq.heappush(todo,(nd,nr))
    if max(dist)>=10**20: raise ValueError('not a numerical semigroup')
    return max(dist)-m+1


def infinity_automorphisms():
    for m in range(2,6):
        z=s.symbols('z')
        P=x+y**m; Q=y
        data=global_case(P,Q,2,3)
        d=3*m; uc=t**d/(t**(d-2)-1); vc=t**(d-3)/(t**(d-2)-1)
        sub={X:1,Y:vc,Z:uc}
        gv=[s.cancel(a.subs(sub,simultaneous=True)) for a in data['g']]
        wv=[s.cancel(a.subs(sub,simultaneous=True)) for a in data['w']]
        b=min(order(a) for a in gv)
        c=d*(d-3)
        check('actual_infinity_content',b==d*(d-2)-1)
        check('actual_infinity_conductor',b==c+d-1)
        check('actual_infinity_semigroup',semigroup_conductor([d-3,d,d*m-2])==c)
        check('actual_infinity_generating_order',order(vc**m+uc**(m-1))==d*m-2)
        check('actual_infinity_primitive_lift',max(0,b-min(order(a) for a in wv))==(m-2)*d+3)
        check('actual_infinity_nonprimitive_zero',all(order(a)>=0 for a in wv))
        check('cusp_normalization',zero(data['Th'].subs(sub,simultaneous=True)))
        check('source_inverse',zero((P-Q**m)-x) and zero(Q-y))


def marked_order_controls():
    # Arithmetic checks are synthetic DVR data, never asserted source realizations.
    for p,q in [(2,3),(4,6),(6,10),(9,12),(10,15)]:
        r,ss=q//int(s.gcd(p,q)),p//int(s.gcd(p,q))
        # Reorder so s*p=r*q.
        r,ss=ss,r
        D=max(ss*p,r*q); N=p+q-2; h=max(p,q)
        for nu in sorted({0,1,N}):
            d=D-nu
            for ell in (1,2,3):
                amin=min((D-p)*ell,(D-q)*ell)
                lam=max(0,nu*ell-amin)
                check('finite_mark_formula',lam==max(0,h-d)*ell)
                check('finite_mark_tor',nu*ell-lam==min(nu,D-h)*ell)
                for e in (1,2,5):
                    c=(d-3)*ell-e+1; b=c+ell-1
                    if c<0 or b<0: continue
                    check('primitive_mark_formula',max(0,nu*ell+b-amin)==max(0,(h-2)*ell-e))
                    check('conductor_sign_not_proved',((d-2)*ell-1-b)==e-1)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('checks.json'))
    args=parser.parse_args()
    for m in (1,2,3):
        for n in (2,3):
            P=x+y**m; Q=y+P**n
            out=global_case(P,Q,1,n,linear_oracle=True)
            check('unbounded_automorphism_pattern',out['nu']==m*n-1 and out['d']==1)
            U,V=s.symbols('U V'); invx=U-(V-U**n)**m; invy=V-U**n
            check('inverse_source_x',zero(invx.subs({U:P,V:Q},simultaneous=True)-x))
            check('inverse_source_y',zero(invy.subs({U:P,V:Q},simultaneous=True)-y))
            check('inverse_target_P',zero(P.subs({x:invx,y:invy},simultaneous=True)-U))
            check('inverse_target_Q',zero(Q.subs({x:invx,y:invy},simultaneous=True)-V))
    global_case(x+y**2,y+(x+y**2)**2,2,3,(1,-2))
    bad=s.Matrix([[1+x*y,-x**2],[y**2,1-x*y]])
    check('nonintegrable_determinant_control',zero(bad.det()-1))
    check('nonintegrable_column_control',s.diff(bad[0,0],y)-s.diff(bad[1,0],x)==x and
          s.diff(bad[0,1],y)-s.diff(bad[1,1],x)==y)
    check('retained_ramification_mutation',s.diff(x*x,x)!=1 and s.diff(x*x,x).subs(x,0)==0)
    dvr_controls(); conductor_controls(); infinity_automorphisms(); marked_order_controls()
    payload=dict(status='PASS',arithmetic='exact QQ polynomials, rational functions and finite multiplication matrices',
        checks_by_group=dict(sorted(counts.items())),total_checks=sum(counts.values()),
        verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sympy_version=s.__version__,
        independent_mathematical_review='NOT RUN',jc2_completed=False,
        scope='Supporting identities, genuine automorphism controls and separately labelled local/arithmetic controls. Not universal proof certification.')
    args.output.write_text(json.dumps(payload,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':payload['status'],'total_checks':payload['total_checks']}))

if __name__=='__main__': main()
