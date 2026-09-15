#!/usr/bin/env python3
"""Exact all-parameter s=1 certificate, independently from the square.
Predictions: high rows eliminate uniquely; resultants have degrees 105,101;
their gcd has ONLY the displayed inadmissible factors. No Groebner basis.
--emit PATH writes all expanded certificate polynomials as canonical terms.
"""
from __future__ import annotations
import argparse, hashlib, json, signal, time
from pathlib import Path
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

START=time.monotonic(); CHECKS=0

def check(label, value):
    global CHECKS
    if not bool(value): raise AssertionError(label)
    CHECKS+=1
    print('PASS:',label,flush=True)

def zero(expr): return s.cancel(expr)==0

def canonical(poly):
    return [[list(mon),str(co)] for mon,co in poly.terms()]

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--emit',type=Path)
    args=parser.parse_args()
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('55-second cap')))
        signal.alarm(55)
    theta=s.Symbol('theta'); ht=s.Symbol('h')
    K=QQ.frac_field(theta)
    R,z,h=ring('z,h',K)
    r=K.from_sympy((6*theta**2-1)/5)
    a=K.from_sympy(1/(4*(1-2*theta)))
    V=z*(z*z+z+h)**2
    def coefficient(poly,n):
        return R.from_dict({(0,j):co for (i,j),co in poly.items() if i==n})
    def square(U,b):
        W=U-V/4-b/6
        return 6*W*W-4*U*(U+r*z*U.diff(z))-b*b/6+b*V
    U=R.ground_new(a)*z**5
    check('leading row vanishes identically',coefficient(square(U,R.zero),10)==0)
    pivots=[]
    for j in (4,3,2,1):
        pivot=(4-4*r*(5+j))*a-3
        rest=coefficient(square(U,R.zero),5+j)
        uj=-rest/pivot
        U+=uj*z**j
        check(f'high row {5+j} solved',coefficient(square(U,R.zero),5+j)==0)
        pivots.append(str(s.factor(K.to_sympy(pivot))))
    beta=(2-20*r)*a-K(3)/2
    check('last scalar pivot is 3 theta',zero(K.to_sympy(beta)-3*theta))
    b=-coefficient(square(U,R.zero),5)/beta
    U+=b
    E=square(U,b)
    check('only the exact residual rows 1 through 4 remain',all(1<=i<=4 for i,j in E))
    quot,rem=divmod(coefficient(E,1),b)
    check('first residual is polynomially divisible by b',rem==0)
    def integer_numerator(poly):
        numerator,denominator=s.cancel(poly.as_expr()).as_numer_denom()
        check('clearing only scalar denominators',not denominator.has(ht))
        return s.Poly(numerator,ht,theta,domain=QQ)
    P=integer_numerator(quot)
    Q3=integer_numerator(coefficient(E,3))
    Q4=integer_numerator(coefficient(E,4))
    check('exact input bidegrees',(P.degree(ht),P.degree(theta),Q3.degree(ht),Q3.degree(theta),Q4.degree(ht),Q4.degree(theta))==(2,17,3,27,3,25))
    R3=s.Poly(s.resultant(P.as_expr(),Q3.as_expr(),ht),theta,domain=QQ)
    R4=s.Poly(s.resultant(P.as_expr(),Q4.as_expr(),ht),theta,domain=QQ)
    check('exact resultant degrees',(R3.degree(),R4.degree())==(105,101))
    expected=(2*theta-1)*(3*theta-2)**2*(6*theta-1)**2*(6*theta**2-1)**6*(14*theta**2-10*theta+1)**3*(24*theta**2-15*theta+1)**6*(54*theta**2-30*theta+1)**12
    gcd=R3.gcd(R4).monic()
    check('exact uniform resultant gcd',gcd==s.Poly(expected,theta).monic())
    check('gcd divides first resultant',R3.rem(gcd).is_zero)
    check('gcd divides second resultant',R4.rem(gcd).is_zero)
    check('remaining resultant factors coprime',R3.exquo(gcd).gcd(R4.exquo(gcd)).degree()==0)
    for A,B,C in [(14,10,1),(24,15,1),(54,30,1)]:
        check(f'quadratic unit bound {A},{B},{C}',A>B and C>0)
    # Independent original-y replay at valid integer r=19, k=10, d=48,
    # both rational leading roots theta=+4,-4, with every h retained.
    y=s.Symbol('y')
    for tval in (4,-4):
        Uf=U.as_expr().subs(theta,tval).subs(s.Symbol('z'),y**19)
        bf=b.as_expr().subs(theta,tval)
        Af=y*Uf
        q=y**10*(y**38+y**19+ht)
        original=6*(Af-q*q/4-bf*y/6)**2-4*y*Af*s.diff(Af,y)-bf*bf*y*y/6+bf*y*q*q
        replay=y*y*E.as_expr().subs(theta,tval).subs(s.Symbol('z'),y**19)
        check(f'independent original square, theta={tval}',s.Poly(s.expand(original-replay),y,ht).is_zero)
    payload={'scope':'s=1, r>=3 odd, m=eta=0, b!=0; p normalized to 1',
             'variables':['h','theta'],'pivots':pivots,
             'P':canonical(P),'Q3':canonical(Q3),'Q4':canonical(Q4),
             'resultant_Q3':canonical(R3),'resultant_Q4':canonical(R4),
             'gcd_factors':str(expected),'gcd':canonical(gcd)}
    digest=hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    print('CERTIFICATE_SHA256',digest,flush=True)
    if args.emit:
        args.emit.parent.mkdir(parents=True,exist_ok=True)
        args.emit.write_text(json.dumps(payload,indent=2)+'\n')
    if hasattr(signal,'SIGALRM'): signal.alarm(0)
    print(f'PASS: {CHECKS} exact checks; {time.monotonic()-START:.3f} seconds',flush=True)

if __name__=='__main__': main()
