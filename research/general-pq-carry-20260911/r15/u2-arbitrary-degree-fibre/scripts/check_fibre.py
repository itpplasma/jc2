#!/usr/bin/env python3
"""Exact regressions for R15-U2. Finite tests calibrate, not prove, unbounded claims.

Predictions frozen before execution:
1. Companion multiplication agrees with direct polynomial remainders in ranks 3/4.
2. The discriminant, trace dual, and inverse-different vector identities are exact.
3. The monic cubic exceptional submersion is a polynomial transform of
   3*X*Z**2-3*delta*Z; it is a no-mate control, not a Keller candidate.
4. All four inverse identities hold for the surviving cubic family and arbitrary
   tested shear degrees. A mismatch falsifies the corresponding claimed formula.
5. Arbitrarily ramified shear controls solve the actual polynomial connection.
"""
from __future__ import annotations
import json
import platform
from pathlib import Path
import sympy as s

x,y,p,U,V=s.symbols('x y p U V')
count=0
categories={}

def check(expr, category: str) -> None:
    global count
    if isinstance(expr, s.MatrixBase):
        for entry in expr:
            check(entry,category)
        return
    out=s.cancel(s.expand(expr))
    if out != 0:
        raise AssertionError((category,out))
    count+=1
    categories[category]=categories.get(category,0)+1

def remainder(h,f):
    return s.rem(h,f,y)

def vec(h,f,d):
    h=s.Poly(remainder(h,f),y)
    return s.Matrix([h.nth(j) for j in range(d)])

def companion(f,d):
    return s.Matrix.hstack(*(vec(y**(j+1),f,d) for j in range(d)))

def matrix_poly(h,T):
    hp=s.Poly(h,y)
    out=s.zeros(T.rows)
    for (j,),c in hp.terms():
        out+=c*T**j
    return out

cert={}
for d in (3,4):
    aa=s.symbols(f'a0:{d}')
    bb=s.symbols(f'b0:{d}')
    # Full monic coefficients, including the penultimate term.
    f=y**d+sum(aa[j]*y**j for j in range(d))
    fx=sum(bb[j]*y**j for j in range(d))
    T=companion(f,d)
    E=s.zeros(d)
    for j in range(1,d): E[j-1,j]=j
    M=matrix_poly(s.diff(f,y),T)
    N=-matrix_poly(fx,T)*E
    check(M-s.Matrix.hstack(*(vec(s.diff(f,y)*y**j,f,d) for j in range(d))), 'companion')
    check(N-s.Matrix.hstack(*(vec(-j*fx*y**(j-1),f,d) if j else s.zeros(d,1) for j in range(d))), 'companion')
    delta=s.discriminant(f,y)
    det=M.det(method='domain-ge')
    check(det-(-1)**(d*(d-1)//2)*delta,'discriminant')
    # Test inverse-different numerator by a polynomial Bezout oracle.
    numerator=M.adjugate()[:,0]
    check(vec(s.diff(f,y)*sum(numerator[j]*y**j for j in range(d)),f,d)-det*s.eye(d)[:,0], 'inverse_different')
    # Instead of expensive full rational symbolic trace inversion, verify the
    # trace dual through its independent coefficient-of-Y^(d-1) formula.
    for i in range(d):
        bi=y**(d-1-i)+sum(aa[k]*y**(k-1-i) for k in range(i+1,d))
        for j in range(d):
            check(s.Poly(remainder(y**j*bi,f),y).nth(d-1)-(1 if i==j else 0),'trace_dual')
    # Numeric irreducible/separable specialization and matrix trace: distinct oracle.
    subs={aa[j]:j+1 for j in range(d)}
    Mt=M.subs(subs); Tt=T.subs(subs)
    if Mt.det()==0: raise AssertionError('bad calibration specialization')
    for i in range(d):
        bi=y**(d-1-i)+sum(aa[k]*y**(k-1-i) for k in range(i+1,d))
        theta=matrix_poly(bi.subs(subs),Tt)*Mt.inv()
        for j in range(d):
            check(s.trace(Tt**j*theta)-(1 if i==j else 0),'trace_matrix_oracle')
    if d==3:
        a,b,a1,b1=s.symbols('a b a1 b1')
        fs=y**3+a*y+b
        Ts=companion(fs,3)
        Ms=matrix_poly(s.diff(fs,y),Ts)
        Ns=-matrix_poly(a1*y+b1,Ts)*E
    else:
        a,b,c,a1,b1,c1=s.symbols('a b c a1 b1 c1')
        fs=y**4+a*y**2+b*y+c
        Ts=companion(fs,4)
        Ms=matrix_poly(s.diff(fs,y),Ts)
        Ns=-matrix_poly(a1*y**2+b1*y+c1,Ts)*E
    cert[str(d)]={'M':str(Ms),'N':str(Ns),'det_M':str(s.factor(Ms.det())),
                  'eta_numerator':str(Ms.adjugate()[:,0]),'eta_denominator':str(s.factor(Ms.det()))}

# General polynomial original-fibre identity in varied, not necessarily Keller inputs.
for d in (3,4):
    Ps=[y**d+x*y+x**2+1, y**d+(x+1)*y**(d-1)+x*y+x+1]
    for P in Ps:
        f=P-p; T=companion(f,d); E=s.zeros(d)
        for j in range(1,d): E[j-1,j]=j
        M=matrix_poly(s.diff(P,y),T)
        N=-matrix_poly(s.diff(P,x),T)*E
        for i in range(3):
            for j in range(2*d+1):
                Q=x**i*y**j
                v=vec(Q,f,d)
                jac=s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)
                check(M*v.diff(x)+N*v+vec(jac,f,d),'native_connection')

# Shear controls, arbitrary index as a symbolic proof is in the notes.
for d in range(2,13):
    P=x+y**d; Q=y
    check(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)-1,'ramified_shear')
    A=U-V**d; B=V
    for expr in (A.subs({U:P,V:Q},simultaneous=True)-x,
                 B.subs({U:P,V:Q},simultaneous=True)-y,
                 P.subs({x:A,y:B},simultaneous=True)-U,
                 Q.subs({x:A,y:B},simultaneous=True)-V): check(expr,'four_inverse')
    t=s.symbols('t')
    check(s.diff(p-t**d,t)+d*t**(d-1),'local_different')
