#!/usr/bin/env python3
"""Exact regression checks for the R17-RF continuation.

This is not a proof of JC2 and not the repository's fast gate. It is standalone,
requires SymPy, and fails loudly on every false assertion. No numerical root
search, floating-point tolerance, omitted coefficient stratum, or network call
is used. Run without -O. Written proofs carry the unbounded quantifiers.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import platform
import time
from pathlib import Path
from typing import Callable
import sympy as S

x, y, z, t, X, tau, c, d = S.symbols('x y z t X tau c d')
checks: dict[str, int] = {}
details: dict[str, object] = {}

def require(condition: bool, label: str, group: str) -> None:
    if not bool(condition):
        raise AssertionError(f'{group}: {label}')
    checks[group] = checks.get(group, 0) + 1

def zero(expr: S.Expr, label: str, group: str) -> None:
    require(S.cancel(S.expand(expr)) == 0, label, group)

def jac(p: S.Expr, q: S.Expr) -> S.Expr:
    return S.expand(S.diff(p, x)*S.diff(q, y)-S.diff(p, y)*S.diff(q, x))

def sparse_jac(p: S.Expr, q: S.Expr) -> S.Expr:
    """Independent monomial convolution, not symbolic differentiation."""
    out: dict[tuple[int, int], S.Expr] = {}
    for (a, b), ca in S.Poly(p, x, y).terms():
        for (k, ell), cb in S.Poly(q, x, y).terms():
            det = a*ell-b*k
            if det:
                key = (a+k-1, b+ell-1)
                if min(key) < 0:
                    raise AssertionError('Nonzero monomial bracket has negative exponent')
                out[key] = out.get(key, S.Integer(0)) + det*ca*cb
    return S.expand(sum(v*x**i*y**j for (i, j), v in out.items()))

def inverse_checks(p: S.Expr, q: S.Expr, aa: S.Expr, bb: S.Expr, group: str) -> None:
    # aa,bb are written in dummy target symbols z,t.
    zero(aa.subs({z:p,t:q}, simultaneous=True)-x, 'left inverse x', group)
    zero(bb.subs({z:p,t:q}, simultaneous=True)-y, 'left inverse y', group)
    zero(p.subs({x:aa,y:bb}, simultaneous=True)-z, 'right inverse P', group)
    zero(q.subs({x:aa,y:bb}, simultaneous=True)-t, 'right inverse Q', group)

def core() -> None:
    g='core'
    ux,uy,vx,vy,hx,hy,aa,bb=S.symbols('ux uy vx vy hx hy aa bb')
    zero((ux+aa*hx)*(vy+bb*hy)-(uy+aa*hy)*(vx+bb*hx)
         -(ux*vy-uy*vx)-aa*(hx*vy-hy*vx)-bb*(ux*hy-uy*hx),
         'bilinear determinant identity',g)
    for r,s in [(2,3),(2,4),(3,5)]:
        h=x**2*y+x+y**2
        u=x+y+x*y; v=y+x**2
        w=r*v-s*u*h**(s-r)
        zero(jac(u+h**r,v+h**s)-jac(u,v)-h**(r-1)*jac(h,w),
             f'normal cofactor {r,s}',g)
        k=x*y+x; hh=k**2+1; ww=k**3-k
        vv=(ww+s*u*hh**(s-r))/r
        coeff=(3*k**2-1)+s*(s-r)*u*hh**(s-r-1)*2*k
        zero(r*jac(u,vv)-coeff*jac(u,k),f'unit product identity {r,s}',g)
    h=y-x; r=3
    p=x+h**r; q=y+h**r
    zero(jac(p,q)-1,'equal exponent control',g)
    inverse_checks(p,q,z-(t-z)**r,t-(t-z)**r,g)
    h=2*y/(3*x); p=x+h**2; q=y+h**3
    zero(jac(p,q)-1,'rational H double-Keller control',g)
    require(S.denom(S.cancel(p)) != 1 and S.denom(S.cancel(q)) != 1,
            'rational control retains poles',g)
    sharp=[]
    for u,v,r,s in [(1,2,2,3),(2,3,3,5),(3,5,2,3)]:
        h=x**u*y**v; U=x-h**r; V=y-h**s
        delta=S.Poly(jac(U,V)-1,x,y)
        grades=[u*j-v*i for (i,j),a in delta.terms() if a != 0]
        require(min(grades)==-u and max(grades)==v,'identity attains defect bounds',g)
        W=r*V-s*U*h**(s-r)
        zero((1-jac(U,V))-h**(r-1)*jac(h,W),'critical-divisor Bezout identity',g)
        sharp.append({'u':u,'v':v,'r':r,'s':s,'grade_min':min(grades),'grade_max':max(grades)})
    details['sharp_defect_controls']=sharp

def prefix() -> None:
    g='prefix'
    h=x**3*y**5+x*y**3
    hx=S.diff(h,x); hy=S.diff(h,y)
    records=[]
    for r,s in [(2,3),(2,5),(3,4),(3,5),(4,5)]:
        for family in [1,2]:
            p=h**r+x+y
            if family==1:
                q=h**s+x+2*y
                expected=1+r*h**(r-1)*(2*hx-hy)+s*h**(s-1)*(hy-hx)
                low_j=S.Integer(1)
            else:
                q=h**s+y+h**r
                expected=1+r*h**(r-1)*hy+s*h**(s-1)*(hy-hx)
                low_j=1+r*h**(r-1)*(hy-hx)
                zero(jac(x+y,y+h**r)-low_j,'F2 lower pair exact defect',g)
                require(S.Poly(low_j,x,y).total_degree()>0,'F2 lower pair nonconstant',g)
            native=jac(p,q)
            zero(native-expected,'predicted complete Jacobian',g)
            zero(native-sparse_jac(p,q),'independent monomial compiler',g)
            require(native != 1,'not a Keller pair',g)
            jp=S.Poly(native,x,y)
            require(jp.coeff_monomial(1)==1,'native constant row',g)
            zero(native.subs(x,0)-1,'complete x=0 row',g)
            zero(native.subs(y,0)-1,'complete y=0 row',g)
            require(jp.degree(x)==3*s and jp.degree(y)==5*s,'exact defect bidegree',g)
            require(jp.coeff_monomial(x**(3*s)*y**(5*s-1))==5*s,'first x nonzero row witness',g)
            require(jp.coeff_monomial(x**(3*s-1)*y**(5*s))==-3*s,'first y nonzero row witness',g)
            for a,rr in [(p,r),(q,s)]:
                poly=S.Poly(a,x,y)
                require(poly.degree(x)==3*rr and poly.degree(y)==5*rr,'closed rectangular support',g)
                require(poly.coeff_monomial(x**(3*rr)*y**(5*rr))==1,'northeast coefficient',g)
                for axis in [0,1]:
                    vals=[ij[axis] for ij,coef in poly.terms() if ij[axis]>0 and coef!=0]
                    require(math.gcd(*vals)==1,'primitive positive exponent support',g)
                px=S.Poly(S.expand(a),x)
                py=S.Poly(S.expand(a),y)
                zero(px.coeff_monomial(x**(3*rr))-y**(5*rr),'monomial x boundary',g)
                zero(py.coeff_monomial(y**(5*rr))-x**(3*rr),'monomial y boundary',g)
                face=sum(coef*x**i*y**j for (i,j),coef in poly.terms() if i-j==-2*rr)
                zero(face-h**rr,'literal first signed face',g)
                zero(S.expand(face.subs({x:tau*X,y:tau**-1}, simultaneous=True)*tau**(2*rr))
                     -(X*(X**2+1))**rr,'shared face polynomial',g)
                zero(px.coeff_monomial(x**(3*rr-1)),'first x correction zero',g)
                zero(py.coeff_monomial(y**(5*rr-1)),'first y correction zero',g)
            quotient=S.cancel((native-1)/h**(r-1))
            require(S.denom(quotient)==1,'exact H-adic congruence',g)
            records.append({'family':family,'r':r,'s':s,'zero_top_x_rows':3*r-1,
                            'zero_top_y_rows':5*r-1,'jacobian_bidegree':[3*s,5*s]})
    details['simultaneous_prefix_controls']=records

def collision() -> None:
    group='collision'
    pp=lambda z:z**2-z
    qq=lambda z:2*z**3-3*z**2+z
    a=52*x-26+S.Rational(176,3)*y
    b=32-156*x+156*x**2-249*y+264*y**2
    U=pp(x)-2*pp(y)+x*y*a
    V=qq(x)-3*qq(y)+x*y*b
    jj=jac(U,V)
    zero(jj.subs(x,0)-1,'nodal base complete x-axis row',group)
    zero(jj.subs(y,0)-1,'nodal base complete y-axis row',group)
    require(jj != 1,'nodal lower pair is not Keller',group)
    zero(jj-sparse_jac(U,V),'nodal base independent compiler',group)
    for xx,yy in [(0,0),(1,0),(0,1)]:
        zero(U.subs({x:xx,y:yy}),'nodal base collision P',group)
        zero(V.subs({x:xx,y:yy}),'nodal base collision Q',group)
        zero(jj.subs({x:xx,y:yy})-1,'nodal collision Jacobian one',group)
    require(S.gcd(S.diff(pp(x),x),S.diff(qq(x),x))==1,
            'nodal parametrization immersion',group)
    records=[]
    for gg,r,s in [(3,2,3),(3,3,4),(4,2,3),(5,2,5)]:
        u,v=3*gg,5*gg
        h=x**u*y**v+x**gg*y**(3*gg)
        p=h**r+U; q=h**s+V
        native=jac(p,q)
        zero(native-sparse_jac(p,q),'scaled collision native compiler',group)
        expected=jj+r*h**(r-1)*jac(h,V)+s*h**(s-1)*jac(U,h)
        zero(native-expected,'scaled collision exact full defect',group)
        zero(native.subs(x,0)-1,'scaled collision x-axis row',group)
        zero(native.subs(y,0)-1,'scaled collision y-axis row',group)
        require(native!=1,'scaled collision is not Keller',group)
        polyj=S.Poly(native,x,y)
        require(polyj.coeff_monomial(1)==1,'scaled native constant row',group)
        require(polyj.degree(x)==u*s+1 and polyj.degree(y)==v*s+1,
                'scaled collision defect exact bidegree',group)
        tx=s*y**(v*s-1)*(2*v+52*(2*v-u)*y)
        ty=s*x**(u*s-1)*(4*u+S.Rational(176,3)*(v-2*u)*x)
        zero(S.Poly(native,x).coeff_monomial(x**(u*s+1))-tx,'first failed x-row',group)
        zero(S.Poly(native,y).coeff_monomial(y**(v*s+1))-ty,'first failed y-row',group)
        require(math.gcd(u,v)>=3,'known arithmetic survivor guard',group)
        for pol,rr in [(p,r),(q,s)]:
            poly=S.Poly(pol,x,y)
            require(poly.degree(x)==u*rr and poly.degree(y)==v*rr,'scaled literal rectangle',group)
            require(poly.coeff_monomial(x**(u*rr)*y**(v*rr))==1,'scaled northeast monomial',group)
            for axis in [0,1]:
                exps=[ij[axis] for ij,coef in poly.terms() if ij[axis]>0 and coef!=0]
                require(math.gcd(*exps)==1,'scaled primitive support',group)
            px=S.Poly(pol,x); py=S.Poly(pol,y)
            zero(px.coeff_monomial(x**(u*rr))-y**(v*rr),'scaled monomial x-edge',group)
            zero(py.coeff_monomial(y**(v*rr))-x**(u*rr),'scaled monomial y-edge',group)
            zero(px.coeff_monomial(x**(u*rr-1)),'scaled first x correction zero',group)
            zero(py.coeff_monomial(y**(v*rr-1)),'scaled first y correction zero',group)
            face=sum(coef*x**i*y**j for (i,j),coef in poly.terms() if i-j==-2*gg*rr)
            zero(face-h**rr,'scaled shared literal first face',group)
            zero(S.expand(face.subs({x:tau*X,y:tau**-1},simultaneous=True)*tau**(2*gg*rr))
                 -(X**gg*(X**(2*gg)+1))**rr,'scaled repeated face polynomial',group)
        for xx,yy in [(0,0),(1,0),(0,1)]:
            zero(p.subs({x:xx,y:yy}),'scaled collision P',group)
            zero(q.subs({x:xx,y:yy}),'scaled collision Q',group)
            zero(native.subs({x:xx,y:yy})-1,'scaled collision Jacobian one',group)
        records.append({'gcd_uv':gg,'u':u,'v':v,'r':r,'s':s,
                        'zero_top_x_rows':u*r-2,'zero_top_y_rows':v*r-2,
                        'failed_x_row':str(tx),'failed_y_row':str(ty)})
        p2=h**r+x+y; q2=h**s+y+h**r
        j2=jac(p2,q2)
        zero(j2-(1+r*h**(r-1)*S.diff(h,y)+s*h**(s-1)*(S.diff(h,y)-S.diff(h,x))),
             'scaled F2 full native residual',group)
        zero(j2.subs(x,0)-1,'scaled F2 x-axis row',group)
        zero(j2.subs(y,0)-1,'scaled F2 y-axis row',group)
        require(S.Poly(j2,x,y).degree(x)==u*s and S.Poly(j2,x,y).degree(y)==v*s,
                'scaled F2 prefix depth',group)
    details['scaled_nodal_collision_controls']=records
    details['nodal_lower_jacobian']=str(S.factor(jj))

def historical() -> None:
    g='historical'
    for dd,kk in [(2,2),(3,2)]:
        p=x+y**dd; q=y+p**kk
        b=t-z**kk; a=z-b**dd
        zero(jac(p,q)-1,'composed automorphism',g)
        inverse_checks(p,q,a,b,g)
    C=x**2*y*(y+1)**3; D=x*y*(y+1)
    zero(jac(C,D)-C,'Abhyankar perfect-power control',g)
    gg=y**2+1; a=gg**2
    p=x**4*a**2+x**3*gg
    q=x**6*a**3+S.Rational(3,2)*x**5*a*gg+S.Rational(3,8)*x**4
    j=jac(p,q); jx=S.Poly(j,x)
    for k in [9,8,7]: zero(jx.coeff_monomial(x**k),'old top row',g)
    require(jx.coeff_monomial(x**6)!=0,'fourth native row fails',g)
    T3=S.Rational(1,16)/gg**3
    L3=2*a*S.diff(T3,y)-3*S.diff(a,y)*T3
    zero(jx.coeff_monomial(x**6)-2*a*L3,'fourth row versus corrected pole',g)
    details['old_three_row_fourth_coefficient']=str(S.factor(jx.coeff_monomial(x**6)))
    for u,v,r,s in [(2,3,2,3),(3,5,2,5),(1,3,3,4)]:
        h=x**u*y**v
        p=h**r; q=h**s+S.Rational(1,r*(u-v))*x**(1-r*u)*y**(1-r*v)
        zero(jac(p,q)-1,'rational RNS full bracket',g)
        require(S.denom(S.cancel(q))!=1,'rational RNS finite poles retained',g)
    C=x*(1+x*y); Z=y/(1+x*y)
    zero(jac(C,Z)-1,'rational symplectic chart',g)
    zero(jac(C**2,C**3+Z/(2*C))-1,'rational repeated-face control',g)
    for n in [1,2,5]:
        zero(jac(x,y)-1,'first local sheet',g)
        zero(jac(x+y**n,y+1)-1,'second local sheet',g)
        zero((x+y**n)-x-y**n,'nontrivial inverse-x contact',g)
    p0=x*y**3-y**2-y
    p1=S.expand(p0.subs(y,y+x))
    rem=3*(x*y)**2+3*x**2*(x*y)+x**4-2*x*y-x**2-x
    zero(p1-p0-rem,'mixed remainder identity',g)
    zero(S.diff(p1,x)-S.diff(p1,y)-(x+y)**3,'mixed remainder gradient difference',g)
    zero(S.diff(p1,y).subs(y,-x)+1,'no finite gradient zero',g)
    z0=x**2*y**3+x+y+1
    p=z0**2; q=z0**3+z0
    zero(jac(p,q),'zero-Jacobian full polynomial control',g)
    zero(q**2-p**3-(2*z0**4+z0**2),'power-difference control',g)
    w=1+x*y
    brian=S.expand(x**2*w**4+3*x*w**3+(3-S.Rational(8,3)*x)*w**2-4*w+y)
    gb=S.groebner([S.diff(brian,x),S.diff(brian,y)],x,y,order='grevlex')
    require(len(gb.polys)==1 and gb.polys[0].as_expr()==1,'Briancon unit gradient ideal',g)
    details['briancon_gradient_groebner_basis']=['1']

PILOT_WEIGHTS={
 (0,0):S.Integer(1),(3,6):-S.Rational(1,4),(4,5):-S.Rational(1,6),
 (5,9):d/8,(6,8):d/12,(6,11):c/8,(6,12):S.Rational(7,40),
 (7,10):-c/24,(7,12):-d**2/16,(8,10):S.Rational(1,12),
 (8,11):-d**2/24,(8,14):-7*c*d/48,(9,13):c*d/16}

def functional(poly: S.Expr, weights: dict[tuple[int,int], S.Expr]=PILOT_WEIGHTS) -> S.Expr:
    pp=S.Poly(poly,x,y)
    return S.expand(sum(weight*pp.coeff_monomial(x**i*y**j) for (i,j),weight in weights.items()))

def cas() -> None:
    g='cas'
    p=x**4*y**6+x+y+c*x*y+d*x**2*y**3
    for k in range(7):
        for ell in range(10):
            q=x**k*y**ell
            native=jac(p,q)
            zero(native-sparse_jac(p,q),'pilot independent native differentiation',g)
            zero(functional(native),'declared full mate column',g)
    zero(functional(S.Integer(1))-1,'pilot normalization',g)
    witness=x**6*y**13
    val=functional(jac(p,witness))
    zero(val-S.Rational(91,40),'undeclared support witness',g)
    require(val!=0,'pilot is not an unrestricted mate dual',g)
    altered=dict(PILOT_WEIGHTS); del altered[(3,6)]
    require(functional(jac(p,x**3*y**7),altered)!=0,'deleted-row mutation detected',g)
    details['pilot']={'declared_columns':70,'undeclared_monomial':'x^6*y^13',
                      'dual_value':'91/40','parameters':'all complex c,d'}

def homogeneous(poly: S.Expr, degree: int) -> S.Expr:
    return S.expand(sum(a*x**i*y**j for (i,j),a in S.Poly(poly,x,y).terms() if i+j==degree))

def local_primitive(p: S.Expr, order: int) -> S.Expr:
    """Polynomial Q of degree <=order+1 with J(P,Q)=1 mod (x,y)^(order+1)."""
    ax=S.diff(p,x).subs({x:0,y:0}); by=S.diff(p,y).subs({x:0,y:0})
    if ax != 0:
        st_to_xy={x:z/ax-by*t,y:ax*t}; sxy=ax*x+by*y; txy=y/ax
    elif by != 0:
        st_to_xy={x:-by*t,y:z/by}; sxy=by*y; txy=-x/by
    else:
        raise ValueError('The origin is critical; the finite-jet theorem does not apply')
    q=S.Integer(0)
    for n in range(order+1):
        residual=homogeneous(1-jac(p,q),n)
        if residual == 0:
            continue
        rt=S.expand(residual.subs(st_to_xy,simultaneous=True))
        corr=S.integrate(rt,t)
        q=S.expand(q+corr.subs({z:sxy,t:txy},simultaneous=True))
    return q

def dual() -> None:
    g='dual'
    for p in [x+y**2,2*x+3*y+x*y+x**3, y+x**2+x*y**2]:
        for order in [0,1,3,5]:
            q=local_primitive(p,order)
            require(S.Poly(q,x,y).total_degree()<=order+1,'primitive degree bound',g)
            residual=S.Poly(jac(p,q)-1,x,y)
            require(all(i+j>=order+1 for (i,j),a in residual.terms() if a!=0),
                    'all native jets retained',g)
    p=x**4*y**6+x+y
    q=local_primitive(p,18)
    q10=homogeneous(q,10); q19=homogeneous(q,19)
    zero(q-y-q10-q19,'only the predicted correction degrees occur',g)
    require(S.Poly(q,x,y).total_degree()==19,'pilot local primitive degree',g)
    weights0={key:val.subs({c:0,d:0}) for key,val in PILOT_WEIGHTS.items()}
    zero(functional(jac(p,q),weights0)-1,'finite local primitive contradicts unrestricted dual',g)
    residual=S.Poly(jac(p,q)-1,x,y)
    require(all(i+j>=19 for (i,j),a in residual.terms() if a!=0),'pilot jet order',g)
    require(S.Poly(q,x,y).degree(y)>9,'primitive lies outside the certified native cap',g)
    critical=x**2+y**2
    for mon in [x,y,x*y,x**3*y**2]:
        zero(jac(critical,mon).subs({x:0,y:0}),'critical-origin evaluation dual',g)
    try:
        local_primitive(critical,1)
    except ValueError:
        require(True,'critical-origin guard rejected',g)
    else:
        raise AssertionError('Critical origin incorrectly admitted')
    details['pilot_local_primitive']={'parameters':{'c':0,'d':0},'degree':19,
                                    'q10':str(q10),'q19':str(q19),
                                    'first_residual_total_degree':min(i+j for (i,j),a in residual.terms() if a!=0)}

SECTIONS: dict[str,Callable[[],None]]={'core':core,'prefix':prefix,'collision':collision,'historical':historical,'cas':cas,'dual':dual}

def main() -> None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--section',choices=['all',*SECTIONS],default='all')
    ap.add_argument('--output',type=Path,default=Path(__file__).with_name('results')/'verification.json')
    args=ap.parse_args()
    start=time.monotonic()
    selected=SECTIONS if args.section=='all' else {args.section:SECTIONS[args.section]}
    times={}
    for name,fn in selected.items():
        ts=time.monotonic(); fn(); times[name]=round(time.monotonic()-ts,6)
    result={'status':'EXACT-COMPUTATION','terminal_verdict':'OPEN',
            'scope':'standalone exact regression; not a full repository gate or independent proof review',
            'python':platform.python_version(),'sympy':S.__version__,
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'section':args.section,'assertions':checks,'total_assertions':sum(checks.values()),
            'seconds':round(time.monotonic()-start,6),'section_seconds':times,'details':details}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:result[k] for k in ['status','terminal_verdict','assertions','total_assertions','seconds']},indent=2))

if __name__=='__main__':
    main()
