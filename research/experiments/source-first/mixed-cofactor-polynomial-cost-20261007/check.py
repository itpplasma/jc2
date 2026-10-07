"""Exact row controls; universal source adapter is a separate proof obligation."""
from pathlib import Path
import json
import sympy as s
X,Y,Z=s.symbols('X Y Z'); checks=[]
def eq(name,a,b):
    assert s.expand(a-b)==0,name
    checks.append(name)
def truth(name,v):
    assert bool(v),name
    checks.append(name)
def H(h,T):
    return s.diff(h,Y)*s.diff(T,X)-s.diff(h,X)*s.diff(T,Y)
# Direct differentiation independently verifies the one-variable equation.
for p,q,u,v,phi,R in [
    (2,1,1,0,(Z-1)**3,Z-1),
    (2,1,1,0,(Z-1)**5,(Z-1)*(3-2*Z)),
    (4,1,1,0,(Z-1)**3,(Z-1)*(5-4*Z)),
    (3,1,1,0,(Z-1)**2,Z-1),
    (3,2,2,1,(Z-2)**4,(Z-2)*(7-3*Z)),
]:
    label=f'{p},{q},{u},{v},{phi}'
    D=p*u-q*v; L0=p-q; zxy=X**q*Y**p
    h=X**u*Y**v*phi.subs(Z,zxy); T=X*Y*R.subs(Z,zxy)
    row=(v-u)*phi*R+L0*Z*s.diff(phi,Z)*R-D*Z*phi*s.diff(R,Z)
    eq('exact source bracket '+label,H(h,T),X**u*Y**v*row.subs(Z,zxy))
# Actual surviving row models, with primitive h and nonzero exact C0.
for p,q,u,v,k,R,C0 in [
    (2,1,1,0,3,Z-1,1),
    (2,1,1,0,5,(Z-1)*(3-2*Z),3),
    (4,1,1,0,3,(Z-1)*(5-4*Z),5),
    (3,1,1,0,2,Z-1,1),
]:
    label=f'{p},{q},{u},{v},{k}'
    phi=(Z-1)**k; D=p*u-q*v; L0=p-q
    row=(v-u)*phi*R+L0*Z*s.diff(phi,Z)*R-D*Z*phi*s.diff(R,Z)
    eq('nonzero cofactor row '+label,row,C0*phi)
    truth('nonzero C0 '+label,C0!=0)
    j=s.degree(R,Z); A=u+q*k; B=v+p*k; N=A+B
    eq('integer degree balance '+label,B-A,D*j)
    eq('ordinary cost '+label,L0*N,D*((p+q)*j+2))
    truth('root count '+label,1<=j)
    truth('squarefree R '+label,s.degree(s.gcd(R,s.diff(R,Z)),Z)==0)
    truth('R avoids zero '+label,R.subs(Z,0)!=0)
    truth('root multiplicity nonresonance '+label,L0*k!=D)
# Complete exact finite systems for rejected profiles. Degree bounds come
# from the proved leading-coefficient equation, not a numerical search cutoff.
for p,q,u,v,k in [(2,1,1,0,1),(2,1,1,0,2),(2,1,1,1,2),(3,1,2,0,1)]:
    phi=(Z-1)**k; D=p*u-q*v; L0=p-q
    expected=s.Rational(v-u+L0*k,D)
    if expected<0:
        truth(f'negative degree obstruction {p,q,u,v,k}',expected<0)
        continue
    # Any nonzero solution has this exact degree; a noninteger value rules
    # out all higher and lower degrees by the same leading coefficient.
    degree=int(s.floor(expected)); coeff=s.symbols(f'r0:{degree+1}')
    R=sum(coeff[i]*Z**i for i in range(degree+1))
    row=s.expand((v-u)*phi*R+L0*Z*s.diff(phi,Z)*R-D*Z*phi*s.diff(R,Z)-phi)
    equations=s.Poly(row,Z).all_coeffs()
    sol=s.linsolve(equations,coeff)
    truth(f'complete rejected row system {p,q,u,v,k}',sol is s.EmptySet or sol==s.EmptySet)
# Zero-cost tower remains infinite before the equation, but ordinary cost
# and scalar-row degree are distinct and computable exactly.
for p,q in [(2,1),(3,1),(3,2),(7,3)]:
    for j in range(7):
        i=1+q*j; k=1+p*j
        eq(f'zero-cost weight {p,q,j}',p*i-q*k,p-q)
        eq(f'ordinary tower cost {p,q,j}',i+k,2+(p+q)*j)
# Local pole coefficient is positive even for the zero-weight binomial.
for L0,D,l,m in [(1,1,2,3),(2,3,1,1),(4,5,3,2)]:
    truth(f'mixed pole coefficient {L0,D,l,m}',l*L0+m*D>0)
report={'status':'PASS','checks':len(checks),'sympy':s.__version__,'scope':'Exact mixed source brackets, surviving nonzero rows, complete rejected row systems, zero-weight versus ordinary degree, and pole-sign controls. These computations do not certify the source adapter.'}
Path(__file__).with_name('checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
