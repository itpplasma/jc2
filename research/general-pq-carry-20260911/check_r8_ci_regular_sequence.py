#!/usr/bin/env python3
"""R8 CI: definition-level oracle and exact symbolic kernel tests, <58s.
Predictions recorded before the associated computations:
P1: d=5 admits no degree-to-weight matching for a monomial CI.
P2: d=4 has matching (9,10,8); d=6 is not obstructed by degrees alone.
P3: hypothetical CI length/top: (90,20),(572,35),(3640,54) at d=4,5,6.
P4: the repeated-index c-free cubic kernel has the displayed positive H.
P5: every low-cubic highest-support stratum has the triangular form proved
    in the note; it proves only the stated partial regular sequence.
P6: first-two-row c-resultants on the q1 axis are nonzero at d=4,5,6.
No Groebner bases. Finite fields are used for exact identities and nonzero
minor certificates, never to promote a modular rank deficiency.
"""
import itertools
import signal
import time
from functools import lru_cache
import sympy as sp
from sympy.polys.rings import ring

COUNT = 0

def check(ok, label):
    global COUNT
    if not ok:
        raise AssertionError('FAIL: '+label)
    COUNT += 1
    print('PASS:', label)


def cap_handler(*_):
    raise TimeoutError('58-second checker cap exceeded')


def matchings(weights, degrees):
    if not weights:
        yield ()
        return
    for i, e in enumerate(degrees):
        if e % weights[0] == 0:
            for rest in matchings(weights[1:], degrees[:i]+degrees[i+1:]):
                yield (e,)+rest


def expected_hilbert(d):
    top = 2*d*d-3*d
    h = [1]+[0]*(top+2*d)
    for w in tuple(range(1,d-1))+(d,):
        for t in range(w,len(h)):
            h[t] += h[t-w]
    for e in range(2*d,3*d-1):
        for t in range(len(h)-1,e-1,-1):
            h[t] -= h[t-e]
    return h


