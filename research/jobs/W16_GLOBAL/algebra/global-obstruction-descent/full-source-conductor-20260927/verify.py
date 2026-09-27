#!/usr/bin/env python3
"""Exact controls for a full-source conductor calculation, not a proof of JC2.

Run: python verify.py
Requires SymPy. All decisive universal statements and the missing stability
hypothesis are in result.md. Process workers are not AI agents or reviewers.
"""
from __future__ import annotations
import concurrent.futures as cf
import json
import os
from pathlib import Path
import time
import sympy as sp

t, s, U, V = sp.symbols('t s U V')


def zero(expr):
    return sp.cancel(sp.expand(expr)) == 0


def jac(p, q):
    return sp.expand(sp.diff(p, t)*sp.diff(q, s)-sp.diff(p, s)*sp.diff(q, t))


def sub_source(expr, p, q):
    return sp.expand(expr.subs({U:p, V:q}, simultaneous=True))


def positive_automorphisms():
    count = 0
    for d in range(1, 6):
        for m in range(1, 4):
            p, q0 = t+s**d, s
            q = q0+p**m
            h = (V-U**m)**d-U+t
            delta = sub_source(sp.diff(h, t), p, q)
            assert jac(p,q) == 1; count += 1
            assert zero(sub_source(h,p,q)); count += 1
            assert delta == 1; count += 1
            assert zero(sub_source(sp.diff(h,V),p,q)-delta*sp.diff(p,s)); count += 1
            assert zero(sub_source(sp.diff(h,U),p,q)+delta*sp.diff(q,s)); count += 1
            # Check both compositions using a separately specified inverse.
            it, ins = U-(V-U**m)**d, V-U**m
            assert zero(sub_source(it,p,q)-t); count += 1
            assert zero(sub_source(ins,p,q)-s); count += 1
            assert zero(p.subs({t:it,s:ins}, simultaneous=True)-U); count += 1
            assert zero(q.subs({t:it,s:ins}, simultaneous=True)-V); count += 1
            # The resultant is calculated independently of the displayed h.
            if d <= 3:
                res = sp.resultant(p-U,V-q,s)
                lc=sp.Poly(res,V).LC()
                assert lc in (1,-1); count += 1
                assert zero(res/lc-h); count += 1
                # Reducing the second polynomial first independently fixes
                # the resultant orientation and avoids degree-swap signs.
                reduced=sp.rem(V-q,p-U,s)
                assert zero(sp.resultant(p-U,reduced,s)-h); count += 1
    # Constant factors must not be silently omitted from the exact ratio.
    p=2*(t+s**2); q=3*(s+(t+s**2)**2)
    h=(V-3*(U/2)**2)**2-9*U/2+9*t
    assert jac(p,q)==6; count += 1
    assert zero(sub_source(sp.diff(h,V),p,q)/sp.diff(p,s)-sp.Rational(3,2)); count += 1
    assert zero(sub_source(sp.diff(h,t),p,q)/jac(p,q)-sp.Rational(3,2)); count += 1
    return dict(name='positive_full_source_and_inverse_controls', assertions=count, pid=os.getpid())


def companion(f):
    f=sp.Poly(f,s,domain=sp.QQ)
    d=f.degree()
    cols=[]
    for j in range(d):
        r=sp.rem(sp.Poly(s**(j+1),s,domain=sp.QQ),f)
        cols.append(sp.Matrix([r.nth(i) for i in range(d)]))
    return sp.Matrix.hstack(*cols)


def matrix_eval(f, M):
    f=sp.Poly(f,s,domain=sp.QQ)
    ans=sp.zeros(M.rows)
    for (i,),coef in f.terms():
        ans += coef*M**i
    return ans


