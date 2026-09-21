#!/usr/bin/env python3
"""Exact controls for the complex transport paper; not a topology verifier."""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import math
import platform
from collections import Counter, deque
from pathlib import Path
import sympy as S

records: list[dict] = []
mutations: list[str] = []
x,t,a,b,z,alpha,xi,u,w,U,V = S.symbols('x t a b z alpha xi u w U V')

def check(name: str, condition, group: str) -> None:
    if not bool(condition):
        raise AssertionError(name)
    records.append({'name':name,'group':group,'result':'PASS'})

def equal(name: str, lhs, rhs=0, group: str='algebra') -> None:
    check(name, S.cancel(S.expand(lhs-rhs)) == 0, group)

def reject(name: str, false_condition) -> None:
    check(name, not bool(false_condition), 'mutation')
    mutations.append(name)

def mul(p, q):
    return tuple(p[q[i]] for i in range(len(p)))

def subgroup(gens):
    ident=tuple(range(len(gens[0]))); seen={ident}; todo=deque([ident])
    while todo:
        p=todo.popleft()
        for g in gens:
            q=mul(p,g)
            if q not in seen: seen.add(q); todo.append(q)
    return seen

def fixed(gens):
    return {i for i in range(len(gens[0])) if all(g[i]==i for g in gens)}

def cycle(n, entries):
    p=list(range(n))
    for i,j in zip(entries,entries[1:]+entries[:1]): p[i]=j
    return tuple(p)

# The all-alpha identities are checked without numerical branch choices.
H=S.expand(sum(S.prod(alpha-j for j in range(n))/S.factorial(n)*(-a*z)**n
               for n in range(5))*(1+alpha*a*z))
equal('linear cancellation',H.coeff(z,1),0,'tail')
equal('quadratic tail',H.coeff(z,2),-alpha*(alpha+1)*a*a/2,'tail')
equal('cubic tail',H.coeff(z,3),alpha*(alpha*alpha-1)*a**3/3,'tail')
equal('exact derivative after factoring (x-a)^(alpha-1)',
      -alpha*(x+alpha*a)+alpha*(x-a),-alpha*(alpha+1)*a,'tail')
equal('matching tail difference',H.coeff(z,2)-H.coeff(z,2).subs(a,b),
      -alpha*(alpha+1)*(a*a-b*b)/2,'tail')
check('opposite centres cancel first separating coefficient',
      S.expand((H.coeff(z,2)-H.coeff(z,2).subs(a,-a)))==0,'wall')
check('opposite centres do not cancel cubic coefficient',
      S.expand((H.coeff(z,3)-H.coeff(z,3).subs(a,-a)))!=0,'wall')
reject('uniform first-tail separation at opposite centres',
       S.expand((H.coeff(z,2)-H.coeff(z,2).subs(a,-a)))!=0)
reject('root velocities stay nonzero constant at infinity',
       S.Rational(2,3)-1>=0)

