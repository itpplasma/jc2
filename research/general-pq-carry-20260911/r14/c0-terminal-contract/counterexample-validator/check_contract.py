#!/usr/bin/env python3
"""C0 exact bounded regressions. They do not establish universal JC2."""
from __future__ import annotations
import json
from pathlib import Path
import sympy as s
from validate import Field, parse_poly, native_jacobian, expression, validate
x,y,z,t,u,v,a,theta = s.symbols('x y z t u v a theta')
checks = []


def check(name, condition):
    ok = bool(condition)
    checks.append({'name':name,'pass':ok})
    if not ok:
        raise AssertionError(name)


def jac(p,q,A=x,B=y):
    return s.cancel(s.diff(p,A)*s.diff(q,B)-s.diff(p,B)*s.diff(q,A))


def rows(expr):
    return [{'powers':list(m),'coefficient':str(c)} for m,c in s.Poly(s.expand(expr),x,y,domain=s.QQ).terms()]


def decode(F,center,R,H):
    """Exact inverse-image marks: every forbidden exponent is returned."""
    if type(R) is not int or type(H) is not int or H <= 0:
        raise ValueError('Need integer R and positive integer H')
    inv = s.cancel(F.subs(z,(x-center)*t**(-R)))
    # Poly in x over QQ(t) rejects nonpolynomial dependence on x.
    s.Poly(inv,x,domain=s.QQ.frac_field(t))
    terms = s.expand(inv).as_ordered_terms()
    decoded, forbidden = s.S(0), {}
    for term in terms:
        powers = term.as_powers_dict()
        i,e = powers.get(x,s.S(0)),powers.get(t,s.S(0))
        if not i.is_Integer or i < 0 or not e.is_Integer:
            raise ValueError('Not a Laurent polynomial')
        coeff = s.cancel(term/(x**i*t**e))
        if coeff.has(x,t) or not coeff.is_Rational:
            raise ValueError('Not a rational-coefficient Laurent polynomial')
        if e <= 0 and int(e) % H == 0:
            decoded += coeff*x**i*y**(-int(e)//H)
        else:
            forbidden[(int(i),int(e))] = forbidden.get((int(i),int(e)),s.S(0))+coeff
    return s.expand(decoded),{m:s.expand(c) for m,c in forbidden.items() if c!=0},s.expand(inv)


def run():
    P=x+y**2
    Q=y+P**3
    g1=u-(v-u**3)**2
    g2=v-u**3
    check('automorphism left inverse x',s.expand(g1.subs({u:P,v:Q},simultaneous=True)-x)==0)
    check('automorphism left inverse y',s.expand(g2.subs({u:P,v:Q},simultaneous=True)-y)==0)
    check('automorphism right inverse P',s.expand(P.subs({x:g1,y:g2},simultaneous=True)-u)==0)
    check('automorphism right inverse Q',s.expand(Q.subs({x:g1,y:g2},simultaneous=True)-v)==0)
    k=Field({'type':'QQ'})
    native=native_jacobian(parse_poly(rows(P),k),parse_poly(rows(Q),k),k)
    check('independent native convolution',expression(native,k,x,y)==jac(P,Q)==1)
    # Perturbations at different degrees: retain every nonconstant Jacobian row.
    for i,j in [(1,0),(0,2),(2,1),(5,3)]:
        Qbad=Q+x**i*y**j
        n=native_jacobian(parse_poly(rows(P),k),parse_poly(rows(Qbad),k),k)
        check(f'all coefficient rows perturbation {i},{j}',s.expand(expression(n,k,x,y)-jac(P,Qbad))==0)
    for R,H,center in [(1,1,t**2),(-2,2,t**3+t),(6,1,t**8)]:
        chart={x:center+z*t**R,y:t**(-H)}
        F,G=(s.expand(f.subs(chart,simultaneous=True)) for f in (P,Q))
        check(f'chart chain rule {R},{H}',s.cancel(jac(F,G,z,t)+H*t**(R-H-1))==0)
        pp,fp,_=decode(F,center,R,H)
        qq,fq,_=decode(G,center,R,H)
        check(f'chart both decoders {R},{H}',pp==P and s.expand(qq-Q)==0 and not fp and not fq)
    # R13/06 NC3c: complete monomial source but illegal native poles.
    F=t**2*(z**2+1)
    G=t**3*(z**3+s.Rational(3,2)*z)
    check('R13 contact source exactly',jac(F,G,z,t)==-3*t**4)
    pd,fp,pi=decode(F,t**8,6,1)
    qd,fq,qi=decode(G,t**8,6,1)
    check('R13 forbidden y^-6 coefficient one',fp[(0,6)]==1)
    check('R13 both native sources rejected',bool(fp) and bool(fq))
    Pr=s.expand(pi.subs(t,1/y)); Qr=s.expand(qi.subs(t,1/y))
    check('R13 rational native constant Jacobian',jac(Pr,Qr)==3)
    check('R13 rational not native polynomial',not Pr.is_polynomial(x,y) and not Qr.is_polynomial(x,y))
    # Equality at lower angular growth threshold cancels the forbidden mark.
    pp,fp,_=decode(t*z+z**2,t**2,1,1)
    check('strict bound cannot become weak',pp==x**2*y**2-x and not fp)
    try:
        decode(1/(t**2-1)+z,t**2,1,1)
    except ValueError:
        check('rational non-Laurent chart rejected',True)
    else:
        check('rational non-Laurent chart rejected',False)
    _,bad,_=decode(z*t,t**2,1,2)
    check('positive exponent forbidden with H=2',bool(bad))
    _,bad,_=decode(t**-1,t**2,1,2)
    check('deck residue mismatch forbidden',bad.get((0,-1))==1)
    # Darboux rational involution, j=2,d=1.
    c=x*y**2-1
    A=x*c**3; B=x*y*c; V=y/c**2
    check('Darboux identity',s.cancel(jac(A,B)+A)==0)
    check('rational chart constant Jacobian',jac(A,V)==-1)
    check('rational chart involution x',s.cancel(A.subs({x:A,y:V},simultaneous=True)-x)==0)
    check('rational chart involution y',s.cancel(V.subs({x:A,y:V},simultaneous=True)-y)==0)
    check('rational chart is not polynomial',not V.is_polynomial(x,y))
    # Exact low-cap bijection and nilpotent-preserving mark transport.
    Bz=z**2+1; I=-z/2
    check('contact Bezout',s.expand(s.diff(Bz,z)*I+Bz)==1)
    aa,bb,cc,dd=s.symbols('aa bb cc dd')
    e=aa+bb*z+cc*z**2+dd*z**3
    low=s.rem(I*e,Bz,z)
    rem=s.rem(s.diff(Bz,z)*low,Bz,z)
    q=s.div(e-rem,Bz,z)[0]
    check('cap coordinate exact inverse',s.expand(Bz*q+rem-e)==0)
    U=low; VV=(q-s.div(s.diff(Bz,z)*low,Bz,z)[0])/2
    check('defect lift exact',s.expand(s.diff(Bz,z)*U+2*Bz*VV-e)==0)
    # Resonant degree-1 low cap does not have source 1.
    Ur=bb/2-aa*z/2; Vr=aa/2
    check('resonant cap response zero',s.diff(Ur,z)+Vr==0)
    check('uncapped lift violates low cap',s.degree(s.diff(Bz,z)*z,z)==2)
    # Graph substitution retaining all marks: (w-a,w^2) gives a^2, not a.
    w=s.symbols('w')
    gb=s.groebner([w-a,w*w],w,a,order='lex')
    check('nilpotent graph mark retained',gb.reduce(a*a)[1]==0 and gb.reduce(a)[1]!=0)
    check('nullstellensatz kappa-power certificate',s.expand((1-u*a)*(1+u*a)+u**2*a*a)==1)
    # Toeplitz identity is a symbolic theta identity at each tested degree.
    for d in range(2,7):
        BB=z**d+sum((i+1)*z**i for i in range(d))
        cs=[s.Poly(BB,z).nth(d-i) for i in range(d+1)]
        def coeffs(exponent):
            arr=[s.S(1)]
            for r in range(1,d-1):
                arr.append(s.expand(sum(((exponent+1)*i-r)*cs[i]*arr[r-i] for i in range(1,min(r,d)+1))/r))
            return arr
        cp,cw=coeffs(theta/d),coeffs(-theta/d)
        PP=s.Matrix(d-1,d-1,lambda i,j:cp[j-i] if j>=i else 0)
        WW=s.Matrix(d-1,d-1,lambda i,j:cw[j-i] if j>=i else 0)
        HH=s.Matrix(d-1,d-1,lambda i,j:s.Poly(s.diff(z**(j+1),z)-theta/d*s.div(s.diff(BB,z)*z**(j+1),BB,z)[0],z).nth(i))
        zero=lambda M:all(s.expand(vv)==0 for vv in M)
        check(f'Toeplitz inverses d={d}',zero(PP*WW-s.eye(d-1)) and zero(WW*PP-s.eye(d-1)))
        check(f'Toeplitz diagonal d={d}',zero(HH*PP-PP*s.diag(*[i-theta for i in range(1,d)])))
    # Exact factor-index boundary; m=1 is outside actual 1<m<n scope.
    M,S,d=2,3,4
    direct=[(j,kk) for j in range(1,S) for kk in range(1,d) if s.Rational(d*(S-j),M)==kk]
    gg=s.igcd(M,d);q0=M//gg
    corrected=[(S-r*q0,r*d//gg) for r in range(1,min(gg-1,(S-1)//q0)+1)]
    check('resonance list retains k<d bound',sorted(direct)==sorted(corrected) and (1,4) not in corrected)
    # Collision evaluator regressions: none is a Keller counterexample.
    example={'field':{'type':'QQ'},'P':rows(x*x),'Q':rows(y),'kappa':'1','witness':{'type':'collision','points':[['1','0'],['-1','0']]}}
    out=validate(example)
    check('collision true non-Keller rejected',out['equal_images'] and out['distinct_points'] and not out['constant_nonzero_jacobian'] and not out['terminal_certificate'])
    example.update(P=rows(P),Q=rows(Q),witness={'type':'collision','points':[['0','0'],['1','0']]})
    out=validate(example)
    check('Keller automorphism fake collision rejected',out['constant_nonzero_jacobian'] and not out['equal_images'] and not out['terminal_certificate'])
    example['witness']={'type':'collision','points':[['0','0'],['0','0']]}
    out=validate(example)
    check('equal point not collision witness',out['equal_images'] and not out['distinct_points'] and not out['terminal_certificate'])
    example={'field':{'type':'number_field','minimal_polynomial':['-2','0','1']},'P':rows(x*x),'Q':rows(y),'kappa':'1','witness':{'type':'collision','points':[[['0','1'],'0'],[['0','-1'],'0']]}}
    out=validate(example)
    check('number field independent evaluators',out['jacobian_evaluators_agree'] and out['collision_evaluators_agree'] and out['distinct_points'] and out['equal_images'] and not out['terminal_certificate'])
    algebraic=dict(example)
    algebraic.update(P=[{'powers':[1,0],'coefficient':['0','1']},{'powers':[0,2],'coefficient':'1'}],Q=rows(y),kappa=['0','1'])
    out=validate(algebraic)
    check('algebraic Jacobian coefficient independently checked',out['constant_nonzero_jacobian'] and out['jacobian_evaluators_agree'] and out['collision_evaluators_agree'] and not out['equal_images'])
    algebraic['kappa']='1'
    out=validate(algebraic)
    check('wrong algebraic kappa rejected',not out['constant_nonzero_jacobian'] and not out['terminal_certificate'])
    for badspec in [{'type':'number_field','minimal_polynomial':['-1','0','1']},{'type':'GF','p':5}]:
        try:
            Field(badspec)
        except ValueError:
            check(f'invalid field rejected {badspec}',True)
        else:
            check('invalid field rejected',False)
    try:
        parse_poly([{'powers':[0,-1],'coefficient':'1'}],k)
    except ValueError:
        check('negative exponent witness rejected',True)
    else:
        check('negative exponent witness rejected',False)
    try:
        k.coeff(0.5)
    except ValueError:
        check('inexact coefficient rejected',True)
    else:
        check('inexact coefficient rejected',False)
    example['witness']={'type':'generic_degree','degree':2}
    out=validate(example)
    check('unverified degree claim rejected',out['status']=='UNVERIFIED' and not out['terminal_certificate'])
    summary={'passed':len(checks),'failed':0,'checks':checks,'universal_JC2_proved':False,'counterexample_found':False}
    print(json.dumps({k:v for k,v in summary.items() if k!='checks'},indent=2,sort_keys=True))
    return summary

if __name__=='__main__':
    run()
