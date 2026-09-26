#!/usr/bin/env python3
"""Exact tests for marked recursive end descent; not a topology proof.

Python >=3.10. The core tests use only the standard library. --resultants
adds independent implicit-curve checks using SymPy. No network or repository
mutation occurs. A finite series without gcd one is reported as insufficient,
never as proof that a later characteristic term does not exist.
"""
from __future__ import annotations
import argparse
import itertools
import json
import math
from collections import Counter
from fractions import Fraction as F
from typing import Iterable

COUNTS: Counter[str] = Counter()

def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)
    COUNTS[label.split(':', 1)[0]] += 1


def mul(a: list[F], b: list[F], n: int) -> list[F]:
    out = [F(0)] * n
    for i, ai in enumerate(a[:n]):
        if ai:
            for j, bj in enumerate(b[:n-i]):
                if bj:
                    out[i+j] += ai*bj
    return out


def power(a: list[F], k: int, n: int) -> list[F]:
    if k < 0:
        return power(inverse(a, n), -k, n)
    out = [F(1)] + [F(0)]*(n-1)
    while k:
        if k & 1:
            out = mul(out, a, n)
        a = mul(a, a, n)
        k //= 2
    return out


def inverse(a: list[F], n: int) -> list[F]:
    if not a or a[0] == 0:
        raise ValueError('Nonunit formal denominator')
    out = [1/a[0]] + [F(0)]*(n-1)
    for k in range(1, n):
        out[k] = -sum(a[i]*out[k-i] for i in range(1, min(k+1, len(a))))/a[0]
    return out


def shifted(a: list[F], shift: int, n: int) -> list[F]:
    return ([F(0)]*shift + a)[:n]


def add(a: list[F], b: list[F], n: int) -> list[F]:
    return [(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0) for i in range(n)]


def corner_series(p: dict[int, F], q: dict[int, F], n: int) -> tuple[int, int, list[F]]:
    """Return M,N,A mod u**n where Q=u**(-N), P=u**(-M)*A.

    Uses u-adic Newton iteration for w=u*t. Each Newton update is verified by
    substitution. q must be monic. No formal limit is called a polynomial.
    """
    M, N = max(p), max(q)
    if q[N] != 1 or not 0 < M < N:
        raise ValueError('Require monic q and 0<deg p<deg q')
    w = [F(1)]
    precision = 1
    while precision < n:
        precision = min(2*precision, n)
        w += [F(0)]*(precision-len(w))
        E = [F(-1)] + [F(0)]*(precision-1)
        D = [F(0)]*precision
        for k, c in q.items():
            E = add(E, shifted([c*v for v in power(w, k, precision)], N-k, precision), precision)
            if k:
                D = add(D, shifted([k*c*v for v in power(w, k-1, precision)], N-k, precision), precision)
        correction = mul(E, inverse(D, precision), precision)
        w = [x-y for x,y in zip(w, correction)]
        residual = [F(-1)] + [F(0)]*(precision-1)
        for k,c in q.items():
            residual = add(residual, shifted([c*v for v in power(w,k,precision)],N-k,precision),precision)
        require(not any(residual), 'Newton: exact substituted Q residual')
    A = [F(0)]*n
    for k,c in p.items():
        A = add(A, shifted([c*v for v in power(w,k,n)],M-k,n),n)
    return M,N,A


def characteristic(M: int, N: int, support: Iterable[int]) -> tuple[list[int],list[int]]:
    if not 0 < M < N:
        raise ValueError('Require 0<M<N')
    ds, js = [math.gcd(M,N)], []
    for j in sorted(set(support)):
        if j > 0 and j % ds[-1]:
            ds.append(math.gcd(ds[-1],j))
            js.append(j)
            if ds[-1] == 1:
                break
    if ds[-1] != 1:
        raise ValueError('Insufficient primitive series: retain more coefficients or certify nonprimitivity')
    return ds, js


