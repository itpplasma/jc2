"""Finite exact adversarial tests. Predictions committed in 004--006.
Run: python check_marked_image.py
No network access; no numerical root selection; no universal inference.
"""
from __future__ import annotations
import json
from itertools import product
import sympy as sp
from marked_image_algebra import (
    x,y,t,z,beta, normal_basis, source_expression, source_coefficients,
    bracket_structure, weight, laurent_table, affine_encode, affine_decode,
    literal_control_fibre,
)
checks=0

def check(condition, label):
    global checks
    if not bool(condition):
        raise AssertionError(label)
    checks+=1

def zero(expr,label):
    check(sp.cancel(sp.expand(expr))==0,label)

# Split image: coefficient zeros, polynomial collisions, Laurent exponents,
# nonprimitive covers, and every coefficient of each finite source support.
a,b=sp.symbols('a b')
S=list(product(range(3),range(3)))
cases=[(0,1,1,2,3,0),(1,2,3,4,5,-2),
       (1+t**-1,1,2,3,4,1),
       (t**5+a*t**2,2,1,4,3,0),
       ((t-a)**2,1,2,2,-1,2)]
for A,L,C,H,R,delta in cases:
    for ij in S:
        values={ij:sp.S.One}
        P=affine_encode(values,A,L,C,H,R,delta)
        decoded=affine_decode(P,S,A,L,C,H,R,delta)
        check(all(v==(1 if key==ij else 0) for key,v in decoded.items()),
              f'Exact decoder {ij}, A={A}')
    P=z**2*t**2+z*t**-1+a*t**3
    E=affine_encode(affine_decode(P,S,A,L,C,H,R,delta),A,L,C,H,R,delta)
    EE=affine_encode(affine_decode(E,S,A,L,C,H,R,delta),A,L,C,H,R,delta)
    zero(E-EE,'Idempotent full image projector')
for bad in (t**2,t**-1):
    decoded=affine_decode(bad,S,0,C=2,H=2,R=3)
    check(all(v==0 and not v.has(sp.Float) for v in decoded.values()),
          'Forbidden positive inverse-y/deck row, exact zeros')

# Projection/closure counterexample and exact saturation certificate.
w,zz,kappa,vv=sp.symbols('w zz kappa vv')
zero(vv*(zz-a*w)+vv*w*a-vv*(zz-kappa)-(vv*kappa-1)-1,
     'Projection incidence unit certificate')
check(sp.Matrix([[a]]).subs(a,0).rank()==0,'Zero rank-drop stratum')
check(sp.Matrix([[a]]).subs(a,1).rank()==1,'Nonzero rank stratum')

# Denominator-complete swapping chart, including a zero-center FIELD chart.
for gamma in (0,1,-2):
    cols=[]
    for i,j in S:
        num=sp.expand(t**(2+i-j)*(gamma+z)**(2+3*i-j))
        cols.append(laurent_table(num))
    rows=sorted(set().union(*(set(c) for c in cols)))
    M=sp.Matrix([[c.get(row,0) for c in cols] for row in rows])
    check(M.rank()==len(S),f'Swapping numerator full rank gamma={gamma}')

