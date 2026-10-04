#!/usr/bin/env python3
"""Exact checks for the stated frame/Rees screen; no JC2 certification."""
from __future__ import annotations
import argparse
from collections import Counter
import json
from pathlib import Path
import sympy as sp

x,y,X,Y,h,u,v,z,w = sp.symbols('x y X Y h u v z w')
counts: Counter[str] = Counter()

def equal(a, b, label):
    if sp.cancel(sp.expand(a-b)) != 0:
        raise AssertionError(label)
    counts[label] += 1

def act(coeff, f, variables=(x,y)):
    return sum(c*sp.diff(f,t) for c,t in zip(coeff,variables))

def commutator(D,E,variables=(x,y)):
    return [act(D,b,variables)-act(E,a,variables) for a,b in zip(D,E)]

def primitive(A,B):
    # Polynomial antiderivative formula with definite constant correction.
    ix=sp.integrate(A,x)
    iy=sp.integrate(B.subs(x,0),y)
    return sp.expand(ix-ix.subs(x,0)+iy-iy.subs(y,0))

def check_reconstruction(P,Q,g1,g2):
    jac=sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
    equal(jac,1,'source_jacobian')
    D=(sp.diff(Q,y),-sp.diff(Q,x))
    E=(-sp.diff(P,y),sp.diff(P,x))
    for c in commutator(D,E): equal(c,0,'source_commutator')
    equal(D[0]*E[1]-D[1]*E[0],1,'frame_determinant')
    for W,coord in ((D,P),(E,Q)):
        equal(act(W,coord),1,'slice_identity')
    equal(act(D,Q),0,'slice_identity')
    equal(act(E,P),0,'slice_identity')
    # Independent reconstruction from the dual coefficient matrix.
    PP=primitive(E[1],-E[0]); QQ=primitive(-D[1],D[0])
    equal(PP,P-P.subs({x:0,y:0}),'polynomial_dual_primitive')
    equal(QQ,Q-Q.subs({x:0,y:0}),'polynomial_dual_primitive')
    sub={u:P,v:Q}
    equal(g1.subs(sub,simultaneous=True),x,'both_inverse_compositions')
    equal(g2.subs(sub,simultaneous=True),y,'both_inverse_compositions')
    sub={x:g1,y:g2}
    equal(P.subs(sub,simultaneous=True),u,'both_inverse_compositions')
    equal(Q.subs(sub,simultaneous=True),v,'both_inverse_compositions')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    # General determinant/commutator identity, with no constant-determinant shortcut.
    a,b,c,d=[sp.Function(n)(x,y) for n in 'abcd']
    D,E=(a,b),(c,d); delta=a*d-b*c
    divD=sp.diff(a,x)+sp.diff(b,y); divE=sp.diff(c,x)+sp.diff(d,y)
    K=commutator(D,E)
    for j in range(2):
        rhs=(delta*divE-act(E,delta))*D[j]+(act(D,delta)-delta*divD)*E[j]
        equal(delta*K[j],rhs,'unrestricted_commutator_identity')

    samples=[]
    for m in (2,3,5,11):
        P,Q=x+y**m,y
        check_reconstruction(P,Q,u-v**m,v)
        DD=(sp.Integer(1),sp.Integer(0)); EE=(-m*Y**(m-1),h**(m-1))
        for coeff in commutator(DD,EE,(X,Y)): equal(coeff,0,'exact_rees_commutator')
        M=sp.Matrix.hstack(sp.Matrix(DD),sp.Matrix(EE))
        equal(M.det(),h**(m-1),'delayed_determinant')
        change=sp.Matrix([[1,m*Y**(m-1)],[0,1]])
        for entry in M*change-sp.diag(1,h**(m-1)): equal(entry,0,'cokernel_diagonalization')
        equal(change.det(),1,'unimodular_column_change')
        Ph,Qh=h**(m-1)*X+Y**m,Y
        for field,f,result in ((DD,Ph,h**(m-1)),(DD,Qh,0),(EE,Ph,0),(EE,Qh,h**(m-1))):
            equal(act(field,f,(X,Y)),result,'homogenized_slice_identity')
        # True dual forms, only after inverting the Rees parameter.
        alpha=(sp.diff(Ph,X)/h**(m-1),sp.diff(Ph,Y)/h**(m-1))
        beta=(sp.Integer(0),1/h**(m-1))
        for form,field,expected in ((alpha,DD,1),(alpha,EE,0),(beta,DD,0),(beta,EE,1)):
            equal(sum(a*b for a,b in zip(form,field)),expected,'localized_dual_frame')
        equal(M.subs(h,0).det(),0,'special_fiber_rank_loss')
        if M.subs(h,0).rank()!=1: raise AssertionError('rank is not one')
        counts['special_fiber_rank_one']+=1
        samples.append({'m':m,'first_nonzero_determinant_parameter_order':m-1,'cokernel':'C[h,X,Y]/(h^(m-1))'})

    for m,k in ((2,2),(2,3),(3,2)):
        P=x+y**m; Q=y+P**k
        check_reconstruction(P,Q,u-(v-u**k)**m,v-u**k)

    for N in (0,1,4,9):
        m=N+2
        equal(sp.rem(h**(m-1),h**(N+1),h),0,'fixed_jet_falsifier')
        if sp.Poly(h**(m-1),h).degree()!=m-1: raise AssertionError('lost recovery term')
        counts['full_polynomial_recovery']+=1

    # Constant determinant without commutation: deliberately missing a hypothesis.
    DD=(sp.Integer(1),sp.Integer(0)); EE=(x,sp.Integer(1))
    equal(DD[0]*EE[1]-DD[1]*EE[0],1,'noncommuting_unit_determinant_control')
    equal(commutator(DD,EE)[0],1,'noncommuting_control_detected')
    equal(sp.diff(-x,x)-sp.diff(sp.Integer(1),y),-1,'nonclosed_dual_detected')

    for e in (2,3,7):
        p,q=z**e,w/(sp.Integer(e)*z**(e-1))
        jac=sp.diff(p,z)*sp.diff(q,w)-sp.diff(p,w)*sp.diff(q,z)
        equal(jac,1,'punctured_exact_jacobian')
        DD=(sp.diff(q,w),-sp.diff(q,z)); EE=(-sp.diff(p,w),sp.diff(p,z))
        for coeff in commutator(DD,EE,(z,w)): equal(coeff,0,'punctured_exact_commutator')
        if sp.denom(sp.cancel(q)).has(z) is not True: raise AssertionError('lost source pole')
        counts['punctured_source_loss']+=1

    report={'status':'PASS','sympy_version':sp.__version__, 'checks':dict(sorted(counts.items())),
            'total_checks':sum(counts.values()),'samples':samples,
            'scope':'Exact finite identity checks; general proofs in result.md. No JC2 claim.',
            'independent_review':'NOT RUN','formal_kernel':'NOT RUN','repository_ci':'NOT RUN'}
    text=json.dumps(report,indent=2)+'\n'
    if args.output: args.output.write_text(text,encoding='utf-8')
    print(text,end='')

if __name__=='__main__': main()
