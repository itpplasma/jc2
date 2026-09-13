#!/usr/bin/env python3
"""Independent symbolic oracle for the complete Laurent descent lane.

Run with python3 -B. No repository imports, file writes, network or subprocesses.
Checks are identities and explicit hostile controls, not a JC2 proof.
"""
import sympy as sp

x, y, r, w, s, X, z, c, alpha = sp.symbols('x y r w s X z c alpha')
checks = 0


def require(condition, label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1


def zero(expr, label):
    require(sp.cancel(sp.expand(expr)) == 0, label)


def jac(P, Q, a, b):
    return sp.expand(sp.diff(P, a)*sp.diff(Q, b)-sp.diff(P, b)*sp.diff(Q, a))


def slices(P):
    out = {}
    for (a, b), coefficient in sp.Poly(sp.expand(P), x, y).terms():
        h = b-2*a
        out[h] = out.get(h, sp.S.Zero)+coefficient*X**a
    return {h: sp.expand(value) for h, value in out.items()}


def dictionary(P, degree, cvalue, label):
    data = slices(P)
    polynomial_part = data.get(0, sp.S.Zero)
    tails = {}
    for h, value in data.items():
        require(sp.degree(value, X) <= degree, label+' x-degree slice bound')
        if h > 0:
            quotient, remainder = sp.div(value, (X-cvalue)**h, X)
            zero(remainder, label+' full positive slice divisibility')
            require(h <= degree and sp.degree(quotient, X) <= degree-h,
                    label+' total-degree bound')
            polynomial_part += r**h*quotient
        elif h < 0:
            k = -h
            zero(sp.rem(value, X**((k+1)//2), X),
                 label+' full negative slice divisibility')
            require(k <= 2*degree, label+' finite tail bound')
            tails[k] = value
    polynomial_part = sp.expand(polynomial_part)
    require(sp.Poly(polynomial_part, r, X).total_degree() <= degree,
            label+' polynomial part total degree')
    rebuilt = polynomial_part.subs({r:x*y**3-cvalue*y, X:x*y**2}, simultaneous=True)
    rebuilt += sum(y**(-k)*v.subs(X, x*y**2) for k, v in tails.items())
    zero(rebuilt-P, label+' reconstruct actual original polynomial')
    chart = sp.expand(P.subs({x:w**2*(cvalue+r*w), y:1/w}, simultaneous=True))
    require(chart.is_polynomial(r, w), label+' literal chart polynomiality')
    laurent = sp.expand(polynomial_part.subs(r, 1/s)+sum(
        s**k*(X-cvalue)**k*v for k, v in tails.items()))
    direct = P.subs({x:s**2*X*(X-cvalue)**2, y:1/(s*(X-cvalue))},
                   simultaneous=True)
    zero(laurent-direct, label+' direct original Laurent substitution')
    zero(laurent.subs(X, cvalue+z)-chart.subs({r:1/s, w:s*z}, simultaneous=True),
         label+' direct chart Laurent substitution')
    for j in range(int(sp.degree(chart, w))+1):
        predicted = sp.diff(polynomial_part, X, j).subs(X, cvalue)/sp.factorial(j)
        predicted = predicted.subs(r, 1/s)
        predicted += sum(s**k*sp.diff(v, X, j-k).subs(X, cvalue)/sp.factorial(j-k)
                         for k, v in tails.items() if k <= j)
        zero(predicted-s**j*chart.coeff(w, j).subs(r, 1/s),
             label+' complete Laurent coefficient dictionary')
    F1 = r*sp.diff(polynomial_part, X).subs(X, cvalue)+tails.get(1, sp.S.Zero).subs(X,cvalue)
    zero(F1-chart.coeff(w, 1), label+' literal first-row multiplier data')
    return polynomial_part, tails, chart, laurent


def check_rows(F, G, cvalue, label):
    P = sp.expand(F.subs({r:1/s,w:s*z}, simultaneous=True))
    Q = sp.expand(G.subs({r:1/s,w:s*z}, simultaneous=True))
    direct = jac(P,Q,s,z)
    original = jac(F,G,r,w)
    zero(direct+original.subs({r:1/s,w:s*z}, simultaneous=True)/s,
         label+' entire determinant coordinate identity')
    pd, qd = int(sp.degree(P,z)), int(sp.degree(Q,z))
    A = [P.coeff(z,j) for j in range(pd+1)]
    B = [Q.coeff(z,j) for j in range(qd+1)]
    for n in range(pd+qd):
        row = sum(j*sp.diff(A[i],s)*B[j]-i*A[i]*sp.diff(B[j],s)
                  for i in range(pd+1) for j in range(qd+1) if i+j==n+1)
        zero(row-direct.coeff(z,n), label+' Laurent row against direct differentiation')
        zero(row+s**(n-1)*original.coeff(w,n).subs(r,1/s),
             label+' old-row equivalence')
    return P,Q,direct,original


def section(name):
    print('PASS:', name, '('+str(checks)+' checks so far)', flush=True)


# Prediction P1: rational coordinate determinants and both dictionary directions.
xrX = X*(X-c)**2/r**2
yrX = r/(X-c)
zero(jac(xrX,yrX,r,X)+(X-c)/r**2, 'r,X coordinate determinant')
xsX = s**2*X*(X-c)**2
ysX = 1/(s*(X-c))
zero(jac(xsX,ysX,s,X)-(X-c), 's,X coordinate determinant')
zero(jac(1/s,s*z,s,z)+1/s, 's,z to r,w determinant')
zero((x*y**3-c*y).subs({x:xsX,y:ysX},simultaneous=True)-1/s,
     'coordinate inverse r')
zero((x*y**2).subs({x:xsX,y:ysX},simultaneous=True)-X,
     'coordinate inverse X')
for gen,label in [(x,'x'),(x*y,'xy'),(x*y**2,'xy2'),(x*y**3-c*y,'r')]:
    dictionary(gen,1,c,'generator '+label)
for a in range(1,5):
    for k in range(1,2*a+1):
        expression=x**a*y**(2*a-k)
        dictionary(expression,a,c,'negative basis '+str((a,k)))
# The positive-slice condition detects this original polynomial's actual pole.
require(sp.rem(X,(X-c)**3,X) != 0, 'xy5 fails the positive-slice criterion')
require(not sp.expand((x*y**5).subs({x:w**2*(c+r*w),y:1/w},
        simultaneous=True)).is_polynomial(r,w), 'xy5 literal pole independently visible')
section('coordinate and slice identities')


# Prediction P5: high z rows can be entirely tails, with residual degree gcd 4.
R=x*y**3-c*y
Pxy=sp.expand(R**8+x**6)
Qxy=sp.expand(R**12+x**9)
Ap,Sp,F,P = dictionary(Pxy,8,c,'high-tail P')
Aq,Sq,G,Q = dictionary(Qxy,12,c,'high-tail Q')
zero(Ap-r**8,'high-tail P polynomial part')
zero(Aq-r**12,'high-tail Q polynomial part')
Pz,Qz,Jsz,Jrw=check_rows(F,G,c,'high-tail control')
zero(Pz.coeff(z,18)-s**12,'high P row is a permitted tail')
zero(Qz.coeff(z,27)-s**18,'high Q row is a permitted tail')
zero(Jsz.coeff(z,44),'top high-tail determinant row vanishes')
require(Jrw != 0 and sp.expand(Jrw/w).has(r,w),'high-tail pair is not Keller')
require(sp.degree(F-r**8,r)<=6 and sp.degree(G-r**12,r)<=10,
        'literal depressed degree bounds')
require(sp.Poly(Pxy,x,y).degree(x)==8 and sp.Poly(Pxy,x,y).degree(y)==24,
        'P full rectangle with exact corner')
require(sp.Poly(Qxy,x,y).degree(x)==12 and sp.Poly(Qxy,x,y).degree(y)==36,
        'Q full rectangle with exact corner')
section('all-structural-hypothesis high-tail falsifier')


# P7: max's exact chart control and finite full-descent repairs.
# Symbolic derivatives are first checked without fixing the cusp polynomial.
Dfun=sp.Function('D')(r)
f_fun=sp.Function('f')(r)
g_fun=sp.Function('g')(r)
p_par,q_par=sp.symbols('p_par q_par',nonzero=True)
Phi=sp.Function('Phi')(z)
Hfun=z*Phi
# In s coordinates, f_s=-r^2*p*D and g_s=-r^3*q*D.
formal_jac=sp.expand((-r**2*p_par*Dfun+alpha*Hfun)*alpha*q_par/p_par*sp.diff(Hfun,z)
                    -(alpha/r*sp.diff(Hfun,z))*(-r**3*q_par*Dfun))
zero(formal_jac-alpha**2*q_par/p_par*Hfun*sp.diff(Hfun,z),
     'uniform max-control determinant for arbitrary cusp polynomial and Phi')
for N in range(0,5):
    # Zero at r=0 (orders 1..3) and double roots at +/-1; all are retained.
    cusp_degree=max(N+3,5)
    divisor=sp.expand(r**(cusp_degree-4)*(r*r-1)**2)
    pval,qval=cusp_degree+1,cusp_degree+2
    ff=sp.expand(pval*sp.integrate(divisor,r))
    gg=sp.expand(qval*sp.integrate(r*divisor,r))
    ratio=sp.Rational(qval,pval)
    kap=alpha**2*ratio
    aN=(-1)**N/c**(N+1)
    phi=1+aN*z**(N+1)
    SN=w+aN*r**(N+1)*w**(N+2)
    finite_lift=(x*y/c)*sum((-(x*y*y-c)/c)**j for j in range(N+1))
    zero(finite_lift.subs({x:w**2*(c+r*w),y:1/w},simultaneous=True)-SN,
         'max finite geometric lift '+str(N))
    PxyN=sp.expand(ff.subs(r,R)+alpha*finite_lift)
    QxyN=sp.expand(gg.subs(r,R)+alpha*ratio*R*finite_lift)
    AA,SS,FF,PP=dictionary(PxyN,pval,c,'max P '+str(N))
    BB,TT,GG,QQ=dictionary(QxyN,qval,c,'max Q '+str(N))
    zero(AA-ff,'max P polynomial part '+str(N))
    zero(SS[1]-alpha*(1+aN*(X-c)**(N+1)),'max exact tail '+str(N))
    zero(SS[1].subs(X,0),'max complete tail descent at X=0 '+str(N))
    zero(SS[1].subs(X,c)-alpha,'max nonzero tail value at fold '+str(N))
    zero(BB-gg-alpha*ratio*(X-c)*(1+aN*(X-c)**(N+1)),
         'max Q polynomial part '+str(N))
    require(not TT,'max Q has no tails '+str(N))
    zero(sp.gcd(sp.diff(ff,r),sp.diff(gg,r))-divisor,'max full cusp gcd '+str(N))
    zero(FF.coeff(w,1)-alpha,'max nonzero first component '+str(N))
    zero(GG.coeff(w,1)-alpha*ratio*r,'max vanishing second component at zero '+str(N))
    PPz,QQz,JS,JW=check_rows(FF,GG,c,'max finite '+str(N))
    zero(JS-kap*(z*phi)*sp.diff(z*phi,z),'max complete Laurent determinant '+str(N))
    expected=-kap*(w+(N+3)*aN*r**(N+1)*w**(N+2)
                     +(N+2)*aN**2*r**(2*N+2)*w**(2*N+3))
    zero(JW-expected,'max exact late determinant defect '+str(N))
    for j in range(N+2):
        zero((JW+kap*w).coeff(w,j),'max prescribed early row '+str((N,j)))
    require((JW+kap*w).coeff(w,N+2)!=0,'max first omitted row nonzero '+str(N))
    zero(JS.coeff(z,2*N+3)-kap*(N+2)*aN*aN,'max extreme top row defect '+str(N))
    require(sp.degree(FF-ff,r)<=pval-2 and sp.degree(GG-gg,r)<=qval-2,
            'max literal depressed bounds '+str(N))
    # Independently compare the full original determinant with the chart.
    zero(jac(PxyN,QxyN,x,y).subs({x:w*w*(c+r*w),y:1/w},simultaneous=True)+JW/w,
         'max full original Jacobian oracle '+str(N))
    # Exact chart completion: this same arbitrary divisor has determinant target.
    Fexact=ff+alpha*w
    Gexact=gg+alpha*ratio*r*w
    zero(jac(Fexact,Gexact,r,w)+kap*w,'max exact completion determinant '+str(N))
    zero(Fexact.subs({r:R,w:1/y},simultaneous=True)-ff.subs(r,R)-alpha/y,
         'max exact completion original pole '+str(N))
    require(not Fexact.subs({r:R,w:1/y},simultaneous=True).is_polynomial(x,y),
            'max exact completion fails global descent '+str(N))
    Uval=sp.Integer(pval)
    Vval=qval*r
    multiplier=alpha/pval
    Wval=sp.diff(Uval,r)*Vval-Uval*sp.diff(Vval,r)
    zero(kap+multiplier**2*Wval,'max full multiplier congruence '+str(N))
    zero(GG.coeff(w,1).subs(r,0),'max retained zero first-row component '+str(N))
    require(FF.coeff(w,1).subs(r,0)!=0,'max other first-row component nonzero '+str(N))
    # Both nonzero at r=1; target interchange realizes the opposite zero stratum.
    require(FF.coeff(w,1).subs(r,1)!=0 and GG.coeff(w,1).subs(r,1)!=0,
            'max equal-order first-row stratum '+str(N))
    zero(jac(Gexact,-Fexact,r,w)+kap*w,'max opposite component zero stratum '+str(N))
section('max exact and finite-row hostile controls, N=0..4 with repeated roots')


# P6 and P8: supplied literal (32,48) near-Keller control, reconstructed
# independently as ORIGINAL polynomials from its finite lift recipes.
R1=x*y**3-y
Hxy=sp.expand(R1**4-3*R1**2*x*y**2+3*(x*y**2)**2-x)
Hrw=sp.expand(Hxy.subs({x:w*w*(1+r*w),y:1/w},simultaneous=True))
h=r**4-3*r**2+3
f=sp.expand(h*h)
g=sp.expand(h**3+r**3)
U=sp.cancel(sp.diff(f,r)/r)
V=sp.cancel(sp.diff(g,r)/r)
Wronskian=sp.expand(sp.diff(U,r)*V-U*sp.diff(V,r))
zero(sp.gcd(sp.diff(f,r),sp.diff(g,r))-r,'near control exact cusp divisor')
require(sp.gcd(U,V)==1,'near reduced derivatives coprime')
zero(Wronskian.subs(r,0)-108,'near cusp reduced Wronskian')
a=sp.expand((1-sp.Rational(3,4)*r)*U-sp.expand(Hrw**2).coeff(w,1))
b=sp.expand((1-sp.Rational(3,4)*r)*V-sp.expand(Hrw**3).coeff(w,1))
E=-(144*r**5-115*r**4-432*r**3+276*r**2+216*r-117)/4
D=-sp.Rational(3,32)*(960*r**9-860*r**8-5760*r**7+4704*r**6+
    13824*r**5-9996*r**4-15552*r**3+9504*r**2+5169*r-3108)


def lift1(poly):
    poly=sp.expand(poly)
    a0=poly.subs(r,0)
    rem=sp.cancel((poly-a0)/r)
    require(rem.is_polynomial(r),'lift1 has polynomial quotient')
    return (x*y*y-1)*rem.subs(r,R1)+a0*x*y


def lift2(poly):
    poly=sp.expand(poly)
    a0=poly.subs(r,0)
    a1=sp.diff(poly,r).subs(r,0)
    rem=sp.cancel((poly-a0-a1*r)/r**2)
    require(rem.is_polynomial(r),'lift2 has polynomial quotient')
    return (x*y*y-1)**2*rem.subs(r,R1)+(a0+a1*R1)*x


Pnear=sp.expand(Hxy**2+lift1(a)+lift2(E))
Qnear=sp.expand(Hxy**3+R1**3+lift1(b)+lift2(D))
Anear,Snear,Fnear,PPnear=dictionary(Pnear,8,1,'near P')
Bnear,Tnear,Gnear,QQnear=dictionary(Qnear,12,1,'near Q')
zero(Fnear.subs(w,0)-f,'near P boundary')
zero(Gnear.subs(w,0)-g,'near Q boundary')
zero(Fnear.coeff(w,1)-(1-sp.Rational(3,4)*r)*U,'near literal F1')
zero(Gnear.coeff(w,1)-(1-sp.Rational(3,4)*r)*V,'near literal G1')
zero(Snear[1].subs(X,1)+36,'near first tail value at fold')
zero(Tnear[1].subs(X,1)+162,'near second tail value at fold')
zero(Snear[1].subs(X,0),'near first tail vanishes at X=0')
zero(Tnear[1].subs(X,0),'near second tail vanishes at X=0')
PPz,QQz,JnearS,JnearW=check_rows(Fnear,Gnear,1,'near control')
require(sp.degree(PPz,z)==6 and sp.degree(QQz,z)==9,'near exact z degrees')
zero(PPz.coeff(z,6)-s**4,'near P extreme row is a tail')
zero(QQz.coeff(z,9)+s**6,'near Q extreme row is a tail')
for n in (12,13,14):
    zero(JnearS.coeff(z,n),'near extreme top determinant row '+str(n))
zero(JnearW.coeff(w,0),'near complete determinant row zero')
zero(JnearW.coeff(w,1)-108,'near complete determinant row one')
zero(JnearW.coeff(w,2).subs(r,0)+sp.Rational(1683,8),'near first defective row at cusp')
zero(-108+(1-sp.Rational(3,4)*r)**2*Wronskian-
     2*r*(Fnear.coeff(w,2)*V-U*Gnear.coeff(w,2)),
     'near literal full cusp congruence')
bezU,bezV,gcdUV=sp.gcdex(U,V,r)
zero(gcdUV-1,'near Bezout gcd normalization')
zero(bezU*(r*sp.diff(Anear,X).subs(X,1)+Snear[1].subs(X,1))+
     bezV*(r*sp.diff(Bnear,X).subs(X,1)+Tnear[1].subs(X,1))-
     (1-sp.Rational(3,4)*r),'near multiplier recovered without dividing by U or V')
Fdep=sp.expand(Fnear.subs(r,r+sp.Rational(3,4)*w))
Gdep=sp.expand(Gnear.subs(r,r+sp.Rational(3,4)*w))
zero(Fdep.coeff(w,1)-U,'near depressed multiplier in first component')
zero(Gdep.coeff(w,1)-V,'near depressed multiplier in second component')
zero(-108+Wronskian-2*r*(Fdep.coeff(w,2)*V-U*Gdep.coeff(w,2)),
     'near depressed cusp congruence')
require(not sp.expand(Fdep.subs({r:R1,w:1/y},simultaneous=True)).is_polynomial(x,y),
        'near translated chart does not preserve literal descent ring')
JnearXY=jac(Pnear,Qnear,x,y)
zero(JnearXY.subs({x:w*w*(1+r*w),y:1/w},simultaneous=True)+JnearW/w,
     'near independent full original determinant')
zero(JnearXY.subs({x:0,y:0})+sp.Rational(257445,16),'near non-Keller origin value')
zero(JnearXY.subs({x:1,y:0})+sp.Rational(1715265,128),'near non-Keller second value')
require(JnearXY.subs({x:0,y:0})!=JnearXY.subs({x:1,y:0}),
        'near original Jacobian independently nonconstant')
for poly,n in ((Pnear,8),(Qnear,12)):
    pp=sp.Poly(poly,x,y)
    require(pp.degree(x)==n and pp.degree(y)==3*n and pp.total_degree()==4*n,
            'near rectangle and exact ordinary degrees')
    zero(pp.as_expr().coeff(x,n)-y**(3*n),'near pure leading x coefficient')
    for weights,expected in [((4,-1),x**(n//4)*(x*y**4-1)**(3*n//4)),
                             ((-2,1),R1**n)]:
        degree=max(weights[0]*a+weights[1]*b for (a,b),coef in pp.terms())
        face=sum(coef*x**a*y**b for (a,b),coef in pp.terms()
                 if weights[0]*a+weights[1]*b==degree)
        zero(face-expected,'near literal Newton face '+str(weights))
# Independent exact generic polynomial gcd checks for the two field identities.
vtest=sp.symbols('vtest')
domain=sp.QQ.frac_field(r)
bgcd=sp.gcd(sp.Poly(f.subs(r,vtest)-f,vtest,domain=domain),
            sp.Poly(g.subs(r,vtest)-g,vtest,domain=domain))
require(bgcd.degree()==1,'near primitive boundary field')
domain2=sp.QQ.frac_field(r,w)
fgcd=sp.gcd(sp.Poly(Fnear.subs(w,vtest)-Fnear,vtest,domain=domain2),
            sp.Poly(Gnear.subs(w,vtest)-Gnear,vtest,domain=domain2))
require(fgcd.degree()==1,'near complete original field identity')
section('supplied (32,48) control, complete dictionaries, rows, faces and fields')
print('INFO: near control highest nonzero determinant row =',sp.degree(JnearS,z),flush=True)
print('INFO: near S_(-1)(X) =',sp.factor(Snear[1]),flush=True)
print('INFO: near T_(-1)(X) =',sp.factor(Tnear[1]),flush=True)


# P9: global residue and axis identities, compared to direct Jacobians.
def global_couplings(Pxy,Qxy,A,SP,B,TQ,Plaur,Qlaur,cvalue,label):
    RR=sp.expand(sum(k*(X-cvalue)**k*(SP.get(k,sp.S.Zero)*B.coeff(r,k)
                         -A.coeff(r,k)*TQ.get(k,sp.S.Zero))
                    for k in range(1,max(int(sp.degree(A,r)),int(sp.degree(B,r)))+1)))
    JJ=jac(Plaur,Qlaur,s,X)
    zero(sp.diff(RR,X)-JJ.coeff(s,-1),label+' Laurent residue identity')
    zero(RR.subs(X,cvalue),label+' residue integration constant fixed')
    aa=A.subs(X,0);bb=B.subs(X,0)
    up=sp.diff(SP.get(1,sp.S.Zero),X).subs(X,0)
    vp=sp.diff(SP.get(2,sp.S.Zero),X).subs(X,0)
    uq=sp.diff(TQ.get(1,sp.S.Zero),X).subs(X,0)
    vq=sp.diff(TQ.get(2,sp.S.Zero),X).subs(X,0)
    AX=sp.expand(sp.diff(aa,r)*(r*r*sp.diff(B,X).subs(X,0)-cvalue*r*uq+cvalue**2*vq)
                -sp.diff(bb,r)*(r*r*sp.diff(A,X).subs(X,0)-cvalue*r*up+cvalue**2*vp))
    zero(AX-cvalue*jac(Pxy,Qxy,x,y).subs({x:0,y:-r/cvalue},simultaneous=True),
         label+' axis identity from original Jacobian')
    zero(AX+JJ.subs({s:1/r,X:0},simultaneous=True),
         label+' axis identity from Laurent Jacobian')
    return RR,AX


RESnear,AXnear=global_couplings(Pnear,Qnear,Anear,Snear,Bnear,Tnear,
                              PPnear,QQnear,sp.S.One,'near control')
require(AXnear!=-108,'near control does not satisfy full Keller axis equation')
print('INFO: near residue obstruction =',sp.factor(RESnear),flush=True)
print('INFO: near axis determinant at r=0 =',AXnear.subs(r,0),flush=True)
# Check the same new identities on a max finite control with symbolic c.
NN=2;dp=r**2*(r*r-1)**2;pv=7;qv=8;kv=alpha**2*sp.Rational(qv,pv)
ff=sp.expand(pv*sp.integrate(dp,r));gg=sp.expand(qv*sp.integrate(r*dp,r))
phiX=1+(X-c)**3/c**3
Pmax=sp.expand(ff.subs(r,R)+(alpha*x*y/c)*sum((-(x*y*y-c)/c)**j for j in range(NN+1)))
Qmax=sp.expand(gg.subs(r,R)+(alpha*sp.Rational(qv,pv)*R*x*y/c)*
               sum((-(x*y*y-c)/c)**j for j in range(NN+1)))
Amax,Smax,Fmax,Lmax=dictionary(Pmax,pv,c,'max residue P')
Bmax,Tmax,Gmax,Mmax=dictionary(Qmax,qv,c,'max residue Q')
RESmax,AXmax=global_couplings(Pmax,Qmax,Amax,Smax,Bmax,Tmax,Lmax,Mmax,c,'max finite control')
zero(RESmax,'max finite control satisfies complete residue condition')
zero(AXmax,'max finite control has entire critical axis')
# A symbolic common-scalar repair always has the same exact obstruction.
phi0,phi1,phi2,phi3=sp.symbols('phi0 phi1 phi2 phi3')
polphi=phi0+phi1*z+phi2*z**2+phi3*z**3
HH=z*polphi
zero(sp.diff(HH**2-z**2,z)-2*(HH*sp.diff(HH,z)-z),
     'common-scalar full determinant integrates exactly')
for nn in range(5):
    pphi=1+(-1)**nn*z**(nn+1)/c**(nn+1)
    zero(pphi.subs(z,-c),'all checked max polynomials vanish at original axis')
    zero((pphi*(pphi+z*sp.diff(pphi,z))).subs(z,-c),
         'all checked max original determinants vanish on x=0')
section('global Laurent-residue and X=0 identities, scalar-repair obstruction')


# P10: literal depressed residual-degree control, retaining BOTH algebraic roots.
tau=sp.symbols('tau')
minimal_tau=6*tau**2-5*tau+324
Cbase=20*r**4-54*r**2+30
Dbase=9*(r*r-1)*(6*r*r-11)*h
Crow=sp.expand(Cbase+tau*U)
Drow=sp.expand(Dbase+tau*V)
Athree=(30-36*tau)*r+36*r*r
Bthree=(297-162*tau)*r+(162+3*tau)*r*r
Ftau=sp.expand(f+U*w+Crow*w*w+Athree*w**3)
Gtau=sp.expand(g+V*w+Drow*w*w+Bthree*w**3)
Ptau=sp.expand(f.subs(r,R1)+lift1(U)+lift2(Crow+36*r))
Qtau=sp.expand(g.subs(r,R1)+lift1(V)+lift2(Drow+162*r))
Atau,Stau,Frebuild,Ltau=dictionary(Ptau,8,1,'literal residual P')
Btau,Ttau,Grebuild,Mtau=dictionary(Qtau,12,1,'literal residual Q')
zero(Frebuild-Ftau,'new first original polynomial gives asserted complete chart')
zero(Grebuild-Gtau,'new second original polynomial gives asserted complete chart')
Ptz,Qtz,JtauS,JtauW=check_rows(Ftau,Gtau,1,'literal residual control')
zero(2*r*(Crow*V-U*Drow)-(Wronskian-108),'new exact polynomial cusp congruence')
zero(JtauW.coeff(w,0),'new determinant row zero')
zero(JtauW.coeff(w,1)-108,'new determinant row one')
zero(JtauW.coeff(w,5)-54*r*r*minimal_tau,'new full extreme-row factorization')
zero(JtauS.coeff(z,5)+54*s*s*minimal_tau,'new full extreme Laurent-row factorization')
zero(JtauW.coeff(w,2).subs(r,0)-36*(9*tau-5),'new precise failed lower row')
zero(minimal_tau.subs(tau,sp.Rational(5,9))-sp.Rational(8723,27),
     'new failed-row nonzero on both quadratic roots')
require(sp.degree(sp.gcd(minimal_tau,9*tau-5),tau)==0,
        'both quadratic roots retain a nonzero determinant defect')
require(sp.degree(sp.gcd(minimal_tau,sp.diff(minimal_tau,tau)),tau)==0,
        'both quadratic root strata are distinct')
for sign in (-1,1):
    root=(5+sign*sp.I*sp.sqrt(7751))/12
    zero(minimal_tau.subs(tau,root),'explicit algebraic top-row root '+str(sign))
require(sp.degree(Ftau-f,r)<=6 and sp.degree(Gtau-g,r)<=10,
        'new bounds hold in the literal descent chart')
for poly,n in ((Ptau,8),(Qtau,12)):
    pp=sp.Poly(poly,x,y)
    require(pp.degree(x)==n and pp.degree(y)==3*n and pp.total_degree()==4*n,
            'new exact x,y,ordinary degree triple')
    zero(poly.coeff(x,n)-y**(3*n),'new pure highest x edge')
    zero(poly.coeff(y,3*n)-x**n,'new pure highest y edge')
require(sp.gcd(8,12)==4 and 12%8!=0,'new residual numerical degree conditions')
zero(Ftau.coeff(w,1)-U,'new literal multiplier L=1, first component')
zero(Gtau.coeff(w,1)-V,'new literal multiplier L=1, second component')
zero(Stau[1]-36*X*(X-2),'new first negative slice')
zero(Stau[1].subs(X,0),'new first negative slice vanishes at original axis')
zero(Stau[1].subs(X,1)+36,'new first negative slice remains nonzero at fold')
zero(Ttau[1].subs(X,0),'new second negative slice vanishes at original axis')
zero(Ttau[1].subs(X,1)+162,'new second negative slice remains nonzero at fold')
RESnew,AXnew=global_couplings(Ptau,Qtau,Atau,Stau,Btau,Ttau,Ltau,Mtau,
                            sp.S.One,'new residual control')

def zero_mod_tau(expr,label):
    # All control coefficients are polynomial in tau; denominators below
    # are constants or r/s units of the expressly Laurent coordinate ring.
    numerator,denominator=sp.cancel(sp.expand(expr)).as_numer_denom()
    require(sp.rem(denominator,minimal_tau,tau)!=0,label+' denominator survives')
    zero(sp.rem(numerator,minimal_tau,tau),label)


zero_mod_tau(JtauS.coeff(z,5),'new top equation on every retained tau root')
# Full field attachment is also retained, without assuming the Keller identity.
# The degrees over C(r) are 3 and 2 after one constant target combination.
lam=(54+tau)/12
reduced_mate=sp.expand(Gtau-lam*Ftau)
zero_mod_tau(reduced_mate.coeff(w,3),'new target combination has w degree <=2')
zero(reduced_mate.coeff(w,2).coeff(r,10)-12*tau,
     'new reduced mate has nonzero quadratic leading coefficient')
require(minimal_tau.subs(tau,0)!=0,'new quadratic coefficient nonzero on both roots')
# gcd(3,2)=1 forces [C(r,w):C(r,F,G)] to divide 1 by the two field towers.
require(sp.degree(Ftau,w)==3 and sp.gcd(3,2)==1,'new field degree tower certificate')
require(bgcd.degree()==1,'new unchanged boundary primitive field')
section('literal depressed gcd-4 control, both algebraic roots retained')
print('INFO: new exact highest-row condition:',minimal_tau,'= 0',flush=True)
print('INFO: new first omitted row at cusp:',36*(9*tau-5),flush=True)
print('INFO: new residue obstruction:',sp.factor(RESnew),flush=True)
print('INFO: new axis determinant at r=0:',sp.factor(AXnew.subs(r,0)),flush=True)
print('PASS:',checks,'exact checks; no JC2 or general immersion assertion.',flush=True)

# Final extreme-row audit: retain the forced highest-row exception M=N=1.
Pex=sp.expand(Fexact.subs({r:1/s,w:s*z},simultaneous=True))
Qex=sp.expand(Gexact.subs({r:1/s,w:s*z},simultaneous=True))
require(sp.degree(Pex,z)==sp.degree(Qex,z)==1,'exact cusp has M=N=1')
cex=Pex.coeff(z,1);dex=Qex.coeff(z,1)
zero(sp.diff(cex,s)*dex-cex*sp.diff(dex,s)-alpha**2*sp.Rational(qval,pval),
     'exact cusp highest row is forced kappa, not zero')
# Leading-r identity on all three pertinent finite/full chart controls.
for ff0,gg0,pp0,qq0,label0 in [(Fnear,Gnear,8,12,'near'),
    (Ftau,Gtau,8,12,'new'),(Fexact,Gexact,pval,qval,'exact cusp')]:
    aa=ff0.coeff(r,pp0-1);bb=gg0.coeff(r,qq0-1)
    zero(jac(ff0,gg0,r,w).coeff(r,pp0+qq0-2)-
         pp0*sp.diff(bb,w)+qq0*sp.diff(aa,w),label0+' leading-r identity')
section('zero strata and exceptional highest-row audit')
print('FINAL PASS:',checks,'exact checks on SymPy',sp.__version__,flush=True)
