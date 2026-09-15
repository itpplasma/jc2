#!/usr/bin/env python3
"""R7-3 exact regressions; standard tier only, no Groebner bases.
Predictions frozen before execution:
1. The original square gives V-A*M, the four origin rows vanish, and the
   natural squarefree slope trace is F_d(a)/a^2 at BOTH leading roots.
2. A trace-only auxiliary-V control has all listed traces zero but a
   NONZERO slope defect. It is not a solution of the prescribed quartic V.
3. The all-d Mason controls are squarefree for generic c; exact c=1
   samples d=3,4,5,8 are predicted to avoid the exceptional parameters.
   The m!=0 radical degree is 8d+3; the cancelled m=0 degree is 4d.
4. The real m=0,c>0 branch has strictly alternating derivatives.
   For q=y^k*prod(y+10*i), d=3..6 and 2<=k<=d, exact Sturm counts
   attain 2d-2k+1 SIMPLE nonzero real zeros. The c<0 hostile control
   q=y^3,b=1,c=-1/100 has three roots, refuting an unsigned extension.
5. For real A,b,c and m=0, the two possible conjugate q^2 branches
   force a=1/4 unless q is real; this a is forbidden for every d>=3.
Independent oracles: original square; quotient multiplication matrices;
polynomial residue calculations. Finite tests are not all-d proofs.
"""
import signal
import time
import sympy as s

START = time.monotonic()
signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('55 s cap')))
signal.alarm(55)
y, z, a, b, c, m, d = s.symbols('y z a b c m d')
passed = 0

def check(name, condition):
    global passed
    if not bool(condition):
        raise AssertionError('FAIL ' + name)
    passed += 1
    print('PASS ' + name)

def square(A, q, mu=m, bb=b, cc=c):
    B = mu*q/4-bb*y/6
    return s.expand(6*(A-q*q/4+B)**2-4*y*A*s.diff(A,y)-6*B**2
                    +bb*y*q*q+mu*cc*y*y*q+2*bb*cc*y**3)

def pieces(A, q, mu=m, bb=b, cc=c):
    L=3*q*q-3*mu*q+2*bb*y
    M=4*y*s.diff(A,y)-6*A+L
    V=s.Rational(3,8)*q**4-s.Rational(3,4)*mu*q**3+s.Rational(3,2)*bb*y*q*q+mu*cc*y*y*q+2*bb*cc*y**3
    return s.expand(L), s.expand(M), s.expand(V)

def reduced(expr, D):
    num, den=s.fraction(s.cancel(expr))
    return s.rem(s.rem(num,D,y)*s.invert(den,D,y),D,y)

def mult_matrix(expr, D):
    n=s.degree(D,y)
    h=reduced(expr,D)
    return s.Matrix(n,n,lambda i,j:s.expand(s.rem(h*y**j,D,y)).coeff(y,i))

A=s.Function('A')(y); q=s.Function('q')(y)
L,M,V=pieces(A,q)
check('original square factorization',s.expand(square(A,q)-(V-A*M))==0)
q2,q3,q4,A3,A4=s.symbols('q2 q3 q4 A3 A4')
qj=m+q2*y**2+q3*y**3+q4*y**4
Aj=-m*m/4+b*y+c*y*y+A3*y**3+A4*y**4
Ej=square(Aj,qj)
for k in range(4): check('origin row '+str(k),Ej.coeff(y,k)==0)
Lj,Mj,Vj=pieces(Aj,qj)
check('m!=0 residue V/(y A^2)',s.residue(Vj/(y*Aj**2),y,0)==-6)
check('m!=0 residue L/(y A)',s.residue(Lj/(y*Aj),y,0)==0)
check('m=0 residue V/(y A^2)',s.residue((Vj/(y*Aj**2)).subs(m,0),y,0)==0)
check('m=0 residue L/(y A)',s.residue((Lj/(y*Aj)).subs(m,0),y,0)==2)
Fd=(6-8*d)*a*a-3*a+s.Rational(3,8)
for eps, rv, rl in [(0,-6,0),(1,0,2)]:
    trace=s.Rational(3,8)/a**2-rv-3/a+rl-4*(2*d-eps)
    check('symbolic trace, epsilon='+str(eps),s.factor(trace-Fd/a**2)==0)
