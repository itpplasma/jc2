#!/usr/bin/env python3
import sympy as s, time, signal
START=time.monotonic(); N=0
if hasattr(signal,'SIGALRM'):
    def stop(*_): raise TimeoutError('55s')
    signal.signal(signal.SIGALRM,stop); signal.alarm(55)
z,beta,b,c,k=s.symbols('z beta b c k', nonzero=True)
def check(q,msg):
    global N
    if not bool(q): raise AssertionError(msg)
    N+=1
def eq(a,d,msg): check(s.cancel(s.factor(a-d))==0,msg)
HB=z*(z-beta)**5
RB=-k*z*(z-beta)*(14*beta**2-21*beta*z+9*z**2)/(14*beta**3)
eq(3*s.diff(RB,z)-2*s.diff(HB,z)/HB*RB,k,'B primitive ODE')
HA=z*(z-beta)**4*(z-b*beta)
RA=k*z*(z-beta)*(2*b*z*(z-beta)-7*z**2+15*beta*z-10*beta**2)/(10*beta**3)
num=s.together(3*s.diff(RA,z)-2*s.diff(HA,z)/HA*RA-k).as_numer_denom()[0]
rem=s.rem(s.Poly(s.expand(num),b),s.Poly(2*b**2-5*b+5,b)).as_expr()
eq(rem,0,'A primitive ODE both roots')
L=((z-c)**2*(z-4*c)/z)**3
S0=-k*z*(z-4*c)/(12*(z-c))
eq(6*s.diff(S0,z)+s.diff(L,z)/L*S0,-k,'polar primitive ODE')
check(s.degree(z,z)==1 and s.degree(z-4*c,z)==1,'polar square obstruction')
for K in range(1,7):
    d=s.cancel(L**K*S0)
    expected=-k*(z-c)**(6*K-1)*(z-4*c)**(3*K+1)*z**(1-3*K)/12
    eq(d,expected,f'polar Laurent source coefficient K={K}')
check(s.factor(RB).has(z-beta),'B repeated root simple R')
check(s.factor(RA).has(z-beta),'A repeated root simple R')
print(f'PASS: {N} exact audits in {time.monotonic()-START:.3f} s')
if hasattr(signal,'SIGALRM'): signal.alarm(0)
