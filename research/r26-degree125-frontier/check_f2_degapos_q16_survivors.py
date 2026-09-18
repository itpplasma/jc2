#!/usr/bin/env python3
"""Exact scoped controls for the R26 F2 deg(a)>0 Q16 packet."""
import sympy as S

w,e=S.symbols('w e')
I=S.I
rt3=S.sqrt(3)
rt6=S.sqrt(6)
checks=[]

def check0(name, expr):
    ok=(S.simplify(S.cancel(expr))==0)
    checks.append((name,ok))
    if not ok:
        raise AssertionError(name)

# Local discriminant-zero residues of the exact normalized Q16 numerator.
# At a simple root normalize r=e,U=e*u,W=e*z,h=h0 and Q17 gives
# X=h0*z+O(e).  The last Q16 residue is the cube (z-3h0*u)^3.
u,z,h0,x1,p0,w0=S.symbols('u z h0 x1 p0 w0')
rr=e
UU=e*u
WW=e*z
hh=h0
XX=h0*z+x1*e
P11=XX/81
F9=(81*UU**4*hh-36*UU**3*WW-27*UU**3*hh**3
    +81*UU**2*WW*hh**2-27*UU*WW**2*hh+WW**3+9*WW**2*hh**3)
N=(F9
   +rr*(-1458*P11*(3*UU**2*hh-UU*WW+WW*hh**2))
   +rr**2*(2187/w0*(3*p0*UU**2+2*p0*WW*hh+27*P11**2*hh*w0))
   +rr**3*(-13122/w0*(27*p0*P11)))
check0('simple-root Q16 cube', S.expand(N).coeff(e,3)-(z-3*h0*u)**3)

# At a full-U-order double root normalize r=e^2,U=e^2*u,W=e^2*z.
# Put delta=(X-hZ)' in this coordinate.  The first two remaining Q16
# coefficients are the displayed cusp and, off delta=0, the P10 pivot.
delta=S.symbols('delta')
rr=e**2
UU=e**2*u
WW=e**2*z
XX=h0*z+delta*e
P11=XX/81
F9=(81*UU**4*h0-36*UU**3*WW-27*UU**3*h0**3
    +81*UU**2*WW*h0**2-27*UU*WW**2*h0+WW**3+9*WW**2*h0**3)
N=(F9
   +rr*(-1458*P11*(3*UU**2*h0-UU*WW+WW*h0**2))
   +rr**2*(2187/w0*(3*p0*UU**2+2*p0*WW*h0+27*P11**2*h0*w0))
   +rr**3*(-13122/w0*(27*p0*P11)))
check0('full-double Q16 cusp',
       S.expand(N).coeff(e,6)-((z-3*h0*u)**3+9*h0*delta**2))
check0('full-double P10 pivot',
       S.expand(N).coeff(e,7)
       -18*delta*(-3*h0*u**2*w0-243*p0+u*w0*z)/w0)


def verify(name,r,h,U,Z,X,P10):
    """Verify the reduced Q17 and full normalized Q16 divisibilities."""
    A=S.cancel(U**2/r)
    Y=S.cancel(h*U/r)
    W=S.expand(r*Z)
    L8=S.expand(3*A**2-3*h*Y*A+6*h*A*Z-U*Z**2+h**2*Z**2)
    Q8=S.cancel(X**2-(3*A+2*h*Z)*X+L8)
    num,_=S.together(Q8).as_numer_denom()
    check0(name+' Q17 remainder', S.rem(S.expand(num),S.expand(r),w))

    P11=X/81
    P9=S.Integer(0)
    F9=(81*U**4*h-36*U**3*W-27*U**3*h**3
        +81*U**2*W*h**2-27*U*W**2*h+W**3+9*W**2*h**3)
    N16=(F9
       +r*(-1458*P11*(3*U**2*h-U*W+W*h**2))
       +r**2*(2187/w*(3*P10*U**2+2*P10*W*h+27*P11**2*h*w))
       +r**3*(-13122/w*(27*P10*P11+P9*W)))
    # w is a unit on r=0 because r(0)!=0.
    check0(name+' Q16 remainder',
           S.rem(S.expand(S.cancel(w*N16)),S.expand(r**4),w))

    s=S.cancel((U+h**2)/3)
    P12=S.cancel((W+3*h*U+h**3)/27)
    ok=(S.degree(h,w)<=3 and S.degree(s,w)<=7 and
        S.degree(P11,w)<=11 and S.degree(P10,w)<=12 and
        S.degree(P12,w)<=12)
    checks.append((name+' native degree bounds',bool(ok)))
    if not ok:
        raise AssertionError(name+' native degree bounds')
    return A,Y

# Choose one root t of t^2-3t+3=0.
t=(3+I*rt3)/2

# S22, deg a=2: both double roots are U-simple.
d=(w-1)*(w-2)
r=d**2
h=d
U=d
Z=S.Rational(3,2)
X=(S.Rational(3,2)*w**2-I*rt3*w**2/4
   -S.Rational(9,2)*w+3*I*rt3*w/4+S.Rational(9,2))
P10=-I*rt3*w/1944
A,Y=verify('S22 deg-a2',r,h,U,Z,X,P10)
check0('S22 deg-a2 A=1',A-1)
check0('S22 deg-a2 Y=1',Y-1)

# S22, deg a=1: w=1 is U-simple and w=2 has full U-order.
r=(w-1)**2*(w-2)**2
h=w-1
U=(w-1)*(w-2)**2
Z=S.Rational(3,2)
X=(w**3*(rt6/4-I*rt3/4)
   +w**2*(-rt6+S.Rational(3,2)+7*I*rt3/4)
   +w*(-S.Rational(9,2)+5*rt6/4-4*I*rt3)
   -rt6/2+S.Rational(9,2)+3*I*rt3)
P10=(w**2*(rt6/243+I*rt3/486)
     +w*(-rt6/108-7*I*rt3/1944)
     +5*rt6/972+I*rt3/972)
verify('S22 deg-a1',r,h,U,Z,X,P10)

# S211, deg a=1: w=1 is U-simple; w=2,3 are simple roots.
# The polynomial Z is chosen so 2Z=3Y at w=1 and Z=3Y at w=2,3.
r=(w-1)**2*(w-2)*(w-3)
h=w-1
U=(w-1)*(w-2)*(w-3)
A=(w-2)*(w-3)
Z=3-S.Rational(3,4)*A
X=(w**3*(-S.Rational(3,4)-I*rt3/8)
   +w**2*(6+5*I*rt3/4)
   +w*(-S.Rational(51,4)-31*I*rt3/8)
   +S.Rational(21,2)+15*I*rt3/4)
P10=(w*(S.Rational(1,162)+7*I*rt3/3888)
     +S.Rational(1,324)+I*rt3/972)
verify('S211 deg-a1',r,h,U,Z,X,P10)

print(f"R26_F2_DEGAPOS_Q16_SURVIVORS_PASS {sum(ok for _,ok in checks)}/{len(checks)}")
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