# Multiplication-matrix oracle: the auxiliary V is DEFINED from A(M+U),
# not from the stated trace. Its jets and top agree with the quartic V;
# its middle coefficients do not. No full-system control is asserted.
for aa in [s.Rational(-1,4),s.Rational(1,12)]:
    for mm,eps in [(s.Integer(1),0),(s.Integer(0),1)]:
        Ac=aa*y**6+y+y**2-mm**2/4
        qc=y**3+mm
        Dc=s.cancel(Ac/y**eps)
        Lc,Mc,Vc=pieces(Ac,qc,mm,s.Integer(1),s.Integer(1))
        U=y**(4-eps)
        Vaux=s.expand(Ac*(Mc+U))
        check('control squarefree D '+str((aa,mm)),s.degree(s.gcd(Dc,s.diff(Dc,y)),y)==0)
        check('control quartic genuinely omitted '+str((aa,mm)),s.expand(Vaux-Vc)!=0)
        check('control matching top '+str((aa,mm)),s.expand(Vaux-Vc).coeff(y,12)==0)
        check('control matching low jets '+str((aa,mm)),all(s.expand(Vaux-Vc).coeff(y,k)==0 for k in range(4)))
        defect=(s.diff(Vaux,y)-s.diff(Ac,y)*(4*y*s.diff(Ac,y)+Lc))/(y*s.diff(Ac,y)**2)
        h=reduced(defect,Dc)
        check('control nonzero slope '+str((aa,mm)),h!=0)
        for r in range(4-2*eps):
            check('matrix trace '+str((aa,mm,r)),mult_matrix(h/y**r,Dc).trace()==0)
D0=(y-1)*(y-2)
T=mult_matrix(2*y-3,D0)
check('traceless unit',T.trace()==0 and T*T==s.eye(2))
Gram=s.Matrix(2,2,lambda i,j:mult_matrix(y**(i+j),D0).trace())
check('trace pairing nondegenerate',Gram.det()!=0)

# Direct polynomial oracles for the all-d generic-pencil proof.
t=s.symbols('t')
Ggen=2*m-4*b*t-s.Rational(8,3)*m*c*t*t-s.Rational(16,3)*b*c*t**3
fgen=t*Ggen
Vz=s.Rational(3,8)*z**4-s.Rational(3,4)*m*z**3+s.Rational(3,2)*b*y*z*z+m*c*y*y*z+2*b*c*y**3
check('parametrized quartic',s.expand(Vz.subs({y:fgen,z:Ggen}))==0)
for dd in [3,4,5,8]:
    qq=1+y**dd
    _,_,VV=pieces(s.Integer(1),qq,s.Integer(1),s.Integer(1),c)
    V0=s.expand(VV.subs(c,0)); Cc=s.expand(s.diff(VV,c))
    check('m=1 pencil coprime d='+str(dd),s.degree(s.gcd(V0,Cc),y)==0)
    Wr=s.expand(s.diff(V0,y)*Cc-V0*s.diff(Cc,y))
    check('m=1 critical polynomial d='+str(dd),s.degree(Wr,y)==5*dd+1 and Wr.coeff(y,5*dd+1)==s.Rational(3,8)*(3*dd-2))
    G=s.expand(Ggen.subs({m:1,b:1,c:1})); f=t*G
    X=s.expand(1+f**dd); H=s.expand(X-G)
    for name,F,var in [('V',s.expand(VV.subs(c,1)),y),('q(f)',X,t),('G',G,t),('H',H,t)]:
        check('m=1 squarefree '+name+' d='+str(dd),s.degree(s.gcd(F,s.diff(F,var)),var)==0)
    check('m=1 coprime triple d='+str(dd),all(s.degree(s.gcd(U,W),t)==0 for U,W in [(X,G),(X,H),(G,H)]))
    raddeg=sum(s.degree(F,t) for F in [X,G,H])
    check('m=1 exact radical d='+str(dd),raddeg==8*dd+3 and 4*dd<=raddeg-1)
    qzero=y**dd
    _,_,Vzero=pieces(s.Integer(1),qzero,s.Integer(0),s.Integer(1),c)
    Fzero=s.cancel(Vzero/y**3)
    check('m=0 pencil from quartic d='+str(dd),s.expand(Fzero-(s.Rational(3,8)*y**(4*dd-3)+s.Rational(3,2)*y**(2*dd-2)+2*c))==0)
    G0=s.expand(Ggen.subs({m:0,b:1,c:1})); f0=t*G0
    X0=s.expand(t**dd*G0**(dd-1)); P=s.expand(X0-1)
    check('m=0 cancellation d='+str(dd),s.expand(f0**dd-G0-G0*P)==0)
    for name,F,var in [('V/y^3',s.expand(Fzero.subs(c,1)),y),('G',G0,t),('P',P,t)]:
        check('m=0 squarefree '+name+' d='+str(dd),s.degree(s.gcd(F,s.diff(F,var)),var)==0)
    radical=s.exquo(X0,s.gcd(X0,s.diff(X0,t)),t)
    check('m=0 exact radical d='+str(dd),s.degree(radical,t)==3 and s.degree(P,t)==4*dd-3 and s.degree(s.gcd(X0,P),t)==0)
    check('m=0 Mason slack d='+str(dd),3+s.degree(P,t)-1-s.degree(X0,t)==2)
