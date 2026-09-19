#!/usr/bin/env python3
"""Exact controls for the AUTHOR fiber-kernel and retained-sheet trace results.
No finite control proves the all-source theorems. No complete JC2 claim.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import platform
import time
import sympy as s
from sympy.polys.matrices import DomainMatrix

x, y, u, v = s.symbols('x y u v')

def jac(p, q):
    return s.expand(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x))

def specialized_pencil(p, c, *, max_columns=250):
    """Construct the source-defined matrix at c directly, without the old solver."""
    p=s.Poly(p,x,y,domain=s.QQ).as_expr()
    d=int(s.Poly(p,x,y).total_degree())
    if d < 1: raise ValueError('Nonconstant source required')
    if list(s.groebner([s.diff(p,x),s.diff(p,y)],x,y)) != [1]:
        raise ValueError('This theorem requires an affine submersion')
    for lam in range(d+1):
        h=s.expand(p.subs(x,x+lam*y))
        a=s.Poly(h,y).coeff_monomial(y**d)
        if a: break
    assert not a.free_symbols
    f=s.Poly((h-c)/a,y,domain=s.QQ.poly_ring(x))
    bound=2*d*d-d
    cols=[(i,j) for j in range(d) for i in range(bound-j+1) if (i,j)!=(0,0)]
    if len(cols)>max_columns: raise RuntimeError('Resource cap: no classification')
    rows=[(i,j) for j in range(d) for i in range(bound+d-1-j)]
    lookup={m:i for i,m in enumerate(rows)}
    ent={}
    for k,(i,j) in enumerate(cols):
        aij=s.Poly(jac(h,x**i*y**j),y,domain=s.QQ.poly_ring(x)).rem(f)
        for mon,coef in s.Poly(aij.as_expr(),x,y).terms():
            if coef: ent[lookup[mon],k]=coef
    A=s.MutableSparseMatrix(len(rows),len(cols),ent)
    rank=len(DomainMatrix.from_Matrix(A).convert_to(s.QQ).rref()[1])
    return h,f,cols,A,rank,lam

def fiber_idempotents(factors):
    """Use exact Bezout inverses; verify the original ideals and polynomiality."""
    field=s.QQ.algebraic_field(s.I).frac_field(x)
    f=s.prod(factors)
    out=[]
    d=int(s.Poly(f,x,y).total_degree())
    for fi in factors:
        gi=s.cancel(f/fi)
        res=s.cancel(s.resultant(fi,gi,y))
        assert res != 0 and not res.free_symbols
        inv=s.invert(s.Poly(gi,y,domain=field),s.Poly(fi,y,domain=field)).as_expr()
        ei=s.expand(s.cancel(inv*gi))
        ep=s.Poly(ei,x,y,extension=s.I)
        assert ep.total_degree() <= d*d-1
        for fj in factors:
            target=1 if fj==fi else 0
            rr=s.Poly(ei-target,y,domain=field).rem(s.Poly(fj,y,domain=field))
            assert rr.is_zero
        assert s.Poly(ei,y).degree() < d
        out.append(ei)
    assert s.expand(sum(out)-1)==0
    return out

def main():
    start=time.monotonic()
    records=[]
    cases=[(x+y*y,0,1),(x+y*y,2,1),(x+x*x*y,0,2),
           (x+x*x*y,1,1),(x+x*x*y*y,0,2),(x+x*x*y*y,1,1),
           (x+x**3*y*y,0,3)]
    idem_count=0
    for p,c,components in cases:
        h,f,cols,A,rank,lam=specialized_pencil(p,c)
        assert len(cols)-rank==components-1,(p,c,rank)
        if c==0 and components>1:
            q=x+lam*y
            if components==3:
                factors=[q,1+s.I*q*y,1-s.I*q*y]
            else:
                factors=[q,1+q*y] if s.Poly(p,x,y).total_degree()==3 else [q,1+q*y*y]
            ids=fiber_idempotents(factors)
            for ei in ids:
                ei-=s.Poly(ei,x,y,extension=s.I).coeff_monomial(1)
                vv=s.Matrix([s.Poly(ei,x,y,extension=s.I).coeff_monomial(x**i*y**j) for i,j in cols])
                assert all(s.expand(z)==0 for z in A*vv)
                assert s.rem(jac(h,ei),f.as_expr(),y)==0
                idem_count+=1
        records.append({'P':str(p),'c':c,'columns':len(cols),'nullity':len(cols)-rank,
                        'geometric_components':components,'shear':lam})
    # Exact sharp retained-sheet detector. F=(x,x*y^m+y) is quasi-finite,
    # surjective, generically m-to-one, and NOT Keller.
    trace_controls=0
    for m in range(2,14):
        C=s.zeros(m)
        for j in range(m-1): C[j+1,j]=1
        C[0,m-1]=v/u
        C[1,m-1]=-1/u
        Cpow=s.eye(m)
        traces=[]
        for j in range(1,m+1):
            Cpow=Cpow*C
            traces.append(s.cancel(s.trace(Cpow)))
        assert all(z==0 for z in traces[:m-2])
        assert s.cancel(traces[m-2]+(m-1)/u)==0
        assert s.cancel(traces[m-1]-m*v/u-(1/u**2 if m==2 else 0))==0
        assert jac(x,x*y**m+y)==1+m*x*y**(m-1)
        trace_controls+=1
    # Newton's identities detect nonzero polar roots even when initial sums cancel.
    newton_controls=0
    for r in range(1,10):
        T=s.Symbol('T')
        for a in (s.Integer(1),s.Integer(3)):
            powers=[s.Integer(0)]*r+[r*a]
            # Characteristic polynomial T^r-a: first r-1 power sums are zero.
            elementary=[s.Integer(1)]
            for k in range(1,r+1):
                elementary.append(s.expand(sum((-1)**(j-1)*elementary[k-j]*powers[j]
                                               for j in range(1,k+1))/k))
            assert elementary[r]==(-1)**(r+1)*a
            newton_controls+=1
    # Invalid source must not get a geometric-component conclusion.
    try: specialized_pencil(x*x+y*y,0)
    except ValueError: pass
    else: raise AssertionError('Singular/submersion guard failed')
    root=Path(__file__).parent
    print(json.dumps({'status':'PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW',
        'python':platform.python_version(),'sympy':s.__version__,
        'fiber_cases':records,'idempotents_checked':idem_count,
        'sharp_non_keller_trace_families':trace_controls,'newton_controls':newton_controls,
        'seconds':round(time.monotonic()-start,3),
        'sha256':{Path(__file__).name:hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
        'scope':'Geometric proofs in companion; finite controls are not their independent review',
        'full_repository_gate':'NOT_RUN_PARTIAL_CHECKOUT_GITHUB_DNS_FAILURE',
        'independent_review':'PENDING'},indent=2))

if __name__=='__main__': main()
