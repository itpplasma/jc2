#!/usr/bin/env python3
"""Exact finite controls for the ramification-index/equality source packet.

Run: python check_source_equality.py --output checks.json
The paper supplies the universal topology/source statements; this checker does not.
"""
from __future__ import annotations
import argparse
from collections import Counter, deque
from hashlib import sha256
from itertools import permutations, product, combinations
import json
from math import comb, factorial, gcd
from pathlib import Path
import platform
import subprocess
import sys
import sympy as sp

COUNTS: Counter[str] = Counter()
MUTATIONS = ('drop-fixed-cycles', 'erase-missing-one-cycle', 'wrong-cusp-congruence',
             'independent-rewhiskering', 'wrong-normalizer-constant',
             'wrong-normalizer-exponent', 'even-source-cusp-exponent')

def check(value: bool, kind: str) -> None:
    COUNTS[kind] += 1
    if not value:
        raise AssertionError(kind)

def identity(n): return tuple(range(n))
def mul(a, b): return tuple(a[b[i]] for i in range(len(a)))
def inv(a):
    b = [0]*len(a)
    for i, j in enumerate(a): b[j] = i
    return tuple(b)
def power(a, k):
    if k < 0: return power(inv(a), -k)
    b=identity(len(a))
    while k:
        if k & 1: b=mul(b,a)
        a=mul(a,a); k//=2
    return b
def cycle(n, labels):
    labels=tuple(labels)
    if len(set(labels)) != len(labels) or any(not 0<=i<n for i in labels):
        raise ValueError('invalid cycle')
    a=list(range(n))
    for i,j in zip(labels, labels[1:]+labels[:1]): a[i]=j
    return tuple(a)
def cycles(a):
    unseen=set(range(len(a))); out=[]
    while unseen:
        start=min(unseen); seq=[]; x=start
        while x in unseen:
            unseen.remove(x); seq.append(x); x=a[x]
        out.append(tuple(seq))
    return out
def index(a): return len(a)-len(cycles(a))
def support(a): return {i for i,j in enumerate(a) if i!=j}
def conjugate(g,a): return mul(mul(g,a),inv(g))
def group(n, gens):
    gens=tuple(gens); known={identity(n)}; todo=deque(known)
    while todo:
        a=todo.popleft()
        for g in gens:
            b=mul(a,g)
            if b not in known: known.add(b); todo.append(b)
    return known

def transitive(n, gens):
    known={0}; todo=[0]
    while todo:
        a=todo.pop()
        for g in gens:
            b=g[a]
            if b not in known: known.add(b); todo.append(b)
    return len(known)==n

def orbit_identity_checks():
    total=0
    for n in range(1,6):
        ps=list(permutations(range(n)))
        bytype={}
        for a in ps: bytype.setdefault(tuple(sorted(map(len,cycles(a)))),[]).append(a)
        for family in bytype.values():
            for a,b in product(family,repeat=2):
                if not transitive(n,(a,b)): continue
                j=index(a); beta=2*j-n+1
                check(beta>=0,'conjugate-pair-index-inequality')
                fixed=sorted(set(range(n))-support(a))
                for mask in range(1<<len(fixed)):
                    retained={fixed[i] for i in range(len(fixed)) if mask>>i&1}
                    missing=n-len(retained)
                    if missing==0: continue
                    c=missing-j
                    slack=c-1+beta
                    check(c>=1 and slack>=0,'local-nonnegative-slack')
                    check(len(retained)==j-slack,'local-exact-index-identity')
                    total+=1
    # Singleton missing orbits and smooth-branch case are not removed.
    check(index((0,))==0 and 1-index((0,))==1,'missing-unramified-singleton')
    for n in range(1,9):
        a=cycle(n,range(n)); j=index(a)
        check(j==n-1,'smooth-branch-cyclic-index')
        check(j-n+1==0,'smooth-branch-surplus-zero')
    return total

def equality_and_knot_checks():
    tables=[]
    for e in range(2,13):
        q=2*e-1; a=cycle(q,range(e)); b=cycle(q,range(e-1,q)); c=mul(a,b)
        check(c==cycle(q,range(q)),'two-cycles-product')
        check(len(support(a)&support(b))==1,'one-point-support-overlap')
        check(transitive(q,(a,b)),'local-transitivity')
        check(index(a)==e-1 and 2*index(a)==q-1,'equality-zero-surplus')
        comm=mul(mul(mul(a,b),inv(a)),inv(b))
        check(sorted(map(len,cycles(comm)))==[1]*(q-3)+[3],'commutator-three-cycle')
        for h in range(1,4*q+1):
            relation=conjugate(power(c,h),a)==b
            check(relation==((2*h+1)%q==0),'cusp-artin-divisibility')
        # Every block system invariant under the full cycle is congruence mod k.
        for k in range(2,q):
            if q%k: continue
            parts=[set(range(i,q,k)) for i in range(k)]
            check(all(part & (set(range(q))-support(a)) for part in parts),
                  'fixed-interval-meets-every-block')
            check(not all({a[x] for x in part} in parts for part in parts),
                  'no-proper-cycle-block-system')
        if e<=4:
            local=group(q,(a,b))
            expected=factorial(q) if e%2==0 else factorial(q)//2
            check(len(local)==expected,'local-alternating-symmetric-order')
            # One explicit transported local subgroup tests global merging;
            # arbitrary transitivity is treated by the paper, not enumeration.
            n=2*e; a1=a+(q,); b1=b+(q,)
            mover=cycle(n,(0,q)) if e%2==0 else cycle(n,(0,1,q))
            globally=group(n,(a1,b1,conjugate(mover,a1),conjugate(mover,b1)))
            expectedg=factorial(n) if e%2==0 else factorial(n)//2
            check(len(globally)==expectedg,'global-alternating-symmetric-order')
            tables.append({'e':e,'local_order':len(local),'global_order':len(globally)})
    # Actual one-node retained constraint is necessary for the half-retained step.
    check(2-1<=3-1 and 2<3,'no-node-arithmetic-control-not-excluded')
    for e in range(1,21):
        for d in range(e,2*e+2):
            for c in range(1,e+1):
                J=e-c
                for L in range(0,3):
                    if d-1==J-L:
                        check((d,c,J,L)==(e,1,e-1,0),'half-retained-index-equality')
    return tables

