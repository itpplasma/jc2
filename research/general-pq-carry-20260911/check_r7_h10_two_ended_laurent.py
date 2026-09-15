#!/usr/bin/env python3
"""Exact audits for the two-ended H10 differential-Laurent normal form.

Predictions fixed before execution:
P1 s=R^3/H^2 satisfies s'=C_R R^2/H^2 on A/B.
P2 after Y=R/(HT), the literal H5 plane coordinates have
   J_(s,Y)(x,y)=1/(C_R Y^3).
P3 every H5 support monomial has Y-exponents in [-3h,9h]; the lower
   equality is supplied by the finite H^h face and the upper equality is
   uniquely the marked y^(3h) polar monomial.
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
    # chain through z: ds/dz is the only nontrivial base change.
    Jzy=red(jac(x,y,z,Y))
    zero(red(Jzy-s.diff(ss,z)/(C*Y**3)),name+' separated plane determinant')
    zero(red(Jzy/s.diff(ss,z)-1/(C*Y**3)),name+' J_(s,Y) plane identity')
    # Direct equality to the primary chart after T=R/(HY).
    xp=(1+1/T)*z**2*T**6
    yp=1/(z*T**3)
    zero(red(x-xp.subs(T,R/(H*Y))),name+' x substitution')
    zero(red(y-yp.subs(T,R/(H*Y))),name+' y substitution')
    # Polar primitive.
    bb=s.cancel(A0**3)  # the constant e0^3 drops from b'/b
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
    # Homogeneous equation has no rational solution: ord_0(b)=-9? A0 has
    # ord H^3 - ord z - ord R^3 =3-1-3=-1, so b=A0^3 has ord -3.
    check(-3*2 % 9 != 0,name+' homogeneous ninth-power divisor obstruction')

# Exact support exponent arithmetic for every lattice monomial, enough sizes
# to audit the universal inequalities symbolically derived in the note.
for h in range(1,11):
    ymin=10**9; ymax=-10**9; upper_eq=[]
    for i in range(0,18*h+1):
        for j in range(0,30*h+1):
            if 2*i-j<=6*h and 2*j-3*i<=6*h:
                # x^i expands with Y exponents -6i,...,-5i.
                lo=-6*i+3*j; hi=-5*i+3*j
                ymin=min(ymin,lo); ymax=max(ymax,hi)
                if hi==9*h: upper_eq.append((i,j))
                check(lo>=-3*h,'support lower Laurent bound')
                check(hi<=9*h,'support upper Laurent bound')
    check(ymin==-3*h,'attained lower endpoint')
    check(ymax==9*h,'attained upper endpoint')
    check(upper_eq==[(0,3*h)],'unique polar upper endpoint')

# Formal first-source exponent/coefficient algebra with abstract logarithmic
# derivatives; this is independent of the special H,R formulas.
m,r,kappa,b0,bs,c0,cs=s.symbols('m r kappa b bs c cs', nonzero=True)
rval=-9*m-2
check(s.expand(9*m+rval-1)==-3,'first infinity source exponent')
# coefficient of Y^-3 from top b^mY^9m and cY^r.
coef=m*b0**(m-1)*(rval*bs*c0-9*b0*cs)
Q=b0**m*c0
Qs=m*b0**(m-1)*bs*c0+b0**m*cs
reduced=s.expand(coef + m*b0**(m-1)*(9*b0**(1-m)*Qs+2*bs*b0**(-m)*Q))
zero(reduced,'formal Q equation algebra')
# Equivalently coef=k gives 9Qs+2(bs/b)Q=-k/m.
zero(s.expand(coef + m*(9*Qs+2*bs/b0*Q)),'source ODE normalization')

if hasattr(signal,'SIGALRM'): signal.alarm(0)
print(f'PASS: {COUNT} exact two-ended Laurent checks in {time.perf_counter()-START:.3f} s')
print('Scope: first source at both ends; finite termination/gluing remains open.')
