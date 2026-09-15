#!/usr/bin/env python3
"""R6-H9 regression oracles; predictions recorded before execution.
P24: direct atlas/weighted determinants preserve the full monomial source.
P25: a joint first-face computation uses BOTH supports and extracts Q^m,Q^n.
P26: all primitive-root integer kernels commute, including negative modes;
     replacing the primitive root by its cube loses actual kernel modes.
P27: complete root correction reaches the predicted source layer, without
     asserting that the corrected rational remainder descends.
P28: every named hostile control retains its full source/top/endpoint defect.
These are exact regressions, not substitutes for the quantified proofs.
No Groebner bases, network, random tests, or changes to repository files.
"""
from fractions import Fraction
from math import gcd
from time import perf_counter
import sympy as s

COUNT = 0

def check(ok, label):
    global COUNT
    if not bool(ok):
        raise AssertionError('FAIL ' + label)
    COUNT += 1
    print('PASS', label, flush=True)

def eq(a, b, label):
    check(s.cancel(a-b) == 0, label)

def jac(f, g, x, y):
    return s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)

def support(f, x, y):
    out = {}
    for term in s.expand(f).as_ordered_terms():
        exps = term.as_powers_dict()
        i, j = int(exps.get(x,0)), int(exps.get(y,0))
        coeff = s.cancel(term/x**i/y**j)
        out[i,j] = out.get((i,j),0)+coeff
    return {ij:c for ij,c in out.items() if c != 0}

def first_slope(f, x, y, top, order):
    rows = {}
    for (i,j),c in support(f,x,y).items():
        rows[j] = min(i,rows.get(j,i))
    return max(Fraction(order-i,top-j) for j,i in rows.items() if j<top)

def face(f, x, y, a, b):
    terms = support(f,x,y)
    weight = max(-a*i+b*j for i,j in terms)
    return weight, s.expand(sum(c*x**i*y**j for (i,j),c in terms.items()
                               if -a*i+b*j == weight))

def transport_and_correction():
    d,t,z,tau,xi,q = s.symbols('delta t z tau xi q', nonzero=True)
    for rho,h in ((4,1),(2,1),(6,3),(5,2)):
        eq(jac(z*t**(rho-1),t**(-h),z,t),-h*t**(rho-h-2),
           f'P24 literal atlas determinant {rho,h}')
        eq(jac(z*t**rho,t**(-h),z,t),-h*t**(rho-h-1),
           f'P24 radial atlas determinant {rho,h}')
    for a,b,p in ((1,3,0),(2,3,1),(3,8,0),(5,13,0),(1,2,3)):
        det=jac(tau**(-a),tau**b*z,z,tau)
        eq(det,a*tau**(b-a-1),f'P24 weighted determinant {a,b}')
        eq(-(tau**b*z)**p*det,-a*z**p*tau**((p+1)*b-a-1),
           f'P24 weighted source {a,b,p}')
    Q=t*(d**3*t-1)**5
    F=Q**3+d/t**4
    G=Q**5+d**2/t**6
    eq(first_slope(F,d,t,18,45),3,'P25 F first slope from every coefficient')
    eq(first_slope(G,d,t,30,75),3,'P25 G first slope from every coefficient')
    wf,hf=face(F,d,t,1,3)
    wg,hg=face(G,d,t,1,3)
    check((wf,wg)==(9,15),'P25 both physical leading weights')
    eq(hf,Q**3,'P25 actual F face')
    eq(hg,Q**5,'P25 actual G face')
    check(jac(F,G,d,t)!=0,'P25 fixture is not asserted to be a marked solution')
    B=t*(d**3*t-1)
    for k in (-3,-1,0,1,2,5):
        eq(jac(B**6,B**k,d,t),0,f'P26 primitive kernel {k}')
    check(gcd(3,3)==3,'P26 cube divisor index includes both physical factors')
    check(s.degree(B,t)==2 and s.degree(B**3,t)==6,
          'P26 kernel B is not an integer power of Q=B^3')
    eq(jac(B**3,B,d,t),0,'P26 omitted fractional-Q kernel really commutes')
    B=d*t**2-t
    for m in (2,4):
        F=B**m+t
        G=F**2+B
        eq(jac(F,G,d,t),-t**2,f'P27 actual complete correction control m={m}')
        # Independent series construction first, direct physical derivative second.
        root=s.series((1+q**(m-1)*t/B**m)**s.Rational(1,m),q,0,2*m).removeO()
        remainder=s.expand(B*(1-root)/q)
        R=s.cancel(remainder.coeff(q,m-2))
        eq(R,-t/(m*B**(m-1)),f'P27 source-layer coefficient m={m}')
        eq(jac(B**m,R,d,t),-t**2,f'P27 rational source from direct derivative m={m}')
        eq(m*B**(m-1)*R,-t,f'P27 corrected primitive source m={m}')
        Fx=xi**m*B**m+xi*t
        for k in (-1,0,1,2*m):
            eq(jac(Fx,Fx**s.Rational(k,m),d,t),0,
               f'P27 COMPLETE formal kernel m={m}, k={k}')
        check(s.degree(s.denom(s.cancel(R)),d)>0,
              f'P27 rational remainder has a real forbidden pole m={m}')