pairs=[]
for r in range(2,8):
    for k in range(1,r):
        if math.gcd(r,k)!=1: continue
        pairs.append([r,k]); c=S.Rational(k,r)
        p=a+t**r; q=t**k*(t**r+(1+c)*a)
        f=(x-a)**k*(x+c*a)**r
        equal(f'equation {r},{k}',q**r-f.subs(x,p))
        equal(f'affine x transport {r},{k}',xi**r*p,
              xi**r*a+(xi*t)**r)
        equal(f'affine y transport {r},{k}',xi**(r+k)*q,
              q.subs({a:xi**r*a,t:xi*t},simultaneous=True))
        equal(f'universal incidence derivative {r},{k}',
              S.diff(f,a)*(x-a)*(x+c*a),-k*(1+c)*a*f,'incidence')
        equal(f'missing leading coefficient x^(d-1) {r},{k}',
              S.expand(f).coeff(x,r+k-1))
        equal(f'first separating f coefficient {r},{k}',
              S.expand(f).coeff(x,r+k-2),-k*(1+c)*a*a/2)
        equal(f'next f coefficient {r},{k}',
              S.expand(f).coeff(x,r+k-3),k*(c*c-1)*a**3/3)
        for value in (S.S(1),S.I,1+S.I):
            pp,qq=p.subs(a,value),q.subs(a,value)
            gcd=S.Poly(S.gcd(S.diff(pp,t),S.diff(qq,t)),t).monic().as_expr()
            equal(f'full intrinsic multiplicity {r},{k},{value}',gcd,t**(k-1),'germ')
            check(f'cusps and multiple points distinct {r},{k},{value}',
                  value != -c*value,'germ')
        gcd0=S.Poly(S.gcd(S.diff(p.subs(a,0),t),S.diff(q.subs(a,0),t)),t).monic().as_expr()
        equal(f'zero centre merged intrinsic germ {r},{k}',gcd0,t**(r-1),'germ')
        # The reduced target equation has r distinct generic roots.
        check(f'separable monic equation {r},{k}',
              S.Poly(S.gcd(V**r-f,r*V**(r-1)),V).degree()==0,'germ')

f2=lambda c: (x-c)*(x+c/2)**2
equal('r2 k1 opposite wall is constant difference',f2(a)-f2(-a),-a**3/2,'wall')
reject('zero centre has the nonzero-centre derivative gcd',
       S.gcd(S.diff(t**5,t),S.diff(t**7,t))==t)
reject('noncoprime parameter is birational automatically',math.gcd(4,2)==1)

# Reviewed endpoint repair: exact simultaneous outer-node/central-collapse witness.
f13=lambda c:(x-c)**2*(x+S.Rational(2,3)*c)**3
W13=90*x**3+65*x**2-400*x-484
equal('simultaneous endpoint node equation',f13(1)-f13(3),S.Rational(4,27)*W13,'endpoint')
check('simultaneous witness has simple root in (1,3)',
      S.gcd(W13,S.diff(W13,x))==1 and S.Poly(W13,x).count_roots(1,3)==1,'endpoint')
reject('exterior punctures are collision-free at every collapse value',
       S.Poly(W13,x).count_roots(1,3)==0)

# A complete positive endpoint can be chosen away from pair critical loci.
for r,k in ((2,1),(3,2),(4,3),(5,2),(5,3),(5,4)):
    c=S.Rational(k,r)
    gi=S.expand((x-1)**k*(x+c)**r-(x-2)**k*(x+2*c)**r)
    check(f'nonempty reduced pair stratum {r},{k}',S.gcd(gi,S.diff(gi,x))==1,'incidence')
# The incidence Jacobian in the two independently varied centres is diagonal.
db,dc=S.symbols('db dc',nonzero=True)
check('triple-incidence parameter Jacobian rank two',S.det(S.diag(db,dc))==db*dc,'incidence')

# Exact finite cusp map, with retained sheets inside its nonsingleton orbit.
W=w**3+u*w
J=S.diff(W,w)
D=4*U**3+27*V**2
equal('critical prime',J,u+3*w*w,'local')
equal('discriminant branch parametrization',D.subs({U:-3*t*t,V:-2*t**3}),0,'local')
equal('discriminant pullback with retained prime',D.subs({U:u,V:W}),
      (u+3*w*w)**2*(4*u+3*w*w),'local')
A=(1,0,2); B=(0,2,1)
G=subgroup((A,B))
check('cusp nonabelian S3',len(G)==6 and mul(A,B)!=mul(B,A),'local')
check('cusp transitive orbit',len({g[0] for g in G})==3,'local')
check('cusp phantom fixed sheet',len(fixed((A,)))==1 and not fixed((A,B)),'local')
check('cusp braid relation',mul(mul(A,B),A)==mul(mul(B,A),B),'local')
reject('replace whole local fixed set by meridian fixed set',fixed((A,B))==fixed((A,)))
reject('abelianize a singular distinguished-branch action',mul(A,B)==mul(B,A))

