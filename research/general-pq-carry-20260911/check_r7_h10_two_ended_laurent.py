#!/usr/bin/env python3
"""Exact audits for the two-ended H10 differential-Laurent normal form.

Predictions fixed before execution:
P1 s=R^3/H^2 satisfies s'=C_R R^2/H^2 on A/B.
P2 after Y=R/(HT), the literal H5 plane coordinates have
   J_(s,Y)(x,y)=1/(C_R Y^3).
P3 every COMPLETE H5 row, including its mandatory (u-1)^v factor, transforms
   into Y exponents in [-3h,9h]. The lower bound is a ROW cancellation and
   is not true monomial by monomial. The lower equality is the finite face;
   the upper equality is uniquely row ell=-3h, i.e. y^(3h).
P4 the first infinity-source exponent is r=-9m-2 and the coefficient
   equation reduces to 9 Q_s+2(b_s/b)Q=-k/m.
P5 the displayed A/B rational Q solve the polar inhomogeneous equation with
   nonzero constants; both A conjugates are retained.
No Groebner basis; these audits do not prove full H10 emptiness.
"""
from __future__ import annotations
import signal,time
import sympy as s

START=time.perf_counter(); COUNT=0
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('45 s cap')))
    signal.alarm(45)

def check(ok,label):
    global COUNT
    if not bool(ok): raise AssertionError(label)
    COUNT+=1

def zero(expr,label): check(s.cancel(expr)==0,label)

def jac(f,g,a,b): return s.diff(f,a)*s.diff(g,b)-s.diff(f,b)*s.diff(g,a)

z,Y,a,T=s.symbols('z Y a T', nonzero=True)
rel=2*a*a-5*a+5

def redA(expr):
    num,den=s.fraction(s.cancel(expr))
    num=s.rem(s.Poly(s.expand(num),a),s.Poly(rel,a)).as_expr()
    den=s.rem(s.Poly(s.expand(den),a),s.Poly(rel,a)).as_expr()
    return s.cancel(num/den)

def row(h,ell):
    q=max(0,(ell+1)//2)
    v=max(0,3*ell-3*h)
    D=6*h+2*ell-q-v
    return q,v,D

families=[
 ('A',z*(z-1)**4*(z-a),z*(z-1)*(z-a)*(z-(5-a)/3),-5*(a+1)/6),
 ('B',z*(z-1)**5,z*(z-1)*(9*z*z-21*z+14)/9,-s.Rational(14,9)),
]
for name,H,R,C in families:
    red=redA if name=='A' else s.cancel
    ss=s.cancel(R**3/H**2)
    zero(red(s.diff(ss,z)-C*R**2/H**2),name+' s derivative')
    A0=s.cancel(H**3/(z*R**3))
    x=z**2*(R/H)**6*Y**-6+z**2*(R/H)**5*Y**-5
    y=A0*Y**3
    Jzy=red(jac(x,y,z,Y))
    zero(red(Jzy-s.diff(ss,z)/(C*Y**3)),name+' separated plane determinant')
    zero(red(Jzy/s.diff(ss,z)-1/(C*Y**3)),name+' J_(s,Y) plane identity')
    xp=(1+1/T)*z**2*T**6
    yp=1/(z*T**3)
    zero(red(x-xp.subs(T,R/(H*Y))),name+' x substitution')
    zero(red(y-yp.subs(T,R/(H*Y))),name+' y substitution')
    bb=s.cancel(A0**3)
    if name=='A':
        gam=(5-a)/3
        Q=z*(z-gam)**2/(z-1)**6
        K=3*(2*a-7)/10
        inv=s.invert(s.Poly(2*a-7,a),s.Poly(rel,a)).as_expr()
        zero(red((2*a-7)*inv-1),'A K unit on both labels')
    else:
        q2=z*z-s.Rational(7,3)*z+s.Rational(14,9)
        Q=z*q2**2/(z-1)**8
        K=-s.Rational(27,14)
    zero(red(9*s.diff(Q,z)+2*s.diff(bb,z)*Q/bb-K*s.diff(ss,z)),
         name+' polar source primitive')
    check(red(K)!=0,name+' polar primitive nonzero source')
    check((-3*2) % 9 != 0,name+' homogeneous ninth-power divisor obstruction')

# P3: exact ROWWISE exponent bounds.  In the primary chart u=1+(H/R)Y and
# t=z(R/H)^3 Y^-3.  Coefficient factors in z do not alter the Y exponents.
# A row is u^q (u-1)^v sum_{r=0}^D a_r (u-1)^r t^ell.
for h in range(1,31):
    lower=[]; upper=[]
    for ell in range(-3*h,6*h+1):
        q,v,D=row(h,ell)
        check(D>=0,'row dimension nonnegative')
        # u^q has exponents 0..q; (u-1)^(v+r) has one exponent v+r.
        ymin=v-3*ell
        ymax=q+v+D-3*ell
        check(ymin>=-3*h,'rowwise lower Laurent bound')
        check(ymax<=9*h,'rowwise upper Laurent bound')
        if ymin==-3*h: lower.append(ell)
        if ymax==9*h: upper.append(ell)
    # finite-face rows ell>=h all begin at -3h; their sum is H^h.
    check(lower==list(range(h,6*h+1)),'finite-face lower endpoint rows')
    # only ell=-3h can attain the upper endpoint; its row has D=q=v=0.
    check(upper==[-3*h],'unique polar upper endpoint row')
    q,v,D=row(h,-3*h)
    check((q,v,D)==(0,0,0),'polar endpoint is y^(3h) row')

# Formal first-source exponent/coefficient algebra.
m,r,kappa,b0,bs,c0,cs=s.symbols('m r kappa b bs c cs', nonzero=True)
rval=-9*m-2
check(s.expand(9*m+rval-1)==-3,'first infinity source exponent')
coef=m*b0**(m-1)*(rval*bs*c0-9*b0*cs)
Q=b0**m*c0
Qs=m*b0**(m-1)*bs*c0+b0**m*cs
reduced=s.expand(coef + m*b0**(m-1)*(9*b0**(1-m)*Qs+2*bs*b0**(-m)*Q))
zero(reduced,'formal Q equation algebra')
zero(s.expand(coef + m*(9*Qs+2*bs/b0*Q)),'source ODE normalization')

if hasattr(signal,'SIGALRM'): signal.alarm(0)
print(f'PASS: {COUNT} exact two-ended Laurent checks in {time.perf_counter()-START:.3f} s')
print('Scope: first source at both ends; finite termination/gluing remains open.')