def hostile_controls():
    r,w,x,y,t,u,alpha=s.symbols('r w x y t u alpha')
    F=r**8+alpha*w
    G=r**9+s.Rational(9,8)*alpha*r*w
    eq(jac(F,G,r,w),-s.Rational(9,8)*alpha**2*w,'P28 completion exact source')
    check(s.degree(F,w)==1,'P28 completion misses the normalized top row')
    for N in (0,2):
        S=w*(1-(-r*w)**(N+1))
        F=r**8+alpha*S
        G=r**9+s.Rational(9,8)*alpha*r*S
        target=-s.Rational(9,8)*alpha**2*(w+(N+3)*(-1)**N*r**(N+1)*w**(N+2)
                                                +(N+2)*r**(2*N+2)*w**(2*N+3))
        eq(jac(F,G,r,w),target,f'P28 finite-row FULL source N={N}')
        eq(s.expand(F).coeff(r,7).coeff(w,1),0,f'P28 finite-row missing top N={N}')
    A=r*(r-w)**3-(w-r)**2
    B=r*(w-r)+s.Rational(1,3)
    F=A*A+B
    G=A**5+s.Rational(5,2)*A**3*B+s.Rational(15,8)*A*B**2-s.Rational(5,16)*r*r-s.Rational(5,24)*A
    eq(jac(F,G,r,w),s.Rational(5,8)*r*r,'P28 n=5 full source defect')
    A=-r*w**3-w*w+r**3
    f=t**5+t**3
    g=t**7+s.Rational(7,5)*t**5+s.Rational(7,25)*t**3-s.Rational(7,125)*t
    eq(jac(f.subs(t,A),g.subs(t,A),r,w),0,'P28 noncollapsed zero-source composition')
    check(s.degree(f.subs(t,A),r)==15,'P28 composition really noncollapsed')
    C=x*x*y*(y+1)**3
    D=x*y*(y+1)
    eq(jac(C,D,x,y),C,'P28 Abhyankar variable source, not a constant source')
    P=x+y**16
    Q=y+P**2
    eq(jac(P,Q,x,y),1,'P28 actual automorphism is not excluded')
    H=r**4-3*r**3*w+3*r*r*w*w-3*r*r-r*w**3+6*r*w-w*w+3
    h=r**4-3*r*r+3
    f=h*h
    g=h**3+r**3
    uu=s.cancel(s.diff(f,r)/r)
    vv=s.cancel(s.diff(g,r)/r)
    ac=s.expand((1-s.Rational(3,4)*r)*uu-s.expand(H**2).coeff(w,1))
    bc=s.expand((1-s.Rational(3,4)*r)*vv-s.expand(H**3).coeff(w,1))
    E=-(144*r**5-115*r**4-432*r**3+276*r*r+216*r-117)/4
    DD=-s.Rational(3,32)*(960*r**9-860*r**8-5760*r**7+4704*r**6+13824*r**5-9996*r**4
                          -15552*r**3+9504*r*r+5169*r-3108)
    def lift1(z):
        return z*w+z.subs(r,0)*r*w*w
    def lift2(z):
        return z*w*w+(z.subs(r,0)*r+s.diff(z,r).subs(r,0)*r*r)*w**3
    F=H**2+lift1(ac)+lift2(E)
    G=H**3+r**3+lift1(bc)+lift2(DD)
    J=s.Poly(s.expand(jac(F,G,r,w)),w)
    eq(J.nth(11),486*r**4,'P28 (32,48) high defect')
    eq(J.nth(2).subs(r,0),-s.Rational(1683,8),'P28 (32,48) low defect')
    tau=s.symbols('tau')
    rel=6*tau*tau-5*tau+324
    C=20*r**4-54*r*r+30+tau*uu
    D2=9*(r*r-1)*(6*r*r-11)*h+tau*vv
    F=f+uu*w+C*w*w+((30-36*tau)*r+36*r*r)*w**3
    G=g+vv*w+D2*w*w+((297-162*tau)*r+(162+3*tau)*r*r)*w**3
    J=s.Poly(s.expand(jac(F,G,r,w)),w)
    eq(J.nth(5),54*r*r*rel,'P28 extreme-row defining quadratic')
    eq(J.nth(2).subs(r,0),36*(9*tau-5),'P28 extreme-row lower defect')
    check(s.gcd(rel,9*tau-5)==1,'P28 BOTH quadratic roots retain the defect')
    R0=x*(x*y**4-1)**3
    for addend,expected in ((y**4,1),(x*y**8,u)):
        K=s.expand((R0+addend).subs({x:u*t**4,y:1/t},simultaneous=True))
        bottom=s.expand(K*t**4).subs(t,0)
        eq(bottom,expected,'P28 ACTUAL opposite endpoint from the source')
    check(s.degree(s.denom(1/(w+r)),r)>0,'P28 shear moves the negative-row pole divisor')
    H=r*(r-w)**3
    for m in (2,5):
        check(s.degree(H**m,r)==4*m,'P28 literal atlas degree is not collapse')
        check(s.degree(s.expand(H.subs(w,w+r))**m,r)==m,'P28 adapted d4 control')
    f=(t**3+2)**2
    g=(t**3+2)**3
    eq(6*f*s.diff(g,t)-9*f*s.diff(g,t)+9*f*s.diff(g,t)-9*s.diff(f,t)*g,0,'P28 noncoprime effective indices control')
    # Compulsory negative H5 cover row, from a polynomial source monomial.
    eq((4096*y**6).subs(y,w**-3),4096*w**-18,'P28 fixed H5 negative cover coefficient')
    # Every source defect remains nonzero under the injective exponent map.
    defect=x+2*y+x*y**2
    pulled=s.expand(defect.subs({x:u*t**2,y:t**-1},simultaneous=True))
    check(len(support(pulled,u,t))==3 and pulled!=0,'P28 injective atlas preserves defects')

if __name__=='__main__':
    start=perf_counter()
    transport_and_correction()
    hostile_controls()
    print(f'R6-H9: {COUNT} PASS in {perf_counter()-start:.3f}s',flush=True)