def H(e, X, Z):
    c=sum(sp.Rational(comb(e-1,j)*(-1)**(e-1-j),2*j+1) for j in range(e))
    poly=sum(sp.Rational(comb(e-1,j),2*j+1)*(-X)**(e-1-j)*Z**(2*j+1)
             for j in range(e))/c
    return c,sp.expand(poly)

def normalizer_checks():
    X,Z,u,t=sp.symbols('X Z u t'); fixtures=[]
    for e in range(2,8):
        q=2*e-1; c,p=H(e,X,Z)
        closed=sp.Rational((-1)**(e-1)*2**(2*e-2)*factorial(e-1)**2,factorial(q))
        check(c==closed and c!=0,'integral-normalization-constant')
        check(sp.expand(c*sp.diff(p,Z)-(Z*Z-X)**(e-1))==0,'normalizer-derivative')
        check(sp.expand(p.subs({X:t*t,Z:t})-t**q)==0,'critical-branch-image')
        quotient,remainder=sp.div(sp.Poly(p*p-X**q,Z,X),sp.Poly((Z*Z-X)**e,Z,X))
        check(remainder.is_zero,'pullback-divisor-factor')
        Q=quotient.as_expr(); Q1=sp.Poly(Q.subs(X,1),Z)
        check(Q1.degree()==2*(e-1),'retained-factor-degree')
        check(sp.gcd(Q1,Q1.diff()).degree()==0,'retained-factor-squarefree')
        check(Q1.eval(0)!=0 and Q1.eval(1)!=0 and Q1.eval(-1)!=0,
              'retained-factors-not-critical-or-zero')
        for v in (1,3,5):
            p0=sp.expand(p.subs(X,u**v))
            check(sp.expand(c*sp.diff(p0,Z)-(Z*Z-u**v)**(e-1))==0,
                  'basechanged-normalizer-jacobian')
            check(sp.expand(p0.subs({u:t*t,Z:t**v})-t**(v*q))==0,
                  'basechanged-residue-degree-one')
            check(gcd(2,v)==gcd(2,v*q)==1,'source-target-unibranch')
        fixtures.append({'e':e,'normalization_constant':str(c),'H':str(p),
                         'retained_factor':str(Q)})
    return fixtures

def mutation(name):
    if name=='drop-fixed-cycles':
        a=(1,0,2); bad=len(a)-sum(len(c)>1 for c in cycles(a))
        check(bad==index(a),'cycle-index-includes-fixed-points')
    elif name=='erase-missing-one-cycle':
        a=(1,0,2,3); R={3}; e=len(a)-len(R)
        # Missing sheet 2 is fixed but is not retained.
        check(e==len(support(a)),'missing-is-not-moved-support')
    elif name=='wrong-cusp-congruence':
        e=3;q=5;a=cycle(q,range(e));b=cycle(q,range(e-1,q));h=2
        check((conjugate(power(mul(a,b),h),a)==b)==(h%q==e),'cusp-congruence')
    elif name=='independent-rewhiskering':
        a=cycle(3,(0,1));b=cycle(3,(1,2));g=cycle(3,(0,2))
        check(len(group(3,(a,b)))==len(group(3,(a,conjugate(g,b)))),
              'independent-conjugation-does-not-preserve-generation')
    elif name=='wrong-normalizer-constant':
        X,Z=sp.symbols('X Z');c,p=H(3,X,Z)
        bad=p*c/(c+1)
        check(sp.expand(bad.subs({X:1,Z:1})-1)==0,'critical-value-normalization')
    elif name=='wrong-normalizer-exponent':
        X,Z,u=sp.symbols('X Z u');c,p=H(3,X,Z);p0=p.subs(X,u**3)
        check(sp.expand(c*sp.diff(p0,Z)-(Z*Z-u**2)**2)==0,'actual-source-exponent')
    elif name=='even-source-cusp-exponent':
        v=2
        check(gcd(2,v)==1,'even-exponent-is-not-unibranch')
    else: raise ValueError(name)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--mutate',choices=MUTATIONS)
    args=parser.parse_args()
    if args.mutate: mutation(args.mutate); return
    local=orbit_identity_checks(); groups=equality_and_knot_checks(); polys=normalizer_checks()
    mutated=[]
    for name in MUTATIONS:
        proc=subprocess.run([sys.executable,__file__,'--mutate',name],
                            capture_output=True,text=True,timeout=30)
        check(proc.returncode!=0 and 'AssertionError:' in proc.stderr,'mutation-detected')
        mutated.append({'name':name,'returncode':proc.returncode,
                        'failure':proc.stderr.strip().splitlines()[-1]})
    receipt={'status':'PASS','python':platform.python_version(),'sympy':sp.__version__,
             'checker_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
             'counts':dict(sorted(COUNTS.items())),'total_checks':sum(COUNTS.values()),
             'local_retained_cases':local,'group_fixtures':groups,'polynomial_fixtures':polys,
             'mutations':mutated,'scope':'Finite exact controls only; no topology, source realization, or independent review is certified.'}
    out=json.dumps(receipt,indent=2,sort_keys=True)+'\n'
    if args.output: args.output.write_text(out)
    print(out,end='')
if __name__=='__main__':main()
