#!/usr/bin/env python3
"""Exact algebraic controls for LC-k. No geometric/source certification.

Requires SymPy. Run python3 check.py. Read proof.md for the universal argument;
this program checks explicit finite germs, arithmetic, and the RH obstruction.
"""
from __future__ import annotations
from collections import Counter, deque
from fractions import Fraction
from math import gcd
import json
import sympy as sp

COUNTS: Counter[str] = Counter()
u,v = sp.symbols('u v')

def check(condition: bool, category: str) -> None:
    if not condition:
        raise AssertionError(category)
    COUNTS[category] += 1

def divisors(n: int) -> list[int]:
    if n < 1:
        raise ValueError('positive integer required')
    return [j for j in range(1,n+1) if n%j==0]

def allowed(e: int,p: int,q: int) -> list[dict[str,int]]:
    if e<2 or not 2<=p<q or gcd(p,q)!=1:
        raise ValueError('require e>=2 and coprime 2<=p<q')
    out=[]
    for r in divisors(e):
        beta=e//r
        for alpha in sorted(set(divisors(p)+divisors(q))):
            if (alpha*r+1)%(p+q) or gcd(alpha,beta)!=1:
                continue
            k=(alpha*r+1)//(p+q)
            if k<1 or (p*q*k*k*beta)%alpha:
                continue
            N=p*q*k*k*beta//alpha
            out.append(dict(k=k,N=N,alpha=alpha,beta=beta,
                            centre=k*beta,surplus=N-e*k))
    return sorted(out,key=lambda z:(z['k'],z['alpha'],z['beta']))

def quotient_basis(P: sp.Expr,Q: sp.Expr) -> set[tuple[int,int]]:
    G=sp.groebner([P,Q],u,v,order='grevlex',domain=sp.QQ)
    if not G.is_zero_dimensional:
        raise AssertionError('model is not finite over zero')
    leading=[tuple(g.LM(order=G.order).exponents) for g in G.polys]
    def standard(m: tuple[int,int]) -> bool:
        return not any(all(m[i]>=ell[i] for i in range(2)) for ell in leading)
    seen={(0,0)}; todo=deque([(0,0)])
    while todo:
        a,b=todo.popleft()
        for m in [(a+1,b),(a,b+1)]:
            if m not in seen and standard(m):
                seen.add(m);todo.append(m)
        if len(seen)>10000:
            raise RuntimeError('model length exceeds explicit safety cap')
    return seen

def quotient_length(P: sp.Expr,Q: sp.Expr) -> int:
    return len(quotient_basis(P,Q))

def model(P: sp.Expr,Q: sp.Expr,e: int,k: int,p: int,q: int,
          expected: int,weights: tuple[int,int]) -> dict[str,int]:
    P,Q=sp.expand(P),sp.expand(Q)
    J=sp.Poly(sp.diff(P,u)*sp.diff(Q,v)-sp.diff(P,v)*sp.diff(Q,u),u,v)
    check(len(J.terms())==1 and J.monoms()[0]==(e-1,0), 'model_jacobian')
    P0,Q0=P.subs(u,0),Q.subs(u,0)
    check(len(sp.Poly(P0,v).terms())==1 and len(sp.Poly(Q0,v).terms())==1,
          'model_restriction')
    orders=(sp.degree(P0,v),sp.degree(Q0,v))
    check(orders==(p*k,q*k) and gcd(*orders)==k,'model_residue')
    for H in [P,Q]:
        wg={weights[0]*a+weights[1]*b for (a,b),_ in sp.Poly(H,u,v).terms()}
        check(len(wg)==1,'positive_weight_homogeneous')
    # Positive homogeneity + zero-dimensional ideal imply zero is the only
    # common zero. Thus this global quotient length is the LOCAL degree.
    N=quotient_length(P,Q)
    check(N==expected,'groebner_length')
    check(Fraction(p*q*e*k*k,(p+q)*k-1)==N,'local_degree_formula')
    check(any(t['k']==k and t['N']==N for t in allowed(e,p,q)), 'signature_filter')
    return dict(e=e,k=k,p=p,q=q,N=N,surplus=N-e*k)

def partitions(n: int,minimum: int=1):
    if n==0:
        yield ()
        return
    for j in range(minimum,n+1):
        for tail in partitions(n-j,j):
            yield (j,)+tail

