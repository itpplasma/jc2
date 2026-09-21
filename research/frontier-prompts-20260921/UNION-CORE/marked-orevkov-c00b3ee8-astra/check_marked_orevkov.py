#!/usr/bin/env python3
"""Exact algebra/action controls, NOT a checker of the topological paper proof."""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import math
import platform
from collections import Counter, deque
from pathlib import Path
import sympy as sp

t, w, z, U, V, lam = sp.symbols('t w z U V lam')
records: list[dict] = []
mutations: list[str] = []

def require(name: str, condition: bool, group: str = 'algebra') -> None:
    if not bool(condition):
        raise AssertionError(name)
    records.append({'name': name, 'group': group, 'result': 'PASS'})

def equal(name: str, lhs, rhs=0, group: str = 'algebra') -> None:
    require(name, sp.cancel(sp.expand(lhs-rhs)) == 0, group)

def mutate(name: str, false_statement: bool) -> None:
    require('reject mutation: '+name, not false_statement, 'mutation')
    mutations.append(name)

def polynomial_part_power(p, k: int):
    """[p(t)^(k/deg(p))]_{t>=0} by finite generalized-binomial arithmetic."""
    p = sp.Poly(p, t)
    r = p.degree()
    if r < 1 or p.LC() != 1 or k < 0:
        raise ValueError('p must be monic, nonconstant; k must be nonnegative')
    h = p.as_expr()-t**r
    answer = sp.S.Zero
    for j in range(k+1):
        coefficient = sp.binomial(sp.Rational(k, r), j)
        if not coefficient:
            continue
        for (d,), c in sp.Poly(sp.expand(h**j), t).terms():
            exponent = k-r*j+d
            if exponent >= 0:
                answer += coefficient*c*t**exponent
    return sp.expand(answer)

def series_oracle(p, k: int):
    """Independent SymPy Taylor-series evaluation in the reciprocal variable."""
    r = sp.degree(p, t)
    base = sp.expand(p.subs(t, 1/w)*w**r)
    expansion = sp.series(base**sp.Rational(k, r), w, 0, k+1).removeO()
    return sp.expand(expansion.subs(w, 1/t)*t**k)

def decompose(p, q):
    """Unitriangular subtraction: q=sum ell[k] E_k(p;t)."""
    rem = sp.Poly(q, t)
    coefficients = {}
    while not rem.is_zero:
        k, c = int(rem.degree()), rem.LC()
        coefficients[k] = c
        rem = sp.Poly(sp.expand(rem.as_expr()-c*polynomial_part_power(p, k)), t)
    return coefficients

def deformation(p, q):
    r = sp.degree(p, t)
    ell = decompose(p, q)
    pp = t**r + lam*(p-t**r)
    qq = sp.expand(sum(c*polynomial_part_power(pp, k) for k,c in ell.items()))
    L = sp.expand(sum(c*z**k for k,c in ell.items()))
    return pp, qq, L, ell

def composite_series(p, ell, depth: int):
    """Compute L(p(t)^(1/r)) at t=1/w to positive reciprocal order."""
    r = sp.degree(p, t)
    base = sp.expand(p.subs(t, 1/w)*w**r)
    return sp.expand(sum(c*w**(-k)*sp.series(base**sp.Rational(k, r), w, 0, k+depth).removeO()
                         for k,c in ell.items()))

def mul(a: tuple[int,...], b: tuple[int,...]) -> tuple[int,...]:
    return tuple(a[b[i]] for i in range(len(a)))

def inv(a: tuple[int,...]) -> tuple[int,...]:
    b = [0]*len(a)
    for i,j in enumerate(a): b[j] = i
    return tuple(b)

def generated(gens: tuple[tuple[int,...],...]) -> set[tuple[int,...]]:
    identity = tuple(range(len(gens[0])))
    seen = {identity}; queue = deque([identity])
    while queue:
        a = queue.popleft()
        for g in gens:
            b = mul(a,g)
            if b not in seen: seen.add(b); queue.append(b)
    return seen

def fixed(a): return {i for i,j in enumerate(a) if i == j}
def support(a): return set(range(len(a)))-fixed(a)
def cycle(n, entries):
    a = list(range(n))
    for i,j in zip(entries,entries[1:]+entries[:1]): a[i]=j
    return tuple(a)

