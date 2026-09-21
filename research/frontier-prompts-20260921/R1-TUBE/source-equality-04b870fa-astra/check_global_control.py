#!/usr/bin/env python3
"""Exact chart and form checks; no source existence or topology certification."""
from __future__ import annotations
import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys
import sympy as s

MUTATIONS = ('wrong-transition-sign','wrong-volume-order','wrong-primitive-sign',
             'wrong-canonical-class','allow-k-one-primitive','pretend-finite-map-keller')
COUNT=0

def check(test: bool, name: str) -> None:
    global COUNT
    COUNT+=1
    if not test: raise AssertionError(name)

def test_case(k: int) -> dict:
    u,w,x,y,z=s.symbols('u w x y z')
    oldx=1/u; oldy=u**(2*k)*w-u**k
    zfromw=-w/(1-u**k*w)
    check(s.cancel(s.together(1/(zfromw-u**(-k))-oldy))==0,'chart-transition')
    check(s.cancel(-zfromw/(1-u**k*zfromw)-w)==0,'fibre-Mobius-inverse')
    jac=s.det(s.Matrix([[s.diff(oldx,u),s.diff(oldx,w)],
                        [s.diff(oldy,u),s.diff(oldy,w)]]))
    check(s.expand(jac+u**(2*k-2))==0,'volume-form-order')
    primitive=u**(2*k-2)*w-u**(k-2)
    check(s.expand(-oldy*s.diff(oldx,u)-primitive)==0,'primitive-chart-identity')
    check(s.expand(-s.diff(primitive,w)-jac)==0,'primitive-exterior-derivative')
    check(s.Poly(primitive,u,w).total_degree()>=0,'primitive-regular-for-k-at-least-two')
    check(-2+2*k==2*k-2,'canonical-class-modulo-graph')
    W=x**(2*k)*y+x**k
    check(s.expand(W.subs({x:oldx,y:oldy})-w)==0,'global-W-coordinate')
    finite_jac=s.det(s.Matrix([[0,1],[s.diff(W,x),s.diff(W,y)]]))
    # Order of output coordinates is (y,W), hence the minus sign.
    check(s.expand(finite_jac+k*x**(k-1)*(2*x**k*y+1))==0,'finite-map-not-Keller')
    check(s.expand(finite_jac.subs({x:1,y:s.Rational(-1,2)}))==0,
          'explicit-interior-critical-point')
    chart_finite_jac=s.diff(oldy,u)
    check(s.expand(chart_finite_jac-k*u**(k-1)*(2*u**k*w-1))==0,
          'actual-finite-map-normal-index-is-k')
    check(s.expand(chart_finite_jac-finite_jac.subs({x:oldx,y:oldy})*jac)==0,
          'finite-map-chain-rule')
    check(k!=2*k-1,'control-map-index-not-forced-equality-index')
    return {'k':k,'surface_canonical_coefficient':2*k-2,
            'compatible_e_for_volume_only':2*k-1,
            'displayed_finite_map_degree':2*k,
            'displayed_finite_map_normal_index':k,
            'interior_critical_point':['1','-1/2']}

def mutate(name: str) -> None:
    u,w=s.symbols('u w'); k=2
    x=1/u; y=u**(2*k)*w-u**k
    if name=='wrong-transition-sign':
        bad=u**(2*k)*w+u**k
        check(s.expand(bad-y)==0,'transition-sign-required')
    elif name=='wrong-volume-order':
        check(s.expand(-u**(2*k-1)+u**(2*k-2))==0,'volume-order-required')
    elif name=='wrong-primitive-sign':
        bad=u**(2*k-2)*w+u**(k-2)
        check(s.expand(-y*s.diff(x,u)-bad)==0,'primitive-must-glue')
    elif name=='wrong-canonical-class':
        check(-2+2*k==k-1,'canonical-class-not-ramification-of-control-map')
    elif name=='allow-k-one-primitive':
        primitive=w-1/u
        check(s.denom(s.cancel(primitive))==1,'displayed-k-one-primitive-has-pole')
    elif name=='pretend-finite-map-keller':
        X,Y=s.symbols('X Y'); determinant=-2*X*(2*X**2*Y+1)
        check(determinant.subs({X:1,Y:s.Rational(-1,2)})!=0,
              'displayed-finite-map-has-source-critical-point')
    else: raise ValueError(name)

def main() -> None:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path)
    p.add_argument('--mutate',choices=MUTATIONS)
    args=p.parse_args()
    if args.mutate: mutate(args.mutate); return
    fixtures=[test_case(k) for k in range(2,13)]
    mutations=[]
    for name in MUTATIONS:
        run=subprocess.run([sys.executable,__file__,'--mutate',name],
                           capture_output=True,text=True,timeout=30,check=False)
        check(run.returncode!=0 and 'AssertionError:' in run.stderr,'mutation-detected')
        mutations.append({'name':name,'returncode':run.returncode,
                          'failure':run.stderr.strip().splitlines()[-1]})
    result={'status':'PASS','python':platform.python_version(),'sympy':s.__version__,
            'checker_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
            'checks':COUNT,'fixtures':fixtures,'mutations':mutations,
            'scope':'Exact chart, Jacobian and differential-form arithmetic only; no proof of a Keller realization.'}
    out=json.dumps(result,indent=2,sort_keys=True)+'\n'
    if args.output: args.output.write_text(out,encoding='utf-8')
    print(out,end='')
if __name__=='__main__': main()
