#!/usr/bin/env python3
"""Exact identity/control checker for the alpha=1 r-collapse author proof.

Predictions were frozen in alpha1-r-collapse-working-packet-20260914.md before the probes. Finite tests
below are regression/falsification tests, not a proof for arbitrary integers.
Two independent representations are used: literal SymPy differentiation and
standard-library Fraction/Laurent dictionaries in oracle_alpha1_r_collapse.
No upstream repository checker is imported.
"""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import argparse
import time
import sympy as s
import oracle_alpha1_r_collapse as o

r,w,v,t,x,y,tau = s.symbols('r w v t x y tau')
counts = {}
start = time.monotonic()


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    counts[label.split('/')[0]] = counts.get(label.split('/')[0],0)+1


def zero(label, expression):
    check(label,s.cancel(expression)==0)


def expr(p, a=r, b=w):
    return s.Add(*(s.Rational(c.numerator,c.denominator)*a**i*b**j
                   for (i,j),c in p.items()))


def laurent(f):
    out = {}
    for term in s.Add.make_args(s.expand(f)):
        powers = term.as_powers_dict()
        i,j = int(powers.get(r,0)),int(powers.get(w,0))
        coefficient = s.cancel(term/r**i/w**j)
        if not coefficient.is_Rational:
            raise ValueError(('not a rational Laurent polynomial',term))
        out[(i,j)] = out.get((i,j),Fraction(0))+Fraction(int(s.numer(coefficient)),int(s.denom(coefficient)))
    return o.clean(out)


def J(f,g,a=r,b=w):
    return s.diff(f,a)*s.diff(g,b)-s.diff(f,b)*s.diff(g,a)


# Literal monomial transport, including negative w powers: no descent inference.
for b in range(3,9):
    Btilde = sum(w**j for j in range(b))
    for i in range(4):
        for j in (0,1,b*i,b*i+1):
            transformed = laurent(s.expand((r*w**b-Btilde)**i*w**(-j)))
            check('descent/top-degree',o.weight(transformed,1,1)==(b+1)*i-j)
            check('descent/w-degree',max(e[1] for e in transformed)==b*i-j)
    for m in range(2,8):
        for i in range(0,4*m+1):
            j = max(0,(b+1)*(i-m))
            check('descent/uniform-bound',b*i-j <= b*m)

# Literal chart chain rule after the tracked shear; all B coefficients may vary.
for b in range(3,11):
    vv=r+w
    xt=r*vv**b-sum(vv**j for j in range(b))
    yt=1/vv
    zero('descent/shifted-chain-rule',J(xt,yt)+vv**(b-2))

# Exact approximate roots, arbitrary b and m, all Euclidean digits retained.
for b,m in ((3,2),(4,2),(4,3),(5,3),(5,4),(6,4)):
    A = r*w**b+r**2
    digits = {j:(j-1)*w**(b-1)+r+j for j in range(2,m+1)}
    F = s.expand(A**m+sum(digits[j]*A**(m-j) for j in digits))
    f = laurent(F)
    ar = o.fractional_projection(f,b,m,1)
    zero('digits/approximate-root',expr(ar)-A)
    R = s.Poly(F-A**m,w,domain=s.QQ.frac_field(r))
    Ap = s.Poly(A,w,domain=s.QQ.frac_field(r))
    for k in range(m-1):
        R, rem = s.div(R,Ap)
        zero('digits/euclidean-digit',rem.as_expr()-digits[m-k]) if m-k>=2 else zero('digits/absent-digit',rem.as_expr())
    check('digits/final-quotient',R.is_zero)
    n = m+1
    for k in range(n+1):
        pk = o.fractional_projection(f,b,m,k)
        jb = o.jacobian(f,pk)
        check('projection/high-rows',not jb or max(j for _,j in jb)<=b*m-2)
        # Direct differentiation is independent of the oracle's Jacobian.
        zero('projection/direct-oracle',J(F,expr(pk))-expr(jb))