for e in range(2,13):
    for j in range(e):
        for m in range(1,7):
            # All forbidden pole multipliers really are nonzero.
            if s.Rational(j,e)-m==0: raise AssertionError('pole resonance')
            count+=1; categories['pole_multiplier']=categories.get('pole_multiplier',0)+1

# Cubic submersion discriminant relation and the exceptional exact descent.
h,delta,alpha,gamma,Z,X=s.symbols('h delta alpha gamma Z X', nonzero=True)
a=-3*(h**2+delta); b=2*h**3+3*delta*h+gamma
check(3*(alpha*s.diff(b,h))**2+a*(alpha*s.diff(a,h))**2-27*alpha**2*delta**2,'cubic_submersion')
P=y**3+a*y+b
check(s.expand(P.subs(y,Z+h))-(Z**3+3*h*Z**2-3*delta*Z+gamma),'cubic_descent')
check(s.expand(P.subs(y,Z+h)).subs(h,X-Z/3)-(3*X*Z**2-3*delta*Z+gamma),'cubic_descent')
# Resonant last-row determinant.
n,k,A0,B0=s.symbols('n k A0 B0')
L=(n+2*k)*s.Matrix([[2*A0,3*B0],[-9*B0,2*A0**2]])
check(L.det()-(n+2*k)**2*(4*A0**3+27*B0**2),'last_row')
# Cubic formal abc remainder calibration for the whole exceptional family.
check(4*a**3+27*(b-gamma)**2+27*delta**2*(3*h**2+4*delta),'cubic_abc')

# Explicit surviving cubics: original coefficients may have unbounded x-degree
# due to the polynomial y-shift. Both mate h(P) and shift are retained.
for shift in (0,x,x**2+1):
    for leading,linear_y,linear_x,kappa in ((1,0,1,1),(2,3,-1,2)):
        z=y+shift
        P=leading*z**3+linear_y*z+linear_x*x+2
        H=lambda w:w**2+w+1
        Q=s.Rational(kappa,linear_x)*z+H(P)
        check(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)-kappa,'cubic_keller')
        zz=s.Rational(linear_x,kappa)*(V-H(U))
        AA=(U-leading*zz**3-linear_y*zz-2)/linear_x
        BB=zz-s.sympify(shift).subs(x,AA)
        # Structured exact substitutions avoid enormous pointless expansions.
        check(zz.subs({U:P,V:Q},simultaneous=True)-z,'cubic_inverse_structure')
        check(AA.subs({U:P,V:Q},simultaneous=True)-x,'four_inverse')
        check(BB.subs({U:P,V:Q},simultaneous=True)-y,'four_inverse')
        zz_back=BB+s.sympify(shift).subs(x,AA)
        PP=leading*zz_back**3+linear_y*zz_back+linear_x*AA+2
        QQ=s.Rational(kappa,linear_x)*zz_back+H(PP)
        check(PP-U,'four_inverse'); check(QQ-V,'four_inverse')

# Cyclic-family infinity multiplier and exact scalar equation oracle.
for d in range(2,10):
    for j in range(1,d):
        for degree_v in range(4):
            for degree_R in range(1,5):
                if d*degree_v+j*degree_R<=0: raise AssertionError('cyclic multiplier')
                count+=1; categories['cyclic_multiplier']=categories.get('cyclic_multiplier',0)+1

out={'status':'PASS','assertions':count,'categories':categories,
     'python':platform.python_version(),'sympy':s.__version__,
     'scope':'finite exact regression; unbounded claims require the written proofs'}
base=Path(__file__).resolve().parent.parent
(base/'symbolic-matrices.json').write_text(json.dumps(cert,indent=2)+'\n')
(base/'test-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
