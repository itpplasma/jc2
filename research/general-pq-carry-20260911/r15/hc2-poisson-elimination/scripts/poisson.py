#!/usr/bin/env python3
"""Exact B_n normal forms, sparse Poisson systems, and independent validators.
Monomials are tuples (q_degree,r_degree,w_degree), the last in {0,1}.
Coefficients are exact SymPy rationals or symbolic polynomial coefficients.
"""
from collections import defaultdict
from fractions import Fraction
from math import factorial
import hashlib, json
import sympy as s
q,r,w,x,y = s.symbols('q r w x y')

def clean(a):
    return {m:s.expand(c) for m,c in a.items() if s.expand(c)!=0}

def add(a,b):
    out=defaultdict(lambda:s.S.Zero,a)
    for m,c in b.items(): out[m]+=c
    return clean(out)

def scale(a,c): return clean({m:c*v for m,v in a.items()})

def mono(i=0,j=0,e=0): return {(i,j,e):s.S.One}

def bracket(a,b,n,coefficient_n=None):
    nc=n if coefficient_n is None else coefficient_n
    out=defaultdict(lambda:s.S.Zero)
    def emit(i,j,e,c):
        if not c: return
        assert min(i,j,e)>=0
        if e<2: out[(i,j,e)]+=c
        else:
            emit(i,j,e-1,c)
            emit(i+n,j+1,e-2,c)
    for (i,j,e),av in a.items():
        for (k,l,f),bv in b.items():
            A=(i*l-j*k)*av*bv
            B=(i*f-e*k+nc*(e*l-j*f))*av*bv
            if A:
                emit(i+k-1,j+l-1,e+f+1,2*A)
                emit(i+k-1,j+l-1,e+f,-A)
            if B: emit(i+k+n-1,j+l,e+f-1,B)
    return clean(out)

def expr(a): return s.expand(sum(c*q**i*r**j*w**e for (i,j,e),c in a.items()))

def parse(v,n):
    p=s.Poly(s.rem(s.expand(v),w*w-w-q**n*r,w),q,r,w)
    return clean(dict(p.terms()))

def independent_bracket(a,b,n):
    A,B=expr(a),expr(b)
    H=(2*w-1)*(s.diff(A,q)*s.diff(B,r)-s.diff(A,r)*s.diff(B,q))
    H+=q**n*(s.diff(A,q)*s.diff(B,w)-s.diff(A,w)*s.diff(B,q))
    H+=n*r*q**(n-1)*(s.diff(A,w)*s.diff(B,r)-s.diff(A,r)*s.diff(B,w))
    return parse(H,n)

def terms(a): return [[*m,str(c)] for m,c in sorted(a.items())]

def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def support_triangle(d):
    return sorted((i,j,e) for i in range(d+1) for j in range(d+1-i) for e in range(2))

def support_staircase(a,b):
    """Union of q and r axes, with w copies: never a dense rectangle."""
    return sorted(set([(i,0,e) for i in range(a+1) for e in range(2)]+[(0,j,e) for j in range(b+1) for e in range(2)]))

def matrix(F,S,n):
    cols=[bracket(F,mono(*m),n) for m in S]
    rows=sorted(set([(0,0,0)]).union(*(set(c) for c in cols)))
    idx={m:i for i,m in enumerate(rows)}
    M=s.MutableSparseMatrix(len(rows),len(S),{})
    for j,c in enumerate(cols):
        for m,v in c.items(): M[idx[m],j]=v
    b=s.zeros(len(rows),1); b[idx[(0,0,0)],0]=1
    return rows,M,b

def dual_solve(F,S,n):
    """Sparse exact row elimination retaining a dual to every inconsistent row.
    A dual is normalized by lambda(1)=1. Its zero rows are omitted.
    Returns the full literal input and a verifiable sparse dual certificate.
    """
    cols=[bracket(F,mono(*m),n) for m in S]
    rows=sorted(set([(0,0,0)]).union(*(set(c) for c in cols)))
    roweq={m:{} for m in rows}
    for j,c in enumerate(cols):
        for m,v in c.items(): roweq[m][j]=Fraction(v)
    piv={}; certificate=None
    for m in rows:
        a=roweq[m].copy(); b=Fraction(int(m==(0,0,0))); v={m:Fraction(1)}
        while a:
            k=min(a)
            if k not in piv:
                z=a[k]; a={j:c/z for j,c in a.items()}; b/=z
                v={j:c/z for j,c in v.items()}; piv[k]=(a,b,v); break
            ap,bp,vp=piv[k]; z=a[k]
            for j,c in ap.items():
                a[j]=a.get(j,Fraction(0))-z*c
                if not a[j]: del a[j]
            b-=z*bp
            for j,c in vp.items():
                v[j]=v.get(j,Fraction(0))-z*c
                if not v[j]: del v[j]
        if not a and b:
            certificate={j:c/b for j,c in v.items()}; break
    data={'n':n,'F':terms(F),'G_support':[list(m) for m in S],
          'rows':len(rows),'columns':len(S)}
    data['input_sha256']=digest(data)
    if certificate is not None:
        assert certificate.get((0,0,0),0)==1
        assert all(sum(certificate.get(m,0)*Fraction(c) for m,c in col.items())==0 for col in cols)
        data.update(status='EXACT_DUAL',dual=terms(certificate),dual_sha256=digest(terms(certificate)))
    else:
        rr,M,b=matrix(F,S,n)
        z,params=M.gauss_jordan_solve(b)
        z=z.subs(dict.fromkeys(params,0))
        G=clean({m:c for m,c in zip(S,z)})
        assert bracket(F,G,n)==mono()
        data.update(status='EXACT_PAIR',G=terms(G))
    return data

def system(S,n):
    nonconstant=[m for m in S if m!=(0,0,0)]
    aa=s.symbols('a:'+str(len(nonconstant))); bb=s.symbols('b:'+str(len(nonconstant)))
    F=dict(zip(nonconstant,aa)); G=dict(zip(nonconstant,bb))
    H=add(bracket(F,G,n),scale(mono(),-1))
    return aa+bb,[H[m] for m in sorted(H)],F,G,H

def q_dual(i,j,e,n):
    return s.Rational((-1)**j*factorial(j+e)*factorial(j),factorial(2*j+e+1)) if i==n*j else s.S.Zero

def r_dual(i,j,e,n):
    if i!=n*j: return s.S.Zero
    return (-s.Rational(1,4))**j*s.rf(s.Rational(1,n),j)/s.rf(s.Rational(1,2)+s.Rational(1,n),j)/(2**e)

if __name__=='__main__':
    import random
    rng=random.Random(1502); tests=0
    for n in (2,4,6,8):
        for _ in range(25):
            A=clean({(rng.randrange(4),rng.randrange(4),rng.randrange(2)):s.Integer(rng.randrange(-3,4)) for _ in range(4)})
            B=clean({(rng.randrange(4),rng.randrange(4),rng.randrange(2)):s.Integer(rng.randrange(-3,4)) for _ in range(4)})
            assert bracket(A,B,n)==independent_bracket(A,B,n); tests+=1
        for F,dual in [(mono(1),q_dual),(mono(0,1),r_dual)]:
            for i in range(5*n+2):
                for j in range(6):
                    for e in range(2):
                        C=bracket(F,mono(i,j,e),n)
                        assert sum(c*dual(*m,n) for m,c in C.items())==0; tests+=1
    print(json.dumps({'status':'PASS','cross_and_dual_checks':tests,'sympy':s.__version__}))