# Triangular formula versus an independent formal-series oracle.
for p in (t, t**2+t+1, t**3-2*t+1, t**4+t,
          t**4+2*t**3-t+sp.I, t**6+t**2+1):
    for k in range(9):
        E = polynomial_part_power(p,k)
        equal(f'binomial/series p={p},k={k}', E, series_oracle(p,k))
        require(f'unitriangular p={p},k={k}', sp.Poly(E,t).degree()==k and sp.Poly(E,t).LC()==1)

examples = [(t**2+t+1,t**3-t), (t**3-2*t+1,t**5+t**2+2),
            (t**4+t,t**6+t**2), (t**4+t,t**6+sp.Rational(3,2)*t**3+sp.Rational(3,8)),
            (t**6+t**2+1,t**8+t**5+1), (t+2,sp.S(3))]
for p,q in examples:
    pp,qq,L,ell = deformation(p,q)
    equal(f'original endpoint {p},{q}', qq.subs(lam,1),q)
    equal(f'power endpoint p {p}', pp.subs(lam,0),t**sp.degree(p,t))
    equal(f'power endpoint q {q}', qq.subs(lam,0),L.subs(z,t))
    for val in (0,1,-2,sp.I):
        pv,qv=sp.expand(pp.subs(lam,val)),sp.expand(qq.subs(lam,val))
        require(f'fixed triangular coefficients {p},{val}', decompose(pv,qv)==ell)
        diff=sp.expand(composite_series(pv,ell,4)-qv.subs(t,1/w))
        require(f'no nonnegative t powers {p},{val}', all(int(term.as_powers_dict().get(w,0))>=1 for term in sp.Add.make_args(diff) if term))

# The coefficient-uniform noncoprime immersed example.
p=t**4+t; q=t**6+t**2
pp,qq,L,ell = deformation(p,q)
expectedL=z**6-sp.Rational(3,2)*z**3+z**2+sp.Rational(3,4)
equal('noncoprime example L',L,expectedL,'example')
require('noncoprime degrees', math.gcd(sp.degree(p,t),sp.degree(q,t))==2,'example')
require('immersion: gcd derivatives', sp.gcd(sp.diff(p,t),sp.diff(q,t))==1,'example')
require('one parameter over origin', sp.gcd(p,q)==t,'example')
require('intra-component nonnegative-part separation', math.gcd(4,*[k for k,c in ell.items() if k>0 and c!=0])==1,'example')
H=sp.resultant(z**4-U,V-L,z)
require('four distinct polynomial-part sheets', sp.degree(H,V)==4 and sp.Poly(sp.gcd(H,sp.diff(H,V)),V).degree()==0,'example')
# All degree-four deformations remain finite birational in these samples.
for val in (0,1,-1,sp.I):
    actual=sp.resultant(pp.subs(lam,val)-U,qq.subs(lam,val)-V,t)
    require(f'actual resultant squarefree lambda={val}', sp.degree(actual,V)==4 and sp.Poly(sp.gcd(actual,sp.diff(actual,V)),V).degree()==0,'example')
for a,b in ((1,2),(1,3),(2,3)):
    equal(f'tangency order two leading coefficient {a},{b}', (a*q-b*q).coeff(t,2),a-b,'example')
    require(f'leading infinity colours disjoint {a},{b}', a*a!=b*b,'example')

# The tied-part countercontrol: original immersion/birationality does not prevent endpoint folding.
pfold=t**4+lam*t
qfold=polynomial_part_power(pfold,6)
equal('fold-family formula',qfold,t**6+sp.Rational(3,2)*lam*t**3+sp.Rational(3,8)*lam**2,'fold')
require('fold original immersed', sp.gcd(sp.diff(pfold.subs(lam,1),t),sp.diff(qfold.subs(lam,1),t))==1,'fold')
res1=sp.resultant(pfold.subs(lam,1)-U,qfold.subs(lam,1)-V,t)
require('fold original birational resultant',sp.degree(res1,V)==4 and sp.Poly(sp.gcd(res1,sp.diff(res1,V)),V).degree()==0,'fold')
res0=sp.resultant(t**4-U,t**6-V,t)
equal('fold endpoint double equation',res0,(V**2-U**3)**2,'fold')
# E6 - p^(3/2) = lambda^3 t^-3/16 + lower terms; t=z+O(z^-2) preserves this coefficient.
tail=sp.expand(qfold.subs(t,1/w)-w**(-6)*sp.series((1+lam*w**3)**sp.Rational(3,2),w,0,13).removeO())
equal('first negative coefficient',tail.coeff(w,3),lam**3/16,'fold')
mutate('preserving polynomial parts alone prevents birational folding',sp.Poly(sp.gcd(res0,sp.diff(res0,V)),V).degree()==0)
mutate('discard negative coefficient distinguishing tied sheets',tail.coeff(w,3).subs(lam,1)==0)
mutate('noncoprime degrees automatically fail separation',math.gcd(4,*[k for k in ell if k>0])>1)
mutate('drop the z^3 coefficient without changing polynomial parts',sp.expand(L-(z**6+z**2+sp.Rational(3,4)))==0)

