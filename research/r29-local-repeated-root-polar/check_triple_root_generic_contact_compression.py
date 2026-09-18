#!/usr/bin/env python3
"""Exact scoped replay for R29 note 08. Not a JC2 proof."""
import sympy as s

v,S,z,w=s.symbols('v S z w')
r,c,Y=s.symbols('r c Y')
a=r-1
b=c-3
X=c*Y

# Note-07 generic simple-tangent branch after P2=0 and k3=0.
d=(Y**2*c+c+8*r**3-16*r**2+8*r-2)/(4*r**2)
e=(4*Y**3*c+Y**3*r-Y**2*c*r+2*Y*c*r+4*Y*c
   +16*Y*r**3-32*Y*r**2+13*Y*r-8*Y-c*r-8*r**3+2*r)/(8*Y**2*r)
C2=(X-4*e-3)/2
C1=-2*b-3
lam=2+b-a*b
assert s.expand(lam-(c*(2-r)+3*r-4))==0

A=v**3*(v**3+d*v**2+e*v+1)
B=b*v**2
C=(C1*v+C2*v**2+(-2*a**2+2*a*d-2*e)*v**3
   +(2*a-2*d)*v**4-2*v**5)
E=((-C1+a*C2+a**4-a**2*e+2*a)
   +(-C2-2*a**3+a**2*d-1)*v
   +(3*a**2-2*a*d+e)*v**2+(-2*a+d)*v**3+v**4)
D=(b+2)-b*v
Psi=s.expand(A+S*B+S**2*C+S**3*D+S**4*E)
F=s.diff(Psi,v)
G=s.expand(4*Psi-S*s.diff(Psi,S))
K=s.cancel(F.subs(S,v*z)/v**2)
H=s.cancel(G.subs(S,v*z)/v**3)

# Hensel expansion z=1+... over the exact rational-function field Q(r,c,Y).
FD=s.QQ.frac_field(r,c,Y)
Hp=s.Poly(s.cancel(H.subs(z,1+w)),v,w,domain=FD)
Kp=s.Poly(s.cancel(K.subs(z,1+w)),v,w,domain=FD)
hterms=[(m,FD.convert(q)) for m,q in Hp.terms()]
kterms=[(m,FD.convert(q)) for m,q in Kp.terms()]
hz=FD.convert(Hp.coeff_monomial(w))
zero=FD.zero
one=FD.one


def powcoef(q,j,n):
    if j==0:
        return one if n==0 else zero
    arr=[zero]*(n+1)
    arr[0]=one
    base=[zero]*(n+1)
    for i in range(1,min(len(q),n+1)):
        base[i]=q[i]
    for _ in range(j):
        out=[zero]*(n+1)
        for i,x in enumerate(arr):
            if x==zero:
                continue
            for k,y in enumerate(base):
                if i+k>n:
                    break
                if y!=zero:
                    out[i+k]+=x*y
        arr=out
    return arr[n]


q=[zero]
ks={}
for n in range(1,7):
    known=zero
    for (iv,iw),coef in hterms:
        if iv<=n and not (iv==0 and iw==1):
            known += coef*powcoef(q,iw,n-iv)
    qn=-known/hz
    q.append(qn)
    val=zero
    for (iv,iw),coef in kterms:
        if iv<=n:
            val += coef*powcoef(q,iw,n-iv)
    ks[n]=val

assert all(ks[i]==zero for i in (1,2,3))

# Primitive polynomial numerators of k4,k5,k6.
N={n:s.Poly(ks[n].numer.as_expr(),c,r,Y,domain=s.QQ).primitive()[1].as_expr()
   for n in (4,5,6)}

# Normalize k4 by its rational scalar.  It is exactly quadratic in c.
scalar4=s.factor_list(N[4])[0]
Q4=s.expand(N[4]/scalar4)
Qp=s.Poly(Q4,c,domain=s.QQ[r,Y])
assert Qp.degree()==2
A2=s.factor(Qp.coeff_monomial(c**2))
A1=s.factor(Qp.coeff_monomial(c))
A0=s.factor(Qp.coeff_monomial(1))
S0=-Y**3*r+16*Y*r**3-32*Y*r**2+13*Y*r-8*Y-16*r**3+4*r
assert s.expand(A0-S0**2)==0

A2_expected=((Y-1)**2*(Y**4-6*Y**3+5*Y**2+4)*r**2
             +16*Y*(Y-1)*(Y**2+1)*r
             +16*Y**2*(Y**2+1))
assert s.expand(A2-A2_expected)==0
assert s.factor(s.discriminant(s.Poly(A2,r),r)) == (
    -64*Y**4*(Y-1)**2*(Y**2+1)*(Y**2-6*Y+1)))

# On A2!=0, pseudo-reduction by Q4 is legitimate.
R5=s.Poly(N[5],c,domain=s.QQ[r,Y]).prem(Qp).as_expr()
R6=s.Poly(N[6],c,domain=s.QQ[r,Y]).prem(Qp).as_expr()
R5p=s.Poly(R5,c,domain=s.QQ[r,Y])
R6p=s.Poly(R6,c,domain=s.QQ[r,Y])
assert R5p.degree()==R6p.degree()==1
L=s.factor(R5p.coeff_monomial(c))
R50=s.factor(R5p.coeff_monomial(1))
M=s.factor(R6p.coeff_monomial(c))
R60=s.factor(R6p.coeff_monomial(1))
T=s.cancel(R50/S0**2)
U=s.cancel(R60/S0**2)
assert s.denom(T)==1
assert s.denom(U)==1

# Eliminate c.  Exact factorization leaves A2^2 and one residual plane
# polynomial in each case, after legal monomials in r,Y are removed.
Eplane=s.factor(s.expand(A2*S0**2*T**2-A1*T*L+L**2))
Dplane=s.factor(s.expand(L*U-M*T))
Ef=s.factor_list(Eplane)[1]
Df=s.factor_list(Dplane)[1]
EF=[f for f,m in Ef if f.has(r,Y) and s.Poly(f,r,Y).total_degree()>8]
DF=[f for f,m in Df if f.has(r,Y) and s.Poly(f,r,Y).total_degree()>8]
assert len(EF)==1 and len(DF)==1
F30,H34=EF[0],DF[0]
assert s.Poly(F30,r,Y).total_degree()==30
assert len(s.Poly(F30,r,Y).terms())==284
assert s.Poly(H34,r,Y).total_degree()==34
assert len(s.Poly(H34,r,Y).terms())==348
assert any(s.expand(f-A2)==0 and m==2 for f,m in Ef)
assert any(s.expand(f-A2)==0 and m==2 for f,m in Df)
assert s.gcd(s.Poly(F30,r,Y,domain=s.QQ),
             s.Poly(H34,r,Y,domain=s.QQ)).total_degree()==0

# Degenerate leading coefficient.  If A2=A1=0, P4=0 also forces S0=0.
# The exact Groebner basis then forces r=0, outside the legal branch.
GB=s.groebner([A2,A1,S0],Y,r,order='lex',method='f5b')
basis=[s.factor(p.as_expr()) for p in GB.polys]
assert 128*Y+343*r**3-104*r**2-64*r in basis
assert r**4 in basis

print('PASS triple-root generic contact compression')
print('A2!=0: k4=k5=k6 candidates are zero-dimensional; A2=0 is one explicit curve')
