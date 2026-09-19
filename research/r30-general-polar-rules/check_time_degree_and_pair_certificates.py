#!/usr/bin/env python3
"""Exact controls for the time-degree theorem and final-pair certificate consumer."""
from __future__ import annotations
from dataclasses import replace
import hashlib
import json
from pathlib import Path
import platform
import time
import sympy as sp
from keller_pair_certificates import (
    x, y, U, V, Budget, ResourceLimit, construct_generic_certificate,
    verify_generic_certificate, certify_keller_pair, certify_native_positive,
)
from time_boundary_budget import BoundaryPlace, from_projective_valuations, analyze_boundary


def must_reject(thunk, kind=ValueError):
    try:
        thunk()
    except kind:
        return
    raise AssertionError("An invalid or incomplete input was accepted")


def main():
    started = time.monotonic()
    counts = dict(polynomial_pairs=0, inverse_identities=0, non_keller_controls=0,
                  tamper_rejections=0, input_rejections=0, projective_sources=0,
                  rational_source_families=0, surjective_curve_controls=0,
                  genus_one_controls=0, grouped_budget_controls=0)
    outputs = []
    proofs = []
    cases = [("identity", x, y),
             ("triangular", x+y*y, y),
             ("composed", (x+y*y)**2+y, -x-y*y),
             ("opposite shears", x+(y+x**3)**2, y+x**3),
             ("mate gauge", x+y*y, y+(x+y*y)**3),
             ("nonunit scalar", x/2+y*y, 3*y)]
    for name, p, q in cases:
        out, cert = certify_keller_pair(p, q)
        assert out["status"] == "CERTIFIED_POLYNOMIAL_AUTOMORPHISM"
        assert out["generic_degree"] == 1
        outputs.append({"name": name, **out})
        proofs.append({"name": name, **cert.as_json_data()})
        counts["polynomial_pairs"] += 1
        counts["inverse_identities"] += out["inverse_identities_verified"]
    out, _ = certify_native_positive(x+y*y, {"status": "POLYNOMIAL_MATE", "rational_mate": y})
    assert out["generic_degree"] == 1
    # This is an adapter check, not a claim that the old native checker ran here.
    for p, q, degree in [(x*x,y,2),(x,x*y,1),(x+x*x*y,x*y+1,1),(x**3,y**2,6)]:
        cert = construct_generic_certificate(p,q)
        check = verify_generic_certificate(cert)
        assert check["generic_degree"] == degree and not check["is_keller"]
        must_reject(lambda: certify_keller_pair(p,q))
        counts["non_keller_controls"] += 1
    cert = construct_generic_certificate(x+y*y,y)
    bad_basis = (cert.basis[0]+sp.Poly(1,x,y,domain=cert.basis[0].domain),)+cert.basis[1:]
    must_reject(lambda: verify_generic_certificate(replace(cert,basis=bad_basis)))
    counts["tamper_rejections"] += 1
    zero = sp.Poly(0,x,y,domain=cert.basis[0].domain)
    bad_reps = ((zero,zero),)+cert.representations[1:]
    must_reject(lambda: verify_generic_certificate(replace(cert,representations=bad_reps)))
    counts["tamper_rejections"] += 1
    for thunk in [lambda: certify_keller_pair(x,1/y),
                  lambda: certify_keller_pair(x+sp.Float('0.5')*y,y),
                  lambda: certify_native_positive(x,{'status':'RATIONAL_ONLY','rational_mate':y}),
                  lambda: certify_native_positive(x,{'status':'POLYNOMIAL_MATE','rational_mate':1/y})]:
        must_reject(thunk)
        counts["input_rejections"] += 1
    must_reject(lambda: certify_keller_pair(x,y,budget=Budget(max_steps=0)), ResourceLimit)
    counts["input_rejections"] += 1
    # Actual parametrized coordinate and rational-only projective source families.
    for d in range(2,9):
        data = from_projective_valuations(d,[("unique end",d,(d-1)**2,1)])
        check=analyze_boundary(data,genus=0,complete=True)
        assert check["nu"]==1 and check["status"]=="DEGREE_ONE_IF_A_MATE_EXISTS"
        counts["projective_sources"] += 1
    for m in range(2,8):
        p=x+x**m*(y-x)
        r=1/((m-1)*x**(m-1))
        assert sp.cancel(sp.diff(p,x)*sp.diff(r,y)-sp.diff(p,y)*sp.diff(r,x)-1)==0
        data=from_projective_valuations(m+1,[("pole",m,m*m-1,1),("finite",1,0,1)])
        check=analyze_boundary(data,genus=0,complete=True)
        assert check["nu"]==m-1 and check["status"]=="CONDITIONAL_NO_POLYNOMIAL_MATE"
        assert not check["rational_local_degree_violations"]
        counts["projective_sources"] += 1
    # x+x^2*y^2: rational parametrization x=p-t^2,y=t/(p-t^2).
    t,p=sp.symbols('t p')
    xs,ys=p-t*t,t/(p-t*t)
    assert sp.cancel((x+x*x*y*y).subs({x:xs,y:ys},simultaneous=True)-p)==0
    eta=sp.cancel(-sp.diff(xs,t)/(2*xs**2*ys))
    assert sp.cancel(eta-1/(p-t*t))==0
    data=from_projective_valuations(4,[("two conjugate simple poles",1,2,2),("finite",2,3,1)])
    assert analyze_boundary(data,genus=0,complete=True)["status"]=="CONDITIONAL_NO_RATIONAL_TIME"
    counts["projective_sources"] += 1
    # P=y+x*(y^s-1)^m is an actual submersion for m>=2.
    for s in range(1,5):
        for m in range(2,5):
            g=y**s-1; psrc=y+x*g**m
            assert sp.rem(sp.diff(psrc,y),g,y)==1
            assert sp.gcd(g,sp.diff(g,y))==1
            data=[BoundaryPlace("g roots",-m,s),BoundaryPlace("infinity",s*m-2)]
            check=analyze_boundary(data,genus=0,complete=True)
            assert check["nu"]==s*(m-1)
            expected="CONDITIONAL_NO_POLYNOMIAL_MATE" if s==1 else "CONDITIONAL_NO_RATIONAL_TIME"
            assert check["status"]==expected
            if s==1:
                r=-1/((m-1)*(y-1)**(m-1))
                assert sp.cancel(sp.diff(psrc,x)*sp.diff(r,y)-1)==0
            counts["rational_source_families"] += 1
    # An actual genus-one rational time; equality in the strict plane bound.
    w=x*y*y-1; h=y**3*w; psrc=h*h+2*y*w; r=-(h+y**-2)/4
    assert sp.cancel(sp.diff(psrc,x)*sp.diff(r,y)-sp.diff(psrc,y)*sp.diff(r,x)-1)==0
    Z=sp.symbols('Z')
    derivative=sp.diff(-Z/(4*y*y),y)+sp.diff(-Z/(4*y*y),Z)*(2*p*y**3/Z)
    assert sp.cancel((derivative-1/(2*Z*y**3))*2*Z*y**3).subs(Z**2,1+p*y**4)==0
    data=[BoundaryPlace('y=0,+',-3),BoundaryPlace('y=0,-',-3),
          BoundaryPlace('y=infinity,+',3),BoundaryPlace('y=infinity,-',3)]
    check=analyze_boundary(data,genus=1,complete=True)
    assert check['nu']==4 and check['status']=='CONDITIONAL_NO_POLYNOMIAL_MATE'
    assert not check['rational_local_degree_violations']
    counts['genus_one_controls'] += 1
    # Surjective etale does NOT mean proper. Verify the exact critical fiber.
    z=sp.symbols('z')
    for n in range(3,10):
        fiber=z**n-n*z+n-1
        quotient,rem=sp.div(fiber,(z-1)**2,z)
        assert rem==0 and quotient.subs(z,1)==n*(n-1)//2
        assert sp.gcd(quotient,z**(n-1)-1)==1
        assert sp.gcd(quotient,sp.diff(quotient,z))==1
        data=[BoundaryPlace('infinity',-n-1)]+[
             BoundaryPlace(f'critical {j}',1,finite_value_group=f'value {j}') for j in range(n-1)]
        check=analyze_boundary(data,genus=0,complete=True)
        assert check['nu']==n and check['status']=='NO_BUDGET_OBSTRUCTION_NOT_A_MATE_CERTIFICATE'
        counts['surjective_curve_controls'] += 1
    # Synthetic grouped data: individual bounds pass; coincident value does not.
    data=[BoundaryPlace('pole',-7)]+[
          BoundaryPlace(f'end{j}',1,finite_value_group='same' if j<3 else f'v{j}') for j in range(5)]
    check=analyze_boundary(data,genus=0,complete=True)
    assert not check['strict_plane_budget_violations'] and check['grouped_plane_budget_violations']==['same']
    assert check['status']=='CONDITIONAL_NO_POLYNOMIAL_MATE'
    counts['grouped_budget_controls'] += 1
    for thunk in [lambda: analyze_boundary(data,genus=0),
                  lambda: analyze_boundary([BoundaryPlace('bad',-2)],genus=1,complete=True),
                  lambda: from_projective_valuations(4,[('incomplete',1,2,1)])]:
        must_reject(thunk)
        counts['input_rejections'] += 1
    root=Path(__file__).resolve().parent
    proof_path=root/'generic_pair_control_certificates.json'
    proof_path.write_text(json.dumps({'scope':'Exact supplied-pair controls, not JC2','certificates':proofs},indent=2)+'\n')
    names=['keller_pair_certificates.py','time_boundary_budget.py',
           'check_time_degree_and_pair_certificates.py','generic_pair_control_certificates.json']
    receipt={'status':'PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW',
             'python':platform.python_version(),'sympy':sp.__version__,
             'counts':counts,'polynomial_pair_outputs':outputs,
             'seconds':round(time.monotonic()-started,4),
             'sha256':{name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in names},
             'independent_review':'PENDING',
             'native_pencil_replay':'NOT_RUN; adapter controls used explicit supplied outputs',
             'full_repository_gate':'NOT_RUN; full checkout unavailable, github.com DNS failure',
             'scope':'Actual pair certificates plus conditional complete-boundary arithmetic; no universal source exclusion'}
    print(json.dumps(receipt,indent=2))

if __name__=='__main__':
    main()
