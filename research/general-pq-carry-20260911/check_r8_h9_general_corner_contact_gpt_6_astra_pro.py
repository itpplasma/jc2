#!/usr/bin/env python3
"""Contact audits; imports the independently executable endpoint checker."""
from __future__ import annotations
import math
import time
import sympy as S
import check_r8_h9_general_corner_gpt_6_astra_pro as B

require, equal, jac = B.require, B.equal, B.jac
u,t,d,z = B.u,B.t,B.d,B.z


def contact(pp: int, mm: int, EE: int):
    if pp < 1 or mm < 2 or EE < 2 or math.gcd(pp,mm) != 1:
        raise ValueError('Contact parameters violate Proposition 7')
    bb, aa = mm*EE-1, mm*(EE-1)-1
    nn = pp*bb
    X = d**bb*t**aa
    coeff = [S.Integer(1)]
    for k in range(1, pp*EE+1):
        coeff.append(coeff[-1]*S.Rational(mm*(pp*EE-k+1),mm*k-pp))
    H = d*t*(1+X)
    K = t**pp*sum(c*X**k for k,c in enumerate(coeff))
    return H,K,nn,coeff[-1]


for pp,mm,EE in [(1,2,2),(1,3,3),(2,3,2),(3,2,2)]:
    H,K,nn,last = contact(pp,mm,EE)
    equal(jac(H,K,d,t), pp*t**pp, 'Full contact-family Jacobian')
    require(math.gcd(mm,nn) == 1, 'Contact indices coprime')
    require((pp+1)*EE-(EE-1) > EE-1, 'Contact pole budget')
    if (pp,mm,EE) == (2,3,2):
        X = d**5*t*t
        equal(K,t*t*(1+12*X+27*X**2+S.Rational(162,7)*X**3
                       +S.Rational(243,35)*X**4),'Literal d=4 contact')
    Hs = S.expand(H.subs(d,u-1+t**(-1)))
    Ks = S.expand(K.subs(d,u-1+t**(-1)))
    equal(jac(Hs,Ks,u,t), pp*t**pp, 'Full sheared-polar contact Jacobian')
    def laurent_row(poly, exponent):
        return S.expand(poly).coeff(t,exponent)
    equal(laurent_row(Hs,-mm),1,'Constant bottom coefficient H')
    equal(laurent_row(Ks,-nn),last,'Constant bottom coefficient K')
    equal(laurent_row(Hs,mm*(EE-1)),(u-1)**(mm*EE),'Retained top H')
    require(laurent_row(Hs,mm*(EE-1)).subs(u,0) != 0,
            'Polar control is rejected by origin descent')
    Hrat = H.subs({d:u**(-pp),t:u*z},simultaneous=True)
    Krat = K.subs({d:u**(-pp),t:u*z},simultaneous=True)
    equal(jac(Hrat,Krat,u,z),-pp*pp*z**pp,
          'Rational pullback has exact source despite failing regularity')
    numerator,denominator = S.fraction(S.cancel(Hrat))
    require(S.degree(denominator,u) > 0,
            'Theorem 6 pole obstruction is visible')

# Independent bounded primitive-normal enumeration, not a proof by cases.
orientations = set()
for mm in range(2,9):
    for nn in range(mm+1,15):
        if math.gcd(mm,nn) != 1:
            continue
        for pp in range(1,7):
            for bb in range(2,15):
                for aa in range(1,bb):
                    if math.gcd(aa,bb) != 1:
                        continue
                    num=(pp+1)*bb-aa
                    if num % (mm+nn):
                        continue
                    DD=num//(mm+nn)
                    if DD <= 0:
                        continue
                    for eps in [0,1]:
                        ii_num=mm*DD+aa*eps
                        jj_num=nn*DD+aa*(1-eps)
                        if ii_num%bb or jj_num%bb:
                            continue
                        ii,jj=ii_num//bb,jj_num//bb
                        if ii<1 or jj<1 or ii+jj!=pp+1:
                            continue
                        for EE in range(1,15):
                            if (mm*EE-eps)%bb or (nn*EE-1+eps)%bb:
                                continue
                            if (aa*EE+DD)%bb:
                                continue
                            WW=(aa*EE+DD)//bb
                            if WW <= 0:
                                continue
                            orientations.add(eps)
                            require((pp+1)*EE-WW>WW,
                                    'Both-orientation contact pole inequality')
require(orientations == {0,1},'Both contact orientations audited')

print(f'PASS CONTACT: {B.CHECKS} cumulative exact audits; {time.monotonic()-B.START:.3f} s.')
print('SCOPE: separated rational completions only; universal H9 is not proved.')
