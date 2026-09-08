#!/usr/bin/env python3
"""Exact finite regressions for HS, PJ/PSG, HO2 and binary residuals.
These checks do NOT prove the universal surface or all-degree theorems.
Only integer arithmetic, explicit finite fields/permutations and Q-polynomials.
"""
from __future__ import annotations
from itertools import product, permutations
from pathlib import Path
import hashlib, json
import sympy as sp

ASSERTIONS = 0

def require(condition: bool, label: str) -> None:
    global ASSERTIONS
    if not condition:
        raise AssertionError(label)
    ASSERTIONS += 1

class Field:
    def __init__(self, q: int):
        if q not in (2, 3, 4, 5):
            raise ValueError('This finite regression implements F2,F3,F4,F5 only')
        self.q = q
    def add(self, a: int, b: int) -> int:
        return a ^ b if self.q == 4 else (a+b) % self.q
    def neg(self, a: int) -> int:
        return a if self.q == 4 else (-a) % self.q
    def mul(self, a: int, b: int) -> int:
        if self.q != 4:
            return a*b % self.q
        # F4=F2[u]/(u^2+u+1), with a=a0+2*a1.
        a0,a1=a&1,a>>1; b0,b1=b&1,b>>1
        return ((a0*b0)^(a1*b1)) + 2*((a0*b1)^(a1*b0)^(a1*b1))
    def power(self, a: int, n: int) -> int:
        out=1
        for _ in range(n): out=self.mul(out,a)
        return out
    def inv(self,a: int) -> int:
        if not a: raise ZeroDivisionError
        for b in range(1,self.q):
            if self.mul(a,b)==1: return b
        raise AssertionError('field inverse absent')
    def total(self, values) -> int:
        out=0
        for a in values: out=self.add(out,a)
        return out

def rank(A: tuple[int,...], d: int, f: Field) -> int:
    a=[list(A[i*d:(i+1)*d]) for i in range(d)]
    r=0
    for col in range(d):
        piv=next((j for j in range(r,d) if a[j][col]),None)
        if piv is None: continue
        a[r],a[piv]=a[piv],a[r]
        inv=f.inv(a[r][col]); a[r]=[f.mul(v,inv) for v in a[r]]
        for j in range(d):
            if j!=r and a[j][col]:
                fac=a[j][col]
                a[j]=[f.add(u,f.neg(f.mul(fac,v))) for u,v in zip(a[j],a[r])]
        r+=1
    return r

def mv(A: tuple[int,...], v: tuple[int,...], d: int, f: Field):
    return tuple(f.total(f.mul(A[i*d+j],v[j]) for j in range(d)) for i in range(d))

def norm(v: tuple[int,...], f: Field):
    a=next(x for x in v if x); ai=f.inv(a)
    return tuple(f.mul(x,ai) for x in v)

def compose(a, b): return tuple(a[b[i]] for i in range(len(a)))
def inverse(a):
    out=[0]*len(a)
    for i,j in enumerate(a): out[j]=i
    return tuple(out)
def support(a): return sum(i!=j for i,j in enumerate(a))

def projective(d: int,q: int, semilinear: bool=False):
    f=Field(q)
    points=sorted({norm(v,f) for v in product(range(q),repeat=d) if any(v)})
    idx={v:i for i,v in enumerate(points)}; n=len(points); identity=tuple(range(n))
    actions=set()
    for A in product(range(q),repeat=d*d):
        first=next((x for x in A if x),None)
        if first!=1 or rank(A,d,f)!=d: continue  # quotient scalar matrices
        for twist in ([1,2] if semilinear and q==4 else [1]):
            perm=tuple(idx[norm(mv(A,tuple(f.power(x,twist) for x in v),d,f),f)] for v in points)
            actions.add(perm)
    sizes=[support(g) for g in actions if g!=identity]
    exception=(d,q)==(2,3) or (semilinear and (d,q)==(2,4))
    for s in sizes:
        if not exception: require(2*s>n, f'projective half bound d={d},q={q}')
    return {'d':d,'q':q,'semilinear':semilinear,'points':n,'group_size':len(actions),'minimum_nonidentity_support':min(sizes),'strict_half_exception':exception}

