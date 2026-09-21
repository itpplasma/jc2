#!/usr/bin/env python3
"""Exact controls for the conditional complex ordered-family transfer."""
import argparse, hashlib, json, math, platform
from pathlib import Path
import sympy as s
x,t,a,b,w=s.symbols('x t a b w')
records=[]; mutations=[]
def check(name,condition):
    if not bool(condition): raise AssertionError(name)
    records.append({'name':name,'result':'PASS'})
def eq(name,l,r=0): check(name,s.cancel(s.expand(l-r))==0)
def mut(name,false): check('reject '+name,not false); mutations.append(name)
for r in range(2,11):
    alpha=s.Rational(1,r)
    expansion=s.series((1-a*w)**alpha*(1+alpha*a*w),w,0,5).removeO().expand()
    eq(f'cancel first tail r={r}',expansion.coeff(w,1))
    eq(f'first separation r={r}',expansion.coeff(w,2),-alpha*(alpha+1)*a*a/2)
    eq(f'next odd coefficient r={r}',expansion.coeff(w,3),alpha*(alpha-1)*(alpha+1)*a**3/3)
    f=s.expand((x-a)*(x+a/r)**r)
    eq(f'equation separating a-squares r={r}',f.coeff(x,r-1),-s.Rational(r+1,2*r)*a*a)
    # A nonzero centre makes the selected branch smooth for k=1.
    p=a+t**r; q=t*(t**r+(1+alpha)*a)
    eq(f'normalization equation r={r}',q**r-f.subs(x,p))
    eq(f'rational inverse r={r}',q/(p+a/r),t)
    eq(f'derivative at centre r={r}',s.diff(q,t).subs(t,0),(1+alpha)*a)
    for val in (1,-2,s.I,1+s.I):
        check(f'immersion r={r},a={val}',s.gcd(s.diff(p.subs(a,val),t),s.diff(q.subs(a,val),t))==1)
    # The finite collision a_i=1, a_j=-r is allowed, not a zero/opposite wall.
    check(f'allowed non-isolated original core r={r}',1!=r*r)
    eq(f'finite cross-collision r={r}',f.subs({x:1,a:-r}))
    # At opposite centres the first separation vanishes, but the next need not.
    opposite=s.expand(expansion-expansion.subs(a,-a))
    eq(f'opposite leading cancellation r={r}',opposite.coeff(w,2))
    check(f'opposite higher coefficient nonzero r={r}',opposite.coeff(w,3)!=0)
    mut(f'transport across opposite-centre wall r={r}',opposite.coeff(w,2)!=0)
    mut(f'zero centre still immersed r={r}',s.gcd(s.diff(p.subs(a,0),t),s.diff(q.subs(a,0),t))==1)
# One small nonreal member verifies genuinely negative rather than nonnegative separation.
r=3; alpha=s.Rational(1,r)
coef=-alpha*(alpha+1)*(s.I**2-(1+s.I)**2)/2
check('complex first-tail coefficient nonzero',coef!=0)
check('first separating exponent negative',alpha-1<0)
# r=3, k=2 is nonimmersive at every selected nonzero centre.
p=1+t**3; q=t**2*(t**3+s.Rational(5,3))
mut('include k>=2 without local-image proof',s.gcd(s.diff(p,t),s.diff(q,t))==1)
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,default=Path(__file__).with_name('complex-checks.json'))
args=parser.parse_args(); root=Path(__file__).parent
result={'status':'PASS_AUTHOR_EXACT_CHECKS','python':platform.python_version(),'sympy':s.__version__,
 'assertions':len(records),'mutations_detected':len(mutations),'mutations':mutations,
 'independent_review':'NOT_PERFORMED','real_endpoint_dependency':'AUTHOR_PROOF_NOT_INDEPENDENTLY_REVIEWED',
 'scope':'Finite exact coefficient/mutation tests only; no certification of marked topology or the incoming endpoint.',
 'sha256':{n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in ('complex-ordered-transfer.md','check_complex_transfer.py')},
 'records':records}
args.output.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('records','mutations')},indent=2))