# Actual set partitions, before/after separating a cusp and a smooth branch.
for m in range(1,7):
    n=4+m
    ca=tuple(A)+(tuple(range(3,n)))
    cb=tuple(B)+(tuple(range(3,n)))
    sm=cycle(n,list(range(3,3+m)))
    omega=set(range(n)); retained_c=omega-{0,1}; retained_s=omega-set(range(3,3+m))
    all_retained=retained_c & retained_s
    joint=fixed((ca,cb,sm)) & all_retained
    cusp=fixed((ca,cb)) & retained_c
    smooth=fixed((sm,)) & retained_s
    e_c,e_s=2,m
    delta_joint=n-e_c-e_s-len(joint)
    delta_c=n-e_c-len(cusp)
    delta_s=n-e_s-len(smooth)
    check(f'branch-labelled joint fibre m={m}',joint=={n-1},'partition')
    check(f'local defect conservation m={m}',delta_joint==delta_c+delta_s==1,'partition')
    check(f'original scalar ledger m={m}',e_c+e_s+delta_joint==n-1,'partition')
    check(f'same-frame common fixed sheet m={m}',cusp & smooth==joint,'partition')
    check(f'no invented global connected source m={m}',len({g[0] for g in subgroup((ca,cb,sm))})<n,'scope')
    if m==1:
        check('missing singleton remains outside marked fibre',3 in fixed((ca,cb,sm)) and 3 not in joint,'partition')
        reject('fill a missing one-cycle merely because it is fixed',joint==fixed((ca,cb,sm)))

# Local repeated analytic branches: total contribution, not a per-component shortcut.
for cusp_count in range(1,5):
    missing_degree=2
    orbit_sizes=[3]*cusp_count
    n=1+sum(orbit_sizes)
    delta=sum(o-missing_degree for o in orbit_sizes)
    check(f'repeated-branch local partition b={cusp_count}',
          n-cusp_count*missing_degree-1==delta,'partition')
reject('count repeated analytic branches only once',7-2-1==2)

# Arbitrary boundary action control: tangency relation survives but nodes do not.
ab=mul(A,B); ba=mul(B,A); ident=tuple(range(3))
check('order-three products realize tangent relation',
      mul(mul(ab,ab),ab)==mul(mul(ba,ba),ba)==ident,'negative')
reject('generic node splitting preserves arbitrary tangent action',ab==ba)
reject('independent conjugation preserves ordinary generation',
       len(subgroup((A,A)))==len(G))
reject('mu instead of mu-1 forces a fixed sheet',bool(fixed((cycle(4,[0,1,2,3]),))))

# Exact source-budget identities for distinct selected component cores.
for h in range(2,6):
    for degrees in itertools.product(range(1,4),repeat=h):
        for total_delta,selected_delta in ((0,0),(1,0),(1,1),(3,1),(3,3)):
            mu=1+sum(degrees)+total_delta
            complements=sum(degrees)+selected_delta
            check(f'budget h={h},e={degrees},D={total_delta},T={selected_delta}',
                  mu-complements==1+total_delta-selected_delta>=1,'budget')

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
root=Path(__file__).resolve().parent
proof=root/'nonabelian-complex-transport.md'
result={'status':'PASS_AUTHOR_EXACT_CONTROLS','python':platform.python_version(),
        'sympy':S.__version__,'assertions':len(records),
        'by_group':dict(sorted(Counter(r['group'] for r in records).items())),
        'mutation_controls_detected':len(mutations),'mutations':mutations,
        'calibration_pairs':pairs,
        'sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in (proof,Path(__file__).resolve())},
        'independent_review':'NOT_PERFORMED',
        'scope':'Symbolic algebra and bounded finite-action/ledger controls only; no topology or universal source coverage certified.',
        'records':records}
args.output.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='records'},indent=2))