def mul(a,b):
    z=a[0]*0
    out=[z for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    out[i+j] += x*y
    return out


def add(*args):
    z=args[0][0]*0
    return [sum((a[i] for a in args if i<len(a)),z)
            for i in range(max(map(len,args)))]


def scale(a,b):
    return [x*b for x in a]


def shift(a,n):
    return [a[0]*0]*n+a


def coeff(a,i):
    return a[i] if 0<=i<len(a) else a[0]*0


@lru_cache(None)
def build(d,p,tau,indices):
    """R5 construction, checked against the original unexpanded square.
    Coefficients remain FULL polynomials in all the named free variables.
    indices=1..d-2 at d=4,5,6; no parameter sampling is used there.
    """
    P,*v=ring(','.join([f'q{i}' for i in indices]+['c']),sp.GF(p))
    qs=dict(zip(indices,v[:-1])); c=v[-1]; zero=P.zero; one=P.one
    inv=lambda n: pow(int(n)%p,-1,p)
    lam=(3+2*tau)*inv(12-16*d)%p; k=6-8*d
    Q=[one]+[qs.get(i,zero) for i in range(1,d)]+[c]
    Q2=mul(Q,Q); Q3=mul(Q2,Q); Q4=mul(Q2,Q2)
    L=[one*lam]+[zero]*(2*d)
    for r in range(1,2*d):
        h=(k+2*r)*sum((L[i]*L[r-i] for i in range(r+1)),zero)
        h-=3*sum((L[i]*coeff(Q2,r-i) for i in range(r+1)),zero)
        h+=3*c*sum((L[i]*coeff(Q,r-d-i) for i in range(r+1)),zero)
        h+=3*inv(8)*coeff(Q4,r)-3*inv(4)*c*coeff(Q3,r-d)
        pivot=(2*k+4*r)*lam-3 if r<2*d-1 else k*lam-3*inv(2)
        L[r]=-inv(pivot)*h
    b=L[2*d-1]; a2=L[2*d-2]; L[2*d]=-inv(4)*c*c
    A=L[::-1]; q=Q[::-1]
    mu1=-inv(3)*c*a2; mu0=inv(3)*b*a2
    # Independent equation oracle: ORIGINAL SQUARE, not expanded E or H_r.
    q2=mul(q,q)
    inner=add(A,scale(q2,-inv(4)),scale(q,c*inv(4)),[zero,-b*inv(6)])
    small=add(scale(q,c*inv(4)),[zero,-b*inv(6)])
    Ap=[(i+1)*A[i+1] for i in range(len(A)-1)]
    E=add(scale(mul(inner,inner),6),scale(shift(mul(A,Ap),1),-4),
          scale(mul(small,small),-6),shift(scale(q2,b),1),
          shift(scale(q,-3*mu1),2),[zero,zero,zero,6*mu0])
    rows={e:coeff(E,4*d-e) for e in range(2*d,4*d-3)}
    assert all(not coeff(E,i) for i in range(4))
    assert all(not coeff(E,i) for i in range(2*d+1,4*d+1))
    weights=indices+(d,)
    assert all(sum(a*w for a,w in zip(ex,weights))==e
               for e,f in rows.items() for ex in f)
    return P,qs,c,lam,L,rows


def kernels_mod(d,p,lam):
    inv=lambda n: pow(int(n)%p,-1,p)
    k=6-8*d
    @lru_cache(None)
    def ell(r):
        return (6*lam-3*inv(2))*inv((2*k+4*r)*lam-3)%p
    @lru_cache(None)
    def pair(r,s):
        h=(k+2*(r+s))*ell(r)*ell(s)-3*lam-3*(ell(r)+ell(s))+9*inv(4)
        return -h*inv((2*k+4*(r+s))*lam-3)%p
    def cubic(r,s,t):
        h=2*inv(3)*(k+2*(r+s+t))*(ell(r)*pair(s,t)+ell(s)*pair(r,t)+ell(t)*pair(r,s))
        h-=ell(r)+ell(s)+ell(t)
        h-=2*(pair(r,s)+pair(r,t)+pair(s,t))
        return (h+3*inv(2))%p
    return ell,pair,cubic


def monomial(indices, chosen, cpower=0):
    return tuple(chosen.count(i) for i in indices)+(cpower,)


def c_axis_resultant(f,g,p):
    def axis(h):
        out=[0,0,0]
        for ex,a in h.items():
            if all(x==0 for x in ex[1:-1]):
                assert ex[-1]<=2
                out[ex[-1]]=(out[ex[-1]]+int(a))%p
        return out
    a0,a1,a2=axis(f); b0,b1,b2=axis(g)
    assert a2 and b2
    syl=sp.Matrix([[a2,a1,a0,0],[0,a2,a1,a0],
                   [b2,b1,b0,0],[0,b2,b1,b0]])
    return int(syl.det())%p


def symbolic_kernel_checks():
    z,r,t=sp.symbols('z r t'); d=3*z*z; k=6-8*d
    lam=1/(4*(1-2*z)); PP=12*z*z-6*z
    D=lambda a:(2*k+4*a)*lam-3
    ell=lambda a:-3*z/(PP-a)
    check(sp.cancel(ell(r)-(6*lam-sp.Rational(3,2))/D(r))==0,
          'linear response simplification from the defining pivot')
    pair=lambda a,b:sp.factor(-((k+2*(a+b))*ell(a)*ell(b)-3*lam-3*(ell(a)+ell(b))+sp.Rational(9,4))/D(a+b))
    N=sp.Rational(2,3)*(k+2*(2*r+t))*(2*ell(r)*pair(r,t)+ell(t)*pair(r,r))
    N-=2*ell(r)+ell(t)+2*(pair(r,r)+2*pair(r,t))-sp.Rational(3,2)
    N=sp.factor(N)
    H=-r*r-r*t-12*r*z*z+16*r*z-5*r+(2*z-1)*t+144*z**4-216*z**3+108*z*z-18*z
    den=2*(PP/2-r)*(PP-r)**2*(PP-t)*(PP-r-t)
    check(sp.cancel(N-3*r*r*t*H/den)==0,'symbolic repeated-index cubic identity')
    diagonal=3*r**3*(r+12*z*z-12*z+3)/(2*(6*z*z-3*z-r)*(PP-r)**3)
    check(sp.cancel(N.subs(t,r)-diagonal)==0,'symbolic diagonal cubic identity')
    corners=[(1,1,8*(3*z*z-3*z+1)*(6*z*z-3*z-1)),
      (1,d-2,2*(3*z-1)*(24*z**3-27*z*z+6*z+1)),
      (d-2,1,(3*z-1)*(33*z**3-45*z*z+27*z-7)),
      (d-2,d-2,2*(3*z*z-3*z+2)*(15*z*z-12*z+1))]
    u=sp.Symbol('u')
    for a,b,wanted in corners:
        value=sp.expand(H.subs({r:a,t:b},simultaneous=True))
        check(sp.expand(value-wanted)==0,f'corner factorization r={a},t={b}')
        for sign in (1,-1):
            poly=sp.Poly(value.subs(z,sign*(1+u)).expand(),u)
            check(all(x>=0 for x in poly.all_coeffs()) and poly.nth(0)>0,
                  f'corner positivity, theta sign {sign}, r={a},t={b}')
    check(sp.diff(H,r,2)==-2 and sp.diff(H,t,2)==0,
          'rectangle minimum: concave in r and affine in t')


def degree_checks():
    check(list(matchings((1,2,3,5),(10,11,12,13)))==[], 'd=5 monomial-CI obstruction')
    check(list(matchings((1,2,4),(8,9,10)))==[(9,10,8)], 'd=4 permitted matching')
    check(bool(list(matchings((1,2,3,4,6),tuple(range(12,17))))), 'd=6 degree test inconclusive')
    t=sp.Symbol('t')
    for d,length,top in ((4,90,20),(5,572,35),(6,3640,54)):
        h=expected_hilbert(d)
        check(sum(h)==length and max(i for i,a in enumerate(h) if a)==top
              and all(a>=0 for a in h),f'd={d} hypothetical CI Hilbert values')
        den=(1-t**d)*sp.prod(1-t**r for r in range(1,d-1))
        num=sp.prod(1-t**e for e in range(2*d,3*d-1))
        check(sp.Poly(sum(a*t**i for i,a in enumerate(h))*den-num,t).is_zero,
              f'd={d} exact Hilbert-expression multiplication')


def definition_checks():
    for d in (4,5,6,7,8,9,10,12,13):
        indices=tuple(range(1,d-1)) if d<=6 else tuple(range(5,d-1))
        p=30071
        while not sp.sqrt_mod(3*d,p,all_roots=True):
            p=int(sp.nextprime(p))
        for tau in sp.sqrt_mod(3*d,p,all_roots=True):
            P,qs,c,lam,L,rows=build(d,p,int(tau),indices)
            check(True,f'd={d},tau={tau}: original-square high/low rows and grading')
            low={ex:int(v)%p for ex,v in rows[2*d].items() if sum(ex)<=2}
            ex=(0,)*len(indices)+(2,)
            check(set(low)=={ex} and low[ex]!=0,f'd={d}: first initial form is eta*c^2')
            ell,pair,cubic=kernels_mod(d,p,lam)
            if d<=6:
                ok=all(int(L[r].get(monomial(indices,[r]),0))%p==ell(r) for r in indices)
                for r,s in itertools.combinations_with_replacement(indices,2):
                    want=pair(r,s)*(1 if r==s else 2)%p
                    ok &= int(L[r+s].get(monomial(indices,[r,s]),0))%p==want
                check(ok,f'd={d}: linear and quadratic response from definitions')
                res=c_axis_resultant(rows[2*d],rows[2*d+1],p)
                check(res!=0,f'd={d},tau={tau}: first-two resultant = {res} mod {p}')
            expected={e:P.zero for e in range(2*d+1,3*d-1)}
            for r,s,t in itertools.combinations_with_replacement(indices,3):
                e=r+s+t
                if e not in expected:
                    continue
                multiplicity=1 if r==t else 3 if r==s or s==t else 6
                expected[e] += multiplicity*cubic(r,s,t)*qs[r]*qs[s]*qs[t]
            actual={e:P.from_dict({ex:v for ex,v in rows[e].items()
                       if ex[-1]==0 and sum(ex)==3}) for e in expected}
            check(actual==expected,f'd={d}: complete c-free cubic window from original square')
            if d>=7:
                n=d-2; h=(d-1)//3; rr=h-1
                ok=True
                for s in range(1,n+1):
                    if 2*d+1<=3*s<=2*d+rr:
                        C=actual[3*s]
                        restricted={ex:int(v)%p for ex,v in C.items()
                          if all(a==0 for i,a in zip(indices,ex[:-1]) if i>s)}
                        ok &= set(restricted)=={monomial(indices,[s,s,s])}
                    if 3*s>2*d+rr:
                        for j in range(1,rr+1):
                            ell_index=2*d+j-2*s
                            if ell_index not in qs or s not in qs:
                                ok=False
                                continue
                            f=actual[2*d+j]
                            ex=monomial(indices,[s,s,ell_index])
                            ok &= int(f.get(ex,0))%p != 0
                            for powers in f:
                                if any(a for i,a in zip(indices,powers[:-1]) if i>s):
                                    continue
                                ok &= not any(a for i,a in zip(indices,powers[:-1]) if i<ell_index)
                                if powers[indices.index(ell_index)]:
                                    ok &= powers==ex
                check(ok,f'd={d}: highest-support triangular strata for h={h}')


def hostile_checks():
    x,y,c=sp.symbols('x y c')
    jac=lambda f,g:sp.expand(sp.diff(f,x)*sp.diff(g,y)-sp.diff(f,y)*sp.diff(g,x))
    C=x*x*y*(y+1)**3; D=x*y*(y+1)
    check(sp.expand(jac(C,D)-C)==0,'Abhyankar: bracket C, not a constant-Keller input')
    H=x+y*y
    check(jac(H**2,H**3)==0,'Jacobian-zero composition retained')
    for n,k in ((2,3),(3,2),(16,2)):
        F=x+y**n; G=y+F**k
        check(jac(F,G)==1,f'triangular automorphism control ({n},{k}) retained')
    q=y**3+c; A=-q*q/4
    error=6*(A-q*q/4+c*q/4)**2-4*y*A*sp.diff(A,y)-6*(c*q/4)**2
    check(sp.expand(error)==0,'genuine d=3 non-origin family retained')


def main():
    signal.signal(signal.SIGALRM,cap_handler)
    signal.alarm(58)
    started=time.monotonic()
    degree_checks()
    symbolic_kernel_checks()
    definition_checks()
    hostile_checks()
    signal.alarm(0)
    print(f'ALL {COUNT} PASS in {time.monotonic()-started:.3f}s.')
    print('Uniform CI_d is OPEN; only the stated partial prefix is proved.')

if __name__=='__main__':
    main()
