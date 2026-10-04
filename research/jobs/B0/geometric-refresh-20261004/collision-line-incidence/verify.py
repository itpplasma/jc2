#!/usr/bin/env python3
"""Exact identity/control tests; not independent proof review or a JC2 certificate."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sympy as sp


def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('checks.json'))
    args=parser.parse_args()
    counts=Counter(); certificates=[]
    def check(group: str, condition: bool) -> None:
        if not bool(condition): raise AssertionError(group)
        counts[group]+=1
    def zero(group: str, expr: sp.Expr) -> None:
        check(group,sp.cancel(expr)==0)

    x,y,u,v,a,b,t,s,z=sp.symbols('x y u v a b t s z')
    A,B,C,D,d1,d2=sp.symbols('A B C D d1 d2')
    line=sp.Matrix([y-v,u-x,x*v-y*u])
    zero('joining_line',line.dot(sp.Matrix([x,y,1])))
    zero('joining_line',line.dot(sp.Matrix([u,v,1])))
    check('joining_line_swap',line+sp.Matrix([v-y,x-u,u*y-v*x]) == sp.zeros(3,1))

    # Independent symbolic differential: a virtual local second sheet with prescribed derivative.
    w=sp.Matrix([d1+A*x+B*y,d2+C*x+D*y])
    slope=(w[1]-y)/(w[0]-x); intercept=y-slope*x
    derivative=sp.Matrix([slope,intercept]).jacobian([x,y]).subs({x:0,y:0})
    chord=sp.Matrix([d1,d2]); linear=sp.Matrix([[A,B],[C,D]])
    expected=sp.det(sp.Matrix.hstack(chord,linear*chord))/d1**3
    zero('incidence_differential',derivative.det()-expected)
    # A shear gives a nonzero critical-locus numerator despite determinant one.
    zero('det_one_not_line_etale',sp.det(sp.Matrix([[1,1],[0,1]]))-1)
    check('det_one_not_line_etale',sp.expand(sp.det(sp.Matrix.hstack(chord,sp.Matrix([[1,1],[0,1]])*chord)))==-d2**2)

    h=t**3-3*t; hp=sp.diff(h,t)
    P=h; Q=y/hp
    zero('localized_full_jacobian',sp.det(sp.Matrix([P,Q]).jacobian([t,y]))-1)
    cc=t*t+t*v+v*v-3
    zero('cubic_divided_differences',(h.subs(t,v)-h)-(v-t)*cc)
    numerator=(a*t+b)*(v*v-1)-(a*v+b)*(t*t-1)
    zero('cubic_divided_differences',numerator-(v-t)*(a*(t*v+1)+b*(t+v)))
    sigma,pi=sp.symbols('sigma pi')
    zero('symmetric_elimination',(sigma*sigma-4*(sigma*sigma-3))-(12-3*sigma*sigma))
    zero('symmetric_elimination',((sigma*sigma-3)**2-(6-sigma*sigma)+1)-(sigma*sigma-1)*(sigma*sigma-4))
    zero('symmetric_elimination',(a*(pi+1)+b*sigma).subs(pi,sigma*sigma-3)-(a*(sigma*sigma-2)+b*sigma))
    forbidden=[-2,-1,1,2]
    pairs={(i,j) for i in forbidden for j in forbidden if i*j==-2}
    check('all_parameter_root_certificate',pairs=={(-2,1),(1,-2),(-1,2),(2,-1)})
    zero('all_parameter_root_certificate',(sigma*sigma+sigma-2)-(sigma-1)*(sigma+2))
    zero('all_parameter_root_certificate',(sigma*sigma-sigma-2)-(sigma+1)*(sigma-2))
    check('all_parameter_root_certificate',0 not in forbidden)

    # Independent oracle: solve the original pair equations with source and diagonal exclusions.
    # This does not reuse the symmetric-root test to decide solvability.
    for aa in range(-3,4):
        for bb in range(-3,4):
            equations=[cc,aa*(t*v+1)+bb*(t+v),1-z*(t-v)*(t*t-1)*(v*v-1)]
            gb=sp.groebner(equations,z,v,t,domain=sp.QQ)
            exists=not any(p.as_expr()==1 for p in gb.polys)
            prediction=not (aa!=0 and bb in (aa,-aa))
            check('constructible_image_groebner',exists==prediction)
            certificates.append({'a':aa,'b':bb,'collision_exists':exists,
                                 'zero_dimensional':bool(gb.is_zero_dimensional)})
            if aa==0 and bb==0:
                check('punctured_line_fibre',not gb.is_zero_dimensional)
    # A one-parameter dense open certificate and two genuine missing strata.
    for aa,bb in [(1,1),(1,-1),(2,2),(2,-2)]:
        g=sp.groebner([cc,aa*(t*v+1)+bb*(t+v),1-z*(t-v)*(t*t-1)*(v*v-1)],z,v,t,domain=sp.QQ)
        check('good_line_strata',len(g.polys)==1 and g.polys[0].as_expr()==1)
    for c in (-3,-2,0,2,3):
        check('vertical_complete_line_control',c*c-1!=0)
        zero('vertical_complete_line_control',sp.diff(Q.subs(t,c),y)-sp.Rational(1,3*(c*c-1)))

    # Genuine whole-plane automorphisms. Explicit divided-difference Bezout certificates
    # are independently checked in the source-line variables, not inferred from samples.
    for m,n in [(1,2),(2,2),(2,3),(3,2)]:
        pp=x+y**m; qq=y+pp**n
        zero('automorphism_jacobian',sp.det(sp.Matrix([pp,qq]).jacobian([x,y]))-1)
        uu,vv=sp.symbols('uu vv')
        iy=vv-uu**n; ix=uu-iy**m
        zero('four_inverse_identities',ix.subs({uu:pp,vv:qq},simultaneous=True)-x)
        zero('four_inverse_identities',iy.subs({uu:pp,vv:qq},simultaneous=True)-y)
        zero('four_inverse_identities',pp.subs({x:ix,y:iy},simultaneous=True)-uu)
        zero('four_inverse_identities',qq.subs({x:ix,y:iy},simultaneous=True)-vv)
        p1=pp.subs({x:t,y:a*t+b},simultaneous=True); p2=pp.subs({x:v,y:a*v+b},simultaneous=True)
        q1=qq.subs({x:t,y:a*t+b},simultaneous=True); q2=qq.subs({x:v,y:a*v+b},simultaneous=True)
        sy=sum((a*t+b)**(m-1-j)*(a*v+b)**j for j in range(m))
        spow=sum(p1**(n-1-j)*p2**j for j in range(n))
        zero('whole_line_bezout_certificate',(1+sy*spow)*(p1-p2)-sy*(q1-q2)-(t-v))
        check('mutated_bezout_rejected',sp.cancel((1-sy*spow)*(p1-p2)-sy*(q1-q2)-(t-v))!=0)
        pv1=pp.subs({x:b,y:t},simultaneous=True); pv2=pp.subs({x:b,y:v},simultaneous=True)
        qv1=qq.subs({x:b,y:t},simultaneous=True); qv2=qq.subs({x:b,y:v},simultaneous=True)
        sn=sum(pv1**(n-1-j)*pv2**j for j in range(n))
        zero('vertical_bezout_certificate',qv1-qv2-sn*(pv1-pv2)-(t-v))

    # Root-of-unity leading escape equations, checked using exact polynomial gcds.
    zeta=sp.symbols('zeta')
    for p in range(1,9):
        for q in range(1,9):
            common=sp.gcd(sp.Poly(zeta**p-1,zeta),sp.Poly(zeta**q-1,zeta)).monic().as_expr()
            zero('escape_roots',common-(zeta**sp.igcd(p,q)-1))
            check('diagonal_leading_exclusion',sum(zeta**j for j in range(p)).subs(zeta,1)==p)
    check('nonkeller_mutation',sp.det(sp.Matrix([x*x,y]).jacobian([x,y]))!=1)
    report={'status':'PASS','arithmetic':'Exact QQ identities, polynomial Groebner ideals and integer gcds',
            'checks_by_group':dict(sorted(counts.items())),'total_checks':sum(counts.values()),
            'constructible_image_certificates':certificates,
            'scope':'Identity and hostile-control checks; not proof of properness, existence of a good source line, or JC2.',
            'independent_mathematical_review':'NOT RUN','jc2_completed':False,
            'sympy_version':sp.__version__,
            'verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'status':'PASS','checks':report['total_checks']}))

if __name__=='__main__': main()
