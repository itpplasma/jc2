"""Exact algebra replays, not a proof of the universal candidate or JC2."""
import math
import sympy as S
s,z,t=S.symbols('s z t')
checks=0
for h,k,d in [(2,3,1),(3,2,2),(3,4,1),(2,5,1)]:
    p,q=d*h,d*k; N=p+q-1
    A=sum((s**2+(j+1)*s+j+2)*z**j for j in range(p+1))
    B=sum((2*s**2+(j+2)*s-j+1)*z**j for j in range(q+1))
    D=S.Poly(S.expand(k*S.diff(A,z)*B-h*A*S.diff(B,z)),z)
    assert D.degree()<=N-1;checks+=1
    P=S.expand(t**p*A.subs(z,1/t));Q=S.expand(t**q*B.subs(z,1/t))
    E=S.diff(A,s)*(q*B-z*S.diff(B,z))-(p*A-z*S.diff(A,z))*S.diff(B,s)
    J=S.diff(P,s)*S.diff(Q,t)-S.diff(P,t)*S.diff(Q,s)
    assert S.expand(t**N*E.subs(z,1/t)-J)==0;checks+=1
    c,e,K=S.symbols('c e K',nonzero=True)
    Azs=K/c*z**p;B0=z**(q-1)*(c+e*z)
    assert S.expand(k*S.diff(Azs,z)*B0-h*Azs*S.diff(B0,z)-h*K*z**(N-1))==0;checks+=1
    A0=z**(p-1)*(c+e*z);Bzs=-K/c*z**q
    assert S.expand(k*S.diff(A0,z)*Bzs-h*A0*S.diff(Bzs,z)-k*K*z**(N-1))==0;checks+=1
    for m in range(1,2*d+2):
        assert N-h*(d-m)==d*k+h*m-1>0
        assert N-k*(d-m)==d*h+k*m-1>0
        checks+=2
# Differential substitution in (3), with arbitrary polynomial r and Delta.
for h,k,d in [(2,3,1),(3,4,2)]:
    L=h*k-h-k;N=d*(h+k)-1;w=d*L+1
    r=s**3+2*s+1;Delta=s**2-s+3
    gamma=-Delta*r**L/N
    lhs=S.expand(w*S.diff(r,s)*gamma-d*r*S.diff(gamma,s))
    rhs=S.expand(r**L*(d*r*S.diff(Delta,s)-S.diff(r,s)*Delta)/N)
    assert S.expand(lhs-rhs)==0;checks+=1
# Reviewed non-Keller control: equality power loss alone is insufficient.
A=1+z**2;B=1+S.Rational(3,2)*z**2
assert S.expand(B**2-A**3-z**4*(-S.Rational(3,4)-z**2))==0;checks+=1
assert S.expand(3*S.diff(A,z)*B-2*A*S.diff(B,z)-3*z**3)==0;checks+=1
print(f'{checks} exact algebra/control checks passed; independent proof review remains pending.')
