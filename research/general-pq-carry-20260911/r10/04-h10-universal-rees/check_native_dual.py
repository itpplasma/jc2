#!/usr/bin/env python3
"""Exact regression controls for 04-native-source-dual-and-full-mark-control.md.
Predictions were committed in that note before this checker was executed.
No project-checker import, network, floating point, or Groebner basis.
These controls do not establish all-strata source survival or universal H10.
"""
from __future__ import annotations
import sympy as sp

u,t,x,y,X,z = sp.symbols('u t x y X z')
COUNT=0


def check(name: str, condition: bool) -> None:
    global COUNT
    if not bool(condition):
        raise AssertionError('FAIL: '+name)
    COUNT+=1
    print('PASS:',name)


def zero(expr) -> bool:
    return sp.cancel(expr)==0


def infinity_coefficient(P, exponent, degree: int):
    """Finite binomial definition at infinity, with the monic branch."""
    poly=sp.Poly(P,u)
    D=poly.degree()
    exponent=sp.Rational(exponent)
    top=exponent*D
    if poly.LC()!=1 or not top.is_Integer:
        raise ValueError('Require monic polynomial and integral top exponent')
    gap=int(top)-degree
    if gap<0:
        return sp.Integer(0)
    unit_tail=sum(poly.nth(D-j)*X**j for j in range(1,min(D,gap)+1))
    finite=sum(sp.binomial(exponent,k)*unit_tail**k for k in range(gap+1))
    return sp.expand(finite).coeff(X,gap)


def rows(expr, variable):
    result={}
    for term in sp.Add.make_args(sp.expand(expr)):
        i=sp.sympify(term.as_powers_dict().get(variable,0))
        if not i.is_Integer:
            raise ValueError('Nonintegral Laurent exponent')
        i=int(i)
        c=sp.cancel(term/variable**i)
        result[i]=result.get(i,0)+c
    return {i:sp.expand(c) for i,c in result.items() if not zero(c)}


def special_pi(H, R, q: int):
    """Direct binomial coefficient for F=R^2*t^8+u*t^4, not a reversion oracle."""
    if q==0:
        raise ValueError('This residue formula requires q!=0')
    value=sp.Integer(0)
    for i,c in rows(H,t).items():
        d=i-q
        if d>=0 and d%4==0:
            k=d//4
            value+=sp.Rational(i,q)*c*sp.binomial(-sp.Rational(q,8),k)*(u/R**2)**k
    return sp.cancel(value)


