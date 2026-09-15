#!/usr/bin/env python3
"""Exact symbolic checker for the gcd-2 chi=m^2 pencil reduction."""
import sympy as s, time
T=time.time(); z=s.symbols('z')
P,S,R,Pp,Sp=s.symbols('P S R Pp Sp')
x,beta,eta,m=s.symbols('x beta eta m')

def ck(name,e):
    if s.expand(e)!=0: raise AssertionError(name+': '+str(s.factor(e)))
    print('PASS',name)
    if time.time()-T>55: raise TimeoutError('55 s cap')

# m-free building blocks after E=P-x/4, O=m*S, b=m*beta, x=m^2.
K0=-6*P+8*z*Pp+3*z*R**2
J0=-2*S+8*z*Sp+3*R+2*beta
L0=3*z*R**3+6*beta*z*R**2+4*eta*z*R+8*beta*eta*z
L1=-3*R+6*beta
M0=48*P**2-64*z*P*Pp-24*z*P*R**2+3*z**2*R**4
M1=-24*P+16*z*Pp+6*z*R**2+24*beta*z*R+8*eta*z
A0=s.expand(L0-4*K0*S-4*P*J0)
A1=s.expand(L1-6*S+J0)
N1=s.expand(M1-8*z*S*J0)
ck('A1 Euler simplification',A1-8*(z*Sp-S+beta))

# Rebuild the four parity polynomials of the previous checkpoint and check
# exact affine splitting.  Treat x=m^2 algebraically at the end.
E=P-x/4; O=m*S; b=m*beta
K=-6*E+8*z*Pp+3*z*R**2
J=-2*O+8*z*m*Sp+3*m*R+2*b
L=3*m*z*R**3+6*b*z*R**2+4*eta*m*z*R-3*m**3*R+8*b*eta*z+6*b*m**2
M=48*E**2-64*z*E*Pp-24*z*E*R**2+3*z**2*R**4+24*b*m*z*R+8*eta*m**2*z-3*m**4
subs={m**2:x,m**3:m*x,m**4:x**2}
def red(e):
    e=s.expand(e)
    # repeated substitutions are deterministic after expansion
    return s.expand(e.xreplace({m**4:x**2,m**3:m*x,m**2:x}))
ck('K affine',red(K)-(K0+s.Rational(3,2)*x))
ck('J linear m',red(J)-m*J0)
ck('L affine after m',red(L)-m*(L0+x*L1))
ck('M affine chi',red(M)-(M0+x*M1))

odd_pencil=s.expand(A0+x*A1)
even_pencil=s.expand(M0+x*N1)
ck('odd pencil reconstruction',red((L-4*K*O-4*E*J)/m)-odd_pencil)
ck('even pencil reconstruction',red(M-8*z*O*J)-even_pencil)

# Eliminate chi without division.
D=s.expand(A0*N1-M0*A1)
ck('determinant elimination identity',s.expand(A1*even_pencil-N1*odd_pencil)+D)

# Constant-ratio consequences: if A0+x*A1=0 with x constant then its
# Wronskian vanishes.  Verify the algebraic implication symbolically using
# formal derivatives A0d,A1d etc.
A0d,A1d,M0d,N1d=s.symbols('A0d A1d M0d N1d')
ck('odd Wronskian consequence',s.expand((A0d+x*A1d)*A1-(A0+x*A1)*A1d)-(A0d*A1-A0*A1d))
ck('even Wronskian consequence',s.expand((M0d+x*N1d)*N1-(M0+x*N1)*N1d)-(M0d*N1-M0*N1d))

# For S=beta+s1 z+...+sn z^n, A1 has no z^0 or z^1 term and leading
# coefficient 8(n-1)sn. Check on a generic finite symbolic polynomial.
n=6; cc=s.symbols('s0:'+str(n+1))
Sg=beta+sum(cc[k]*z**k for k in range(1,n+1))
Ag=s.expand(8*(z*s.diff(Sg,z)-Sg+beta))
ck('A1 constant',Ag.subs(z,0))
ck('A1 linear',s.expand(Ag).coeff(z,1))
ck('A1 leading',s.expand(Ag).coeff(z,n)-8*(n-1)*cc[n])

print('PASS all chi-pencil checks; %.3f s'%(time.time()-T))