def affine(d: int,q: int):
    f=Field(q); points=list(product(range(q),repeat=d)); idx={v:i for i,v in enumerate(points)}
    n=len(points); identity=tuple(range(n)); smallest=n; count=0; half=0
    for A in product(range(q),repeat=d*d):
        if rank(A,d,f)!=d: continue
        Av=[mv(A,v,d,f) for v in points]
        for b in points:
            g=tuple(idx[tuple(f.add(x,y) for x,y in zip(v,b))] for v in Av)
            count+=1
            if g==identity: continue
            s=support(g); smallest=min(smallest,s)
            if q%2: require(2*s>n,'odd affine strict half')
            else:
                require(2*s>=n,'binary affine weak half')
                if 2*s==n:
                    half+=1
                    require(compose(g,g)==identity,'binary half-support is involution')
    return {'d':d,'q':q,'points':n,'group_size':count,'minimum_nonidentity_support':smallest,'half_support_elements':half}

def holomorph_s3():
    N=list(permutations(range(3))); pos={g:i for i,g in enumerate(N)}; ident=pos[(0,1,2)]
    def mul(a,b): return pos[compose(N[a],N[b])]
    inv=[pos[inverse(g)] for g in N]
    parity=[sum(g[i]>g[j] for i in range(3) for j in range(i+1,3))%2 for g in N]
    hol=set()
    for a in range(6):
        for b in range(6):
            hol.add(tuple(mul(a,mul(b,mul(x,inv[b]))) for x in range(6)))
    half=[g for g in hol if support(g)==3]
    require(len(hol)==36,'Hol(S3) order')
    require(bool(half),'Hol(S3) nonempty half-support set')
    for g in half:
        require(all(parity[g[x]]==parity[x] for x in range(6)),'half inertia fixes unique-index-two quotient')
    g=half[0]
    generators={compose(h,compose(g,inverse(h))) for h in hol}
    closure={tuple(range(6))}; todo=list(closure)
    while todo:
        a=todo.pop()
        for b in generators:
            c=compose(a,b)
            if c not in closure: closure.add(c);todo.append(c)
    orbit={a[ident] for a in closure}
    require(len(orbit)<6,'normal meridian closure cannot be transitive')
    return {'underlying_group':'S3','degree':6,'holomorph_order':len(hol),'half_support_count':len(half),'chosen_inertia_normal_closure_order':len(closure),'chosen_inertia_orbit_size':len(orbit)}

def main():
    projects=[projective(d,q) for d,q in [(2,2),(3,2),(2,3),(3,3),(2,4),(2,5)]]
    projects.append(projective(2,4,True))
    expected=[6,168,24,5616,60,120,120]
    for r,n in zip(projects,expected): require(r['group_size']==n,'exact projective group count')
    # Semilinear F4 Frobenius in dimension three: PG(2,2) is its fixed set.
    f=Field(4); pts={norm(v,f) for v in product(range(4),repeat=3) if any(v)}
    fixed=sum(norm(tuple(f.mul(x,x) for x in v),f)==v for v in pts)
    require(len(pts)==21 and fixed==7,'F4 dimension-three Frobenius fixed count')
    affs=[affine(2,3),affine(2,5),affine(3,2)]
    for r,n in zip(affs,[432,12000,1344]): require(r['group_size']==n,'exact affine group count')
    hol=holomorph_s3()
    t=sp.symbols('t')
    g=t**3-2*t*t+sp.Rational(4,3)*t-2*sp.Rational(4,27)
    require(sp.expand(g-(t-sp.Rational(2,3))**3)==0,'original control total normalization fiber length three')
    # One double and one simple normalization root: generic simple-branch fixture.
    require(sp.expand(t**3-2*t*t-t*t*(t-2))==0,'generic transposition fixture')
    u=sp.symbols('u')
    for p in [2,3,5,7]:
        aspoly=sp.Poly(u**p-u,u, modulus=p)
        require(aspoly.diff()==sp.Poly(-1,u,modulus=p),'Artin-Schreier derivative -1')
        require(aspoly.eval(0)==aspoly.eval(1)==0,'Artin-Schreier exact collision')
    result={'status':'pass','assertions':ASSERTIONS,'scope':'finite exact group permutations, F4 semilinear fixed counts, Q cubic fiber and Artin-Schreier controls','projective_actions':projects,'affine_actions':affs,'holomorph':hol,'semilinear_PG2_F4_Frobenius':{'points':21,'fixed':fixed},'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'universal_proof':'written geometry and all-degree group arguments; not this enumeration','independent_review':False}
    print(json.dumps(result,indent=2))

if __name__=='__main__': main()
