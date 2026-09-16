"""Exact finite source-equation experiment; not universal H9.

Coefficient field: Q[beta]/(54 beta^2-36 beta+5), retaining both embeddings.
Only nonzero coefficient-field units may be pivots. Every source row remains.
Run: python finite_source_elimination.py --rounds 3
Requires SymPy; all scalar arithmetic uses standard-library Fraction.
"""
from __future__ import annotations
from collections import defaultdict
from math import comb
from pathlib import Path
import json,pickle
from fractions import Fraction as fmpq
import sympy as sp
from marked_image_algebra import (
    x,y,beta,bracket_structure,literal_control_fibre,
)
BASE=Path(__file__).resolve().parent
USE_CACHE=False
FIBRE_MEMO=None
Z=(fmpq(0),fmpq(0)); ONE=(fmpq(1),fmpq(0))
p=fmpq(2,3); q=fmpq(-5,54)


def rat(v):
    v=sp.Rational(v)
    return fmpq(int(v.p),int(v.q))


def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    bd=a[1]*b[1]
    return (a[0]*b[0]+q*bd,a[0]*b[1]+a[1]*b[0]+p*bd)
def scale(a,c):return (a[0]*c,a[1]*c)
def inv(a):
    if a==Z:raise ZeroDivisionError('No zero or variable pivots')
    norm=a[0]*a[0]+p*a[0]*a[1]-q*a[1]*a[1]
    if not norm:raise AssertionError('Nonunit algebraic coefficient')
    b=((a[0]+p*a[1])/norm,-a[1]/norm)
    if mul(a,b)!=ONE:raise AssertionError('Unit verification failed')
    return b


def pair(expr):
    poly=sp.Poly(sp.expand(expr),beta)
    rem=sp.rem(poly,sp.Poly(54*beta**2-36*beta+5,beta)).as_expr()
    return rat(rem.subs(beta,0)),rat(rem.coeff(beta))


def acc(poly,key,value):
    if value==Z:return
    v=add(poly.get(key,Z),value)
    if v==Z:poly.pop(key,None)
    else:poly[key]=v


def affine_product(F,G):
    out={}
    for i,f in F.items():
        for j,g in G.items():
            key=tuple(sorted(v for v in (i,j) if v>=0))
            acc(out,key,mul(f,g))
    return out


def load_fibres():
    global FIBRE_MEMO
    if FIBRE_MEMO is not None:return FIBRE_MEMO
    cache=BASE/'linear-fibres.pkl'
    if USE_CACHE and cache.exists():fs=pickle.loads(cache.read_bytes())
    else:fs=[literal_control_fibre(r) for r in (3,4)]
    if not all(f.verify() for f in fs):raise AssertionError('Linear marks')
    cache.write_bytes(pickle.dumps(fs));FIBRE_MEMO=fs
    return fs


def coefficients(f,offset):
    out={v:{-1:pair(c)} for v,c in f.top.items() if c!=0}
    for i,v in enumerate(f.lower):
        c=(rat(f.particular_constant[i]),rat(f.particular_beta[i]))
        row={-1:c} if c!=Z else {}
        for j in range(f.nullspace.cols):
            if f.nullspace[i,j]:row[offset+j]=(rat(f.nullspace[i,j]),fmpq(0))
        if row:out[v]=row
    return out


def build_rows():
    fs=load_fibres()
    F=coefficients(fs[0],0)
    G=coefficients(fs[1],fs[0].nullspace.cols)
    rows={}
    for v,f in F.items():
        for w,g in G.items():
            structures=bracket_structure(v,w,4)
            if not structures:continue
            prod=affine_product(f,g)
            for index,c in structures.items():
                row=rows.setdefault(index,{})
                for monomial,val in prod.items():acc(row,monomial,scale(val,c))
    kappa=pair(-beta*(4*beta/9-sp.Rational(4,81)))
    acc(rows.setdefault((0,0,0),{}),(),neg(kappa))
    return {key:row for key,row in rows.items() if row}


