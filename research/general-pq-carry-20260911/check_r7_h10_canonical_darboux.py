#!/usr/bin/env python3
"""Exact audits for r7-h10-canonical-darboux-subfield.

Predictions fixed before execution:
P1 primary chart has J_(z,T)(x,y)=-T and is birational;
P2 corrected primitives obey 3R'-2(H'/H)R=C_R on both A labels and B;
P3 X=H*T^3, Y=R/(H*T) obey J_(z,T)(X,Y)=-C_R*T;
P4 q=1/(X*Y^3)=H^2/R^3=(z-1)^L/D;
P5 D-XY^3(z-1)^L is degree L=5/7 in z and the finite q=1 remainder
   has degree L-3, retaining the missing finite sheets.
These are identity audits; they do not prove full H10 emptiness.
"""
from __future__ import annotations
import signal, time
import sympy as s

START=time.perf_counter(); COUNT=0
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('45 s cap')))
    signal.alarm(45)

def check(ok,label):
    global COUNT
    if not bool(ok): raise AssertionError(label)
    COUNT += 1

def zero(expr,label): check(s.cancel(expr)==0,label)

def jac(f,g,a,b): return s.diff(f,a)*s.diff(g,b)-s.diff(f,b)*s.diff(g,a)

z,T,a,Xs,Ys=s.symbols('z T a X Y', nonzero=True)
rel=2*a*a-5*a+5

def red(expr):
    num,den=s.fraction(s.cancel(expr))
    num=s.rem(s.Poly(s.expand(num),a),s.Poly(rel,a)).as_expr()
    den=s.rem(s.Poly(s.expand(den),a),s.Poly(rel,a)).as_expr()
    return s.cancel(num/den)

# Primary chart from the literal H5 substitution.
x=(1+1/T)*z**2*T**6
y=1/(z*T**3)
zero(jac(x,y,z,T)+T,'primary chart Jacobian')
u=s.cancel(x*y*y)
zero(u-(1+1/T),'u dictionary')
zero(1/(u-1)-T,'T inverse')
zero((u-1)**3/y-z,'z inverse')

families=[
 ('A',4,5,z*(z-1)**4*(z-a),z*(z-1)*(z-a)*(z-(5-a)/3),-5*(a+1)/6,
  z*(z-a)*(z-(5-a)/3)**3),
 ('B',5,7,z*(z-1)**5,z*(z-1)*(9*z*z-21*z+14)/9,-s.Rational(14,9),
  z*(z*z-s.Rational(7,3)*z+s.Rational(14,9))**3),
]
for name,e,L,H,R,C,D in families:
    reduce=red if name=='A' else s.cancel
    zero(reduce(3*s.diff(R,z)-2*s.diff(H,z)*R/H-C),name+' primitive ODE')
    check(reduce(C)!=0,name+' source unit')
    if name=='A':
        # units on both conjugates by quotient arithmetic
        for f,label in [(a,'a'),(a-1,'a-1'),(a+1,'a+1'),(5-a,'5-a')]:
            inv=s.invert(s.Poly(f,a),s.Poly(rel,a)).as_expr()
            zero(red(f*inv-1),'A unit '+label)
    XX=H*T**3
    YY=R/(H*T)
    zero(reduce(jac(XX,YY,z,T)+C*T),name+' Darboux chart identity')
    # chain ratio J_XY / J_xy
    zero(reduce(jac(XX,YY,z,T)-C*jac(x,y,z,T)),name+' constant plane Jacobian ratio')
    q=s.cancel(1/(XX*YY**3))
    zero(reduce(q-H**2/R**3),name+' q from X,Y')
    zero(reduce(H**2/R**3-(z-1)**L/D),name+' canonical rational function')
    zero(reduce(D-XX*YY**3*(z-1)**L),name+' prime-degree equation')
    poly=s.Poly(s.together(D-Xs*Ys**3*(z-1)**L),z)
    check(poly.degree()==L,name+' equation z-degree L')
    check(poly.LC()!=0,name+' equation leading coefficient nonzero polynomial')
    # q=1: cancellation of top 3 degrees is exact, leaving L-3 finite sheets.
    rem=reduce(s.expand(D-(z-1)**L))
    check(s.degree(s.fraction(rem)[0],z)==L-3,name+' finite q=1 sheet degree')
    # q' identity independently detects the ramified infinity order 3.
    qq=reduce((z-1)**L/D)
    zero(reduce(s.diff(qq,z)+C*H**2/R**4),name+' q derivative identity')
    # general beta homogeneity of the primitive
    beta=s.symbols('beta', nonzero=True)
    Hb=s.expand(beta**6*H.subs(z,z/beta))
    Rb=s.expand(beta**4*R.subs(z,z/beta))
    Cb=beta**3*C
    zero(reduce(3*s.diff(Rb,z)-2*s.diff(Hb,z)*Rb/Hb-Cb),name+' beta-scaled primitive')

# A trace/derivation sanity oracle in a generic quadratic separable extension:
# trace commutes with d/dX after implicit differentiation w^2-X=0.
w,Q=s.symbols('w Q')
# element A=p+q*w has trace 2p; derivative in the extension w_X=1/(2w).
p=s.Function('p')(Xs); qf=s.Function('q')(Xs)
A=p+qf*w
Ax=s.diff(p,Xs)+s.diff(qf,Xs)*w+qf/(2*w)
Ax_conj=Ax.subs(w,-w)
zero(s.simplify(Ax+Ax_conj-2*s.diff(p,Xs)),'trace commutes with derivation control')

if hasattr(signal,'SIGALRM'): signal.alarm(0)
print(f'PASS: {COUNT} exact canonical-Darboux checks in {time.perf_counter()-START:.3f} s')
print('Scope: field/symplectic reduction only; full A/B H10 remains open.')
