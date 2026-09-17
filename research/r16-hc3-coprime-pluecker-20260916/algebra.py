#!/usr/bin/env python3
"""Exact coprime Laurent elimination over Q. No numerical/modular arithmetic."""
from __future__ import annotations
import json
from pathlib import Path
import sympy as s
OUT=Path(__file__).resolve().parent
H,R,A,C,D1,D2,D3=s.symbols('H R A C D1 D2 D3')
lambda_,mu=s.symbols('lambda mu')
c1,c2,c3,c4,c5=s.symbols('c1 c2 c3 c4 c5')
vars_=(H,R,A,C,D1,D2,D3)
dvars=s.symbols('H_w R_w A_w C_w D1_w D2_w D3_w')

def dw(f):
    return sum(s.diff(f,v)*dv for v,dv in zip(vars_,dvars))

def mul(a,b,cap):
    out={}
    for i,f in a.items():
        for j,g in b.items():
            if i+j<=cap: out[i+j]=out.get(i+j,0)+f*g
    return {i:s.expand(f) for i,f in out.items() if f!=0}

def negative_part(F,b,d,constants):
    """sum c_k (F^(k/b))_<0 with F_-b=H^b; rational H is not a unit in B2."""
    assert s.expand(F[-b]-H**b)==0
    X={i+b:v/H**b for i,v in F.items() if i>-b}
    out={-j:s.S.Zero for j in range(1,d+1)}
    for k in range(1,d+1):
        power={0:s.S.One}
        for m in range(k):
            for exp,coeff in power.items():
                if exp<k:
                    out[exp-k]+=constants[k]*H**k*s.binomial(s.Rational(k,b),m)*coeff
            power=mul(power,X,k-1)
    return {i:s.factor(v) for i,v in out.items()}

def bracket_rows(F,G,derivative=dw):
    out={}
    for i,f in F.items():
        for j,g in G.items():
            k=i+j+1
            out[k]=out.get(k,0)+i*f*derivative(g)-j*derivative(f)*g
    return {k:s.cancel(v) for k,v in sorted(out.items())}