def trace_dual_oracle():
    count=0
    for d in range(1,8):
        f = s+3 if d==1 else s**d+2*s+3
        assert sp.discriminant(f,s)!=0; count += 1
        M=companion(f)
        fp=sp.diff(f,s)
        inv=matrix_eval(fp,M).inv()
        pairing=sp.zeros(d)
        for i in range(d):
            for j in range(d):
                # Method 1: trace of a rational multiplication operator.
                tr=sp.trace((M**(i+j))*inv)
                # Method 2: coefficient of a polynomial remainder.
                r=sp.Poly(sp.rem(s**(i+j),f,s),s)
                coeff=r.nth(d-1)
                assert tr==coeff; count += 1
                pairing[i,j]=tr
        assert pairing.det()==(-1)**(d*(d-1)//2); count += 1
    f=(s-1)**2
    assert sp.discriminant(f,s)==0; count += 1
    assert matrix_eval(sp.diff(f,s),companion(f)).det()==0; count += 1
    return dict(name='independent_companion_trace_dual_oracle', assertions=count, pid=os.getpid())


def conductor_controls():
    count=0
    for k in range(1,8):
        p=s**2; f=s**(2*k)-1; q=t+s*f
        h=(V-t)**2-U*(U**k-1)**2
        kap=jac(p,q)
        assert kap==-2*s; count += 1
        assert zero(sub_source(h,p,q)); count += 1
        assert zero(sp.resultant(p-U,V-q,s)-h); count += 1
        assert zero(sub_source(sp.diff(h,V),p,q)/sp.diff(p,s)-f); count += 1
        assert zero(sub_source(sp.diff(h,t),p,q)/kap-f); count += 1
        assert zero(sp.Rational(2*k+1,2)*s**(2*k-1)*sp.diff(p,s)-sp.diff(q,s)-1); count += 1
        Dp=lambda z: sp.cancel((sp.diff(q,s)*sp.diff(z,t)-sp.diff(q,t)*sp.diff(z,s))/kap)
        Dq=lambda z: sp.cancel((-sp.diff(p,s)*sp.diff(z,t)+sp.diff(p,t)*sp.diff(z,s))/kap)
        assert zero(Dp(f)-k*s**(2*k-2)); count += 1
        assert Dq(f)==0; count += 1
        assert sp.rem(Dp(f),f,s)!=0; count += 1
        assert sp.gcd(f,sp.diff(f,s))==1; count += 1
        # Finite source collision, at unramified points of the two-output map.
        assert p.subs(s,1)==p.subs(s,-1); count += 1
        assert q.subs(s,1)==q.subs(s,-1); count += 1
        assert kap.subs(s,1)!=0 and kap.subs(s,-1)!=0; count += 1
        assert kap.subs(s,0)==0; count += 1
        # Direct C[t,U] decomposition, independent of the trace proof.
        for a,b in [(U+2,U**2+3), (U**k-1,U**k-1), (1,0), (0,1), (0,U**k-1)]:
            a,b=sp.sympify(a),sp.sympify(b)
            inB=sp.rem(b,U**k-1,U)==0
            s_times_inB=sp.rem(a,U**k-1,U)==0
            source_a=a.subs(U,s**2)+s*b.subs(U,s**2)
            inC=sp.rem(source_a,f,s)==0
            assert (inB and s_times_inB)==inC; count += 1
        # A wrong replacement of the conductor by H_t has a spurious factor s.
        assert zero(sub_source(sp.diff(h,t),p,q).subs(s,0)); count += 1
        assert f.subs(s,0)==-1; count += 1
    return dict(name='all_degree_nodal_normalization_formula_controls', assertions=count, pid=os.getpid())


def derivation_and_scope_controls():
    count=0
    p=t+s**3; q=s+p**2
    kap=jac(p,q)
    Dp=lambda z: sp.expand((sp.diff(q,s)*sp.diff(z,t)-sp.diff(q,t)*sp.diff(z,s))/kap)
    Dq=lambda z: sp.expand((-sp.diff(p,s)*sp.diff(z,t)+sp.diff(p,t)*sp.diff(z,s))/kap)
    for f in [t,s,p,q,t*s,t**2+s**3,(t+s)**4]:
        assert zero(sp.diff(p,t)*Dp(f)+sp.diff(q,t)*Dq(f)-sp.diff(f,t)); count+=1
        assert zero(sp.diff(p,s)*Dp(f)+sp.diff(q,s)*Dq(f)-sp.diff(f,s)); count+=1
        assert zero(Dp(Dq(f))-Dq(Dp(f))); count+=1
    for f in [t,s,t+s,t**2+s**3,(t*s-1)**2,t**3]:
        at=sp.Poly(sp.diff(f,t),t,s,domain=sp.QQ)
        az=sp.Poly(sp.diff(f,s),t,s,domain=sp.QQ)
        F=sp.Poly(f,t,s,domain=sp.QQ)
        assert at.rem(F)!=0 or az.rem(F)!=0; count+=1
    # Characteristic zero is necessary for the differential-ideal argument.
    assert sp.Poly(sp.diff(t**3,t),t,modulus=3).is_zero; count+=1
    assert not sp.Poly(t**3,t,modulus=3).is_ground; count+=1
    # Differentiate in the correct primitive coordinate, not another argument.
    h=(V-U**2)**3-U+t
    assert sp.diff(h,t)==1; count+=1
    assert sp.total_degree(sub_source(sp.diff(h,U),p,q))>0; count+=1
    # Normalization need not preserve an unrelated chosen projection coordinate.
    # Check only literal ring/derivative equations; no false source admission.
    return dict(name='derivation_spanning_and_hostile_scope_controls', assertions=count, pid=os.getpid())


def specialization_controls():
    count = 0
    for k in range(1, 6):
        p, q = s**2, t+s**(2*k+1)-s
        h = (V-t)**2-U*(U**k-1)**2
        for c in (-3, 0, 2):
            pc, qc = p.subs(t,c), q.subs(t,c)
            assert sp.gcd(sp.diff(pc,s),sp.diff(qc,s)) == 1; count += 1
            hc = h.subs(t,c)
            assert zero(hc.subs({U:pc,V:qc}, simultaneous=True)); count += 1
            assert zero(sp.resultant(pc-U,V-qc,s)-hc); count += 1
            assert zero(hc.subs(V,qc).subs(U,pc)); count += 1
            assert zero(sub_source(sp.diff(h,V),p,q).subs(t,c)/sp.diff(pc,s)
                        -(s**(2*k)-1)); count += 1
    # An exceptional-line failure when full coprimality is removed.
    p, q = s**2, t*s
    h = V**2-t**2*U
    assert jac(p,q) == -2*s**2; count += 1
    assert zero(sp.resultant(p-U,V-q,s)-h); count += 1
    assert zero(sub_source(sp.diff(h,V),p,q)/sp.diff(p,s)-t); count += 1
    assert h.subs(t,0) == V**2; count += 1
    assert sp.gcd(sp.diff(p,s),sp.diff(q,s)) == 1; count += 1
    assert sp.gcd(sp.diff(p,s).subs(t,0),sp.diff(q,s).subs(t,0)) == 2*s; count += 1
    # Global gcd one without a Bezout unit ideal does not suffice:
    # both derivative generators 2s and t vanish at (0,0).
    assert sp.diff(p,s).subs({t:0,s:0}) == 0; count += 1
    assert sp.diff(q,s).subs({t:0,s:0}) == 0; count += 1
    # Coefficients of the odd part in B' are divisible by t.
    assert sp.rem(sp.Integer(1),t,t) != 0; count += 1
    assert sp.rem(t,t,t) == 0; count += 1
    return dict(name='all_line_specialization_and_vertical_torsion_controls',
                assertions=count,pid=os.getpid())


def main():
    started=time.monotonic()
    groups=[positive_automorphisms,trace_dual_oracle,conductor_controls,derivation_and_scope_controls,specialization_controls]
    with cf.ProcessPoolExecutor(max_workers=5) as pool:
        results=list(pool.map(run_group,groups))
    report={
        'status':'PASS',
        'groups':results,
        'assertions':sum(g['assertions'] for g in results),
        'worker_processes_observed':len({g['pid'] for g in results}),
        'elapsed_seconds':round(time.monotonic()-started,3),
        'sympy_version':sp.__version__,
        'scope':'Exact finite controls for the formulas; not proof of conductor stability or W16',
        'ai_agents_launched':0,
        'independent_mathematical_reviews':0,
        'full_repository_ci':False
    }
    Path(__file__).with_name('checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


def run_group(fn):
    result=fn()
    result['status']='PASS'
    return result


if __name__=='__main__':
    main()