def marked_data(M: int, N: int, ds: list[int], js: list[int]) -> tuple[list[int],list[dict[str,int]]]:
    betas=[M*N//(ds[0]*ds[0])]
    cables=[]
    for old,new,j in zip(ds,ds[1:],js):
        winding=old//new
        exponent=j//new
        slope=winding*betas[-1]-exponent
        beta=winding*slope+exponent
        require(math.gcd(winding,slope)==1,'Cabling: primitive slope')
        betas.append(beta)
        cables.append(dict(winding=winding,meridian=slope,exponent=exponent,beta=beta))
    return betas,cables


def direct_contact(M: int, N: int, support: list[int]) -> list[int]:
    # Independent path: every individual conjugate root, no gcd chain used.
    result=[]
    for a in range(1,N):
        first=next((j for j in sorted(support) if a*(j-M)%N),None)
        if first is None:
            raise ValueError('Conjugate sheets remain identical in the supplied data')
        result.append(first)
    return result


def check_family(M: int,N: int,A: dict[int,F]) -> dict:
    support=[j for j,c in A.items() if c]
    ds,js=characteristic(M,N,support)
    betas,cables=marked_data(M,N,ds,js)
    retained=[0]+js
    contacts=direct_contact(M,N,support)
    truncated=direct_contact(M,N,retained)
    require(contacts==truncated,'Separation: all conjugates retain their first nonzero term')
    expected=Counter({0:N-ds[0]})
    for old,new,j in zip(ds,ds[1:],js):
        expected[j]+=old-new
    require(Counter(contacts)==+expected,'Separation: contact multiplicity partition')
    require(len(js) <= ds[0].bit_length()-1,'Termination: logarithmic depth bound')
    require(all(new<=old//2 for old,new in zip(ds,ds[1:])),'Termination: strict divisor descent')
    for ell,d in enumerate(ds):
        raw=M*N-sum((ds[k]-ds[k+1])*js[k] for k in range(ell))
        require(raw % (d*d)==0,'Framing: exact integrality')
        require(raw//(d*d)==betas[ell],'Framing: closed expression agrees with recursion')
    require(betas[-1]==M*N-sum(contacts),'Framing: direct conjugate-product degree agrees')
    # Rigorous conservative bound for finite rational-coefficient examples.
    amin=min(abs(A[j]) for j in retained)
    total=sum(abs(c) for c in A.values())
    eps=min(F(1,2),amin/(2*N*total))
    for a,j0 in enumerate(contacts,1):
        # |1-zeta**k| >= 4/N for every nontrivial Nth root.
        lead=4*abs(A[j0])/N*eps**j0
        tail=2*sum(abs(c)*eps**j for j,c in A.items() if j>j0)
        require(lead>tail,'Separation: exact all-homotopy triangle bound')
    return dict(M=M,N=N,gcd_chain=ds,characteristic=js,betas=betas,cables=cables)


def test_lifts() -> None:
    for B in range(-24,25):
        for e in range(1,33):
            b=3
            j=11
            k=e*b+B+j
            g=math.gcd(e,B)
            Nstar=e//g
            Astar=B//g
            # Enumerate the first actual closed lift rather than using gcd.
            first=next(n for n in range(1,e+1) if n*(k-j)%e==0)
            require(first==Nstar,'Lift: first closed lift independently enumerated')
            h0=Nstar*(k-j)//e
            d0=-Nstar
            require(e*h0+k*d0==-Nstar*j and -d0==Nstar,'Lift: pushed cycle is exactly Nstar times fibre')
            require(h0+b*d0==Astar,'Lift: normal-frame correction')
            require(math.gcd(abs(Astar),Nstar)==1,'Lift: primitive lifted slope')
    # Forbidden global-centrality substitution: full turns need not be one.
    require(5//math.gcd(5,7)==5,'Mutation: closed one-turn lift is not automatic')


def resultants() -> None:
    import sympy as s
    t,X,Y=s.symbols('t X Y')
    examples=[(4,6,[1]),(6,9,[2]),(8,12,[2,3]),(12,18,[4,5])]
    for M,N,js in examples:
        p=t**M+sum(t**(M-j) for j in js)
        q=t**N
        ds,chars=characteristic(M,N,[0]+js)
        betas,_=marked_data(M,N,ds,chars)
        implicit=s.resultant(t**N-Y,p-X,t)
        on_curve=s.Poly(s.diff(implicit,X).subs({X:p,Y:q}).expand(),t)
        require(not on_curve.is_zero,'Resultant: nonzero differential on normalization')
        require(on_curve.degree()+M==betas[-1],'Resultant: implicit derivative agrees with marked framing')


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--resultants',action='store_true')
    args=parser.parse_args()
    cases=0
    for N in range(3,29):
        for M in range(2,N):
            for extra in itertools.combinations(range(1,min(M,9)+1),2):
                support=[0,*extra]
                if math.gcd(M,N,*extra)!=1:
                    continue
                check_family(M,N,{0:F(1),extra[0]:F(2,3),extra[1]:F(-3,5)})
                cases+=1
    examples=[]
    for M,N,js in [(8,12,[2,3]),(12,18,[4,5]),(16,24,[4,6,7]),(32,48,[8,12,14,15])]:
        examples.append(check_family(M,N,{j:F(1) for j in [0,*js]}))
    # Recover the actual repo's two-pair example by an independent formal solver.
    M,N,A=corner_series({4:F(1),1:F(1)},{6:F(1),3:F(3,2)},17)
    ds,js=characteristic(M,N,[i for i,a in enumerate(A) if a])
    require(js==[9] and ds==[2,1],'Newton: C280 exponent is nine, not the naive three')
    _,cables=marked_data(M,N,ds,js)
    require(cables[0]['meridian']==3,'Newton: C280 preferred cabling coefficient')
    # Nonmonomial Q, three-level residual (8 -> 4 -> 2 -> 1).
    M,N,A=corner_series({16:F(1)},{24:F(1),20:F(1),18:F(1),17:F(1)},12)
    ds,js=characteristic(M,N,[i for i,a in enumerate(A) if a])
    require(ds==[8,4,2,1] and js==[4,6,7],'Newton: three levels survive exact reparametrization')
    # Dropping the final term fuses sheets: rejected rather than "simplified".
    for func in (lambda: characteristic(8,12,[0,2]), lambda: direct_contact(8,12,[0,2])):
        try:
            func()
        except ValueError:
            require(True,'Mutation: nonprimitive truncation rejected')
        else:
            raise AssertionError('Missing last characteristic term was silently accepted')
    # Forgetting the analytic-framing correction demonstrably changes the cable.
    _,c=marked_data(8,12,[4,2,1],[2,3])
    require(c[1]['meridian']==43 and c[1]['meridian']!=-c[1]['exponent'],'Mutation: preferred longitude is not the analytic parallel')
    test_lifts()
    if args.resultants:
        resultants()
    print(json.dumps({'status':'PASS','family_cases':cases,'assertions':sum(COUNTS.values()),
                     'counts':dict(sorted(COUNTS.items())),'examples':examples},indent=2))

if __name__=='__main__':
    main()
