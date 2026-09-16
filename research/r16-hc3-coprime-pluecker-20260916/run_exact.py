#!/usr/bin/env python3
"""Characteristic-zero verification and complete residual producer for R16-HC3."""
import json,hashlib
from pathlib import Path
import sympy as s
from algebra import (H,R,A,C,D1,D2,D3,lambda_,mu,c1,c2,c3,c4,c5,
                    negative_part,bracket_rows,OUT)
checks=[]
def check(name,e):
    assert s.cancel(e)==0,(name,e)
    checks.append(name)

def build(b,d):
    F={2:R**2,1:2*R*A,0:A**2+C,-1:D1}
    if b>2:F[-2]=D2
    if b>3:F[-3]=D3
    F[-b]=H**b
    constants=dict(enumerate([None,c1,c2,c3,c4,c5]))
    E=negative_part(F,b,d,constants)
    G={3:R**3,2:3*R**2*A,1:R*(3*A**2+s.Rational(3,2)*C+lambda_),
       0:A**3+(s.Rational(3,2)*C+lambda_)*A+mu+s.Rational(3,2)*R*D1,**E}
    rows=bracket_rows(F,G)
    eliminated=list(range(1-b-d,1-b))+list(range(3,7))
    for k in eliminated: check(f'{b},{d}:row{k}',rows[k])
    keep={k:s.factor(v-int(k==0)) for k,v in rows.items() if k not in eliminated}
    assert set(keep)==set(range(1-b,3))
    return F,G,E,rows,eliminated,keep

reports={}
for b,d in [(2,3),(3,4),(3,5),(4,5)]:
    F,G,E,rows,elim,keep=build(b,d)
    report={'system':{'n':2,'top':[2,3],'bottom':[-b,-d],'bracket':1},
      'output_contract':('exact recurrence eliminating an unbounded class' if b<=3 else 'exact smaller residual system'),
      'F':{str(k):str(v) for k,v in F.items()},
      'G':{str(k):str(v) for k,v in G.items()},
      'E':{str(-k):str(s.expand(v)) for k,v in E.items()},
      'eliminated_weights':elim,'remaining_weights':sorted(keep),
      'regularity':'T=w*(w-1); T|H; T^ceil(j/2)|D_j and E_j, as polynomial quotients, NOT just Laurent identities',
      'saturation':'H and R nonzero polynomials; c_d nonzero constant; all coefficient-stratum nonvanishing constraints retained',
      'decomposability':'Every coefficient bivector is parameterized by p_ab=f_a*g_b-f_b*g_a. This imposes ALL Pluecker equations identically.',
      'residual':{str(k):{'numerator':str(s.fraction(v)[0]),'denominator':str(s.fraction(v)[1])} for k,v in keep.items()},
      'outcome':('INCONSISTENT: see 01-exact-eliminations.md' if b<=3 else 'EQUIVALENCE ONLY: residual consistency not decided')}
    reports[b,d]=report
    (OUT/f'result-{b}-{d}.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
# Closed recurrences used in the proofs.
check('2,3:E2',s.sympify(reports[2,3]['E']['2'])-(s.Rational(3,2)*c3*H*D1+c2*H**2))
check('3,4:E2',s.sympify(reports[3,4]['E']['2'])-(c4*(s.Rational(4,3)*H*D1+s.Rational(2,9)*D2**2/H**2)+c3*D2+c2*H**2))
# The all-index valuation contradiction for (3,5), not a finite extrapolation.
m,u=s.symbols('m u',integer=True,nonnegative=True)
h=3*m+2;v=4*m+3
check('35-resonance',3*v-4*h-1)
L=4*v-7*h
check('35-leading-pole',L-(-5*m-2))
for name,val,gap in [
    ('D1D2^2/H^4',u+2*v-4*h,u+m),
    ('D1^2/H',2*u-h,2*u+2*m),
    ('D2^3/H^5',3*v-5*h,2*m+1),
    ('D1D2/H^2',u+v-2*h,u+3*m+1)]:
    check('35-gap:'+name,val-L-gap)
# First repeated-root resonance in the (4,5) residual.
t=s.symbols('t')
check('45-pole-polynomial',s.Rational(5,32)*t**2-s.Rational(15,128)*t+s.Rational(35,2048)-s.Rational(5,2048)*(64*t*t-48*t+7))
for sign in [-1,1]:
    root=(3+sign*s.sqrt(2))/8
    check(f'45-root:{sign}',64*root**2-48*root+7)
    assert s.simplify(8*root-1)!=0
    checks.append(f'45-nonzero-E2:{sign}')
# Universal Pluecker polynomial identity implies every four-index instance.
a=s.symbols('a0:4');bb=s.symbols('b0:4');p=lambda i,j:a[i]*bb[j]-a[j]*bb[i]
check('all-Pluecker-by-parametrization',p(0,1)*p(2,3)-p(0,2)*p(1,3)+p(0,3)*p(1,2))
summary={'arithmetic':'exact Q / symbolic characteristic zero; no modular reconnaissance',
         'assertions':len(checks),'checks':checks,
         'outputs':{'2,3':'unbounded inconsistency recurrence','3,4':'unbounded inconsistency recurrence',
                    '3,5':'unbounded inconsistency recurrence','4,5':'six-row exact residual'},
         'terminal_pair_found':False,'unrestricted_JC2_claim':False}
(OUT/'checks.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
print(json.dumps(summary,indent=2))
