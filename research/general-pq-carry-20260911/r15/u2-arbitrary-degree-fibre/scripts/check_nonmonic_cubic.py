#!/usr/bin/env python3
"""R15-U2 nonmonic cubic closure: frozen exact predictions.

Predicted pattern: after the original primitive pole bound removes all A(x)
denominators, the highest p-row of the cubic connection has c4=c3=0. The
trace-dual identity then forces its two nonconstant coefficients to vanish at
a repeated leading root, so its entire highest p-row is scalar. Any failed
symbolic identity falsifies that step. Valuation calibrations do not replace
the all-multiplicity proof or the quoted no-affine-line component theorem.
"""
from __future__ import annotations
import json
import platform
from pathlib import Path
import sympy as s

x,y,p,W,U,V=s.symbols('x y p W U V')
count=0; categories={}
def check(expr, category):
    global count
    if isinstance(expr,s.MatrixBase):
        for item in expr: check(item,category)
        return
    out=s.cancel(s.expand(expr))
    if out != 0: raise AssertionError((category,out))
    count+=1; categories[category]=categories.get(category,0)+1

def record(condition,category):
    global count
    if not condition: raise AssertionError(category)
    count+=1; categories[category]=categories.get(category,0)+1

# Arbitrary-coefficient raw remainder, with independent coefficient symbols.
A,B,C,D,Ax,Bx,Cx,Dx=s.symbols('A B C D Ax Bx Cx Dx',nonzero=True)
v0,v1,v2,w0,w1,w2=s.symbols('v0 v1 v2 w0 w1 w2')
f=A*y**3+B*y**2+C*y+D-p
raw=(3*A*y**2+2*B*y+C)*(w0+w1*y+w2*y**2) \
    -(Ax*y**3+Bx*y**2+Cx*y+Dx)*(v1+2*v2*y)
c4=3*A*w2-2*Ax*v2
c3=3*A*w1+2*B*w2-Ax*v1-2*Bx*v2
rem=s.Poly(s.rem(raw,f,y),y)
check(s.diff(rem.nth(0),p)-(c3/A-B*c4/A**2),'highest_p_row')
check(s.diff(rem.nth(1),p)-c4/A,'highest_p_row')
check(s.diff(rem.nth(2),p),'highest_p_row')

# Safe cubic model and generic discriminant at a repeated leading root.
H,b,cc,dd=s.symbols('H b cc dd')
r=b/3; S=cc-b**2/3; T=H*dd-r**3-S*r
P=H**2*y**3+H*b*y**2+cc*y+dd
F=W**3+S*W+T-p*H
check(F.subs(W,H*y+r)-H*(P-p),'safe_monic_model')
check(s.diff(F,W).subs(W,H*y+r)-s.diff(P,y),'safe_monic_model')
check(F.subs(W,r)-H*(dd-p),'affine_root')
Delta=s.discriminant(F,W)
check(Delta-(-4*S**3-27*(T-p*H)**2),'generic_discriminant')
check(s.diff(Delta,p)-54*H*(T-p*H),'generic_discriminant')
check(T.subs({H:0,cc:b**2/4})+b**3/108,'generic_discriminant')
check(F.subs({H:0,cc:b**2/4})-(W-b/3)*(W+b/6)**2,'double_factor')

# All local cases obey the claimed pole/inverse-different inequalities.
# l=ord H, sigma=ord quadratic discriminant, 1<=sigma<=l.
for l in range(1,17):
    for sigma in range(1,l+1):
        e=1 if sigma%2==0 else 2
        if sigma==2:
            record(e-1-e*s.Rational(sigma,2)==-1,'individual_residue_guard')
            continue
        qord=min(s.Integer(0),e*(1-s.Rational(sigma,2)))
        theta01=e*(l-s.Rational(sigma,2))
        theta2=e*(2*l-s.Rational(sigma,2))
        record(qord+theta01>=0,'trace_pole_bound')
        record(qord+theta2>=0,'trace_pole_bound')
        record(e*s.Rational(sigma,2)==int(e*s.Rational(sigma,2)), 'integral_orders')