def normal_coefficients_of_source(expr):
    X=sp.Symbol('X')
    poly=sp.Poly(sp.expand(expr.subs(x,X+1)),X,y)
    out={}
    for (i,k),coefficient in poly.terms():
        r=min(i,k//4)
        for j in range(r+1):
            key=(i-r,k-4*r,j)
            acc(out,key,scale(pair(coefficient),comb(r,j)))
    return out


def control_values():
    v=x*y**4-1
    P=x**3*v**9+x**2*y*v**5+beta*x*y**2*v
    G=(x**4*v**12+sp.Rational(4,3)*x**3*y*v**8
       +(sp.Rational(2,9)+4*beta/3)*x**2*y**2*v**4
       +(4*beta/9-sp.Rational(4,81))*x*y**3)
    fs=load_fibres();values=[]
    for f,expr in zip(fs,(P,G)):
        nc=normal_coefficients_of_source(expr)
        values.extend(nc.get(f.lower[i],Z) for i in f.free_columns)
    return values


def evaluate(poly,values):
    result=Z
    for monomial,coefficient in poly.items():
        for i in monomial:coefficient=mul(coefficient,values[i])
        result=add(result,coefficient)
    return result


def row_statistics(rows):
    degrees=defaultdict(int)
    for row in rows.values():degrees[max(map(len,row),default=0)]+=1
    return {'equations':len(rows),'terms':sum(len(r) for r in rows.values()),
            'degrees':dict(sorted(degrees.items()))}


def verify_control(rows):
    values=control_values()
    actual={i:v for i,r in rows.items() if (v:=evaluate(r,values))!=Z}
    kappa=pair(-beta*(4*beta/9-sp.Rational(4,81)))
    expected={(0,0,1):kappa,(0,4,0):kappa}
    if actual!=expected:raise AssertionError(('Source control mismatch',actual))
    return len(actual)


def linear_substitution(rows):
    """Verify each pivot's derivation from complete source rows."""
    pivots={}; provenance={}; contradiction=None
    for index,poly in rows.items():
        if any(len(m)>1 for m in poly):continue
        row={m[0] if m else -1:c for m,c in poly.items()}
        prov={index:ONE}
        for pivot,old in sorted(pivots.items()):
            factor=row.get(pivot,Z)
            if factor!=Z:
                for j,c in old.items():acc(row,j,neg(mul(factor,c)))
                for j,c in provenance[pivot].items():acc(prov,j,neg(mul(factor,c)))
        variables=sorted(j for j in row if j>=0)
        if not variables:
            if row.get(-1,Z)!=Z:
                contradiction=(index,row[-1]);break
            continue
        pivot=variables[0]
        reciprocal=inv(row[pivot])
        row={j:mul(c,reciprocal) for j,c in row.items()}
        prov={j:mul(c,reciprocal) for j,c in prov.items()}
        pivots[pivot]=row;provenance[pivot]=prov
    if contradiction is not None:return {},contradiction,{}
    for pivot in sorted(pivots,reverse=True):
        row=pivots[pivot];prov=provenance[pivot]
        for j in sorted(v for v in row if v>pivot and v in pivots):
            factor=row.get(j,Z)
            if factor!=Z:
                for k,c in pivots[j].items():acc(row,k,neg(mul(factor,c)))
                for k,c in provenance[j].items():acc(prov,k,neg(mul(factor,c)))
    substitutions={}
    for pivot,row in pivots.items():
        substitutions[pivot]={(() if j==-1 else (j,)):neg(c)
                              for j,c in row.items() if j!=pivot}
        derived={}
        for index,coefficient in provenance[pivot].items():
            for monomial,c in rows[index].items():
                acc(derived,monomial,mul(coefficient,c))
        expected={(pivot,):ONE}
        for monomial,c in substitutions[pivot].items():acc(expected,monomial,neg(c))
        if derived!=expected:raise AssertionError('Unverified pivot provenance')
    return substitutions,None,provenance


def substitute(poly,substitutions):
    out={}
    for monomial,c in poly.items():
        terms={():c}
        for i in monomial:
            factor=substitutions.get(i,{(i,):ONE})
            new={}
            for a,ca in terms.items():
                for b,cb in factor.items():
                    acc(new,tuple(sorted(a+b)),mul(ca,cb))
            terms=new
        for m,c in terms.items():acc(out,m,c)
    return out


def one_elimination_round(rows):
    substitutions,bad,provenance=linear_substitution(rows)
    if bad:return rows,{'constant_contradiction':str(bad)},[]
    if not substitutions:return rows,{'eliminated':0},[]
    out={i:s for i,p in rows.items() if (s:=substitute(p,substitutions))}
    for i,p in rows.items():
        if all(len(m)<=1 for m in p):
            if substitute(p,substitutions):raise AssertionError('Unsolved linear row')
    trace=[]
    for pivot,replacement in substitutions.items():
        trace.append({'pivot':pivot,
                      'replacement':[{'monomial':list(m),'coefficient':[str(c[0]),str(c[1])]}
                                     for m,c in sorted(replacement.items())],
                      'derivation':[{'source_row':list(i),'coefficient':[str(c[0]),str(c[1])]}
                                    for i,c in sorted(provenance[pivot].items())]})
    return out,{'eliminated':len(substitutions),
                'remaining_variables':len({j for p in out.values() for m in p for j in m}),
                'pivot_derivations_verified':len(substitutions)},trace


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--rounds',type=int,default=0)
    ap.add_argument('--reuse-cache',action='store_true',
                    help='Reuse only trusted local pickle files; default rebuilds everything')
    args=ap.parse_args()
    USE_CACHE=args.reuse_cache
    cache=BASE/'full-source-rows.pkl'
    if USE_CACHE and cache.exists():rows=pickle.loads(cache.read_bytes())
    else:
        rows=build_rows();cache.write_bytes(pickle.dumps(rows))
    trace=[]
    report={'initial':row_statistics(rows),'control_failed_rows':verify_control(rows),
            'scope':'Fixed R9-02 family only; no universal H9 inference','rounds':[]}
    for r in range(args.rounds):
        rows,info,step=one_elimination_round(rows)
        trace.append(step)
        info.update(row_statistics(rows));report['rounds'].append(info)
        if info.get('constant_contradiction') or not info.get('eliminated'):break
    (BASE/'elimination-trace.json').write_text(json.dumps(trace,indent=2)+'\n')
    (BASE/'last-elimination-rows.pkl').write_bytes(pickle.dumps(rows))
    print(json.dumps(report,indent=2))