# Zero defect does not imply local abelianness: exact transitive cusp quotient.
A=(1,2,3,4,0); B=(2,0,4,1,3)
G=generated((A,B))
require('A5 cusp braid relation',mul(mul(A,B),A)==mul(mul(B,A),B),'group')
require('A5 cusp noncommutativity',mul(A,B)!=mul(B,A),'group')
require('A5 cusp image order',len(G)==60,'group')
require('A5 transitive',len({g[0] for g in G})==5,'group')
require('one full missing cycle',len(support(A))==5 and len(fixed(A))==0,'group')
mutate('zero local retained defect makes singular-branch action abelian',mul(A,B)==mul(B,A))
# One more fixed sheet gives a local model satisfying the numeric plane ledger only.
A6=A+(5,); B6=B+(5,); C6=cycle(6,[0,1,2,3,5])
G6=generated((A6,B6,C6))
require('extended local fixed sheet',{5}==fixed(A6)&fixed(B6),'group')
require('numeric plane ledger control',5==6-1 and 6-5-1==0,'group')
require('global abstract transitivity/order',len(G6)==360 and len({g[0] for g in G6})==6,'group')
conjugates={mul(mul(g,A6),inv(g)) for g in G6}
require('normal meridian generation in the abstract control',len(generated(tuple(conjugates)))==360,'group')
mutate('a numerical source ledger implies local quotient factorization',all(mul(a,b)==mul(b,a) for a,b in ((A6,B6),)))

S=(1,0,2); T=(0,2,1)
require('S3 ordinary pair generates',len(generated((S,T)))==6,'group')
require('positive meridian conjugate',mul(mul((0,2,1),S),inv((0,2,1)))==(2,1,0),'group')
mutate('normal generation is ordinary generation of one subgroup',len(generated((S,)))==6)
mutate('independent rewhiskering preserves generation',len(generated((S,S)))==6)
mutate('inactive deletion permits a nonidentity meridian',S==tuple(range(3)))
# F_2 has a nonabelian S3 quotient, so the parallel-line Orevkov quotient need not be abelian.
mutate('h-meridian generation requires an abelian quotient',mul(S,T)==mul(T,S))

# Exact finite calibration of the union bound, not universal exhaustive geometry.
perms=list(itertools.permutations(range(4)))
for a in perms:
    for b in perms:
        lower=4-len(support(a))-len(support(b))
        require(f'fixed support union bound {a},{b}',len(fixed(a)&fixed(b))>=lower,'budget')
        if lower>=1:
            require(f'sharp budget supplies a fixed sheet {a},{b}',bool(fixed(a)&fixed(b)),'budget')
mutate('replace mu-1 by mu in fixed-sheet consumer',bool(fixed(cycle(4,[0,1,2,3]))))
mutate('component label alone fixes original whisker',S==T)

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,default=Path(__file__).with_name('checks.json'))
args=parser.parse_args()
root=Path(__file__).parent
hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.glob('*.md')) if p.name in {'proof.md','controls.md'}}
hashes[Path(__file__).name]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
result={
 'status':'PASS_AUTHOR_EXACT_CHECKS',
 'python':platform.python_version(),'sympy':sp.__version__,
 'assertions':len(records),'by_group':dict(sorted(Counter(r['group'] for r in records).items())),
 'mutation_controls_detected':len(mutations),'mutations':mutations,
 'A5_generators_one_based':[[x+1 for x in A],[x+1 for x in B]],
 'A5_order':len(G),'abstract_A6_order':len(G6),
 'example_polynomial_part':str(L),
 'frozen_sha256':hashes,
 'scope':'Finite exact algebra/permutation controls. Topological LCP, marked gluing, source applicability and universal coverage are NOT computationally certified.',
 'independent_review':'NOT_PERFORMED',
 'records':records
}
args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in {'records','mutations'}},indent=2))
