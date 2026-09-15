#!/usr/bin/env python3
"""R6-1 exact oracle. No Groebner bases; finite tests do not prove all-d claims.
Run: python check_r6_mixed_moment_duality.py
The universal proofs, hypotheses, and remaining sectors are in the companion note.
"""
import time
import sympy as s

START = time.perf_counter()
COUNT = 0

def check(label, value):
    global COUNT
    if not bool(value):
        raise AssertionError(label)
    COUNT += 1

def zero(label, expr):
    check(label, s.cancel(expr) == 0)

def square_equation(y, q, A, b, m=0):
    B = m*q/4-b*y/6
    return s.expand(6*(A-q*q/4+B)**2-4*y*A*s.diff(A,y)-6*B*B+b*y*q*q)

y,x=s.symbols('y x')
b,eta,m=s.symbols('b eta m', nonzero=True)
# Independent source jet, starting with the square equation, not the T formula.
u2,u3=s.symbols('u2 u3')
q=eta*y**2
U=b+u2*y**2+u3*y**3
E=s.Poly(s.cancel(square_equation(y,q,y*U,b)/y**2),y)
zero('source coefficient y^2', E.nth(2)+6*b*u2)
zero('source coefficient y^3', E.nth(3)+10*b*u3+s.Rational(3,2)*b*eta**2)
u3v=-3*eta**2/20
T=(4*y*U-q*q-4*b*y)/(8*y*y*U)
zero('exact source coefficient T2',s.limit((T/y**2).subs({u2:0,u3:u3v}),y,0)+eta**2/(5*b))

# Independent simple-contact jet of A, derived from E at y=alpha+x.
alpha,Q1,Q2,A2,A3=s.symbols('alpha Q1 Q2 A2 A3', nonzero=True)
q=Q1*(y-alpha)+Q2*(y-alpha)**2
A=A2*(y-alpha)**2+A3*(y-alpha)**3
Ec=s.Poly(square_equation(y,q,A,b).subs(y,alpha+x).expand(),x)
A2v=s.Rational(3,4)*Q1**2
zero('contact leading equation',Ec.nth(2)-alpha*b*(-2*A2+s.Rational(3,2)*Q1**2))
A3v=s.solve(Ec.nth(3).subs(A2,A2v),A3)[0]
zero('contact cubic jet',A3v-(s.Rational(3,2)*Q1*Q2-9*Q1**4/(4*b)))
Tc=s.cancel((4*A-q*q-4*b*y)/(8*y*A)).subs({A2:A2v,A3:A3v}).subs(y,alpha+x)
zero('contact double pole',s.limit(x*x*Tc,x,0)+2*b/(3*Q1**2))
zero('contact simple pole',s.limit(s.diff(x*x*Tc,x),x,0)-(4*b*Q2/(3*Q1**3)-2))

# Global rational reconstruction and elimination, arbitrary multiplicities f,g.
f,g,t,z,theta=s.symbols('f g t z theta', nonzero=True)
a=s.symbols('a', nonzero=True)
Tr=theta*y*y/((y-a)**2*(y-1))
zero('simple-A residue',s.limit((y-1)*Tr,y,1)-theta/(1-a)**2)
lead=s.limit((y-a)**2*Tr,y,a)
res=s.diff(theta*y*y/(y-1),y).subs(y,a)
contact=(res+2+2*lead*(2/a+f/(a-1)+g/(a-z))).subs(theta,(a-1)**2)
D0=(2*f+5)*a*a-6*a+2
zero('contact residue equation',contact-(D0+2*g*a*a*(a-1)/(a-z)))
zv=a*((2*f+2*g+5)*a*a-(2*g+6)*a+2)/D0
zero('third location',contact.subs(z,zv))
R=s.factor(zv/(a-zv))
W=f+s.Rational(5,2)+(f-s.Rational(1,2))/t+1/(t*(1+t))
zero('uniform R decomposition',R.subs(a,1+t)+1+W/g)
zero('source T coefficient',s.limit(Tr/y**2,y,0)+theta/a**2)
for F in range(1,5):
    for G in range(1,5):
        eta2=a*a*z**(2*G)
        bs=a*a*eta2/(5*t*t)
        bc=-s.Rational(3,2)*a**6*t**(2*F+1)*(a-z)**(2*G)
        relation=(z/(a-z))**(2*G)+s.Rational(15,2)*a*a*t**(2*F+3)
        zero(f'b elimination {F},{G}',(bs-bc)*5*t*t/(a**4*(a-z)**(2*G))-relation)

# Exact field and inequality algebra supplementing the written universal proof.
u,v,r=s.symbols('u v r', real=True)
zero('quadratic field constant term',s.rem((u+v*t)**2,t*t+r,t)-(u*u-r*v*v+2*u*v*t))
S=s.symbols('S',positive=True)
Wreal=s.factor(W.subs(t,-S))
zero('real W gap',f+3-Wreal-(s.Rational(1,2)+(f-s.Rational(1,2))/S-1/(S*(S-1))))
zero('real uniform positive gap',f+3-Wreal-((f-1)/S+(S-1)/(2*S)+(S-2)/(S*(S-1))))
zero('imaginary W real part',s.re(W.subs({t:s.I*S,f:s.symbols('F',real=True)}))-(s.symbols('F',real=True)+s.Rational(5,2)-1/(1+S*S)))
check('elementary squarefree constants',s.factorint(30)=={2:1,3:1,5:1} and s.factorint(15)=={3:1,5:1})
for F in range(1,8):
    check('real final comparison',30*3**(2*F+3)>3**(2*F+6))
    check('imaginary final comparison',s.Rational(15,2)*(1+15**2)*15**(2*F+3)>3**(4*F+6))

# Hostile control: necessary local moments are not the nonzero source jet.
R11=R.subs({a:1+t,f:1,g:1})
residual=s.cancel(R11**2+s.Rational(15,2)*(1+t)**2*t**5)
num,den=s.fraction(residual)
modulus=3*t**4-5
check('local-moment control fails full source jet',s.rem(num,modulus,t)!=0)
check('control denominator invertible',s.gcd(den,modulus)==1)

# Genuine solutions outside b!=0, including BOTH leading roots and m!=0.
for A in [y**6/s.Integer(12),-y**6/s.Integer(4)]:
    zero('homogeneous d3 b0 survives',square_equation(y,y**3,A,0))
q=y**3+m
zero('nonzero-m d3 b0 family survives',square_equation(y,q,-q*q/4,0,m))
zero('degree-zero q control outside d>=3',square_equation(y,s.Integer(0),b*y,b))
elapsed=time.perf_counter()-START
check('runtime under 60 seconds',elapsed<60)
print(f'{COUNT} PASS, 0 FAIL; {elapsed:.3f} s. No Groebner computation.')
