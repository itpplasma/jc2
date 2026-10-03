#!/usr/bin/env python3
"""Exact supporting checks, not a universal proof or independent review."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sympy as sp

x,y,X,Y,Z,t,u,v = sp.symbols('x y X Y Z t u v')
COUNTS: Counter[str] = Counter()
CERTS: dict = {}

def check(name: str, value: bool) -> None:
    if not bool(value):
        raise AssertionError(name)
    COUNTS[name] += 1

def eq(name: str, a, b=0) -> None:
    check(name, sp.cancel(a-b) == 0)

def jac(a,b):
    return sp.diff(a,x)*sp.diff(b,y)-sp.diff(a,y)*sp.diff(b,x)

def hom(a):
    p=sp.Poly(sp.expand(a),x,y,domain=sp.QQ)
    d=int(p.total_degree())
    return sp.expand(sum(c*X**i*Y**j*Z**(d-i-j) for (i,j),c in p.terms())),d

def mul_t(n: int) -> sp.Matrix:
    A=sp.zeros(n)
    for i in range(n-1): A[i+1,i]=1
    return A

def in_image(A: sp.Matrix, b: sp.Matrix) -> bool:
    return A.rank() == A.row_join(b).rank()

def dvr_checks() -> None:
    records=[]
    for a in range(1,7):
        for b in range(1,7):
            n=a+b; T=mul_t(n)
            inject=sp.zeros(n,a)
            for j in range(a): inject[b+j,j]=1
            project=sp.eye(n)[:b,:]
            check('dvr_exact_sequence',inject.rank()==a and project.rank()==b and project*inject==sp.zeros(b,a))
            check('dvr_module_maps', T*inject==inject*mul_t(a) and project*T==mul_t(b)*project)
            equations=project.col_join(T**b)
            rhs=sp.zeros(b+n,1); rhs[0,0]=1
            check('dvr_no_linear_section',not in_image(equations,rhs))
            Tb=mul_t(a)**b
            first=None
            for j in range(a+1):
                rhs=sp.zeros(a,1)
                if j<a: rhs[j,0]=1
                possible=in_image(Tb,rhs)
                check('ext_class_annihilator_rank',possible == (j>=min(a,b)))
                if possible and first is None: first=j
            records.append({'a':a,'b':b,'class_annihilator_power':first})
    CERTS['generic_extension_cases']=records

def cyclic_automorphisms() -> None:
    records=[]
    for m,k in [(2,2),(2,3),(3,2),(3,3)]:
        P=x+y**m; Q=y+P**k
        Ph,p=hom(P); Qh,q=hom(Q); Th,d=hom(Q-P**k)
        nu=q-d; n=p+q-2
        M=sp.Matrix([[sp.diff(Ph,X),sp.diff(Qh,X)],[sp.diff(Ph,Y),sp.diff(Qh,Y)]])
        g=sp.Matrix([sp.diff(Th,X),sp.diff(Th,Y)])
        w=sp.Matrix([-k*Ph**(k-1),1])
        eq('actual_J',jac(P,Q),1)
        eq('homogeneous_determinant',M.det(),Z**n)
        for e in M*w-Z**nu*g: eq('full_cocycle_relation',e)
        check('generic_class_nonzero',0<nu<n and n-nu==m-1)
        # w2=1: the second-Ext ideal is the entire polynomial ring.
        check('coprime_r1_point_defect_zero',w[1]==1)
        records.append({'m':m,'k':k,'n':n,'nu':nu,'generic_ext_annihilator':min(nu,n-nu)})
    CERTS['r1_actual_automorphisms']=records

def point_defect_controls() -> None:
    records=[]
    for m in range(2,6):
        P=x+y**m; Q=y+P**2
        Ph,p=hom(P); Qh,q=hom(Q)
        T=Q**2-(P-1)**4; Th,d=hom(T)
        D=max(2*q,4*p); nu=D-d; n=p+q-2
        M=sp.Matrix([[sp.diff(Ph,X),sp.diff(Qh,X)],[sp.diff(Ph,Y),sp.diff(Qh,Y)]])
        g=sp.Matrix([sp.diff(Th,X),sp.diff(Th,Y)])
        w=sp.Matrix([-4*(Ph-Z**p)**3,2*Qh])
        eq('actual_J',jac(P,Q),1)
        check('noncoprime_scope_guard',sp.gcd(2,4)==2)
        check('actual_degree_cancellation',(p,q,d,nu,n)==(m,2*m,3*m,m,3*m-2))
        eq('homogeneous_determinant',M.det(),Z**n)
        for e in M*w-Z**nu*g: eq('full_cocycle_relation',e)
        eq('complete_reduced_factorization',T,(y+2*P-1)*(y+2*P**2-2*P+1))
        # Reduced target factors stay reduced under the explicit automorphism.
        Ttarget=v**2-(u-1)**4
        check('target_squarefree',sp.gcd(Ttarget,sp.gcd(sp.diff(Ttarget,u),sp.diff(Ttarget,v)))==1)
        invy=v-u**2; invx=u-invy**m
        eq('inverse_forward_P', P.subs({x:invx,y:invy}, simultaneous=True),u)
        eq('inverse_forward_Q', Q.subs({x:invx,y:invy}, simultaneous=True),v)
        eq('inverse_backward_y',invy.subs({u:P,v:Q}, simultaneous=True),y)
        eq('inverse_backward_x',invx.subs({u:P,v:Q}, simultaneous=True),x)
        U=Z**(m-1)+Y**m
        gens=[Z**nu,w[0].subs(X,1),w[1].subs(X,1)]
        simpler=[Z**m,U**2]
        A=sp.groebner(gens,Y,Z,order='lex',domain=sp.QQ)
        B=sp.groebner(simpler,Y,Z,order='lex',domain=sp.QQ)
        check('point_ideal_forward',all(B.reduce(sp.expand(f))[1]==0 for f in gens))
        check('point_ideal_reverse',all(A.reduce(sp.expand(f))[1]==0 for f in simpler))
        leading=[f.LM(order=A.order).exponents for f in A.polys]
        std=[(i,j) for i in range(2*m+1) for j in range(m+1)
             if not any(i>=a and j>=b for a,b in leading)]
        check('standard_monomial_length',len(std)==2*m*m)
        check('pure_power_bounds', (2*m,0) in leading and (0,m) in leading)
        records.append({'m':m,'degrees':[p,q,d],'nu':nu,
                        'groebner_basis':[str(f.as_expr()) for f in A.polys],
                        'point_length':len(std),'r':2,'s':4,'coprime':False})
    CERTS['whole_plane_point_defects']=records

def integrability_checks() -> None:
    for P,Q in [(x+y**2,y+(x+y**2)**2),(3*(x+y**2),y),(x,y)]:
        kappa=sp.expand(jac(P,Q))
        check('deformation_source_guard',not kappa.free_symbols and kappa!=0)
        for K in [x**2*y,x*y**3,x**3+y**2,x*y+x**2*y**2]:
            U=jac(K,P)/kappa; V=jac(K,Q)/kappa
            eq('linearized_keller',jac(U,Q)+jac(P,V))
            ax=sp.expand(V*sp.diff(P,x)-U*sp.diff(Q,x))
            ay=sp.expand(V*sp.diff(P,y)-U*sp.diff(Q,y))
            eq('hamiltonian_adapter_x',ax,sp.diff(K,x))
            eq('hamiltonian_adapter_y',ay,sp.diff(K,y))
            primitive=sp.integrate(ax,x)
            correction=sp.expand(ay-sp.diff(primitive,y))
            check('polynomial_primitive_independence',x not in correction.free_symbols)
            primitive+=sp.integrate(correction,y)
            eq('primitive_reconstruction',primitive-K, (primitive-K).subs({x:0,y:0}))
    M=sp.Matrix([[1+x*y,-x**2],[y**2,1-x*y]])
    eq('nonintegrable_determinant',M.det(),1)
    curls=[sp.diff(M[0,j],y)-sp.diff(M[1,j],x) for j in range(2)]
    check('nonintegrable_rejected',curls==[x,y])
    P=x/(1-t*x); Q=y*(1-t*x)**2
    eq('formal_flow_exact_J',jac(P,Q),1)
    eq('formal_flow_P_equation',sp.diff(P,t),P**2)
    eq('formal_flow_Q_equation',sp.diff(Q,t),-2*P*Q)
    check('formal_flow_has_pole',sp.denom(sp.cancel(P)) in [1-t*x,t*x-1])
    for N in range(0,11):
        PN=sum(t**j*x**(j+1) for j in range(N+1)); QN=Q
        JN=sp.expand(jac(PN,QN))
        expected=1-(N+2)*(t*x)**(N+1)+(N+1)*(t*x)**(N+2)
        eq('jet_jacobian_exact',JN,expected)
        check('jet_not_exact_keller',sp.expand(JN-1)!=0)
        eq('jet_passes_only_declared_order',sp.series(JN-1,t,0,N+1).removeO())
    CERTS['formal_flow']='(x/(1-t*x), y*(1-t*x)^2); not polynomial at t != 0'

def main() -> None:
    ap=argparse.ArgumentParser(); ap.add_argument('--output',type=Path,default=Path(__file__).with_name('checks.json'))
    args=ap.parse_args()
    dvr_checks(); cyclic_automorphisms(); point_defect_controls(); integrability_checks()
    out={'status':'PASS','arithmetic':'exact QQ polynomial, rational, Groebner and linear-rank operations',
         'total_checks':sum(COUNTS.values()),'checks_by_group':dict(sorted(COUNTS.items())),
         'certificates':CERTS,'sympy_version':sp.__version__,
         'verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'independent_mathematical_review':'NOT RUN','jc2_completed':False,
         'scope':'Finite supporting controls for written all-degree author arguments; not a universal proof.'}
    args.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':'PASS','checks':out['total_checks'],'output':str(args.output)}))

if __name__=='__main__': main()
