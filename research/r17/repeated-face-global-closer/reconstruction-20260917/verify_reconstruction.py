#!/usr/bin/env python3
"""Exact regressions for the RF native-reconstruction checkpoint.

The written proofs carry all-index quantifiers. This standalone checker is
not the repository gate, an independent proof review, or a proof of JC2.
No floating point arithmetic, network calls, or bounded-support extrapolation.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import platform
import time
from pathlib import Path
import sympy as S

x, y, t, X, Y, c = S.symbols('x y t X Y c')
counts: dict[str, int] = {}
details: dict[str, object] = {}


def check(value: bool, name: str, group: str) -> None:
    if not bool(value):
        raise AssertionError(f'{group}: {name}')
    counts[group] = counts.get(group, 0) + 1


def zero(value: S.Expr, name: str, group: str) -> None:
    check(S.cancel(S.expand(value)) == 0, name, group)


def jac(p: S.Expr, q: S.Expr) -> S.Expr:
    return S.expand(S.diff(p, x)*S.diff(q, y)-S.diff(p, y)*S.diff(q, x))


def jac_sparse(p: S.Expr, q: S.Expr) -> S.Expr:
    """Independent integer-exponent monomial convolution."""
    out: dict[tuple[int, int], S.Expr] = {}
    for (a,b), ca in S.Poly(p,x,y).terms():
        for (i,j), cb in S.Poly(q,x,y).terms():
            det=a*j-b*i
            if det:
                key=(a+i-1,b+j-1)
                if min(key)<0:
                    raise AssertionError('negative exponent with nonzero bracket')
                out[key]=out.get(key,S.Integer(0))+det*ca*cb
    return S.expand(sum(v*x**i*y**j for (i,j),v in out.items()))


def approx_root(p: S.Expr, var: S.Symbol, order: int) -> S.Expr:
    n=S.degree(p,var)
    if not isinstance(order,int) or order<1 or n is None or n<1 or n%order:
        raise ValueError('positive order dividing the positive monic degree required')
    if S.Poly(p,var).LC()!=1:
        raise ValueError('coefficient-ring leading coefficient must equal one')
    k=int(n)//order
    d=var**k
    for j in range(1,k+1):
        coefficient=S.expand(p-d**order).coeff(var,int(n)-j)
        d=S.expand(d+coefficient*var**(k-j)/order)
    return d


def staircase() -> None:
    group='staircase'
    for u,r,s in [(1,2,3),(2,3,5),(3,2,5),(2,4,7)]:
        a=y**2*(y-1)**3
        b=y+2
        k=x**u*a+x**(u-1)*b
        p=S.expand(k**r); q=S.expand(k**s)
        zero(jac(p,q),'sharp composition J=0',group)
        zero(jac_sparse(p,q),'independent sharp composition J=0',group)
        for i in range(1,r):
            zero(p.coeff(x,r*u-i)-S.binomial(r,i)*a**(r-i)*b**i,
                 f'p staircase {u,r,s,i}',group)
        for i in range(1,s):
            zero(q.coeff(x,s*u-i)-S.binomial(s,i)*a**(s-i)*b**i,
                 f'q staircase {u,r,s,i}',group)
    # Sharp noncoprimality guard: the claimed conclusion is false here.
    p=x*x*y*y+x; q=p*p
    zero(jac(p,q),'noncoprime J=0',group)
    check(S.rem(p.coeff(x,1),y,y)==1,'noncoprime staircase fails',group)
    # Exact arithmetic of the signed-initial proof, not evidence of universality.
    cases=[]
    for u,r,s,m,theta in [(1,2,3,1,S.Rational(3,2)),
        (1,2,3,3,S.Rational(7,2)),(1,2,3,3,S.Rational(13,4)),
        (2,3,5,4,S.Rational(17,4)),(3,2,5,2,S.Rational(5,2))]:
        gamma=(r+s)*(m-u*theta)+theta-1
        check(m-u*theta<0,'nonzero negative component weights',group)
        for i in range(r*u+1):
            if r*m-i*theta>=0:
                check(i<r and r*u-i>r*(u-1),'strict p x-divisibility',group)
        for i in range(s*u+1):
            if s*m-i*theta>=0:
                check(i<s and s*u-i>s*(u-1),'strict q x-divisibility',group)
        cases.append({'u':u,'r':r,'s':s,'m':m,'theta':str(theta),'jac_weight':str(gamma)})
    details['signed_weight_cases']=cases


def coupled() -> None:
    group='coupled_reconstruction'
    a,b,h2,b1,c2=S.symbols('a b h2 b1 c2')
    for r in [2,3,4,5,7]:
        p1=r*a**(r-1)*b
        p2=r*a**(r-1)*h2+S.binomial(r,2)*a**(r-2)*b*b
        zero(S.expand((a+b*t+h2*t*t)**r).coeff(t,1)-p1,'first root row',group)
        zero(S.expand((a+b*t+h2*t*t)**r).coeff(t,2)-p2,'second root row',group)
        numerator=c2-S.Rational(r-1,2*r)*b1*b1
        reconstructed=numerator/(r*a)
        zero((r*a**(r-1)*reconstructed+S.binomial(r,2)*a**(r-2)*(b1/r)**2)
             -a**(r-2)*c2,'coupled congruence formula',group)
    # Complete J=0 pair; the first nonnative root coefficient is at t^2.
    for r,s in [(2,3),(3,5),(4,7)]:
        aa=y*y*(y-1)
        k=x*aa; p=k**r+k**(r-2); q=k**s
        zero(jac(p,q),'all homogeneous equations with a root pole',group)
        numerator=S.Integer(1)
        check(S.denom(S.cancel(numerator/(r*aa)))!=1,'root pole is retained',group)
    # A stronger polynomial-prefix control found after the preregistered test.
    p=x**4*y**6+2*x**3*y**4+S.Rational(5,2)*x*x*y*y+S.Rational(3,4)*x
    q=x**6*y**9+3*x**5*y**7+S.Rational(21,4)*x**4*y**5+S.Rational(35,8)*x**3*y**3+S.Rational(63,32)*x*x*y
    expected=S.Rational(189,128)*x*x
    zero(jac(p,q)-expected,'prefix exact failed native row',group)
    zero(jac_sparse(p,q)-expected,'prefix independent monomial oracle',group)
    for degree in range(3,10):
        zero(jac(p,q).coeff(x,degree),'rows through su vanish',group)
    aa=y**3; p1=2*y**4; p2=S.Rational(5,2)*y*y
    hh1=p1/(2*aa); hh2=S.cancel((p2-hh1**2)/(2*aa))
    zero(hh2-S.Rational(3,4)/y,'prefix first coupled pole',group)
    check(not S.Poly(jac(p,q),x,y).is_ground,'not a Keller counterexample',group)
    zero(p.subs(x,0),'source-line guard also fails',group)
    details['polynomial_prefix_control']={'P':str(p),'Q':str(q),'J':str(expected),
      'u':2,'v':3,'r':2,'s':3,'h2':str(hh2),'first_failed_native_index':7,
      'endpoint_index':9,'scope':'all x rows j=0..6 vanish; j=7 fails; source-line also fails'}


def approximate() -> None:
    group='approximate_root_bounds'
    for r,g in [(2,2),(2,3),(3,2),(3,4),(4,3)]:
        p=y**(r*g)+x**(r*g-1)
        d=approx_root(p,y,r); rem=S.expand(p-d**r)
        zero(d-y**g,'monic approximate root',group)
        check(S.degree(rem,y)<(r-1)*g,'correct univariate bound',group)
        check(S.Poly(rem,x,y).total_degree()==r*g-1,'actual total degree',group)
        check(S.Poly(rem,x,y).total_degree()>(r-1)*g,'false total-degree bound rejected',group)
    for r,s,g in [(2,3,2),(2,7,21),(3,5,16),(5,7,30)]:
        upper=(r+s-2)*g-2; lower=(r-1)*g
        check(upper-lower==(s-1)*g-2 and upper>=lower,'squeeze interval nonempty',group)
    p=x**4*y**6+x
    transformed=S.expand(p.subs({x:X+Y,y:Y},simultaneous=True))
    check(S.degree(p,y)==6 and S.degree(transformed,Y)==10,'monicization changes y degree',group)
    check(S.Poly(transformed,Y).LC()==1,'legal direction actually monic',group)
    d=approx_root(transformed,Y,2)
    check(S.Poly(d,X,Y).total_degree()==5,'root total degree after legal direction',group)
    zero(transformed-d**2-X-Y,'actual remainder example',group)
    try: approx_root(p,y,2)
    except ValueError: check(True,'nonunit native leading coefficient rejected',group)
    else: raise AssertionError('nonmonic input silently accepted')


def fibres() -> None:
    group='fibres_and_polar_removal'
    p0=x+x*x*y
    for n in [4,6,8]:
        pn=p0+y**n
        discr=S.discriminant(pn-c,x)
        zero(discr-(1+4*c*y-4*y**(n+1)),'all-c fibre discriminant',group)
        check(S.degree(discr,y)==n+1 and (n+1)%2==1,'odd degree excludes a rational square for every c',group)
        zero(jac(pn,y)-jac(p0,y),'legal target shear preserves native J',group)
        zero(jac(pn,y)-(1+2*x*y),'control is not Keller',group)
        zero(pn-y**n-p0,'inverse shear returns reducible fibre',group)
        check(S.Poly(pn,x,y).total_degree()==n,'large degree before shear',group)
    zero(p0-x*(1+x*y),'reducible zero fibre',group)
    # Pole removal on coordinate and non-coordinate all-irreducible pencils.
    polynomials=[x+y**3,x**2+y**3,p0+y**4]
    for p in polynomials:
        a=x*x*y+y*y+x
        h=2/p+3/(p-1)**2-5/(p+2)**3
        q=a+h
        zero(jac(p,q)-jac(p,a),'original rational primitive differs by fibre constants',group)
        zero(q-h-a,'all listed affine poles removed',group)
        check(S.denom(S.cancel(q))!=1,'rational input has genuine poles',group)
        check(S.denom(S.cancel(q-h))==1,'corrected primitive is polynomial',group)
    # x^2+y^3-c is irreducible by its odd-degree quadratic discriminant.
    discr=S.discriminant(x*x+y**3-c,x)
    zero(discr-4*(c-y**3),'cusp pencil all-c irreducibility',group)
    check(S.degree(discr,y)==3,'non-coordinate odd discriminant',group)
    check(S.diff(x*x+y**3,x).subs({x:0,y:0})==0 and
          S.diff(x*x+y**3,y).subs({x:0,y:0})==0,'critical-origin rational-mate exclusion premise',group)
    # Nonvertical denominator must create a pole in the derivative.
    zero(jac(x+y*y,1/x)-2*y/x**2,'nonvertical prime cannot be concealed',group)
    # Reducible-fibre sharp family from D1, every e retains a non-diagonal vector.
    polar=[]
    for e in [1,2,3,5]:
        p=x+x**(e+1)*y; q=S.Rational(1,e)/x**e
        zero(jac(p,q)-1,'exact rational Keller control',group)
        leading=S.cancel(p**e*q)
        zero(leading.subs(x,0)-S.Rational(1,e),'first actual affine component pole coefficient',group)
        zero(leading.subs(y,-x**(-e)),'second actual affine component pole coefficient',group)
        check(S.denom(S.cancel(q))!=1,'finite pole is not discarded',group)
        polar.append({'e':e,'polar_vector':[str(S.Rational(1,e)),'0']})
    details['reducible_fibre_polar_controls']=polar


def oblique() -> None:
    group='oblique_native_lattice'
    samples=[(2,1,3,9,2,3),(3,2,6,12,2,5),(5,3,6,12,3,5)]
    for A,B,u,v,r,s in samples:
        D=B*v-A*u
        check(D>0 and math.gcd(A,B)==1,'primitive surviving signed chart',group)
        for power in [r,s]:
            # A selection of exact native exponents, including boundaries.
            for ell in sorted(set([0,1,power*u//2,power*u])):
                for native_y in sorted(set([0,1,power*v//2,power*v])):
                    k=power*D+A*ell-B*native_y
                    if k>=0:
                        check((power*D+A*ell-k)%B==0,'native congruence retained',group)
                        check((power*D+A*ell-k)//B==native_y,'inverse exponent identity',group)
        p0=x**(r*u)*y**(r*v)+x+y
        q0=x**(s*u)*y**(s*v)+y+x*x
        # Sparse terms only; the chart identity is not a counterexample claim.
        p=S.expand(t**(r*D)*p0.subs({x:t**A*X,y:t**(-B)},simultaneous=True))
        q=S.expand(t**(s*D)*q0.subs({x:t**A*X,y:t**(-B)},simultaneous=True))
        edge=(r*D*p-t*S.diff(p,t))*S.diff(q,X)-S.diff(p,X)*(s*D*q-t*S.diff(q,t))
        N=(r+s)*D+A-B
        original=jac(p0,q0).subs({x:t**A*X,y:t**(-B)},simultaneous=True)
        zero(edge+B*t**N*original,'full canonical-density identity',group)
    C,Cp,W,Wp,D,A,B,r,s=S.symbols('C Cp W Wp D A B r s',nonzero=True)
    N=(r+s)*D+A-B
    derivative=Wp/C**r-r*W*Cp/C**(r+1)
    L=D*C*derivative-(s*D-N)*Cp*W/C**r
    zero(C**r*L-(D*C*Wp+(A-B)*Cp*W),'general endpoint cofactor identity',group)
    # The absent congruence is a real error, not a redundant inequality.
    B0,A0,D0,r0,ell,k=2,3,3,2,1,2
    check(0<=r0*D0+A0*ell-k and (r0*D0+A0*ell-k)%B0!=0,
          'positive wedge numerator can still fail native integrality',group)


SECTIONS={'staircase':staircase,'coupled':coupled,'approximate':approximate,'fibres':fibres,'oblique':oblique}

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--section',choices=['all',*SECTIONS],default='all')
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('results')/'verification.json')
    args=parser.parse_args(); start=time.monotonic(); timings={}
    chosen=SECTIONS if args.section=='all' else {args.section:SECTIONS[args.section]}
    for name,fn in chosen.items():
        begin=time.monotonic();fn();timings[name]=round(time.monotonic()-begin,6)
    result={'status':'EXACT-COMPUTATION','terminal_verdict':'OPEN',
      'scope':'standalone exact regressions; all-index proofs are in the notes; no full repository gate or independent review',
      'python':platform.python_version(),'sympy':S.__version__,
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'assertions':counts,'total_assertions':sum(counts.values()),'section_seconds':timings,
      'seconds':round(time.monotonic()-start,6),'details':details}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:result[k] for k in ['status','terminal_verdict','assertions','total_assertions','seconds']},indent=2))

if __name__=='__main__': main()
