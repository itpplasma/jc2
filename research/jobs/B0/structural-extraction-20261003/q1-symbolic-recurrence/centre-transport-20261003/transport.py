"""Exact Laurent transport; a checker, not a Keller-source constructor."""
from __future__ import annotations
from fractions import Fraction
from math import gcd
from typing import Mapping

Coefficients = dict[int, Fraction]

def clean(phi: Mapping[int, int | Fraction]) -> Coefficients:
    return {j: Fraction(value) for j, value in phi.items() if value}

def validate(phi: Mapping[int, int | Fraction], d: int, e: int) -> Coefficients:
    if not isinstance(d,int) or not isinstance(e,int) or not 2 <= d < e:
        raise ValueError('Require integer degrees 2 <= d < e')
    if any(not isinstance(j,int) or not 1-d <= j <= e for j in phi):
        raise ValueError('Support must be in [1-d,e]')
    out=clean(phi)
    if not out.get(e):
        raise ValueError('Leading coefficient must be nonzero')
    return out

def binomial(z: Fraction, k: int) -> Fraction:
    out=Fraction(1)
    for i in range(k):
        out *= (z-i)/(i+1)
    return out

def transport(phi: Mapping[int,int | Fraction], d: int, e: int,
              a: int | Fraction, b: int | Fraction) -> Coefficients:
    """Truncate Phi((T**d+a)**(1/d))-b at exponent 1-d."""
    phi=validate(phi,d,e)
    a,b=Fraction(a),Fraction(b)
    out: Coefficients={}
    for j,value in phi.items():
        for k in range((j+d-1)//d+1):
            exponent=j-k*d
            out[exponent]=out.get(exponent,Fraction(0))+value*binomial(Fraction(j,d),k)*a**k
    out[0]=out.get(0,Fraction(0))-b
    return clean(out)

def complexity(phi: Mapping[int,int | Fraction], d: int, e: int) -> int:
    phi=validate(phi,d,e)
    return max([1]+[d+j for j,c in phi.items() if c and j<e])

def flag(phi: Mapping[int,int | Fraction], d: int, e: int,
         *, precritical: bool=False) -> tuple[tuple[int,int,Fraction,int], ...]:
    """Record previous gcd, breaking exponent, coefficient and new gcd."""
    phi=validate(phi,d,e)
    h=d
    steps=[]
    for j in sorted(phi,reverse=True):
        if precritical and j==1-d:
            continue
        if j % h:
            new_h=gcd(h,abs(j))
            steps.append((h,j,phi[j],new_h))
            h=new_h
    return tuple(steps)

def canonical_center(phi: Mapping[int,int | Fraction], d: int, e: int) -> tuple[Fraction,Fraction]:
    phi=validate(phi,d,e)
    a=-Fraction(d,e)*phi.get(e-d,Fraction(0))/phi[e]
    b=transport(phi,d,e,a,0).get(0,Fraction(0))
    return a,b

def predicted_complexity(phi: Mapping[int,int | Fraction], d: int, e: int,
                         a: int | Fraction, b: int | Fraction) -> int:
    """Exhaustive centre-stratum formula, not a fit to samples."""
    phi=validate(phi,d,e)
    high=[j for j in phi if e-d<j<e]
    if high:
        return d+max(high)
    a0,b0=canonical_center(phi,d,e)
    if Fraction(a)!=a0:
        return e
    on_line=transport(phi,d,e,a0,0)
    positive=[j for j in on_line if 0<j<e]
    if positive:
        return d+max(positive)
    if Fraction(b)!=b0:
        return d
    return complexity(transport(phi,d,e,a0,b0),d,e)
