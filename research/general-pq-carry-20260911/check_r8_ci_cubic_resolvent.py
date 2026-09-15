#!/usr/bin/env python3
"""Predictions fixed before checks.
P1: the GGV cubic response equals (3/2) X (E+g)(P-E)^(-1)(X^2),
    X_i=i*q_i/(P-i), P=12*theta^2-6*theta, g=6*(2*theta-1)^2.
P2: for t_j>=t_0>0, the inverse of S*T(S^2)=t_0-a*z, S(0)=1,
    has every nonconstant coefficient negative, through each allowed degree.
P3: the previously open marked coefficient K_h is nonzero at both roots
    for every d=3h+2, h>=2; finite replays test definitions, not uniformity.
No Groebner bases. 58-second cap. Needs the sibling boundary-cascade builder.
"""
import itertools, signal, time
from functools import lru_cache
import sympy as sp
from check_r8_ci_boundary_cascade import build
COUNT=0

def check(ok,label):
    global COUNT
    if not ok: raise AssertionError('FAIL: '+label)
    COUNT+=1; print('PASS:',label)

def cap(*_): raise TimeoutError('58-second cap')

def conv(a,b,n):
    return [sum((a[i]*b[j-i] for i in range(j+1) if i<len(a) and j-i<len(b)),a[0]*0)
            for j in range(n+1)]

def symbolic():
    z,r,s,t=sp.symbols('z r s t'); P=12*z*z-6*z; g=6*(2*z-1)**2
    k=6-24*z*z; lam=1/(4*(1-2*z))
    ell=lambda i:-3*z/(P-i)
    def pair(i,j):
        return sp.factor(-((k+2*(i+j))*ell(i)*ell(j)-3*lam-3*(ell(i)+ell(j))+sp.Rational(9,4))
                         /((2*k+4*(i+j))*lam-3))
    raw=sp.Rational(2,3)*(k+2*(r+s+t))*(ell(r)*pair(s,t)+ell(s)*pair(r,t)+ell(t)*pair(r,s))
    raw-=ell(r)+ell(s)+ell(t)+2*(pair(r,s)+pair(r,t)+pair(s,t))-sp.Rational(3,2)
    compact=sp.Rational(1,2)*r*s*t/((P-r)*(P-s)*(P-t))*sum((i+j+g)/(P-i-j) for i,j in ((r,s),(r,t),(s,t)))
    check(sp.cancel(sp.factor(raw)-sp.factor(compact))==0,'full symbolic three-index kernel factorization')
    V=P+2-4*z
    check(sp.expand(P+g-3*V)==0,'P+g=3(P+2-4 theta)')
    B,j=sp.symbols('B j'); A=sp.Symbol('A')
    check(sp.cancel((A/(B-j)-1)-(A/B-1)-A*j/(B*(B-j)))==0,
          'positive multiplier increments')
    Y,Z,TZ,t0=sp.symbols('Y Z TZ t0')
    H=Y-Z/2
    check(sp.expand(Y*TZ-t0*H-(Y*(TZ-t0*Z)+t0*(Z*Y-Y+Z/2)))==0,
          'positive inverse-recursion identity, before substitution')
    for n in range(2,40):
        a=lambda i:-sp.binomial(sp.Rational(1,2),i)*(-1)**i
        check(a(n-1)-a(n)>0 and sp.cancel(a(n)/a(n-1)-sp.Rational(2*n-3,2*n))==0,
              f'square-root coefficient difference positive, n={n}')

def inverse_series(mult,n):
    """Direct cubic inversion; independently checked by the positive recursion."""
    c=[sp.S.One,-sp.S.One]
    for j in range(2,n+1):
        c0=c+[sp.S.Zero]
        square=conv(c0,c0,j)
        known=conv(c0,[mult[i]*square[i] for i in range(j+1)],j)[j]
        c.append(-known/(mult[0]+2*mult[j]))
    return c

def positivity_tests():
    for seed in (1,2,3):
        n=12;t0=sp.Rational(seed,3)
        # Nonmonotone sequences are also allowed; only t_j>=t_0 is used.
        tt=[t0]+[t0+sp.Rational((7*j+seed)%9,5) for j in range(1,n+1)]
        c=inverse_series(tt,n); Z=conv(c,c,n); Z=[(1 if j==0 else 0)-Z[j] for j in range(n+1)]
        Y=[(1 if j==0 else 0)-c[j] for j in range(n+1)]
        assert all(x<0 for x in c[1:]) and all(x>0 for x in Z[1:])
        tz=[tt[j]*Z[j] for j in range(n+1)]
        rhs=conv(Y,[tz[j]-tt[0]*Z[j] for j in range(n+1)],n)
        yz=conv(Y,Z,n)
        for j in range(2,n+1):
            rhs[j]+=tt[0]*(yz[j]-Y[j]+Z[j]/2)
            assert rhs[j]>0 and (tt[j]+tt[0]/2)*Z[j]==rhs[j]
        check(True,f'positive inverse recursion vs direct cubic inversion, nonmonotone seed={seed}')
    # The hypothesis matters: choose a positive but much smaller t_2.
    # No failure outside the theorem's hypothesis is asserted without a witness.
    bad=inverse_series([sp.S.One,sp.Rational(1,100),sp.Rational(1,100),sp.Rational(1,100)],3)
    check(bad[3]>0,'hostile multiplier below t_0 breaks the negative-coefficient conclusion')

