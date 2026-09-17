#!/usr/bin/env python3
"""Exact terminal-Newton identities and hostile controls, not a JC2 proof.

The Faber expressions are checked by two algorithms: a differential
recurrence and truncated generalized-binomial convolution in 1/Y.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sympy as S

x,y,t,z,W,X,Y,p=S.symbols('x y t z W X Y p')
checks=[]
def check(name, condition):
    checks.append({'name':name,'pass':bool(condition)})
def eq(name, a, b=0):
    check(name,S.cancel(a-b)==0)
def jac(a,b,v=x,w=y):
    return S.expand(S.diff(a,v)*S.diff(b,w)-S.diff(a,w)*S.diff(b,v))
def rectangle(a, ux, vy):
    return all(i<=ux and j<=vy for (i,j),c in S.Poly(S.expand(a),x,y).terms() if c)
def faber_recurrence(a,m):
    a=S.Poly(a,Y); N=a.degree()
    assert a.LC()==1
    b={N-k[0]:c for k,c in a.terms() if 0<N-k[0]<=m}
    lam=S.Rational(m,N); out=[S.S.One]
    for n in range(1,m+1):
        out.append(S.expand(sum(((lam+1)*k-n)*val*out[n-k]
                               for k,val in b.items() if k<=n)/n))
    return S.expand(sum(out[j]*Y**(m-j) for j in range(m+1)))
def faber_binomial(a,m):
    a=S.Poly(a,Y); N=a.degree(); lam=S.Rational(m,N)
    e={N-k[0]:c for k,c in a.terms() if 0<N-k[0]<=m}
    term={0:S.S.One}; out={0:S.S.One}; choose=S.S.One
    for q in range(1,m+1):
        nxt={}
        for i,ai in term.items():
            for j,bj in e.items():
                if i+j<=m: nxt[i+j]=nxt.get(i+j,0)+ai*bj
        term={k:S.expand(c) for k,c in nxt.items()}
        if not term: break
        choose=choose*(lam-q+1)/q
        for k,c in term.items(): out[k]=out.get(k,0)+choose*c
    return S.expand(sum(c*Y**(m-k) for k,c in out.items()))
def native(a):
    return S.expand(a.subs({X:x-y,Y:y},simultaneous=True))

def endpoint():
    alpha=S.symbols('alpha',nonzero=True)
    for delta in [4,6,8]:
        prefix=alpha+t**2+2*t**3
        zz=prefix+t**delta*W
        eq(f'coordinate_det_delta{delta}',
           jac(t*zz,t**-2/zz,t,W),t**(delta-2)/zz)
        aa=[W**2+(j+1)*W+j for j in range(delta)]
        bb=[W**3+(j+2)*W**2-j for j in range(delta)]
        P=sum(a*t**j for j,a in enumerate(aa))
        Q=sum(b*t**j for j,b in enumerate(bb))
        for n in range(delta-1):
            raw=sum(i*aa[i]*S.diff(bb[j],W)-j*S.diff(aa[i],W)*bb[j]
                    for i in range(delta) for j in range(delta) if i+j==n+1)
            eq(f'raw_wedge_delta{delta}_n{n}',S.expand(jac(P,Q,t,W)).coeff(t,n),raw)
    # Exact local family defeating removal of a singular tangent direction.
    for delta,r in [(4,2),(4,3),(6,2)]:
        n=delta-2
        P=W**r+t
        Q=S.expand(S.integrate((p-W**r)**n,W).subs(p,P))
        eq(f'cusp_family_exact_jac_{delta}_{r}',jac(P,Q,t,W),t**n)
        A=P.subs(t,0); B=Q.subs(t,0)
        check(f'cusp_family_degrees_{delta}_{r}',S.degree(A,W)==r and S.degree(B,W)==r*n+1)
        check(f'cusp_family_not_immersed_{delta}_{r}',S.degree(S.gcd(S.diff(A,W),S.diff(B,W)),W)>0)
    P=W**2+t; Q=W*t**2+S.Rational(4,3)*W**3*t+S.Rational(8,15)*W**5
    eq('cusp_25_endpoint_entirely_lower_cross_term',S.expand(jac(P,Q,t,W)).coeff(t,2),1)
    eq('cusp_25_degree3_transverse_terms_absent',P.coeff(t,3)+Q.coeff(t,3),0)
    eq('cusp_25_singular_tangent_ratio',1/S.diff(P.subs(t,0),W),1/(2*W))

def quadratic_cubic_normal_form():
    a=S.Function('a')(t); b0=S.Function('b0')(t)
    b1=S.Function('b1')(t); b2=S.Function('b2')(t); b3=S.Function('b3')(t)
    P=W**2+a; Q=b3*W**3+b2*W**2+b1*W+b0
    expected=(-2*S.diff(b3,t)*W**4-2*S.diff(b2,t)*W**3
              +(3*S.diff(a,t)*b3-2*S.diff(b1,t))*W**2
              +(2*S.diff(a,t)*b2-2*S.diff(b0,t))*W+S.diff(a,t)*b1)
    eq('quadratic_cubic_full_coefficient_identity',jac(P,Q,t,W),expected)
    beta,b,c=S.symbols('beta b c',nonzero=True)
    for delta in [4,6,8,10,12]:
        N=delta-1
        check(f'quadratic_cubic_cusp_parity_delta{delta}',
              all(2*k-1!=delta-2 for k in range(1,delta+1)))
        a=c/(N*b)*t**N
        P=W**2+a
        Q=beta*W**3+b*W+S.Rational(3,2)*beta*a*W
        eq(f'quadratic_cubic_normal_form_endpoint_delta{delta}',
           S.series(jac(P,Q,t,W),t,0,delta-1).removeO(),c*t**(delta-2))
    eq('quadratic_cubic_nodal_eliminant',(beta*W**3+b*W)**2-W**2*(beta*W**2+b)**2)

def native_controls():
    H=y**2*(x*x*y-1); zz=x*x*y
    P=S.expand(H**2+x**3/3)
    Q=S.expand(H**3+H+x**3*H/2)
    check('native_node_P_rectangle',rectangle(P,4,6))
    check('native_node_Q_rectangle',rectangle(Q,6,9))
    eq('native_node_exact_jac',jac(P,Q),zz*(3*zz-2)*(1+x**3/2))
    A=W**2; B=W**3+W
    eq('node_target_eliminant',B**2-A*(A+1)**2)
    check('node_immersed',S.gcd(S.diff(A,W),S.diff(B,W))==1)
    eq('node_collision_P',A.subs(W,S.I),A.subs(W,-S.I))
    eq('node_collision_Q',B.subs(W,S.I),B.subs(W,-S.I))
    eq('node_function_field_recovery',B/(A+1),W)
    # Actual terminal toric substitution, not an inferred Jacobian order.
    zt=1+t**4*W
    Pt=P.subs({x:t*zt,y:t**-2/zt},simultaneous=True)
    Qt=Q.subs({x:t*zt,y:t**-2/zt},simultaneous=True)
    eq('node_terminal_P',S.limit(Pt,t,0),A)
    eq('node_terminal_Q',S.limit(Qt,t,0),B)
    jt=S.series(jac(Pt,Qt,t,W),t,0,3).removeO().expand()
    eq('node_endpoint_full',jt,t**2)
    eq('node_source_not_Keller',jac(P,Q).subs({x:0,y:0}),0)
    eq('node_P_critical_at_origin_x',S.diff(P,x).subs({x:0,y:0}),0)
    eq('node_P_critical_at_origin_y',S.diff(P,y).subs({x:0,y:0}),0)
    Pp=S.expand(H**2+2*H/y)
    Qp=S.expand(H**3+3*H**2/y+3*H/y**2)
    check('native_pole_PQ_polynomial',S.denom(Pp)==S.denom(Qp)==1)
    eq('native_pole_control_J',jac(Pp,Qp),-12*x*y*(x*x*y-1)*(x*x*y**4-y**3+1))
    eq('common_power_zero_J',jac(H**2,H**3),0)
    return H,P,Q,Pt,Qt

def faber_control(H,P,Q,Pt,Qt):
    Phat=S.expand(P.subs({x:X+Y,y:Y},simultaneous=True))
    phis={}
    for m in [1,5,10,15]:
        a=faber_recurrence(Phat,m)
        b=faber_binomial(Phat,m)
        eq(f'Faber_two_algorithms_m{m}',a,b)
        phis[m]=native(a)
    eq('Phi1_exact',phis[1],(2*x+3*y)/5)
    eq('Phi5_exact',phis[5],H)
    eq('Phi10_exact',phis[10],P)
    eq('Phi15_exact',phis[15],H**3+x**3*H/2+(4*x-3*y)/24)
    Qscalar=S.expand(phis[15]+H+S.Rational(5,24)*phis[1])
    eq('scalar_forced_x_correction',Qscalar,Q+x/4)
    check('scalar_control_native_rectangle',rectangle(Qscalar,6,9))
    zt=1+t**4*W
    Qst=Qscalar.subs({x:t*zt,y:t**-2/zt},simultaneous=True)
    eq('scalar_control_target_unchanged',S.limit(Qst,t,0),W**3+W)
    eq('scalar_control_early_J_failure',S.limit(jac(Pt,Qst,t,W),t,0),-W/2)
    for m in [2,3,4,6,7,8]:
        theta=S.Rational(2*m,5)
        # Native y^m and x^m coefficients of the universal leading form.
        cy=(-1)**m*S.binomial(theta-1,m)
        cx=S.binomial(theta,m)
        check(f'control_nonzero_extreme_top_m{m}',cy!=0 and cx!=0)
    beta,b,c=S.symbols('beta b c')
    Qall=beta*(Qscalar-H)+b*H+c*P
    Qat=Qall.subs({x:t*zt,y:t**-2/zt},simultaneous=True)
    eq('entire_control_scalar_finite_space_early_J',S.limit(jac(Pt,Qat,t,W),t,0),-beta*W/2)

def main():
    try:
        endpoint(); quadratic_cubic_normal_form()
        data=native_controls()
        faber_control(*data)
    except Exception as exc:
        checks.append({'name':'exception','pass':False,'detail':repr(exc)})
    failed=[c for c in checks if not c['pass']]
    report={'status':'FAIL' if failed else 'PASS','checks':len(checks),
            'passed':len(checks)-len(failed),'failed':failed,'details':checks,
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'scope':'Exact symbolic identities and named hostile controls, not unrestricted JC2'}
    Path(__file__).with_name('terminal-newton-verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(f"{report['status']}: {report['passed']}/{report['checks']} exact checks")
    for f in failed: print(f)
    return int(bool(failed))
if __name__=='__main__': raise SystemExit(main())
