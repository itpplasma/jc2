#!/usr/bin/env python3
"""Finite checks of the explicit all-k exterior control, not a Keller proof."""
from __future__ import annotations
import hashlib
import json
from math import gcd
from pathlib import Path
import sys
from exterior37 import permutations_for, report, cycles
from check_retention_atoms import centralizer, compose, inverse, retention_atoms


def run():
    reports=[]
    for k in range(26):
        row=report(k)
        assert row['atom_size']==1
        assert row['half_degree_passes']==(k>=3)
        assert row['two_branch_capacity']==k-3
        reports.append(row)
    large=[]
    for s in (0,1,2):
        k=5+861*s
        row=report(k,check_atoms=False)
        e=9+10*k;mu=row['mu'];d=row['retained']
        assert 10*mu-21*e==861
        assert 11*mu-21*d==84
        assert gcd(mu,e)==gcd(e,9)==1
        assert gcd(mu,d) in (1,2,4)
        assert e>4
        row['rigorous_arithmetic_subfamily']=True
        if s==0:
            x,y=permutations_for(k)
            assert len(centralizer((x,y)))==1
            row['centralizer_direct_order']=1
        large.append(row)
    # Degree-210 primitive/prime-cycle certificate premises; Jordan is mathematical input.
    x,y=permutations_for(5);m=inverse(compose(x,y))
    p9=tuple(range(210))
    for _ in range(9):p9=compose(m,p9)
    assert sorted(map(len,cycles(p9)))==[1]*151+[59]
    assert (210-len(cycles(x)))%2==(210-len(cycles(y)))%2==0
    large_blocks=[a for a in range(2,210) if 210%a==0 and a>=59]
    assert large_blocks==[70,105]
    assert sum(m[i]==i for i in range(210))==106
    identities=0
    for s in range(10001):
        k=5+861*s;mu=105+21*k;d=51+11*k;e=9+10*k
        assert gcd(mu,e)==gcd(e,9)==1
        assert gcd(mu,d) in (1,2,4)
        assert 2*(54+10*k)<=mu
        identities+=1
    rejected=0
    for value in (-1,True,1.5,'2'):
        try:permutations_for(value)
        except ValueError:rejected+=1
        else:raise AssertionError('invalid graft parameter accepted')
    for k in range(26):
        mu=105+21*k
        # Whole integral Seifert abelian presentation: all orders are one.
        rel=(35+7*k)-2*(15+3*k)
        alpha_total=5+(k+1)
        assert rel-alpha_total==-1
        assert rel+alpha_total!=1 and rel+alpha_total!=-1
        # A node and one unibranch defect give only a NUMERICAL Euler ledger.
        if k>=3:
            M=54+10*k;d=51+11*k
            n_node=k-3;delta_cusp=d-1
            assert mu==n_node+2*M
            assert mu==1+delta_cusp+M
            assert mu-M-delta_cusp==1
    return {'status':'PASS_SCOPED_EXPLICIT_EXTERIOR_CHECKS',
            'python':sys.version.split()[0],
            'constructed_small_covers':len(reports),
            'large_subfamily_covers':large,
            'small_cover_reports':reports,
            'subfamily_arithmetic_instances':identities,
            'invalid_parameters_rejected':rejected,
            'wrong_filling_sign_rejected':True,
            'degree210_Jordan_premises_checked':True,
            'An_identification_by_group_order_computation':False,
            'global_plane_complement_cover_constructed':False,
            'actual_source_T1_T2_verified':False,
            'actual_source_cap_realization_verified':False,
            'independent_mathematical_review':'NOT_RUN',
            'JC2_counterexample':False,
            'sha256':{name:hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                      for name in ('exterior37.py','check_exterior37.py','check_retention_atoms.py')}}

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
