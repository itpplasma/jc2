#!/usr/bin/env python3
"""Exact bounded tests of a stated conditional theorem; not verification of JC2."""
from __future__ import annotations
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import hashlib
import json
import random
import sys
from balance_core import (Cap, analyze_cover, checked_perm, classified_shape,
                          determinant_bareiss, filling_matrix, filling_summary,
                          shape_equation)


def gaussian_det(rows):
    a = [[Fraction(x) for x in r] for r in rows]
    n, out = len(a), Fraction(1)
    for k in range(n):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None: return Fraction(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]; out = -out
        v = a[k][k]; out *= v
        for j in range(k, n): a[k][j] /= v
        for i in range(k + 1, n):
            v = a[i][k]
            for j in range(k, n): a[i][j] -= v * a[k][j]
    return out


def run():
    counts = {}
    rng = random.Random(20260921)
    x = (1,2,0,4,5,3,7,8,6,9)
    y = (1,0,4,9,3,8,5,6,7,2)
    ten = analyze_cover(3,4,1,-1,x,y,{0:Cap(6,1,1)})
    assert ten["degree"] == 10 and ten["retained"] == 4
    assert ten["genus"] == 0 and ten["topological_sphere"]
    assert sorted(ten["cone_orders"]) == [2,3]
    assert ten["E"] == -Fraction(1,6) and ten["signed_D"] == -1
    assert ten["relative_E"] == Fraction(5,6)
    assert ten["orbifold_chi"] == Fraction(5,6) and ten["balance_rhs"] == 2
    identity = analyze_cover(3,4,1,-1,(0,),(0,),{})
    assert identity["topological_sphere"] and identity["degree"] == 1
    thirteen = analyze_cover(3,4,1,-1,
        (1,2,0,4,5,3,7,8,6,10,11,9,12),
        (2,6,3,12,4,1,11,10,7,8,9,5,0),
        {1:Cap(5,4,3),2:Cap(3,2,1),6:Cap(2,3,1)})
    assert not thirteen["topological_sphere"]
    assert len(thirteen["cone_orders"]) == 5
    six = analyze_cover(2,3,1,-1,
        (1,0,3,2,5,4), (1,2,0,4,5,3), {1:Cap(4,6,5)})
    assert six["degree"]==6 and six["retained"]==2
    assert six["genus"]==0 and six["topological_sphere"]
    assert six["cone_orders"]==(6,) and six["signed_D"]==1
    assert six["E"]==Fraction(1,6)
    counts["displayed_connected_exterior_covers"] = 4

    perfect = filling_summary(0,[(2,-1),(3,1)],[(5,1)])
    assert perfect["signed_D"] == 1 and not perfect["topological_sphere"]
    assert perfect["cone_orders"] == (2,3,5)

    for _ in range(600):
        pairs = []
        for _ in range(rng.randint(2,8)):
            a = rng.randint(1,12)
            b = rng.randint(-15,15)
            while gcd(a,b) != 1: b = rng.randint(-15,15)
            pairs.append((a,b))
        split = rng.randrange(len(pairs))
        cones, slopes = pairs[:split], pairs[split:]
        g = rng.randrange(3)
        base = filling_summary(g,cones,slopes)
        mat = filling_matrix(cones,slopes)
        assert determinant_bareiss(mat) == gaussian_det(mat)
        shifts = [rng.randint(-4,4) for _ in pairs[:-1]]
        shifts.append(-sum(shifts))
        shifted = [(a,b-a*v) for (a,b),v in zip(pairs,shifts)]
        after = filling_summary(g,shifted[:split],shifted[split:])
        assert (base["E"],base["signed_D"],base["topological_sphere"]) == (
            after["E"],after["signed_D"],after["topological_sphere"])
    counts["integer_determinant_and_section_checks"] = 600

    coprime_pairs = [(p,q) for p in range(2,10) for q in range(p+1,18) if gcd(p,q)==1]
    for _ in range(3000):
        p,q = rng.choice(coprime_pairs); L=p+q
        caps=[]
        for _ in range(rng.randint(1,5)):
            a = rng.randint(1,15)
            while gcd(a,L) != 1: a=rng.randint(1,15)
            alpha = (pow(L,-1,a) if a>1 else 1) + a*rng.randint(0,4)
            if alpha < 1: alpha += a
            cap=Cap((L*alpha-1)//a,a,alpha);cap.validate(L);caps.append(cap)
        d=rng.randrange(20);mu=d+sum(c.normal_degree for c in caps)
        E=Fraction(mu,p*q)-sum((Fraction(c.alpha,c.order) for c in caps),Fraction(0))
        chi=mu*(Fraction(1,p)+Fraction(1,q)-1)+d+sum((Fraction(1,c.order) for c in caps),Fraction(0))
        rhs=2*sum((Fraction(1,c.order) for c in caps),Fraction(0))
        assert chi-L*E==rhs
    counts["synthetic_balance_identities"] = 3000

    for _ in range(3000):
        p,q=rng.choice(coprime_pairs);L=p+q
        components=rng.randint(1,9)
        caps=[]
        for _ in range(rng.randint(1,5)):
            a=rng.randint(1,15)
            while gcd(a,L)!=1:a=rng.randint(1,15)
            alpha=(pow(L,-1,a) if a>1 else 1)+a*rng.randint(0,5)
            if alpha<1:alpha+=a
            cap=Cap((L*alpha-1)//a,a,alpha);cap.validate(L);caps.append(cap)
        total_missing=sum(c.normal_degree for c in caps)
        mu=(total_missing+components-1)//components+rng.randint(0,20)
        d=components*mu-total_missing
        assert d>=0
        E=Fraction(mu,p*q)-sum((Fraction(c.alpha,c.order) for c in caps),Fraction(0))
        orb=mu*(Fraction(1,p)+Fraction(1,q)-components)+d+sum((Fraction(1,c.order) for c in caps),Fraction(0))
        assert orb-L*E==2*sum((Fraction(1,c.order) for c in caps),Fraction(0))
    counts["synthetic_regular_link_balances"] = 3000

    tails=0
    for length in range(1,7):
        for weights in product(range(2,6),repeat=length):
            alpha,beta=1,0
            for weight in reversed(weights):alpha,beta=weight*alpha-beta,alpha
            assert 0<beta<alpha and beta>=length
            for L in range(5,13):
                if gcd(alpha,L)!=1:continue
                for e in range(1,40):
                    if (beta*e+1)%alpha:continue
                    if (alpha*L-1)%e:continue
                    a=(alpha*L-1)//e
                    assert (beta-a)%alpha==0
                    assert length<=beta<=a
                    tails+=1
    counts["compatible_tail_length_instances"] = tails

    comparisons=0; accepted=0
    for p in range(2,7):
      for q in range(p+1,11):
        if gcd(p,q)!=1: continue
        L=p+q
        inherited=[a for a in range(2,q+1) if p%a==0 or q%a==0]
        new=list(range(2,L+q+3))
        kinds=[(2,0,[(a,b) for a in inherited for b in inherited],0,0),
               (1,0,[(1,b) for b in inherited],0,0),
               (1,1,[(a,b) for a in new for b in inherited],1,0),
               (0,0,[(1,1)],0,0),
               (0,1,[(a,1) for a in new],1,0),
               (0,2,[(a,b) for a in new for b in new],1,1)]
        for s,j,ab,da,db in kinds:
          for A,B in ab:
            if gcd(A,B)!=1: continue
            for k in range(L+3):
              for sign in (-1,1):
                direct=shape_equation(L,A,B,k,da,db,sign)
                table=classified_shape(L,s,j,A,B,k,sign)
                assert direct==table,(p,q,s,j,A,B,k,sign,direct,table)
                comparisons+=1
                if direct:
                    accepted+=1
                    assert A<=L+q and B<=L+q and k<=(L+2)//2
                    assert k+j <= (L+2)//2
                    if sign==1:
                        assert k==0 and j==1 and s<=1
                        assert A==(L+1 if s==0 else L+B)
    counts["master_equation_vs_closed_table"] = comparisons
    counts["accepted_bounded_shape_records"] = accepted

    full_checks=0
    for p in range(2,18):
      for q in range(p+1,24):
        if gcd(p,q)!=1:continue
        for k in range(1,2*(p+q)+1):
          for sign in (-1,1):
            assert not shape_equation(p+q,p,q,k,0,0,sign)
            full_checks+=1
    counts["full_inherited_cone_negative_controls"] = full_checks

    for t in range(1,101):
        mu,e,d=12*t-2,7*t-1,5*t-1
        assert mu==e+d
        cap=Cap(e,1,t);cap.validate(7)
        assert Fraction(mu,12)-t == -Fraction(1,6)
        assert ((mu-1)//3+1)+((mu-2)//4+1)+(d+1) == mu+2
    counts["unbounded_family_formula_samples_not_cover_constructions"] = 100

    rejected=0
    def bad(call):
        nonlocal rejected
        try: call()
        except (ValueError,ArithmeticError): rejected+=1;return
        raise AssertionError("invalid input accepted")
    bad(lambda:checked_perm([0,0]))
    bad(lambda:checked_perm([False,1]))
    bad(lambda:analyze_cover(3,4,-1,1,x,y,{0:Cap(6,1,1)}))
    bad(lambda:analyze_cover(3,4,1,-1,x,y,{}))
    bad(lambda:analyze_cover(3,4,1,-1,x,y,{0:Cap(5,1,1)}))
    bad(lambda:analyze_cover(3,4,1,-1,x,y,{0:Cap(6,2,1)}))
    bad(lambda:analyze_cover(3,4,1,-1,x,y,{99:Cap(6,1,1)}))
    bad(lambda:analyze_cover(3,4,1,-1,(0,1),(0,1),{}))
    bad(lambda:Cap(6,0,1).validate(7))
    bad(lambda:filling_matrix([(3,0)],[(1,0)]))
    bad(lambda:determinant_bareiss([[1,2]]))
    truncated=Fraction(1,3)-Fraction(1,2)-1
    assert truncated != ten["E"]
    assert ten["orbifold_chi"]-7*ten["E"] != 1
    counts["invalid_inputs_rejected"] = rejected
    counts["formula_mutations_detected"] = 2

    files = {}
    for name in ("balance_core.py","check_global_balance.py"):
        files[name]=hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
    return {"status":"PASS_SCOPED_EXACT_CHECKS", "python":sys.version.split()[0],
            "counts":counts, "degree_ten":ten, "degree_one":identity,
            "degree_thirteen":thirteen,"degree_six_positive":six, "three_cone_homology_sphere_control":perfect,
            "source_theorem_proved_by_code":False,"JC2_proved":False,
            "independent_mathematical_review":"NOT_RUN", "sha256":files}


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True,default=str))