# A rational-r root coefficient must be retained rather than declared polynomial.
F = r**3*w**12+w**11+r*w**2+1
A = expr(o.fractional_projection(laurent(F),4,3,1))
check('digits/rational-coefficient',s.denom(s.cancel(s.expand(A).coeff(w,3))) != 1)
check('digits/remainder-bound',max(j for _,j in laurent(s.expand(F-A**3))) <= 7)

# High-row Euler operator and rational monomial resonance, independently.
for b in range(3,9):
    for m in range(2,6):
        for j,h in ((0,0),(b,1),(b+1,1),(2*b,2),(2*b,-1)):
            lhs = o.jacobian(o.monomial(m,b*m),o.monomial(h,j))
            rhs = o.monomial(m+h-1,b*m+j-1,m*(j-b*h))
            check('high-row/euler',lhs==rhs)

# Weighted operator from actual differentiation of physical homogeneous forms.
for b in range(3,9):
    for a,c in ((2,1),(3,1),(3,2)):
        if a>b: continue
        Q = r*(w**b+r**c*w**(b-a))
        D = a+b*c
        M = Q.subs(r,1).subs(w,v)
        for k,h in ((1,0),(2,1),(-1,2),(-2,3)):
            R = r**h/Q**k
            q = a*h-k*D
            N = s.cancel(R.subs(r,1).subs(w,v))
            lhs = s.cancel(J(Q,R).subs({r:t**a,w:t**c*v}, simultaneous=True))
            rhs = t**(D+q-a-c)*(D*M*s.diff(N,v)-q*s.diff(M,v)*N)/a
            zero('weighted/operator',lhs-rhs)
            zero('weighted/integer-kernel',J(Q,Q**k))

# Local principal-pole coefficient, including repeated and resonant roots.
D,L,u0,u1,z0,z1 = s.symbols('D L u0 u1 z0 z1')
for e in range(1,7):
    for ell in range(1,8):
        M = v**e*(u0+u1*v)
        N = v**(-ell)*(z0+z1*v)
        poly = s.expand((D*M*s.diff(N,v)-L*s.diff(M,v)*N)*v**(ell+1-e))
        zero('poles/principal-coefficient',poly.subs(v,0)+(D*ell+L*e)*u0*z0)
        if ell<e:
            zero('poles/apparent-local-resonance',(D*ell+L*e).subs(L,-D*s.Rational(ell,e)))

# Integer infinity resonances and their exact absorption; finite test of formula.
resonances=[]
for b in range(3,31):
    for a in range(2,b+1):
        for c in range(1,a):
            if gcd(a,c)!=1: continue
            D = a+b*c; lam=(b-2)*a-(b-1)*c
            check('resonance/gamma-bound',lam+D==(b-1)*a+c and lam+D>0)
            if lam%D==0:
                h=lam//D
                check('resonance/nonnegative',0<=h<=b-3)
                check('resonance/equation',(b-2-h)*a==(b*(h+1)-1)*c)
                resonances.append([b,a,c,h])
for b,a,c,h in resonances[:30]:
    D=a+b*c; lam=h*D
    M=v**(b-a)*(v**a+1)
    zero('resonance/absorb',D*M*s.diff(M**h,v)-lam*s.diff(M,v)*M**h)

# Single-root case genuinely survives the necessary companion equation.
for b in range(3,16):
    Q=o.monomial(1,b)
    U=o.monomial(b-2,1-b,Fraction(1,b*b-b-1))
    check('poles/single-root-survivor',o.jacobian(Q,U)==o.monomial(b-2,0,-1))

# Lattice is essential: an angular rational solution excluded by physical lattice.
M=v**4+1; N=v; D=44; lam=11
zero('hostile/nonlattice-equation',D*M*s.diff(N,v)-lam*s.diff(M,v)*N-44)
check('hostile/nonlattice-rejected',s.Rational(lam-7,16)==s.Rational(1,4))
Q0=r*w**4+r**2
zero('hostile/nonprimitive-kernel',J(Q0**2,Q0))
check('hostile/nonprimitive-valuation',s.Poly(Q0**2,r).terms()[-1][0][0]==2)