# Real simple-root theorem: independent original-polynomial Sturm oracle,
# plus differentiation of the radical branch, not its logarithmic formula.
x=s.symbols('x',positive=True)
k=s.symbols('k',integer=True,positive=True)
Q=s.symbols('Q',real=True)
sx=s.sqrt(1+s.Rational(4,3)*x)
Z=s.sqrt(2*x*(1+sx))
phi=Z/x**k
_,_,Vreal=pieces(s.Integer(1),Q,s.Integer(0),s.Integer(1),s.Integer(1))
fact=s.Rational(3,8)*(Q*Q-2*x*(1+sx))*(Q*Q-2*x*(1-sx))
check('real quartic branch factorization',s.simplify(Vreal.subs(y,-x)-fact)==0)
R=(k-s.Rational(3,4))/x+1/(4*x*sx)
check('log derivative from branch',s.simplify(-s.diff(phi,x)/phi-R)==0)
scaled=Vz.subs({m:0,y:b*x/c,z:b*Q/s.sqrt(c)},simultaneous=True)
normal=Vz.subs({m:0,b:1,c:1,y:x,z:Q},simultaneous=True)
check('real dilation of prescribed quartic',s.simplify(scaled-b**4/c**2*normal)==0)
for kk in [2,3,4,5]:
    value=phi.subs(k,kk)
    for j in range(7):
        test=s.simplify((-1)**j*value.subs(x,s.Rational(9,4)))
        check('strict derivative sign '+str((kk,j)),test.is_positive)
        value=s.diff(value,x)
for dd in range(3,7):
    for kk in range(2,dd+1):
        qt=y**kk*s.prod(y+10*i for i in range(1,dd-kk+1))
        _,_,Vt=pieces(s.Integer(1),qt,s.Integer(0),s.Integer(1),s.Integer(1))
        Ft=s.Poly(s.cancel(Vt/y**3),y)
        check('sharpness control squarefree '+str((dd,kk)),s.degree(s.gcd(Ft,Ft.diff()))==0)
        check('sharpness exact Sturm count '+str((dd,kk)),Ft.count_roots(-s.oo,0)==2*dd-2*kk+1 and Ft.count_roots(0,s.oo)==0)
_,_,Vbad=pieces(s.Integer(1),y**3,s.Integer(0),s.Integer(1),s.Rational(-1,100))
Fbad=s.Poly(s.cancel(Vbad/y**3),y)
check('negative-c hostile control',Fbad.count_roots(-s.oo,s.oo)==3)
# Controls outside bc != 0 must survive; no perfect-power step is used.
for dd in [3,5,12]:
    for sign in [-1,1]:
        theta=sign*s.sqrt(s.Rational(dd,3))
        aa=1/(4*(1-2*theta))
        Ec=square(aa*y**(2*dd),y**dd,s.Integer(0),s.Integer(0),s.Integer(0))
        check('homogeneous solution both leading roots '+str((dd,sign)),s.simplify(Ec)==0)
u=s.symbols('u')
def bracket(P,Q):
    return s.expand(s.diff(P,u)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,u))
C=u*u*y*(y+1)**3; D=u*y*(y+1)
check('Abhyankar control',s.expand(bracket(C,D)-C)==0)
P=u+y**3; Q=y+P**2
check('triangular automorphism control',bracket(P,Q)==1)
check('Jacobian-zero composition control',bracket(P**2,P**3)==0)
# Conjugation rigidity at the full m=0 equation, derived from the square.
Z1,Z2=s.symbols('Z1 Z2')
qc1,qc2=s.symbols('qc1 qc2')
AA=s.Function('AA')(y)
E1=s.Poly(square(AA,qc1,s.Integer(0),b,c),qc1)
E2=s.Poly(square(AA,qc2,s.Integer(0),b,c),qc2)
S1=sum(v*Z1**(j[0]//2) for j,v in E1.terms())
S2=sum(v*Z2**(j[0]//2) for j,v in E2.terms())
check('conjugation difference from original square',s.expand(S1-S2-(Z1-Z2)*(s.Rational(3,8)*(Z1+Z2)+s.Rational(3,2)*b*y-3*AA))==0)
check('quarter leading coefficient forbidden all d',s.expand(Fd.subs(a,s.Rational(1,4))+d/2)==0)
signal.alarm(0)
print(f'{passed} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')
