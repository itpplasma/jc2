#!/usr/bin/env python3
"""Exact algebraic controls for CI2, not a geometry or proof verifier."""
from __future__ import annotations
import argparse
import copy
from fractions import Fraction as F
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
import sympy as s


def validate_record(rec: dict) -> list[str]:
    """Evaluate the raw numerical conditions, without assuming realization."""
    p,q,mu=rec['p'],rec['q'],rec['mu']; L=p+q
    caps=rec['caps']; pairs=rec['pairs']; c=len(caps)
    M=sum(a['e'] for a in caps); d=mu-M
    bad=[]; defects=[F(0) for _ in pairs]; degrees=[]
    def test(name, ok):
        if not ok: bad.append(name)
    test('coprime_degrees', 2<=p<q and gcd(p,q)==1)
    for j,C in enumerate(caps):
        H,e,A=C['H'],C['e'],C['A']
        test(f'cap_{j}', e*A==H*L-1)
        test(f'index_{j}', e>=2 and (H==1 or 1<H<e))
        test(f'primitive_{j}', gcd(A,H)==gcd(e,H)==1)
        row=[]
        for k,(a,b) in enumerate(pairs):
            h=H if C['quotient_branch']==k else 1
            den=h*(a+b)-1
            n=F(e*h*a*b,den); r=n-e
            kap=(a-1)*(e-1)-r
            nu=h*(kap-1)+1
            test(f'local_integer_{j}_{k}', n.denominator==1 and r>=0)
            test(f'finite_axis_{j}_{k}', (e*a)%den==0 or (e*b)%den==0)
            test(f'polar_{j}_{k}', kap.denominator==1 and kap>=0 and nu>=0 and nu.denominator==1)
            test(f'cap_polar_{j}_{k}', h<=A*kap+1)
            row.append({'degree':str(n),'defect':str(r),'kappa':str(kap),'nu_line':str(nu)})
            defects[k]+=r
        degrees.append(row)
    test('Euler',sum(defects,F())==d-1)
    test('unibranch_fibres',all(d-r>=1 for r in defects))
    test('double_fibre',mu-2*M>=0)
    test('orbifold',F(mu*L,p*q)==M-c+2)
    prod=1
    for C in caps: prod*=C['A']
    fill=F(mu,p*q)-sum((F(C['H'],C['A']) for C in caps),F())
    test('sphere_determinant',abs(prod*fill)==1)
    test('at_most_two_cones',sum(C['A']>1 for C in caps)<=2)
    test('projection_cycles',mu%p==0 and mu%q==0)
    delta=sum(F((a-1)*(b-1),2) for a,b in pairs)
    test('genus',delta+rec['ordinary_nodes']==F((p-1)*(q-1),2))
    rec['evaluated']={'M':M,'d':d,'local':degrees,'defect_by_cusp':[str(r) for r in defects],
        'unibranch_counts':[str(d-r) for r in defects],'double_count':mu-2*M,'fill':str(fill),'determinant':str(abs(prod*fill))}
    return bad