# Exact root-correction layer with n-m=2 and all chosen lower modes retained.
# This is NOT a Keller pair; its true Jacobian fixes the stopping layer.
Q=r*(w**4+r); F=Q**3+r
P={0:s.Integer(1),1:Q,2:Q**2,4:Q**4+s.Rational(4,3)*r*Q,
   5:Q**5+s.Rational(5,3)*r*Q**2}
G=P[5]+2*P[4]+3*P[2]+5*P[1]+7
Fpol=laurent(s.expand(F)); Gpol=laurent(s.expand(G))
for k,pk in P.items():
    zero('correction/projection',pk-expr(o.fractional_projection(Fpol,4,3,k)))
R=-s.Rational(5,9)*r**2/Q
actual=o.face(o.jacobian(Fpol,Gpol),4,1)
zero('correction/stopping-layer',expr(actual)-J(Q**3,R))
check('correction/nonzero-source',bool(actual))
# The other modes' first root-tail weights are strictly below the stopping layer 0.
check('correction/lower-modes',max(4*8-2*20,2*8-20,8-20)<0)

# Abhyankar: retain the nonzero high source, do not infer a perfect power.
C=x**2*y*(y+1)**3; A=x*y*(y+1)
zero('hostile/abhyankar-jacobian',J(C,A,x,y)-C)
check('hostile/abhyankar-not-square',any(e%2 for _,e in s.factor_list(y*(y+1)**3,y)[1]))

# Completion and finite-row family, checked both by oracle and literal descent.
alpha=s.Rational(2); p=4; q=5; kap=alpha**2*s.Rational(q,p)
Fc=r**p+alpha*w; Gc=r**q+alpha*s.Rational(q,p)*r*w
zero('hostile/completion-jacobian',J(Fc,Gc)+kap*w)
Rxy=x*y**3-y
check('hostile/completion-fails-descent',s.denom(s.cancel(Fc.subs({r:Rxy,w:1/y}, simultaneous=True)))==y)
for n in range(6):
    aa=(-1)**n
    phi=1+aa*(r*w)**(n+1)
    FF=r**p+alpha*w*phi; GG=r**q+alpha*s.Rational(q,p)*r*w*phi
    expected=-kap*w*(1+(n+3)*aa*(r*w)**(n+1)+(n+2)*(r*w)**(2*n+2))
    zero('hostile/finite-row-determinant',J(FF,GG)-expected)
    check('hostile/finite-row-oracle',o.jacobian(laurent(FF),laurent(GG))==laurent(expected))
    for H in (FF,GG):
        check('hostile/finite-row-descent',s.denom(s.cancel(H.subs({r:Rxy,w:1/y}, simultaneous=True)))==1)
    defect=s.expand(J(FF,GG)+kap*w)
    check('hostile/finite-row-first-defect',min(j for _,j in laurent(defect))==n+2)

# Genuine Keller automorphism, all inverse identities, and failure of chart descent.
for ell,k,b in ((2,3,4),(3,2,5),(4,3,6)):
    P=x+y**ell; Q=y+P**k
    zero('hostile/automorphism-J',J(P,Q,x,y)-1)
    X,Y=s.symbols('X Y')
    invy=Y-X**k; invx=X-invy**ell
    zero('hostile/automorphism-left-x',invx.subs({X:P,Y:Q},simultaneous=True)-x)
    zero('hostile/automorphism-left-y',invy.subs({X:P,Y:Q},simultaneous=True)-y)
    zero('hostile/automorphism-right-x',P.subs({x:invx,y:invy},simultaneous=True)-X)
    zero('hostile/automorphism-right-y',Q.subs({x:invx,y:invy},simultaneous=True)-Y)
    shifted=s.cancel(P.subs({x:r*(r+w)**b+(r+w)**(b-1),y:1/(r+w)},simultaneous=True))
    check('hostile/automorphism-not-descended',s.denom(shifted)!=(s.Integer(1)))

# Jacobian-zero compositions: nonlinear r terms survive, as they must.
for b,m,n in ((4,2,3),(5,3,4),(6,4,5)):
    Q=r*w**b+r**2+w
    f=laurent(s.expand(Q**m)); g=laurent(s.expand(Q**n))
    check('hostile/zero-composition',o.jacobian(f,g)=={})
    check('hostile/zero-noncollapsed',max(i for i,_ in f)>m)
    check('hostile/zero-top-form',o.face(f,1,1)==o.monomial(m,b*m))

