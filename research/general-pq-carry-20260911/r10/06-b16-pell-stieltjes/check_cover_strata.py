#!/usr/bin/env python3
"""Exact regression oracle for R10-06 cover/stratum lemmas; not B16 emptiness."""
import sympy as S

count = 0
def zero(label, value):
    global count
    if S.cancel(S.expand(value)) != 0:
        raise AssertionError((label, S.factor(value)))
    count += 1

def main():
    y,z,b,u,uy,W = S.symbols("y z b u uy W")
    A=b*y*u
    Ap=b*(u+y*uy)
    q2=b*y*W
    E=6*(A-q2/4-b*y/6)**2-4*y*A*Ap-b**2*y**2/6+b*y*q2-6*b**2*y**3
    ell=W/2-2*u+1
    pell=3*(ell**2-1-4*y)-8*u*(u-1+y*uy)
    zero("source residual is half Pell residual", E-b**2*y**2*pell/2)
    R=S.symbols("R")
    quad=R**2+(-8*A+4*b*y)*R+16*A**2-S.Rational(16,3)*b*y*A-S.Rational(32,3)*y*A*Ap-16*b**2*y**3
    zero("independent quadratic in q squared", quad.subs(R,q2)-S.Rational(8,3)*E)
    discr=S.discriminant(quad,R)
    zero("original discriminant", discr-S.Rational(16,3)*y*(8*A*(Ap-b)+3*b**2*y*(1+4*y)))
    L=S.symbols("L")
    M=(L+z)/(z-1); Mm=-(L-z)/(z+1)
    zero("conjugation P2",(z-1)*M+(z+1)*Mm-2*z)
    zero("norm factor",M*Mm+(L**2-z**2)/(z**2-1))
    # P1 residual is -Pell/(4y), with the cover relation imposed.
    v=(u-1+y*uy)/y
    norm=2*u*v+3*M*Mm
    zero("P1 from Pell",S.cancel(norm).subs(z**2,1+4*y)+
         (3*(L**2-1-4*y)-8*u*(u-1+y*uy))/(4*y))
    zero("P3 L relation",2*u-(1+z)+(z-1)*M-(2*u+L-1))
    cp=S.symbols("cp")
    zero("fixed cubic divisor",(y**3*cp**2/2).subs(y,(z*z-1)/4)-(z*z-1)**3*cp**2/128)
    u2,c0=S.symbols("u2 c0")
    us=1-3*y+u2*y*y; ws=y**3*c0**2
    ls=ws/2-2*us+1
    ms=S.cancel((ls.subs(y,(z*z-1)/4)+z)/(z-1))
    zero("M at 1",ms.subs(z,1)-4)
    zero("M at -1",ms.subs(z,-1)-1)
    vs=S.cancel((us-1+y*S.diff(us,y))/y)
    zero("v at origin",vs.subs(y,0)+6)
    lift=us.subs(y,(z*z-1)/4)
    zero("chain rule",S.diff(lift,z)-z*S.diff(us,y).subs(y,(z*z-1)/4)/2)
    a1,a2,t,l1=S.symbols("a1 a2 t l1")
    ub=a1*t+a2*t*t; lb=l1*t
    branch=S.expand(3*(lb**2-4*t)-8*ub*(ub-1+(t-S.Rational(1,4))*S.diff(ub,t)))
    zero("ramified slope polynomial",branch.coeff(t,1)-2*(a1*a1+4*a1-6))
    zero("ramified square value",(-S.Rational(1,4))**3*128/2+1)
    mb=S.series((l1*z*z/4+z)/(z-1),z,0,3).removeO()
    zero("M simple at branch",mb.coeff(z,1)+1)
    r,k,sg=S.symbols("r k sg")
    jet=6*sg*z*((sg*z-1)*(6*z/(z*z-1)+2*k)-2*r)-6*z+8*r-4*(z*z-1)*r*r/z
    for sign in (-1,1):
        kval=-(5*z-sign)/(2*(z*z-1))
        zero("repeated-root logarithmic equation "+str(sign),jet.subs({sg:sign,r:0,k:kval}))
        c,cz=S.symbols("c cz")
        D=(z*z-1)**3*c*c/128
        Dz=(6*z*(z*z-1)**2*c*c+2*(z*z-1)**3*c*cz)/128
        # Derivative of D/(sign*z-1) controls the repeated-root stratum.
        zero("repeated-factor differential numerator "+str(sign),
             (sign*z-1)*Dz-sign*D -
             (z*z-1)**2*c*(sign*z-1)*(2*(z*z-1)*cz+(5*z-sign)*c)/128)
    th=S.symbols("th")
    d=3*th*th; p=2*d-1
    xi=(d+th)/(2*p); lam=1/(4*(2*th+1))
    zero("source leading quadratic",xi**2-d*xi/p+d*(3*d-1)/(12*p*p))
    zero("ODE leading quadratic",(64*d-48)*lam**2+24*lam-3)
    zero("leading branch pairing",xi-((4*d-3)*lam+3*(2*d+1)/4)/(3*p))
    zero("leading Pell ratio",1/(2*lam)-2-4*th)
    print(f"PASS: {count} exact algebra/jet checks. Terminal B16 emptiness is NOT tested.")

if __name__ == "__main__":
    main()