def main() -> None:
    fixtures=[('d4',4,1,1,0,u*(u-1)**3,u*(-4*u**2+9*u-5)/5),
              ('H5-native',2,1,3,0,u**3*(u-1)**15,u*(-3+5*u-2*u**2)/9),
              ('h2',3,2,1,0,u*(u**2-1)**4,u*(u**2-1)),
              ('h3',5,3,1,0,u*(u**3-1)**3,u*(u**3-1))]
    for name,rho,h,r0,s0,R,E in fixtures:
        W=rho*r0-h*s0; a=rho-h
        dR=int(sp.degree(R,u)); e=int(sp.degree(E,u)); delta=(e-1)//h
        ee=sp.Poly(E,u).LC()
        check(f'eigenface highest-degree equality {name}', a*dR==W*e)
        check(f'exact eigenface differential equation {name}', zero(W*R*sp.diff(E,u)-a*sp.diff(R,u)*E+h*R))
        mismatch=[sp.Poly(E,u).nth(j)-ee*infinity_coefficient(R,sp.Rational(a,W),j)
                  for j in range(1,e)]
        check(f'all pre-source infinity coefficients {name}', all(v==0 for v in mismatch[1:]))
        check(f'first true inhomogeneous coefficient {name}', mismatch[0]==sp.Rational(1,W*delta))
        for m,n in [(2,3),(3,5)]:
            K=m*n-m-n
            C=sp.Poly(sp.expand(-R**K*E),u)
            top=K*dR+e; source=K*dR+1
            b=infinity_coefficient(R,K+sp.Rational(a,W),source)
            check(f'two-row native source dual {name},{m,n}', C.nth(source)-b*C.nth(top)==-sp.Rational(1,W*delta))

    # General lag algebra without a numerical corner substitution.
    K,A,B,h,S,slack,Dr,W,a,M1=sp.symbols('K A B h S slack Dr W a M1')
    I=S*M1+B*a-A
    opposite=(K+S)*M1+B*(K*W+a)-A*(K*Dr+1)
    difference=sp.expand((I-opposite).subs(M1,A*Dr+B*h*slack-B*W))
    check('all-parameter inhomogeneous source lag', difference==-K*B*h*slack)

    H=z*(z-1)**5
    Rfin=z-sp.Rational(5,2)*z**2+sp.Rational(15,7)*z**3-sp.Rational(9,14)*z**4
    check('adapted H5 primitive direct differentiation', zero(3*sp.diff(Rfin,z)*H-2*sp.diff(H,z)*Rfin-H))
    adapted=1-(-sp.Rational(9,14))*(-sp.binomial(sp.Rational(10,3),3))
    check('adapted H5 source dual retains -1/9', adapted==-sp.Rational(1,9))
    check('native and adapted H5 diagnostics not identified', -sp.Rational(1,12)!=adapted)

    # Original plane coefficients, expanded independently of any marked-row formula.
    xx=x*y**4
    ff=(-4*xx**2+9*xx-5)/5
    HH=x*(xx-1)**3
    P=sp.expand(HH**2+x)
    Q=sp.expand(HH**3-4*y*ff)
    for r,component in [(2,P),(3,Q)]:
        terms=sp.Poly(component,x,y).terms()
        support=[ij for ij,c in terms]
        check(f'complete original rectangle size={r}', all(0<=i<=4*r and 0<=j<=12*r for i,j in support))
        check(f'complete starting-weight bound size={r}', all(4*i-j<=4*r for i,j in support))
        face=sum(c*x**i*y**j for (i,j),c in terms if 4*i-j==4*r)
        check(f'entire original starting face size={r}', zero(face-HH**r))
        check(f'strict successor and unique upper vertex size={r}', all(j-2*i<=4*r and (j-2*i<4*r or (i,j)==(4*r,12*r)) for i,j in support))
        check(f'entire highest-y face size={r}', sp.Poly(component,y).nth(12*r)==x**(4*r))
        translated=sp.expand(component.subs({x:1+u*t**4,y:t**(-1)}))
        actual_rows=rows(translated,t)
        check(f'translated bottom exact and constant size={r}', min(actual_rows)==-12*r and actual_rows[-12*r]==1)
        check(f'translated starting face exact size={r}', max(actual_rows)==4*r and zero(actual_rows[4*r]-(u*(u-1)**3)**r))
        inverse=sp.expand(component.subs(x,x+1).subs(x,x-1))
        check(f'exact same-pair inverse source translation size={r}', zero(inverse-component))

    R=u*(u-1)**3
    E=u*(-4*u**2+9*u-5)/5
    F=R**2*t**8+u*t**4
    G=R**3*t**12-4*(E/u)*t**(-1)
    original_F=sp.expand(P.subs({x:u*t**4,y:t**(-1)}))
    original_G=sp.expand(Q.subs({x:u*t**4,y:t**(-1)}))
    check('native F from original polynomial', zero(original_F-F))
    check('native G from original polynomial', zero(original_G-G))
    check('raw polynomial pair satisfies canonical linear source block', zero(special_pi(G,R,-5)+E/(2*R**2)))
    J=sp.expand(sp.diff(F,u)*sp.diff(G,t)-sp.diff(F,t)*sp.diff(G,u))
    jr=rows(J,t)
    check('complete Jacobian has the predicted nonzero high row', max(jr)==15 and zero(jr[15]-12*R**2*(R-u*sp.diff(R,u))) and jr[15]!=0)
    check('complete source remains false despite the canonical block', not zero(J+t**2))
    check('nonlinear diagnostic retains the full-source hypothesis', zero(special_pi(G**2-F**3,R,7)-11*R*E))
    check('nonlinear diagnostic is not the forced Keller value', not zero(special_pi(G**2-F**3,R,7)+R*E))
    Jplane=sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
    check('original-source chain rule detects the same defect', zero(J+t**2*Jplane.subs({x:u*t**4,y:t**(-1)})))
    print(f'{COUNT} PASS; 0 FAIL. Universal H10 remains OPEN.')


if __name__=='__main__':
    main()
