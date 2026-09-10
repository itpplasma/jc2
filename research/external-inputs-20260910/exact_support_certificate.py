#!/usr/bin/env python3
"""Modular support selection followed by exact rational certificate replay.

The public Helali/GaugeGap certificate workflow motivates the method; this
implementation is original. A modular answer is never promoted without a
rational identity against every original matrix column or row.
"""
from __future__ import annotations
from functools import lru_cache
from math import gcd, lcm
from typing import Any, Sequence
import sympy as sp


def _mod(value: Any, prime: int) -> int:
    value = sp.Rational(value)
    den = int(value.q) % prime
    if not den:
        raise ValueError('Prime divides an input denominator.')
    return (int(value.p) % prime) * pow(den, -1, prime) % prime


def _integers(values: Sequence[Any]) -> list[int]:
    values = [sp.Rational(v) for v in values]
    den = lcm(*(int(v.q) for v in values))
    out = [int(v*den) for v in values]
    content = 0
    for value in out:
        content = gcd(content, abs(value))
    if content:
        out = [value//content for value in out]
        if next(v for v in out if v) < 0:
            out = [-v for v in out]
    return out


def certify(rows: Sequence[dict[int, Any]], rhs: Sequence[Any], ncols: int,
            prime: int = 101) -> dict[str, Any]:
    """Return an exact solution, exact obstruction, or INCONCLUSIVE.

    On an unlucky prime, exact validation may reject the proposed support.
    This function intentionally does not turn such rejection into a claim.
    Rows not selected modulo prime still participate in the final checks.
    """
    if len(rows) != len(rhs) or ncols < 0 or not sp.isprime(prime):
        raise ValueError('Invalid matrix, right side, column count, or prime.')
    if any(j < 0 or j >= ncols for row in rows for j in row):
        raise ValueError('Column index out of range.')
    rows = [{j:sp.Rational(v) for j,v in row.items() if v} for row in rows]
    rhs = [sp.Rational(v) for v in rhs]
    basis: dict[int, tuple[dict[int,int],int]] = {}
    selected: list[int] = []
    pivots: list[int] = []
    contradiction: int | None = None
    try:
        for i,(source,b) in enumerate(zip(rows,rhs)):
            row={j:_mod(v,prime) for j,v in source.items() if _mod(v,prime)}
            value=_mod(b,prime)
            while row:
                pivot=min(row)
                if pivot not in basis:
                    scale=pow(row[pivot],-1,prime)
                    row={j:v*scale%prime for j,v in row.items()}
                    basis[pivot]=(row,value*scale%prime)
                    selected.append(i);pivots.append(pivot)
                    break
                brow,brhs=basis[pivot]; factor=row[pivot]
                for j,v in brow.items():
                    nv=(row.get(j,0)-factor*v)%prime
                    if nv:row[j]=nv
                    else:row.pop(j,None)
                value=(value-factor*brhs)%prime
            else:
                if value:
                    contradiction=i
                    break
    except ValueError:
        return {'status':'INCONCLUSIVE','reason':'input denominator','prime':prime}
    rank=len(selected)
    matrix=sp.Matrix([[rows[i].get(j,0) for j in pivots] for i in selected])
    # Its determinant is nonzero modulo prime, hence nonzero over Q.
    if contradiction is not None:
        j=contradiction
        if rank:
            coefficients=matrix.T.inv()*sp.Matrix([rows[j].get(c,0) for c in pivots])
        else:
            coefficients=[]
        support=selected+[j]
        covector=_integers([-a for a in coefficients]+[1])
        combined:dict[int,Any]={}
        for i,a in zip(support,covector):
            for c,v in rows[i].items():combined[c]=combined.get(c,0)+a*v
        pairing=sum(a*rhs[i] for i,a in zip(support,covector))
        if any(v != 0 for v in combined.values()) or pairing == 0:
            return {'status':'INCONCLUSIVE','reason':'unlucky-prime obstruction support',
                    'prime':prime,'modular_rank':rank}
        nonzero=[(i,a) for i,a in zip(support,covector) if a]
        return {'status':'EXACT_OBSTRUCTION','prime':prime,'modular_rank':rank,
                'rows':[i for i,a in nonzero], 'covector':[a for i,a in nonzero],
                'pairing':str(pairing), 'verified_columns':ncols}
    coefficients=matrix.inv()*sp.Matrix([rhs[i] for i in selected]) if rank else []
    solution={j:a for j,a in zip(pivots,coefficients) if a}
    if any(sum(v*solution.get(j,0) for j,v in row.items()) != b for row,b in zip(rows,rhs)):
        return {'status':'INCONCLUSIVE','reason':'unlucky-prime solution support',
                'prime':prime,'modular_rank':rank}
    return {'status':'EXACT_SOLUTION','prime':prime,'modular_rank':rank,
            'columns':list(solution), 'coefficients':[str(a) for a in solution.values()],
            'verified_rows':len(rows)}


def universal_first_tail(degree: int):
    """Build the normalized plane map, ALL Jacobian equations, and r_(d+1).

    Coefficients of the formal inverse on the target y-axis are obtained by
    polynomial recursion, not numerical evaluation. No Jacobian generator
    is substituted away. Intended for bounded exact discovery experiments.
    """
    if not 2 <= degree <= 4:
        raise ValueError('This reference implementation supports degree 2..4.')
    x,y,t=sp.symbols('x y t')
    monomials=[(i,k-i) for k in range(2,degree+1) for i in range(k,-1,-1)]
    aa=sp.symbols(' '.join(f'a{i}{j}' for i,j in monomials))
    bb=sp.symbols(' '.join(f'b{i}{j}' for i,j in monomials))
    variables=tuple(aa)+tuple(bb)
    weights=tuple((i-1,j) for i,j in monomials)+tuple((i,j-1) for i,j in monomials)
    polynomials=[x+sum(a*x**i*y**j for a,(i,j) in zip(aa,monomials)),
                 y+sum(b*x**i*y**j for b,(i,j) in zip(bb,monomials))]
    jac=sp.Poly(sp.expand(sp.det(sp.Matrix(polynomials).jacobian((x,y)))-1),x,y)
    jacobian=list(jac.terms())
    # Truncated series as lists. Coefficient n receives only already-known jets.
    limit=degree+1
    def multiply(a,b):
        out=[sp.S.Zero]*(limit+1)
        for i,ai in enumerate(a):
            if not ai:continue
            for j,bj in enumerate(b[:limit+1-i]):
                if bj:out[i+j]+=ai*bj
        return [sp.expand(c) for c in out]
    def power(a,n):
        out=[sp.S.One]+[sp.S.Zero]*limit
        for _ in range(n):out=multiply(out,a)
        return out
    seriesx=[sp.S.Zero]*(limit+1)
    seriesy=[sp.S.Zero]*(limit+1);seriesy[1]=sp.S.One
    tail=None
    for n in range(2,limit+1):
        products=[multiply(power(seriesx,i),power(seriesy,j))[n] for i,j in monomials]
        hx=sp.expand(sum(a*v for a,v in zip(aa,products)))
        hy=sp.expand(sum(b*v for b,v in zip(bb,products)))
        if n==limit:tail=hy;break
        seriesx[n]=-hx;seriesy[n]=-hy
    assert tail is not None
    return variables,weights,jacobian,sp.expand(tail)


def macaulay_first_tail(degree: int, exponent: int = 1):
    """Exhaust the complete bidegree component of the ORIGINAL ideal.

    Each coefficient variable has positive total weight. Therefore every
    multiplier monomial of the needed bidegree is in the finite list below;
    a validated negative answer is full ideal nonmembership at this power,
    not merely failure of a guessed coefficient support. It is NOT failure
    of radical membership.
    """
    if exponent < 1:raise ValueError('Exponent must be positive.')
    variables,weights,jacobian,target=universal_first_tail(degree)
    goal=(0,degree*exponent)
    @lru_cache(None)
    def monomials(pos:int, wx:int, wy:int):
        total=wx+wy
        if total<0:return ()
        if pos==len(weights):return ((),) if wx==wy==0 else ()
        a,b=weights[pos]; weight=a+b
        out=[]
        for n in range(total//weight+1):
            out.extend((n,)+tail for tail in monomials(pos+1,wx-n*a,wy-n*b))
        return tuple(out)
    target_poly=sp.Poly(sp.expand(target**exponent),*variables)
    target_terms=target_poly.as_dict()
    columns=[];labels=[]
    for index,((wx,wy),equation) in enumerate(jacobian):
        eq=sp.Poly(equation,*variables).as_dict()
        # Verify homogeneity rather than trusting a weight convention.
        for powers in eq:
            assert tuple(sum(n*w[k] for n,w in zip(powers,weights)) for k in range(2))==(wx,wy)
        for multiplier in monomials(0,goal[0]-wx,goal[1]-wy):
            column={tuple(a+b for a,b in zip(monomial,multiplier)):value for monomial,value in eq.items()}
            columns.append(column);labels.append((index,multiplier))
    for powers in target_terms:
        assert tuple(sum(n*w[k] for n,w in zip(powers,weights)) for k in range(2))==goal
    allrows=sorted(set(target_terms).union(*(set(c) for c in columns)))
    indices={monomial:i for i,monomial in enumerate(allrows)}
    rows=[{} for _ in allrows]
    for j,column in enumerate(columns):
        for monomial,value in column.items():rows[indices[monomial]][j]=value
    rhs=[target_terms.get(monomial,0) for monomial in allrows]
    return rows,rhs,labels,allrows,variables,jacobian,target
