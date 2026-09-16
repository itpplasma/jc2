#!/usr/bin/env python3
"""Finite symbolic oracles for the unbounded proofs in 03 and 04."""
import hashlib,json
from pathlib import Path
import sympy as s
x,y,q,w,r=s.symbols('x y q w r')
checks=[]
def zero(name,e):
    assert s.cancel(s.expand(e))==0,(name,e)
    checks.append(name)
def jac(f,g):return s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)
def reduce_w(e,n):return s.rem(s.Poly(s.expand(e),w),s.Poly(w*w-w-q**n*r,w)).as_expr()
def bracket(F,G,n):
    return reduce_w((2*w-1)*(s.diff(F,q)*s.diff(G,r)-s.diff(F,r)*s.diff(G,q))
     +q**n*(s.diff(F,q)*s.diff(G,w)-s.diff(F,w)*s.diff(G,q))
     +n*r*q**(n-1)*(s.diff(F,w)*s.diff(G,r)-s.diff(F,r)*s.diff(G,w)),n)
orders=[(-2,1),(1,0),(0,1)]
for i in range(3):
    for j in range(i+1,3):
        assert s.det(s.Matrix([orders[i],orders[j]]))!=0
        checks.append(f'two retained divisor orders independent {i} {j}')
# All integer exponents are handled in the proof; this is a finite hostile replay.
count=0
for a in range(-8,9):
 for b in range(-8,9):
  c,d=1-a,1-b
  if abs(a*d-b*c)!=1: continue
  count+=1
  exps=[2*a-c,2*b-d,2*a-2*c,2*b-2*d,-a+2*c,-b+2*d,-a+c,-b+d]
  assert not all(e>=0 for e in exps)
checks.append(f'finite monomial-volume calibration {count} matrices')
for n in [2,3,4,5]:
    D=1+x**n*y
    qq=x*D; ww=D**n
    rr=sum(s.binomial(n,j)*x**(n*(j-1))*y**j for j in range(1,n+1))
    zero(f'n={n} native relation',qq**n*rr-ww*(ww-1))
    zero(f'n={n} polynomial quotient',x**n*rr-(D**n-1))
    zero(f'n={n} bracket q w',jac(qq,ww)-n*qq**n)
    zero(f'n={n} bracket q r',jac(qq,rr)-n*(2*ww-1))
    zero(f'n={n} bracket w r',jac(ww,rr)-n*n*rr*qq**(n-1))
    PP=s.cancel(x**(-n)-qq**(-n))
    zero(f'n={n} shifted rational Jacobian',jac(PP,qq)+n)
    zero(f'n={n} constant-residue cancellation',1+PP*qq**n-D**n)
    zero(f'n={n} second regular combination',PP*(1+PP*qq**n)-rr)
    relation=q**n*r-w*(w-1)
    for gen in [q,w,r]:zero(f'n={n} bracket relation {gen}',bracket(relation,gen,n))
    zero(f'n={n} sum of two brackets',bracket(q,r*(2*w-1),n)-s.Rational(6,n-1)*bracket(w,r*q,n)-1)
    if n%2==0:
        for pt in [(1,0),(-1,-2)]:
            sub={x:pt[0],y:pt[1]}
            zero(f'n={n} collision q {pt}',qq.subs(sub)-1)
            zero(f'n={n} collision w {pt}',ww.subs(sub)-1)
            zero(f'n={n} collision r {pt}',rr.subs(sub))
# Exact false-scope control for the rational-primitive lemma.
zero('one-critical-point countercontrol',jac(x**-2,x+x**3*y)+2)
print(json.dumps({'status':'PASS','checks':len(checks),'names':checks,
 'sympy':s.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},indent=2))