def main() -> None:
    models=[]
    # Independent polynomial-ideal oracle: rank-one integral models.
    t=sp.symbols('t')
    for e in range(2,7):
        for m in range(2,6):
            P=u+v**m
            Q=sp.expand(sum((-1)**j*sp.binomial(e-1,j)*P**(e-1-j)*v**(m*j+1)
                            /sp.Integer(m*j+1) for j in range(e)))
            q=(e-1)*m+1
            models.append(model(P,Q,e,1,m,q,q,(m,1)))
    # Arbitrary transverse-power compositions of a k=2 ordinary cusp germ.
    P=v**4+u*v; Q=v**6+sp.Rational(3,2)*u*v**3+sp.Rational(3,8)*u**2
    for b in range(1,9):
        g=gcd(3,b)
        models.append(model(P.subs(u,u**b),Q.subs(u,u**b),3*b,2,2,3,8*b,(3//g,b//g)))
    # k=3 ordinary cusp, independent Padé/Wronskian construction.
    P=v**6+u*v**4+sp.Rational(5,8)*u**2*v**2+sp.Rational(3,32)*u**3
    Q=(v**9+sp.Rational(3,2)*u*v**7+sp.Rational(21,16)*u**2*v**5
       +sp.Rational(35,64)*u**3*v**3+sp.Rational(63,512)*u**4*v)
    for b in range(1,5):
        g=gcd(2,b)
        models.append(model(P.subs(u,u**b),Q.subs(u,u**b),7*b,3,2,3,27*b,(2//g,b//g)))
    # Important scope control: e=4 CAN have k=3 over (2,5), not (2,3).
    P=v**6+u*v
    Q=v**15+sp.Rational(5,2)*u*v**10+sp.Rational(15,8)*u**2*v**5+sp.Rational(5,16)*u**3
    for b in range(1,5):
        g=gcd(5,b)
        models.append(model(P.subs(u,u**b),Q.subs(u,u**b),4*b,3,2,5,18*b,(5//g,b//g)))
    # Diagonal-invariant Artinian quotients: independent local-length check
    # for the actual cyclic quotient extension in source-applications.md.
    quotient_examples=[]
    tuples=[
      (3,2,2,3,v**4+u*v,v**6+sp.Rational(3,2)*u*v**3+sp.Rational(3,8)*u**2),
      (7,3,2,3,v**6+u*v**4+sp.Rational(5,8)*u**2*v**2+sp.Rational(3,32)*u**3,
       v**9+sp.Rational(3,2)*u*v**7+sp.Rational(21,16)*u**2*v**5+sp.Rational(35,64)*u**3*v**3+sp.Rational(63,512)*u**4*v),
      (4,3,2,5,v**6+u*v,v**15+sp.Rational(5,2)*u*v**10+sp.Rational(15,8)*u**2*v**5+sp.Rational(5,16)*u**3)
    ]
    for e,g,p,q,P,Q in tuples:
        for H in [P,Q]:
            check(all((a-e*b)%g==0 for (a,b),coef in sp.Poly(H,u,v).terms()),'quotient_invariant_equations')
        basis=quotient_basis(P,Q)
        inv=sum((a-e*b)%g==0 for a,b in basis)
        check(len(basis)==g*inv,'quotient_invariant_length')
        check(inv==Fraction(p*q*e*g,(p+q)*g-1),'quotient_local_formula')
        quotient_examples.append(dict(e=e,g=g,k=1,p=p,q=q,N=inv,surplus=inv-e))
    for e in [2,4,10,20]:
        check({x['k'] for x in allowed(e,2,3)}=={1},'whole_component_singleton_list')
    for e in list(sp.primerange(3,150)):
        K={x['k'] for x in allowed(e,2,3)}
        al=[a for a in [1,2,3] if (a*e+1)%5==0]
        expected=set() if not al else {(al[0]*e+1)//5}
        check(K==expected,'ordinary_prime_index_formula')
    # Compare raw exterior Euler/linking identities with each signature.
    for e in range(2,101):
        for p in range(2,7):
            for q in range(p+1,11):
                if gcd(p,q)!=1: continue
                sig=allowed(e,p,q)
                for z in sig:
                    k,N,al,be=z['k'],z['N'],z['alpha'],z['beta'];c=k*be;a=N-e*k
                    check(a>=0 and a%c==0,'retained_cycle_partition')
                    check((N//c)**2*al*be==N*p*q,'raw_linking_transfer')
                    check(Fraction(1,al)-Fraction(a,c)==Fraction(N,c)*(Fraction(1,p)+Fraction(1,q)-1),
                          'raw_exterior_orbifold_euler')
                if p==2:
                    check(any(z['k']==1 for z in sig)==(e%((q+1)//2)==0), 'multiplicity_two_k1')
    # Ordinary cusp: index-four list really forces local k=1.
    check({z['k'] for z in allowed(4,2,3)}=={1},'index_four_ordinary')
    check({z['k'] for z in allowed(7,2,3)}=={3},'index_seven_ordinary')
    check(not allowed(5,2,3) and not allowed(11,2,3),'empty_signature')
    # No uniform k=1 or k<=2 extension survives the explicit germs.
    check(any(m['k']==3 and m['e']==7 for m in models),'mutation_k_le_two_rejected')
    check(any(m['k']==3 and m['e']==4 and m['q']==5 for m in models),
          'mutation_all_index_four_unramified_rejected')
    # Exact partition oracle for two incompatible target values.
    for f in range(1,14):
        pp=list(partitions(f))
        for A in pp:
            for B in pp:
                singles=A.count(1)+B.count(1)
                R=2*f-len(A)-len(B)
                check(2*R>=2*f-singles,'ramification_partition_bound')
                if singles<=1:
                    check(R>=f,'two_bad_values_exceed_polynomial_RH')
    # Sharpness of the at-most-one-exception input: Chebyshev maps have
    # two exceptional unramified preimages across the two branch fibres.
    for f in range(2,15):
        T=sp.chebyshevt(f,v);singles=0;ram=0
        for val in [-1,1]:
            _,factors=sp.factor_list(T-val,v)
            for fac,exponent in factors:
                d=sp.degree(fac,v)
                singles+=int(d)*(exponent==1)
                ram+=int(d)*(exponent-1)
                check(exponent in (1,2),'chebyshev_fibre_indices')
        check(singles==2 and ram==f-1,'two_exception_sharpness')
    print(json.dumps(dict(status='PASS',assertions=sum(COUNTS.values()),counts=dict(sorted(COUNTS.items())),
             explicit_models=len(models),quotient_examples=quotient_examples,model_examples=[m for m in models if (m['e'],m['k'],m['p'],m['q'])
                       in [(2,1,2,3),(3,2,2,3),(7,3,2,3),(4,3,2,5)]],
             ordinary_table={str(e):sorted({z['k'] for z in allowed(e,2,3)}) for e in range(2,21)}),indent=2))

if __name__=='__main__':
    main()
