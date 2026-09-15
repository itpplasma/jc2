#!/usr/bin/env python3
"""R6-4 independent symbolic checks. Predictions: both-face normalization works; the two exceptional local models have exactly the displayed source; the (3,7) cubic and uniform resultant are recovered from coefficient expansion; endpoint translation is invertible; face-B keeps both roots; hostile controls remain distinct. No Groebner basis. Target <60 s."""
import sympy as S, time, sys
T=time.monotonic(); P=F=0

def ck(name,x):
    global P,F
    x=bool(x); P+=x; F+=not x; print(('PASS ' if x else 'FAIL ')+name)

def br(a,b,x,y): return S.diff(a,x)*S.diff(b,y)-S.diff(a,y)*S.diff(b,x)
def zero(x): return S.cancel(x)==0

def rows(f,g,M,N,p,z):
    out={}
    for i,fi in f.items():
      for j,gj in g.items():
        out[i+j]=S.cancel(out.get(i+j,0)+(M-p*i)*fi*S.diff(gj,z)-(N-p*j)*S.diff(fi,z)*gj)
    return out

def unit(q,b,kmax=6):
    t=S.symbols('t'); e=sum(S.binomial(q,k)*(t+b*t*t)**k for k in range(kmax+1))
    return [S.expand(e).coeff(t,k) for k in range(kmax+1)]

z,b,q=S.symbols('z b q'); c,l=S.symbols('c l', nonzero=True)
sx=c**2/l**3; sy=l**2/c
ck('both face variables normalize',zero(sx*sy**2-l) and zero(sx**2*sy**3-c))
ck('both complete faces have same scalar',zero(sx**3*l**15-(c*l)**6) and zero(sy**3*c**9-(c*l)**6))

# Family n=4m-1: definition-derived operator rows.
for m in (2,3,5):
    n=4*m-1; p=3*m-1; r=S.Rational(n,m)
    f={0:z**(4*m),1:z}; g={k:S.binomial(r,k)*z**(n*(4-k)) for k in range(5)}
    rr=rows(f,g,3*m,3*n,p,z)
    ck(f'4m-1 model m={m}',all(v==0 for k,v in rr.items() if k!=5) and zero(rr[5]+S.binomial(r,4)) and rr[5]!=0)
    ck(f'4m-1 source exponent m={m}',5*p==3*(m+n)-2)

# Family 2n=5m-1, independently expand the unit power.
for m in (3,5,7):
    n=(5*m-1)//2; p=(3*m-1)//2; r=S.Rational(n,m); C=unit(r,b)
    f={0:z**(5*m),1:z**(n+1),2:b*z}; g={k:C[k]*z**(n*(5-k)) for k in range(6)}
    rr=rows(f,g,3*m,3*n,p,z)
    ck(f'5m-1 model rows m={m}',all(v==0 for k,v in rr.items() if k not in (6,7)) and zero(rr[6]-6*m*C[6]*z**n) and zero(rr[7]+b*C[5]))
    ck(f'5m-1 source exponent m={m}',7*p==3*(m+n)-2)
    ck(f'5m-1 no common root m={m}',S.gcd(S.Poly(C[6],b),S.Poly(b*C[5],b)).degree()==0)

C=unit(q,b)
p6=S.cancel(C[6]/S.expand_func(S.binomial(q,3))); p5=S.cancel(C[5]/S.expand_func(S.binomial(q,3)))
expected=-(q-4)*(q-3)**2*(2*q-3)**2*(2*q-1)/6000
ck('uniform resultant',zero(S.factor(S.resultant(p6,p5,b))-expected))
q37=S.Rational(7,3)
ck('(3,7) cubic recovered',zero(C[6].subs(q,q37)-S.Rational(7,6561)*(162*b**3-162*b**2+45*b-4)))

# Endpoint translation and inverse, including negative rows.
u,d=S.symbols('u d')
for h,j in ((2,-6),(2,11),(3,14),(7,41)):
    a=max(0,(j+1)//2); D=6*h+2*j; lam=S.Integer(2)
    aa={r:S.Integer((r*r+3*r+1)%7-3) for r in range(a,D+1)}
    bb={t:sum(v*S.binomial(r,t)*lam**(r-t) for r,v in aa.items() if r>=t) for t in range(D+1)}
    inv={r:sum(bb[t]*S.binomial(t,r)*(-lam)**(t-r) for t in range(r,D+1)) for r in range(D+1)}
    ck(f'endpoint transfer h={h} j={j}',all(inv[r]==aa.get(r,0) for r in inv))

# Face-B roots retained as a quadratic quotient calculation.
a=S.symbols('a'); beta=(5-a)/3
H=z*(z-1)**4*(z-a); R=z*(z-1)*(z-a)*(z-beta)
num=S.Poly(S.together(6*S.diff(R,z)-4*R*S.diff(H,z)/H+2*a*beta).as_numer_denom()[0],z)
quad=S.Poly(2*a*a-5*a+5,a)
ck('both face-B roots satisfy primitive',all(S.rem(S.Poly(cc,a),quad).is_zero for cc in num.all_coeffs()))
ck('face-B source/root factors nonzero on both roots',S.gcd(quad,S.Poly(a*(a-1)*(5-a),a)).degree()==0)

# Hostile controls.
x,y=S.symbols('x y')
A=x*x*y*(y+1)**3; B=x*y*(y+1)
ck('Abhyankar nonconstant bracket',zero(br(A,B,x,y)-A))
U=x+y**3; V=y+U**2
ck('triangular automorphism bracket one',zero(br(U,V,x,y)-1))

# Finite regular jets do not imply termination.
d=S.symbols('d'); cut=d**6*sum(S.binomial(S.Rational(1,2),k)*d**k for k in range(4))
f=z*z+cut; g=z**3+S.Rational(3,2)*cut*z
lop=(6*f-d*S.diff(f,d))*S.diff(g,z)-(9*g-d*S.diff(g,d))*S.diff(f,z)
defect=S.Poly(S.expand(lop+S.Rational(3,4)*d**13),d)
ck('finite jets are not polynomial termination',not defect.is_zero and min(k[0] for k,v in defect.terms() if v)>13)

print(f'SUMMARY: {P} PASS, {F} FAIL; {time.monotonic()-T:.3f} s; SymPy {S.__version__}')
sys.exit(1 if F else 0)
