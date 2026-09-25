"""Bounded exact arithmetic and independent substitution checks for the figures."""
from pathlib import Path
from fractions import Fraction
from functools import lru_cache
import json
import sympy as S

OUT=Path(__file__).resolve().parent

@lru_cache(None)
def partitions(n, cap=None):
    if n==0:
        return ((),)
    cap=min(n, n if cap is None else cap)
    return tuple((v,)+p for v in range(cap,0,-1)
                 for p in partitions(n-v,v))

def main():
    z,t,x,y=S.symbols('z t x y')
    H=y*y-x*(x-S.Rational(3,4))**2
    phi=S.expand(H.subs({x:z*z,y:z**3+z}))
    phi0=S.Rational(7,16)*z*z*(8*z*z+1)
    assert S.expand(phi-phi0)==0
    phi1=phi0+S.Rational(1,16)
    assert S.degree(S.gcd(phi0,phi1),z)==0
    assert S.degree(S.Poly(phi0,z).sqf_part(),z)==3
    assert S.degree(S.Poly(phi1,z).sqf_part(),z)==4
    roots=[dict(id='Z0: double',m=2,group=0),
           dict(id='Z0: simple a',m=1,group=0),
           dict(id='Z0: simple b',m=1,group=0)]
    roots += [dict(id=f'Z1: simple {k}',m=1,group=1) for k in range(1,5)]
    m9=[]
    for delta in range(3,19):
        residual=partitions(delta-3)
        for p in residual:
            assert 3+sum(p)==delta
        m9.append(dict(delta=delta,mod3=delta%3,remaining=delta-3,
            marked_partitions=[(3,)+p for p in residual],
            contact_totals=[r['m']*delta for r in roots],
            retained_genus_floor=[max(0,r-delta+1) for r in range(1,8)]))
    # An independent recurrence checks the bounded partition counts.
    dp=[0]*16; dp[0]=1
    for part in range(1,16):
        for n in range(part,16): dp[n]+=dp[n-part]
    assert [len(v['marked_partitions']) for v in m9]==dp
    m7=[]
    for m in range(1,13):
        for s in range(1,7):
            for iota in range(m*s//3+1):
                tau=m*s-3*iota
                different=m*(s-1)
                defect=m-3*iota
                assert tau==different+defect and tau>=0
                m7.append(dict(m=m,s=s,iota=iota,tau=tau,
                               different=different,defect=defect))
    g0=y*y-x**3
    g1=g0+S.Rational(3,4)*x+S.Rational(1,4)
    h0=S.expand(g0.subs({x:z*z,y:z**3+z}))
    h1=S.expand(g1.subs({x:z*z,y:z**3+z}))
    assert h0==2*z**4+z*z
    assert h1==2*z**4+S.Rational(7,4)*z*z+S.Rational(1,4)
    control=[]
    for k in range(1,25):
        delta=t**(2*k)+S.Rational(1,3)
        p0,p1=[S.Poly(h.subs(z,t**k),t) for h in [h0,h1]]
        assert p0.degree()==p1.degree()==4*k
        assert S.degree(S.gcd(p0,delta),t)==0
        assert S.degree(S.gcd(p1,delta),t)==0
        assert S.degree(S.gcd(p1,p1.diff()),t)==0
        assert S.degree(S.gcd(p0,p0.diff()),t)==2*k-1
        control.append(dict(k=k,zero_total=4*k,curve_rh=2*k-2,
            h0_weighted_different=2*(k-1),h0_unmarked_defect=2*k+2,
            h1_weighted_different=0,h1_unmarked_defect=4*k,pole_order=4*k))
    g=y*y-x*(x+1)**2
    tangency=S.expand(g.subs({x:z*z,y:z**3-z}))
    node=S.expand(g.subs({x:z*z-1,y:z**3-z/2}))
    level=S.expand(g.subs({x:z*z-S.Rational(4,3),y:z*(z*z-1)}))
    assert tangency==-4*z**4 and node==z*z/4 and level==S.Rational(4,27)
    strata=[dict(name='smooth',branches=1,units_per_lift=3,marked=6,missing=1,mu_floor=7),
            dict(name='node',branches=2,units_per_lift=3,marked=12,missing=1,mu_floor=13),
            dict(name='cusp',branches=1,units_per_lift=4,marked=8,missing=1,mu_floor=9)]
    smooth=[]
    for m in range(1,19):
        rows=[]
        for part in partitions(3):
            if all((m*e)%3==0 for e in part):
                ell=[m*e//3 for e in part]
                assert sum(ell)==m
                rows.append(dict(e=part,ell=ell))
        smooth.append(dict(m=m,partitions=rows))
    payload=dict(scope='Finite exact arithmetic; no actual-source realization or finite reduction.',
        ranges=dict(delta=[3,18],r=[1,7],m=[1,12],s=[1,6],k=[1,24],contact_m=[1,18]),
        m9_roots=roots,m9=m9,m7=m7,m7_control=control,d0_strata=strata,
        smooth_partitions=smooth,
        d0_controls=[dict(name='smooth tangency',finite=4,infinity=5),
                     dict(name='node contact',finite=2,infinity=7),
                     dict(name='critical level',finite=0,infinity=9)])
    (OUT/'data/ledgers.json').write_text(json.dumps(payload,indent=2)+'\n')
    checks=dict(result='PASS',finite=True,
        checks=['m9 polynomial substitutions and seven distinct roots',
                'marked partitions checked against independent coin-change recurrence',
                'm7 local signed identity on declared finite grid',
                'm7 control substitution, degree, gcd with source-line equation, root multiplicities for k=1..24',
                'd0 three exact target-curve substitutions',
                'smooth contact integer partitions for m=1..18'],
        sympy_version=S.__version__)
    (OUT/'data/checks.json').write_text(json.dumps(checks,indent=2)+'\n')
    print('PASS: exact substitutions and bounded arithmetic; no source profile classified.')

if __name__=='__main__':
    main()
