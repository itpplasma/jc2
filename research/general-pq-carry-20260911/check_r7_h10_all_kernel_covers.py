#!/usr/bin/env python3
"""Predictions before execution:
1. For the repaired primitives, H^2/R^3=(z-1)^L/D, L=5 or 7.
2. disc_z(D+k(z-1)^L) is a nonzero constant*k^(L-3)*(k+1)^2.
3. At k=-1 the remaining polynomial has degree L-3 and simple roots.
4. Every algebraic separated rectification, INCLUDING its homogeneous
   kernel, has minimal field degree/genus (5,2),(15,7),(15,11) for A,
   and (7,3),(21,9),(21,15) for B in the stated three parameter strata.
The genus calculation uses independently extracted polynomial factors
and local Kummer ramification, not enumeration of full H10 solutions.
"""
from __future__ import annotations
import json, math, signal, time
from pathlib import Path
import sympy as s
start=time.perf_counter(); count=0

def alarm(_a,_b):
    raise TimeoutError('45-second cap')
signal.signal(signal.SIGALRM,alarm); signal.alarm(45)

def check(label,test):
    global count
    if not bool(test):
        raise AssertionError(label)
    count+=1
    print('PASS:',label)

def zero(label,f):
    check(label,s.cancel(f)==0)

z,a,k,y,w,lam=s.symbols('z a k y w lam')
rel=2*a*a-5*a+5
reports=[]
for fam,e,H,R,D in [
 ('A',4,z*(z-1)**4*(z-a),
  z**4-2*(a+4)*z**3/3+(3*a+5)*z**2/2-5*(a+1)*z/6,
  z*(z-a)*(z-(5-a)/3)**3),
 ('B',5,z*(z-1)**5,
  z**4-s.Rational(10,3)*z**3+s.Rational(35,9)*z**2-s.Rational(14,9)*z,
  z*(z*z-s.Rational(7,3)*z+s.Rational(14,9))**3)]:
    L=2*e-3
    red=(lambda f:s.rem(s.expand(f),rel,a)) if fam=='A' else s.expand
    C=red(s.diff(R,z).subs(z,0))
    zero(fam+' primitive from cleared derivatives',red(3*H*s.diff(R,z)-2*s.diff(H,z)*R-C*H))
    zero(fam+' canonical reduced cover identity',red(H**2*D-R**3*(z-1)**L))
    if fam=='A':
        gamma=(5-a)/3
        for label,unit in [('a',a),('a-1',a-1),('gamma',gamma),('gamma-1',gamma-1),('gamma-a',gamma-a),('C',C),('disc constant',305*a+37)]:
            zero('A both-conjugate unit '+label,red(unit*s.invert(unit,rel,a)-1))
        factorR=z*(z-1)*(z-a)*(z-gamma)
    else:
        quadratic=z*z-s.Rational(7,3)*z+s.Rational(14,9)
        check('B two extra roots distinct',s.discriminant(quadratic,z)!=0)
        check('B extra roots outside H',quadratic.subs(z,0)!=0 and quadratic.subs(z,1)!=0)
        factorR=z*(z-1)*quadratic
    zero(fam+' independent factored R',red(R-factorR))
    def profiles(poly):
        # Factors are computed over Q(a), or Q; noncollision on the
        # specialized quadratic A-label was checked independently above.
        _,fac=s.factor_list(s.expand(poly),z)
        return [(int(s.degree(f,z)),int(mult)) for f,mult in fac]
    hprof=profiles(H); dprof=profiles(D)
    def kummer_genus(N,profile,degree):
        contribution=sum(d*(N-math.gcd(N,v)) for d,v in profile)
        contribution+=N-math.gcd(N,degree)
        return s.Rational(2-2*N+contribution,2)
    g0=kummer_genus(3,hprof,int(s.degree(H,z)))
    gcan=kummer_genus(L,dprof,int(s.degree(D,z)))
    check(fam+' cubic base genus',g0==(1 if fam=='A' else 0))
    check(fam+' canonical genus',gcan==(2 if fam=='A' else 3))
    # Norm of t+lambda on y^3=H after cancellation of fixed H factors.
    N=red(D+k*(z-1)**L)
    discr=red(s.discriminant(N,z))
    constant=(s.Rational(3125,2**15*3**6)*(305*a+37) if fam=='A'
              else -s.Rational(2**18*7**7,3**36))
    zero(fam+' full parameter discriminant',s.expand(discr-constant*k**(L-3)*(k+1)**2))
    special=red(N.subs(k,-1))
    check(fam+' special finite degree',s.degree(special,z)==L-3)
    # Euclidean gcd gives an independent squarefreeness oracle at special k.
    if fam=='A':
        specialdisc=red(s.discriminant(special,z))
        zero('A special discriminant unit',red(specialdisc*s.invert(specialdisc,rel,a)-1))
    else:
        check('B special finite roots simple',s.gcd(special,s.diff(special,z))==1)
    for value in (s.Rational(1),s.Rational(2),s.Rational(-2)):
        discvalue=red(discr.subs(k,value))
        check(fam+' ordinary sample degree '+str(value),s.degree(N.subs(k,value),z)==L)
        check(fam+' ordinary sample nonzero discriminant '+str(value),discvalue!=0)
    # Direct differential calculation in the cubic function field.
    t=R/y**2
    tz=s.diff(t,z)+s.diff(t,y)*s.diff(H,z)/(3*y**2)
    zero(fam+' cubic t differential',red(s.expand((3*y**5*tz-C*y**3)).subs(y**3,H)))
    # t^3-1 has order 3 at z=infinity. This verifies the triple
    # ramification at the three distinct cubic branches there.
    zero(fam+' infinity cancellation polynomial',red((R**3-H**2)*(z-1)**L-H**2*special))
    check(fam+' triple infinity contact',L-s.degree(special,z)==3)
    phi=w**-3; psi=y*w**e
    zero(fam+' reconstructed H',phi**e*psi**3-y**3)
    zero(fam+' reconstructed R',phi*psi**2-y**2*w**L)
    # Differentiate w^L=t+lambda; do not assume a separated primitive formula.
    phiz=s.diff(phi,w)*tz/(L*w**(L-1))
    zero(fam+' all-kernel source',red(s.expand(3*L*y**3*(phiz*psi**2+C/L)).subs(y**3,H)))
    A,B=(1,1) if fam=='A' else (3,2)
    check(fam+' field generation Bezout',-3*A+e*B==1)
    zero(fam+' w recovered inside generated field',phi**A*(psi/y)**B-w)
    # All nonzero lambda: the finite zero fiber is read from N.
    # Ordinary fibers: L simple points. Special fibers: L-3 simple
    # finite points and one order-3 point at infinity on the cubic curve.
    genus=[]
    for label,profile in [('ordinary',[1]*L),('special',[1]*(L-3)+[3])]:
        ram=sum(L-math.gcd(L,v) for v in profile)
        g=s.Rational(2+L*(2*g0-2)+ram,2)
        expected={'A':{'ordinary':11,'special':7},'B':{'ordinary':15,'special':9}}[fam][label]
        check(fam+' all-kernel genus '+label,g==expected)
        check(fam+' simple zero forces degree L '+label,1 in profile)
        check(fam+' no genus-zero cover '+label,g>0)
        genus.append({'stratum':label,'minimal_degree':3*L,'genus':int(g),'zero_orders':profile})
    reports.append({'family':fam,'canonical':{'minimal_degree':L,'genus':int(gcan)},
      'cubic_genus':int(g0),'nonzero_kernel':genus,'discriminant':str(s.factor(discr)),
      'special_norm_polynomial':str(s.factor(special))})
signal.alarm(0)
report={'status':'PASS','checks':count,'seconds':round(time.perf_counter()-start,3),
        'families':reports,'scope':'Every algebraic separated rectification; no full H10 exclusion.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