# Exact highest-row ODE solutions and trace forcing in the sixth-power case.
c,c1,hN=s.symbols('c c1 hN')
for multiplicity in (1,2,3,4):
    K=x**multiplicity
    bb=2+x+x**2
    AA=K**6; BB=K**3*bb; CC=bb**2/4+x
    V2=c*K**4
    V1=s.Rational(2,3)*c*K*bb+c1*K**2
    check(3*AA*s.diff(V2,x)-2*s.diff(AA,x)*V2,'highest_ODE')
    check(3*AA*s.diff(V1,x)+2*BB*s.diff(V2,x)
          -s.diff(AA,x)*V1-2*s.diff(BB,x)*V2,'highest_ODE')
    vzero=1+x+x**3
    trace=3*vzero-BB*V1/AA+(BB**2/AA**2-2*CC/AA)*V2
    check(trace-(3*vzero+c*(bb**2/3-2*CC)/K**2-c1*bb/K),'trace_last_row')
    # Multiply by the legitimate scalar polynomial before evaluating at K=0.
    cleared=s.cancel(K**2*(trace-hN))
    check(cleared.subs(x,0)+s.Rational(2,3)*c,'trace_last_row')
    after_c=s.cancel(K*(trace.subs(c,0)-hN))
    check(after_c.subs(x,0)+2*c1,'trace_last_row')

# The raw trace pairing includes all three conjugate branches.
for deg in (3,4):
    aa=s.symbols('a',nonzero=True)
    ff=aa*y**deg+y+x-p
    def vec(h):
        rr=s.Poly(s.rem(h,ff,y),y)
        return s.Matrix([rr.nth(j) for j in range(deg)])
    TT=s.Matrix.hstack(*(vec(y**(j+1)) for j in range(deg)))
    MM=deg*aa*TT**(deg-1)+s.eye(deg)
    check(MM.det()-(-1)**(deg*(deg-1)//2)*aa**(2-deg)*s.discriminant(ff,y),'nonmonic_norm')
    coeff=s.Poly(ff,y)
    for i in range(deg):
        bi=sum(coeff.nth(k)*y**(k-1-i) for k in range(i+1,deg+1))
        for j in range(deg):
            check(s.Poly(s.rem(y**j*bi,ff,y),y).nth(deg-1)/aa
                  -(1 if i==j else 0),'nonmonic_trace_dual')

# Solved even-power calibration: actual inverse formula and critical equation.
ss,sp,alpha,leading=s.symbols('ss sp alpha leading',nonzero=True)
z=s.symbols('z')
for m in range(2,7):
    py=2*m*leading*z**(2*m-1)+m*ss*z**(m-1)
    check(py-m*z**(m-1)*(2*leading*z**m+ss),'even_power_critical')
    check(s.rem(sp*z**m+alpha,z**m+ss/(2*leading),z)
          -(alpha-ss*sp/(2*leading)),'even_power_critical')
    zz=y+x**2+1
    F0=lambda z:2*z**(2*m)+3*z**m
    P=F0(zz)+2*x+1
    hh=lambda w:w**2+w
    Q=s.Rational(3,2)*zz+hh(P)
    check(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)-3,'even_power_Keller')
    Z=s.Rational(2,3)*(V-hh(U))
    II=(U-F0(Z)-1)/2; JJ=Z-II**2-1
    check(Z.subs({U:P,V:Q},simultaneous=True)-zz,'even_power_inverse')
    check(II.subs({U:P,V:Q},simultaneous=True)-x,'even_power_inverse')
    check(JJ.subs({U:P,V:Q},simultaneous=True)-y,'even_power_inverse')
    PP=F0(JJ+II**2+1)+2*II+1
    QQ=s.Rational(3,2)*(JJ+II**2+1)+hh(PP)
    check(PP-U,'even_power_inverse'); check(QQ-V,'even_power_inverse')

out={'status':'PASS','assertions':count,'categories':categories,
     'python':platform.python_version(),'sympy':s.__version__,
     'scope':'finite exact regression; written unbounded proof and external theorem remain review obligations'}
base=Path(__file__).resolve().parent.parent
(base/'nonmonic-cubic-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
