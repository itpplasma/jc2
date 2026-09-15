#!/usr/bin/env python3
"""FALSIFY prediction: the positive diagonal inverse theorem might extend
by ruling out two consecutive zero coefficients under quadratic forcing,
or the actual fractional-linear multipliers might yield the symmetric
three-term recurrence P_(n+1)=(a_n*x)P_n+b_n*P_(n-1).
Both candidate shortcuts fail in the exact scopes checked below.
This is NOT a GGV solution or a counterexample to CI_d. No GB search.
"""
import signal,time
import sympy as s
from sympy.polys.rings import ring
from check_r8_ci_cubic_resolvent import roots
from check_r8_ci_boundary_cascade import build
COUNT=0

def check(ok,label):
    global COUNT
    if not ok:raise AssertionError('FAIL: '+label)
    COUNT+=1;print('PASS:',label)

def cap(*_):raise TimeoutError('58-second cap')

def general_control():
    z=s.Symbol('z');S=1+z-z*z/6;T0=s.Poly(S*S,z)
    TT=sum(T0.nth(i)*(16 if i==4 else 1)*z**i for i in range(5))
    C=s.expand(S*TT)
    expected=1+3*z+s.Rational(5,2)*z*z+z**5/2-s.Rational(2,27)*z**6
    check(s.expand(C-expected)==0,'positive multipliers and a quadratic forcing with S3=S4=0')
    check(S.coeff(z,2)!=0 and C.coeff(z,5)!=0,
          'control is nontrivial and agrees only through the declared finite window')

def recurrence_obstruction(tau,p):
    d=10;r=6;iv=lambda n:pow(int(n)%p,-1,p)
    theta=tau*iv(3)%p;P=(12*theta*theta-6*theta)%p;g=6*(2*theta-1)**2%p
    mu=[(2*r+j+g)*iv(P-2*r-j)%p for j in range(5)]
    R,x=ring('x',s.GF(p));zero=R.zero;one=R.one;A=[one]
    def coefficient(a,b,n):
        return sum((a[i]*b[n-i] for i in range(n+1) if i<len(a) and n-i<len(b)),zero)
    for j in range(1,5):
        padded=A+[zero]
        square=[coefficient(padded,padded,k) for k in range(j+1)]
        known=coefficient(padded,[mu[k]*square[k] for k in range(j+1)],j)
        forced=x if j==1 else one if j==2 else zero
        A.append((forced-known)*iv(mu[0]+2*mu[j]))
    sq=[coefficient(A,A,j) for j in range(5)]
    out=[coefficient(A,[mu[j]*sq[j] for j in range(5)],k) for k in range(5)]
    assert out==[mu[0]*one,x,one,zero,zero]
    cols=[x*A[3],A[2],A[4]]
    matrix=s.Matrix([[int(f.get((i,),0)) for f in cols] for i in (4,2,0)])
    det=int(matrix.det())%p
    check(det!=0,f'd=10, tau={tau}, p={p}: three-term obstruction determinant {det}')
    # Direct recovery of the only possible two scalars gives a nonzero remainder.
    a=A[4][(4,)]/(x*A[3])[(4,)]
    rem=A[4]-a*x*A[3];b=rem[(2,)]/A[2][(2,)]
    check(bool(rem-b*A[2]),f'tau={tau}: independent leading-coefficient recurrence mismatch')

def main():
    signal.signal(signal.SIGALRM,cap);signal.alarm(58);start=time.monotonic()
    general_control();p,rr=roots(10)
    for tau in rr:recurrence_obstruction(tau,p)
    for d in (4,5,6):
        pp,rt=roots(d)
        for tau in rt:build(d,pp,tau,tuple(range(1,d-1)))
        check(True,f'd={d}: full original-square calibration retained')
    signal.alarm(0)
    print(f'{COUNT} PASS, 0 FAIL in {time.monotonic()-start:.3f} seconds')
if __name__=='__main__':main()
