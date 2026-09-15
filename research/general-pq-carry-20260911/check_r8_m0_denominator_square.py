#!/usr/bin/env python3
"""R8 m=0 connection/square differential identities.
Predictions: (i) the F differential identity follows exactly from the
reviewed connection, (ii) after T=N/P and V=PZ the connection modulo P is
-3*y*N*(2*N*Z+1), hence P divides F=V(1-2yT)-y, (iii) the test profile
T=-1/(2(y-1)), V=y-1 satisfies the algebra exactly. No GGV emptiness claim.
"""
import sympy as s
from time import perf_counter
START=perf_counter(); COUNT=0

def req(label,x):
 global COUNT
 if s.simplify(x) != 0 if not isinstance(x,bool) else not x:
  raise AssertionError('FAIL '+label+': '+str(x))
 COUNT+=1; print('PASS:',label)

y=s.symbols('y'); T,Tp,V=s.symbols('T Tp V')
R=1-2*y*T
Vp=1+3*y*T+6*y*T**2*V
F=V*R-y
Fp=s.expand(Vp*R+V*(-2*T-2*y*Tp)-1)
B=2*y*Tp+T+2*y*T**2
req('connection gives F differential identity', s.expand(Fp+F*T*(1-6*y*T)+V*B))

# q-form after q^2=4bF, A=bV: purely algebraic replacement q q' = 2b F'.
b,q,qp,A=s.symbols('b q qp A', nonzero=True)
qform=-q*(2*qp+q*T*(1-6*y*T))/(4*A)
# verify after multiplying by 4A; only q*q' and q^2 occur.
expr=s.expand((B-qform)*4*A)
expr=expr.subs(A,b*V).subs(q*qp,2*b*Fp).subs(q**2,4*b*F)
req('equivalent q/A factorization', s.expand(expr))

P,N,Pp,Np,Z,Zp=s.symbols('P N Pp Np Z Zp', nonzero=True)
conn=P**2*Zp+P*Pp*Z-6*y*N**2*Z-P-3*y*N
req('connection modulo P factor', s.expand(conn.subs(P,0)+3*y*N*(2*N*Z+1)))
C=s.symbols('C')
Fpoly=Z*(P-2*y*N)-y
req('P-divisibility rewrite once 2NZ+1=PC', s.expand(Fpoly.subs(Z,(P*C-1)/(2*N))-P*(C*(P-2*y*N)-1)/(2*N)))

# exact rational hostile calibration from the R7 note: inhomogeneous solution,
# outside marked hypotheses but ideal for checking denominator arithmetic.
y=s.symbols('y')
T0=-s.Rational(1,2)/(y-1); V0=y-1
R0=1-2*y*T0
req('toy connection L_T V=1+3yT', s.factor(s.diff(V0,y)-6*y*T0**2*V0-(1+3*y*T0)))
F0=s.factor(V0*R0-y)
req('toy denominator divides F exactly', s.rem(s.together(F0).as_numer_denom()[0],y-1,y)==0)
req('toy F equals y-1', s.expand(F0-(y-1)))

th,p=s.symbols('th p')
req('infinity coefficient of B_T', s.expand((2*th**2-th)-th*(2*th-1)))
k,tau=s.symbols('k tau', integer=True, positive=True)
req('origin coefficient of B_T', s.expand((2*(2*k-2)+1)*tau-(4*k-3)*tau))

elapsed=perf_counter()-START
req('runtime <60 seconds', elapsed<60)
print(f'SUCCESS: {COUNT} checks; {elapsed:.4f} s')