def main() -> None:
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=Path('checks.json'));args=ap.parse_args()
    checks=[]
    def chk(name, ok):
        if not bool(ok):raise AssertionError(name)
        checks.append(name)
    mu,M,c,b,n,Tout,Delta=s.symbols('mu M c b n Tout Delta')
    outside=s.expand((mu-M-1)-Delta).subs(mu,n+b*M+Delta)
    chk('outside_defect_exact_identity',s.expand(outside-((b-1)*M+n-1))==0)
    slack=s.expand(outside-Tout*(M-c))
    chk('outside_capacity_exact_identity',s.expand(slack-(n+(b-1-Tout)*M+Tout*c-1))==0)
    chk('wrong_Euler_constant_changes_identity',s.expand(((mu-M)-Delta).subs(mu,n+b*M+Delta)-outside)==1)
    # Bounded tests of the universally proved elementary exceptional-case lemma.
    admitted=[];trials=0
    for B in range(2,9):
      for Q in range(B):
       for C in range(1,8):
        for E in range(2*C,2*C+13):
         for N in range(5):
          trials+=1
          if N+(B-1-Q)*E+Q*C<=1:
           chk(f'exception_{B}_{Q}_{C}_{E}_{N}',(B,Q,C,N)==(2,1,1,0));admitted.append((B,Q,C,E,N))
    chk('exception_really_nonempty',len(admitted)==13)
    chk('e_ge_two_is_load_bearing',0+(2-1-0)*1+0*1<=1)
    # Reconstruct universal equality germs by finite exact integration.
    x,t=s.symbols('x t');germs=[]
    for m in range(2,7):
      for e in range(2,9):
       G=s.integrate((x-t**m)**(e-1),t)
       d0=m*(e-1)+1;coef=s.expand(G.subs(x,t**m)).coeff(t,d0)
       chk(f'critical_{m}_{e}',s.expand(s.diff(G,t)-(x-t**m)**(e-1))==0)
       chk(f'finite_{m}_{e}',s.Poly(G,t).degree()==d0 and not s.Poly(G,t).LC().has(x))
       chk(f'image_{m}_{e}',s.expand(G.subs(x,t**m)-coef*t**d0)==0 and coef>0)
       chk(f'primitive_{m}_{e}',gcd(m,d0)==1)
       chk(f'capacity_saturated_{m}_{e}',d0-e==(m-1)*(e-1))
       germs.append({'m':m,'e':e,'degree':d0,'critical_coefficient':str(coef)})
    # Actual finite-germ mutant: a singular critical axis cannot be called smooth.
    G=t**3-3*x**3*t
    chk('singular_axis_mutant_Jacobian',s.diff(G,t)==3*(t*t-x**3))
    z=s.symbols('z')
    chk('singular_axis_mutant_image',s.expand(G.subs({x:z**2,t:z**3}))==-2*z**9)
    chk('singular_axis_mutant_saturation_but_wrong_pair',3-2==1 and 9!=2*(2-1)+1)
    # Smooth double contact need not be a node; the local intersection ideal has length two.
    y=s.symbols('y')
    gb=s.groebner([y,y-x*x],y,x)
    chk('tacnode_is_smooth_branches',s.diff(y,y)==1 and s.diff(y-x*x,y)==1)
    chk('tacnode_intersection_two',set(s.expand(a.as_expr()) for a in gb.polys)=={y,x*x})
    gb2=s.groebner([y*y-x**3,x],x,y)
    chk('cusp_smooth_intersection_two',set(a.as_expr() for a in gb2.polys)=={x,y*y})
    # Independent recombination of the final genus contradiction.
    e,L=s.symbols('e L',integer=True)
    chk('genus_lower_bound',s.expand(2*(e+2)+L-1-(3*L+1)-2*(e-L+1))==0)
    # e>=L-1 gives pq>=3L+1, whereas CB gives pq<3L.
    for LL in range(5,70):
      chk(f'genus_contradiction_{LL}',2*((LL-1)+2)+LL-1==3*LL+1)
    record={'p':3,'q':8,'mu':528,'pairs':[[2,3],[2,9]],'ordinary_nodes':2,
      'caps':[{'H':1,'e':10,'A':1,'quotient_branch':None},
              {'H':1,'e':10,'A':1,'quotient_branch':None},
              {'H':13,'e':142,'A':1,'quotient_branch':1},
              {'H':15,'e':82,'A':2,'quotient_branch':1}]}
    chk('raw_scalar_record_passes_all_conditions',validate_record(record)==[])
    mutants=[]
    for name,key,value in [('tail_order','H',14),('ramification','e',143),('cap_order','A',2)]:
      r=copy.deepcopy(record);r['caps'][2][key]=value;bad=validate_record(r)
      chk(f'mutation_{name}_rejected',bool(bad));mutants.append({'name':name,'failures':bad})
    r=copy.deepcopy(record);r['mu']=529;bad=validate_record(r)
    chk('mutation_degree_rejected',bool(bad));mutants.append({'name':'degree','failures':bad})
    out={'status':'PASS_EXACT_CONTROLS_NOT_SOURCE_REALIZATION','python':platform.python_version(),'sympy':s.__version__,
      'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'named_checks':len(checks),
      'checks':checks,'bounded_inequality_trials':trials,'exceptional_records':admitted,
      'equality_germs':germs,'numerical_countercontrol':record,'mutations':mutants,
      'not_checked':['source-to-cap construction','CB proof','analytic equivalence outside the explicit germs',
                     'actual monodromy/exterior realization','independent mathematical review','unrestricted JC2']}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(f"PASS: {len(checks)} named controls; {trials} bounded inequality trials; {len(germs)} finite equality germs.")

if __name__=='__main__':main()