# Exact published-in-repository near-Keller (32,48) control; no B16 research.
h=r**4-3*r**2+3
H=r**4-3*r**3*w+3*r**2*w**2-3*r**2-r*w**3+6*r*w-w**2+3
U=4*h*(2*r**2-3); V=6*h**2*(2*r**2-3)+3*r
fa=(1-3*r/4)*U-2*h*(-3*r**3+6*r)
ga=(1-3*r/4)*V-3*h**2*(-3*r**3+6*r)
E=-(144*r**5-115*r**4-432*r**3+276*r**2+216*r-117)/4
DD=-3*(960*r**9-860*r**8-5760*r**7+4704*r**6+13824*r**5-9996*r**4-15552*r**3+9504*r**2+5169*r-3108)/32

def T1(a):
    return w*a+a.subs(r,0)*r*w**2

def T2(a):
    return w**2*a+r*(a.subs(r,0)+s.diff(a,r).subs(r,0)*r)*w**3

F=s.expand(H**2+T1(fa)+T2(E)); G=s.expand(H**3+r**3+T1(ga)+T2(DD))
j=o.jacobian(laurent(F),laurent(G)); jj=expr(j)
zero('hostile/near-direct-oracle',J(F,G)-jj)
zero('hostile/near-row0',s.expand(jj).coeff(w,0))
zero('hostile/near-row1',s.expand(jj).coeff(w,1)-108)
zero('hostile/near-row2',s.expand(jj).coeff(w,2).subs(r,0)+s.Rational(1683,8))
check('hostile/near-row11',s.expand(jj).coeff(w,11)!=0)
zero('hostile/near-row11-exact',s.expand(jj).coeff(w,11)-486*r**4)
for i in (12,13,14): zero('hostile/near-top-rows',s.expand(jj).coeff(w,i))
for pp,e in ((F,2),(G,3)):
    check('hostile/near-leading-face',o.face(laurent(pp),1,1)==laurent((r*(r-w)**3)**e))
    check('hostile/near-descent',s.denom(s.cancel(pp.subs({r:Rxy,w:1/y},simultaneous=True)))==1)
# Also the genuinely descended zero-Jacobian composition control.
check('hostile/descended-zero-composition',o.jacobian(laurent(s.expand(H**2)),laurent(s.expand(H**3)))=={})

# Exact extreme-row control. Do not choose or saturate away either tau root.
f=h**2; g=h**3+r**3
U=s.cancel(s.diff(f,r)/r); V=s.cancel(s.diff(g,r)/r)
C=20*r**4-54*r**2+30+tau*U
D2=9*(r**2-1)*(6*r**2-11)*h+tau*V
A3=(30-36*tau)*r+36*r**2
B3=(297-162*tau)*r+(162+3*tau)*r**2
F=f+U*w+C*w**2+A3*w**3
G=g+V*w+D2*w**2+B3*w**3
jj=s.Poly(s.expand(J(F,G)),w)
zero('hostile/extreme-row0',jj.nth(0))
zero('hostile/extreme-row1',jj.nth(1)-108)
zero('hostile/extreme-row5',jj.nth(5)-54*r**2*(6*tau**2-5*tau+324))
zero('hostile/extreme-row2',jj.nth(2).subs(r,0)-36*(9*tau-5))
check('hostile/extreme-both-roots',s.gcd(6*tau**2-5*tau+324,9*tau-5)==1)
for pp in (F,G):
    check('hostile/extreme-descent',s.denom(s.cancel(pp.subs({r:Rxy,w:1/y},simultaneous=True)))==1)

report={'result':'PASS','checks':sum(counts.values()),'groups':counts,
        'integer_resonances_tested':len(resonances),
        'seconds':round(time.monotonic()-start,3),
        'evidence':'Exact identity/control regression only; universal proof is in the note.',
        'independent_review':'NOT PERFORMED'}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--report', type=Path, help='Optional JSON output; default changes no files.')
args = parser.parse_args()
if args.report:
    args.report.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