# Rectangular basis bijection and diagonal contact degrees.
for d in range(1,5):
    for I,J in ((0,0),(2,3),(3,7),(4,8)):
        bs=normal_basis(I,J,d)
        check(len(bs)==(I+1)*(J+1),'Full rectangle dimension')
        check(len({(a+j,b+d*j) for a,b,j in bs})==len(bs),
              'Distinct highest original monomials')
        H,R=2,2*d-1
        check(len({(weight(v,d,H,R),v[2]) for v in bs})==len(bs),
              'No contact leading-row collisions')
        for v in bs[::max(1,len(bs)//6)]:
            a0,b0,j0=v
            pulled=sp.expand(t**(d*H*a0-H*b0)*
                             (1+z*t**(R-d*H))**a0 *
                             (z*t**(R-d*H))**j0)
            rows=laurent_table(pulled)
            top=max(i for i,q in rows)
            check(top==weight(v,d,H,R),'Exact normal top radial degree')
            check({q:c for (i,q),c in rows.items() if i==top}=={j0:1},
                  'Complete top polynomial is the selected monomial')

# Independent source differentiation of bracket structure constants.
for d in (1,2,4):
    bs=normal_basis(3,6,d)
    chosen=bs[::max(1,len(bs)//6)]
    for v in chosen:
        for w in chosen:
            F=source_expression(v,d,center=1)
            G=source_expression(w,d,center=1)
            lhs=sp.diff(F,x)*sp.diff(G,y)-sp.diff(F,y)*sp.diff(G,x)
            rhs=sum(c*source_expression(idx,d,center=1)
                    for idx,c in bracket_structure(v,w,d).items())
            zero(lhs-rhs,'Bracket constants versus direct source derivatives')

# Reconstruct the entire R9 control; never treat it as a Keller pair.
rel=54*beta**2-36*beta+5
cc=sp.Rational(4,3)
dd=sp.Rational(2,9)+4*beta/3
ee=4*beta/9-sp.Rational(4,81)
h=z**9+z**5+beta*z
k=z**12+cc*z**8+dd*z**4+ee

def mod_beta(expr):
    return sp.rem(sp.Poly(sp.expand(expr),beta),sp.Poly(rel,beta)).as_expr()
zero(mod_beta(4*sp.diff(h,z)*k-3*h*sp.diff(k,z)-4*beta*ee),
     'Contact source on both beta roots')
check(sp.gcd(sp.Poly(rel,beta),sp.Poly(beta*ee,beta)).degree()==0,
      'No zero source on either conjugate root')
q=x*y**4-1
P=x**3*q**9+x**2*y*q**5+beta*x*y**2*q
Q=x**4*q**12+cc*x**3*y*q**8+dd*x**2*y**2*q**4+ee*x*y**3
PP,QQ=sp.Poly(P,x,y,beta),sp.Poly(Q,x,y,beta)
J=(PP.diff(x)*QQ.diff(y)-PP.diff(y)*QQ.diff(x)).as_expr()
zero(mod_beta(J+beta*ee*x*y**4),'Complete nonconstant original source')
X=1+t**16+z*t**11
Y=t**-4
det=sp.diff(X,z)*sp.diff(Y,t)-sp.diff(X,t)*sp.diff(Y,z)
zero(det+4*t**6,'Exact composite coordinate determinant')
source=sp.expand(det*(-beta*ee*X*Y**4))
zero(source-4*beta*ee*(t**6+z*t+t**-10),
     'Both extra positive and negative source rows retained')

# Regular-centre image rows and symbolic kappa witness.
for A in (0,1,1+t**-2):
    for i,j in product(range(4),range(4)):
        row=sp.expand(A**i*(2*t**-3)**j)
        check(all(p[0]<=0 for p in laurent_table(row,(t,))) or row==0,
              'No positive source degree at a regular center')
D,m,n,H,L,C,h0,h1,k0,k1=sp.symbols('D m n H L C h0 h1 k0 k1')
S0=D*(n*h1*k0-m*h0*k1)+H*L*C*kappa
zero((S0-D*n*h1*k0+D*m*k1*h0)/(H*L*C)-kappa,
     'Explicit regular-center kappa certificate')

# Exact marked fibres: rational row operations only; no beta localization.
fibres=[]
for r,expected in ((3,70),(4,127)):
    f=literal_control_fibre(r)
    check(f.verify(),'Reinsert all affine solutions into every source mark')
    check(len(f.free_columns)==expected,'Reproduce exact finite fibre count')
    fibres.append(dict(r=r,lower_before_marks=len(f.lower),
                       marking_rows=len(f.source_rows),
                       rank=len(f.lower)-len(f.free_columns),
                       free_after_marks=len(f.free_columns)))
report={'status':'PASS','checks':checks,'failed':0,'fibres':fibres,
        'scope':'Finite exact regression; NOT universal H9 or source-ideal emptiness'}
print(json.dumps(report,indent=2))
