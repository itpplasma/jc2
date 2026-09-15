#!/usr/bin/env python3
"""Symbolic oracle for the gcd-2 parity reduction in the B16 source-open.
No repository imports, no Groebner bases, no finite-degree extrapolation.
"""
import sympy as s, time
T=time.time(); z=s.symbols('z')
E,O,R,Ep,Op,Rp=s.symbols('E O R Ep Op Rp')
m,b,eta=s.symbols('m b eta')

def ck(name,x):
    if s.expand(x)!=0: raise AssertionError(name+': '+str(s.factor(x)))
    print('PASS',name)
    if time.time()-T>55: raise TimeoutError('55 s cap')

def add(x,y): return (s.expand(x[0]+y[0]),s.expand(x[1]+y[1]))
def mul(x,y): return (s.expand(x[0]*y[0]+z*x[1]*y[1]),s.expand(x[0]*y[1]+x[1]*y[0]))
def sc(a,x): return (s.expand(a*x[0]),s.expand(a*x[1]))
def ymul(x): return (s.expand(z*x[1]),s.expand(x[0]))

# q=m+yR, A=E+yO; derivatives with respect to y.
q=(m,R); A=(E,O); Ay=(O+2*z*Op,2*Ep)
B=(m*m/s.Integer(4),m*R/s.Integer(4)-b/s.Integer(6))
q2=mul(q,q)
inner=add(add(A,sc(-s.Rational(1,4),q2)),B)
mu1=-m*eta/3; mu0=b*eta/3
SQ=add(sc(6,mul(inner,inner)),sc(-4,ymul(mul(A,Ay))))
SQ=add(SQ,sc(-6,mul(B,B)))
SQ=add(SQ,sc(b,ymul(q2)))
SQ=add(SQ,sc(-3*mu1*z,q))
SQ=add(SQ,(0,6*mu0*z))
EV,OD=map(s.expand,SQ)

EV_expected=(24*b*m*R*z-16*b*O*z+48*E**2-64*E*Ep*z-24*E*R**2*z
 +8*eta*m**2*z-3*m**4-24*m*O*R*z+16*O**2*z-64*O*Op*z**2+3*R**4*z**2)/8
OD_expected=(-8*b*E+8*b*eta*z+6*b*m**2+6*b*R**2*z-12*E*m*R+32*E*O
 -32*E*Op*z-32*Ep*O*z+4*eta*m*R*z-3*m**3*R+3*m*R**3*z-12*O*R**2*z)/4
ck('even part from original square',EV-EV_expected)
ck('odd part from original square',OD-OD_expected)

K=-6*E+8*z*Ep+3*z*R**2
L=3*m*z*R**3+6*b*z*R**2+4*eta*m*z*R-3*m**3*R+8*b*eta*z+6*b*m**2
M=48*E**2-64*z*E*Ep-24*z*E*R**2+3*z**2*R**4+24*b*m*z*R+8*eta*m**2*z-3*m**4
J=-2*O+8*z*Op+3*m*R+2*b

# Exact linear recombination of the odd equation.
ck('odd factor identity',L-4*K*O-4*E*J-4*OD)

# The even equation becomes M=8z O J once OD=EV=0.  Verify the
# polynomial syzygy before imposing either equation.
ck('even factor syzygy',M-8*z*O*J-8*EV-4*O*OD)

# Eliminate O' from OD and compare with the compact quadratic.
op_solution=s.solve(s.Eq(OD,0),Op)[0]
num,den=s.together(EV.subs(Op,op_solution)).as_numer_denom()
quad=8*z*K*O**2-2*z*L*O+E*M
# sympy's denominator is 8E with this normalization.
ck('quadratic elimination',s.expand(num*8*E/den)-s.expand(quad))

# Discriminant square identity modulo the quadratic, written as a syzygy.
A2=8*z*K; A1=-2*z*L; A0=E*M
Disc=s.expand(A1**2-4*A2*A0)
root=-2*z*(L-8*K*O)
ck('discriminant syzygy',Disc-root**2+32*z*K*quad)

# Leading coefficients in the d=2n+1 parity sector.  The R5 axis solve
# gives g=-1/[2(3 theta-2)] at [y^d]A/m.  J's top coefficient is the
# displayed scalar, nonzero for every d>=5 at both theta signs.
theta=s.symbols('theta')
d=3*theta**2
g=-1/(2*(3*theta-2))
jtop=s.factor((4*d-6)*g+3)
ck('J top scalar formula',jtop + 3*(theta-1)*(2*theta-1)/(3*theta-2))

# Constant-term guards: E(0)=-m^2/4, O(0)=b, R(0)=0 imply J(0)=M(0)=0.
ck('J origin guard',J.subs({O:b,R:0,z:0}))
ck('M origin guard',M.subs({E:-m**2/4,R:0,z:0}))

print('PASS all symbolic parity checks; %.3f s'%(time.time()-T))