def roots(d):
    p=30071
    while True:
        rr=sp.sqrt_mod(3*d,p,all_roots=True)
        if len(rr)==2:return p,tuple(map(int,rr))
        p=int(sp.nextprime(p))

def compact_coefficients(d,p,tau):
    iv=lambda x:pow(int(x)%p,-1,p)
    theta=tau*iv(3)%p; P=(12*theta*theta-6*theta)%p; g=6*(2*theta-1)**2%p
    def ci(i): return i*iv(P-i)%p
    def tt(j): return (j+g)*iv(P-j)%p
    def N(i,j,k):return iv(2)*ci(i)*ci(j)*ci(k)*(tt(i+j)+tt(i+k)+tt(j+k))%p
    return ci,tt,N

def original_rows(d,p,tau,indices):
    R,qs,c,rows=build(d,p,tau,indices)
    ci,tt,N=compact_coefficients(d,p,tau)
    # Compare every ordinary-cubic coefficient, not just diagonal samples.
    for e in range(2*d+1,3*d-1):
        expected=R.zero
        for triple in itertools.combinations_with_replacement(indices,3):
            if sum(triple)!=e:continue
            mult=6
            for i in set(triple):mult//=sp.factorial(triple.count(i))
            expected+=int(mult)*N(*triple)*sp.prod(qs[i] for i in triple)
        actual=R.from_dict({ex:co for ex,co in rows[e].items() if ex[-1]==0 and sum(ex[:-1])==3})
        assert actual==expected,(d,tau,e)
    check(True,f'd={d}, tau={tau}: every cubic coefficient from original square')

def adjacent(h,p,tau):
    d=3*h+2;r=2*h+1;m=h-1; ii=tuple(range(r,d-1))
    R,qs,c,rows=build(d,p,tau,ii); iv=lambda x:pow(int(x)%p,-1,p)
    ci,tt,N=compact_coefficients(d,p,tau)
    aa=[1,1]
    def known(j):
        return sum(N(r+i,r+k,r+j-i-k)*aa[i]*aa[k]*aa[j-i-k]
                   for i in range(j) for k in range(j-i+1) if k<j and j-i-k<j)%p
    for j in range(2,h):aa.append(-known(j)*iv(3*N(r,r,r+j))%p)
    K=known(h); assert K
    virtual=-K*iv(3*N(r,r,r+h))%p
    # Independently invert the compact polynomial multiplier series.
    beta=ci(r+1)*iv(ci(r))%p
    xx=[1,beta]
    for j in range(2,h+1):
        ss=conv(xx+[0],xx+[0],j)
        yy=[tt(2*r+i)*ss[i]%p for i in range(j+1)]
        zz=conv(xx+[0],yy,j)[j]%p
        xx.append(-zz*iv(tt(2*r)+2*tt(2*r+j))%p)
    expected=[xx[j]*ci(r)*iv(ci(r+j))%p for j in range(h+1)]
    assert expected[:h]==aa and expected[h]==virtual
    for j in range(2,h+1):
        val=0
        for ex,co in rows[3*r+j].items():
            assert ex[-1]==0 and sum(ex[:-1])==3
            term=int(co)
            for a,b in zip(ex[:-1],aa):term=term*pow(b,a,p)%p
            val=(val+term)%p
        assert val==(K if j==h else 0)
    check(True,f'd={d}, tau={tau}: marked K_h and virtual coefficient from two definitions')

def main():
    signal.signal(signal.SIGALRM,cap);signal.alarm(58);start=time.monotonic()
    symbolic();positivity_tests()
    for d in (4,5,6):
        p,rr=roots(d)
        for tau in rr:original_rows(d,p,tau,tuple(range(1,d-1)))
    for h in range(2,13):
        d=3*h+2;p,rr=roots(d)
        for tau in rr:
            if h<=4:original_rows(d,p,tau,tuple(range(2*h+1,d-1)))
            adjacent(h,p,tau)
    signal.alarm(0)
    print(f'{COUNT} PASS, 0 FAIL in {time.monotonic()-start:.3f} seconds')
if __name__=='__main__':main()
