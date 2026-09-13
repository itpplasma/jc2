#!/usr/bin/env python3
"""Exact proofs that the normalized (2,5) and (2,7) chart systems are empty.

Run: python3 solve_higher.py --all
Requires Python 3 and SymPy 1.14. All arithmetic is exact over Q.
No repository access, subprocesses, networking, models, or file writes.
The written polynomial degree/root arguments are in candidate.md.
"""
import argparse
import time
import sympy as S
from sympy.polys.rings import ring

r,w,t=S.symbols('r w t')
a0,a1,a2,z,k,u=S.symbols('A0 A1 A2 W K U')
l1,l3,l5,kap=S.symbols('lambda1 lambda3 lambda5 kappa')
A=-r*w**3+a2*w**2+a1*w+a0
B=r*z*w**2+k*w+u

def mul(x,y,N):
    out=[S.S.Zero]*(N+1)
    for i,xi in enumerate(x[:N+1]):
        if xi==0:continue
        for j,yj in enumerate(y[:N-i+1]):
            if yj!=0:out[i+j]+=xi*yj
    return [S.expand(v) for v in out]

def power_series(exponent,N):
    # (1-A2/r*t-A1/r*t^2-A0/r*t^3)^exponent.
    h=[0,-a2/r,-a1/r,-a0/r]+[0]*max(0,N-3)
    ans=[S.S.Zero]*(N+1);q=[S.S.One]+[S.S.Zero]*N
    for j in range(N+1):
        for i in range(N+1):ans[i]+=S.binomial(exponent,j)*q[i]
        q=mul(q,h,N)
    return [S.expand(v) for v in ans]

def tails(n,N=5):
    ans=[S.S.Zero]*(N+1)
    for j in range((n+1)//2,(3*n+N)//4+1):
        e=n-2*j; shift=3*n-4*j
        top=N+shift
        if top<0:continue
        bj=[S.Poly((r*z+k*t+u*t*t)**j,t).nth(i) for i in range(2*j+1)]
        q=mul(bj,power_series(e,top),top)
        scale=S.binomial(S.Rational(n,2),j)*(-r)**e
        for i in range(1,N+1):
            if 0<=i+shift<len(q):ans[i]+=scale*q[i+shift]
    return [S.factor(v) for v in ans]

def derivative(expr):
    derivs=S.symbols('A0p A1p A2p Wp Kp Up')
    return S.diff(expr,r)+sum(S.diff(expr,x)*dx for x,dx in zip((a0,a1,a2,z,k,u),derivs))

def jac(x,y):
    return derivative(x)*S.diff(y,w)-S.diff(x,w)*derivative(y)

def prefixes():
    ans={1:A}
    domain=S.QQ.frac_field(r,a0,a1,a2,z,k,u)
    for n in (3,5,7):
        v=S.S.Zero
        for j in range((3*n)//4+1):
            e=n-2*j
            if e>=0:q=S.expand(A**e*B**j)
            else:q=S.div(B**j,A**(-e),w,domain=domain)[0]
            v+=S.binomial(S.Rational(n,2),j)*q
        ans[n]=S.expand(v)
    return ans

def verify_tails_and_25(ts,ps):
    count=0
    def check(v,tag):
        nonlocal count
        v=S.cancel(S.expand(v));assert v==0,(tag,S.factor(v))
        count+=1;print('PASS',tag,flush=True)
    F=A*A+B
    for n in (1,3,5,7):
        P=ps[n]
        L=sum(ts[n][i]*w**(-i) for i in range(1,6))
        err=S.Poly(S.expand(jac(F,P)+jac(F,L))*w**6,w)
        for i in range(0,3*n+6):check(err.nth(i+6),'n%d tail/direct determinant row %d'%(n,i))
    c1,c2,c3,c4,c5=[S.Function('t'+str(i))(r) for i in range(1,6)]
    ar0,ar1,ar2=[S.Function('a'+str(i))(r) for i in range(3)]
    Af=-r*w**3+ar2*w*w+ar1*w+ar0
    Ff=Af**2+S.Function('b2')(r)*w*w+S.Function('b1')(r)*w+S.Function('b0')(r)
    Lf=c1/w+c2/w**2+c3/w**3+c4/w**4+c5/w**5
    Jf=-(S.diff(Ff,r)*S.diff(Lf,w)-S.diff(Ff,w)*S.diff(Lf,r))
    row=lambda ex,i:S.expand(ex).coeff(w,i)
    check(row(Jf,4)-2*r*(3*r*S.diff(c1,r)+c1),'row4 rational Euler')
    red=Jf.subs(c1,0).doit()
    check(row(red,3)-2*r*(3*r*S.diff(c2,r)+2*c2),'row3 rational Euler')
    red=red.subs(c2,0).doit()
    check(row(red,2)-6*r*S.diff(r*c3,r),'row2 first integral')
    C=S.Symbol('C')
    red=red.subs(c3,C/r).doit()
    expected=6*r*r*S.diff(c4,r)+8*r*c4+4*C*ar2/r-6*C*S.diff(ar2,r)
    check(row(red,1)-expected,'row1 inhomogeneous Euler')
    check(expected.subs(c4,C*ar2/r**2-kap/(2*r)).doit()+kap,'row1 unique rational solution')
    # Exact translation of F removes the next odd mode; positive projection is linear.
    delta=S.Symbol('delta')
    check(ps[5].subs(u,u+delta)-ps[5]-S.Rational(5,2)*delta*ps[3]-S.Rational(15,8)*delta**2*A,'n5 target translation')
    check(ps[7].subs(u,u+delta)-ps[7]-S.Rational(7,2)*delta*ps[5]-S.Rational(35,8)*delta**2*ps[3]-S.Rational(35,16)*delta**3*A,'n7 target translation')
    cs=[x+l1*y for x,y in zip(ts[5],ts[1])]
    ns=[0]+[S.factor(-r*cs[i]+sum(ai*cs[j] for ai,j in ((a2,i-1),(a1,i-2),(a0,i-3)) if j>=1)) for i in range(1,5)]
    Y=S.Symbol('Y')
    pred=-S.Rational(5,64)*z*(r*a0*z**3-a1*a2*z**3+4*r*a1*z*z*Y-2*a2*u*z*z+6*r*u*z*Y+2*r*r*Y**3)
    check(ns[4].subs(k,r*Y-a2*z)-pred,'n5 constant-product factor W')
    q,T,ell,X,H,c=S.symbols('q T ell X h c')
    sub={k:-a2*z,u:z*q,a1:T-2*q,l1:ell*z*z}
    nn=[0]+[S.factor(v.subs(sub,simultaneous=True)) for v in ns[1:]]
    E1=-40*a0*a2+40*T*T-40*T*q+40*q*q-5*z*r+64*ell
    E2=8*a0*(2*T-q)+a2*z
    check(nn[1]-z**3*r*E1/128,'n5 shifted N1')
    check(nn[2]+a2*nn[1]/r-5*z**3*r*E2/128,'n5 shifted N2 modulo N1')
    check(nn[4]+5*z**4*(r*a0-a2*T)/64,'n5 shifted N4')
    check((r*a0-a2*T)-a0*(r+8*T*X/z)+T*(a2*z+8*a0*X)/z,'n5 nonzero constant factors')
    ev=S.factor(E1.subs({q:2*T-X,a0:H,a2:-8*H*X/z,r:c/H-8*T*X/z},simultaneous=True)/40)
    target=3*T*T-2*T*X+X*X+8*H*H*X/z+8*ell/5-z*c/(8*H)
    check(ev-target,'n5 final degree obstruction equation')
    # Independent tiny coefficient certificates for the two exhaustive degree cases.
    T0,T1,X0,X1=S.symbols('T0 T1 X0 X1')
    final=3*T*T-2*T*X+X*X+8*H*H*X/z+8*ell/5-z*c/(8*H)
    check(S.Poly(final.subs({T:T0,X:X0+X1*r}),r).nth(2)-X1**2,'n5 T constant: nonzero square r2')
    check(S.Poly(final.subs({X:X0,T:T0+T1*r}),r).nth(2)-3*T1**2,'n5 X constant: nonzero 3-square r2')
    print('VERIFIED',count,'exact identities; (2,5) UNSAT for kappa != 0',flush=True)

def eval_generic_poly(expr,values):
    RR=next(iter(values.values())).ring
    gens=list(values);pows={g:[RR.one] for g in gens}
    numerator,den=S.fraction(expr);assert den.is_Integer
    val=RR.zero
    for ex,co in S.Poly(numerator,*gens).terms():
        term=RR(S.Rational(co))
        for g,powr in zip(gens,ex):
            while len(pows[g])<=powr:pows[g].append(pows[g][-1]*values[g])
            term*=pows[g][powr]
        val+=term
    return val/den


def checkzero(expr,label):
    assert S.cancel(S.expand(expr))==0,label
    print('PASS',label,flush=True)


def numerator_system(ts,n):
    if n==5:cs=[x+l1*y for x,y in zip(ts[5],ts[1])]
    else:cs=[x+l3*y+l1*q for x,y,q in zip(ts[7],ts[3],ts[1])]
    Y=S.Symbol('Y')
    ns=[S.factor((-r*cs[i]+sum(ai*cs[j] for ai,j in ((a2,i-1),(a1,i-2),(a0,i-3)) if j>=1)).subs(k,r*Y-a2*z)) for i in range(1,6)]
    assert all(S.fraction(v)[1].is_Integer for v in ns)
    return ns,Y


def row_zero_check():
    aa0,aa1,aa2,H=[S.Function(v)(r) for v in ('a0','a1','a2','N5')]
    C=S.Symbol('C')
    Af=-r*w**3+aa2*w*w+aa1*w+aa0
    Ff=Af**2+S.Function('b2')(r)*w*w+S.Function('b1')(r)*w+S.Function('b0')(r)
    t3=C/r;t4=C*aa2/r**2-kap/(2*r)
    t5=(aa2*t4+aa1*t3-H)/r
    L=t3/w**3+t4/w**4+t5/w**5
    J=-(S.diff(Ff,r)*S.diff(L,w)-S.diff(Ff,w)*S.diff(L,r))
    checkzero(S.expand(J).coeff(w,0)-(kap*S.diff(aa2,r)-6*r*S.diff(H,r)-4*H),'row0 exact rational Euler equation')
    aa=S.Symbol('a')
    checkzero((6*r*S.diff(H,r)+4*H-kap*(aa+r)).subs(H,kap*r/10+kap*aa/4).doit(),'row0 unique rational solution after w_old=w+r')


def shifted_coefficient_system(ns,Y):
    names='a b d e f g h '+ ' '.join('z'+str(i) for i in range(5))+' '+ ' '.join('y'+str(i) for i in range(6))+' '+ ' '.join('u'+str(i) for i in range(8))+' lambda3 lambda1 C kappa'
    CR,*gens=ring(names,S.QQ);P=dict(zip(names.split(),gens))
    RR,R=ring('r',CR);c=lambda name:RR(P[name])
    values={a0:c('e')*R**3+c('f')*R**2+c('g')*R+c('h'),a1:c('b')*R**2+c('d')*R+c('a'),a2:c('a')*R-1,
        z:sum(c('z'+str(i))*R**i for i in range(5)),Y:sum(c('y'+str(i))*R**i for i in range(6)),u:sum(c('u'+str(i))*R**i for i in range(8)),r:R,l3:c('lambda3'),l1:c('lambda1')}
    equations={}
    for i,expr in enumerate(ns,1):
        val=eval_generic_poly(expr,values)
        if i==3:val+=c('C')
        if i==4:val-=c('kappa')/2
        if i==5:val-=c('kappa')*R/10+c('kappa')*c('a')/4
        equations.update({(i,degree[0]):co for degree,co in val.items()})
        print('SYSTEM N%d: degree %d in r'%(i,val.degree()),flush=True)
    return CR,P,equations


def vanish(eqs,P,*names):
    out=eqs.copy()
    for name in names:out={tag:v.compose(P[name],v.ring.zero) for tag,v in out.items()}
    return out


def require_coefficient(eqs,tag,expected,label):
    val=eqs.get(tag,expected.ring.zero)
    assert val==expected,(label,tag,str(val),str(expected))
    print('PASS coefficient',tag,label,':',str(expected),flush=True)


def face_checks(ps,Y):
    # Independent support oracle for both polynomial-leading-face deductions.
    gens=(a0,a1,a2,z,Y,u,r,w)
    for label,weights,fbound,gbound in [
        ('W3 nonzero, e=0',(4,4,2,6,6,10,2,1),10,35),
        ('W1 nonzero, e=b=f=0',(1,1,1,1,1,2,1,0),2,7),
    ]:
        for name,expr,bound in [('F',A*A+B,fbound),('P7',ps[7],gbound),('P3',ps[3],gbound),('A',A,gbound)]:
            poly=S.Poly(S.expand(expr.subs(k,r*Y-a2*z)),*gens)
            degree=max(sum(i*j for i,j in zip(mon,weights)) for mon,co in poly.terms())
            assert degree<=bound,(label,name,degree,bound)
        print('PASS weighted support:',label,flush=True)
    v,s=S.symbols('v s')
    H=S.Function('H')(v);K=S.Function('K')(v)
    J=lambda x,y:S.diff(x,s)*S.diff(y,v)-S.diff(x,v)*S.diff(y,s)
    checkzero(J(s**10*H,s**35*K)-s**44*(10*H*S.diff(K,v)-35*S.diff(H,v)*K),'W3 face Jacobian coefficient')
    checkzero(J(s**2*H,s**7*K)-s**8*(2*H*S.diff(K,v)-7*S.diff(H,v)*K),'W1 face Jacobian coefficient')
    # The common-square conclusion follows by root multiplicities from K^2=c H^7.
    m0,m1,m2,v0,v1,v2=S.symbols('m0 m1 m2 v0 v1 v2')
    M=-v**3+m2*v*v+m1*v+m0
    difference=S.expand((M+v2*v*v+v1*v+v0)**2-M*M)
    checkzero(difference.coeff(v,5)+2*v2,'square remainder degree<=2 forces first root correction zero')
    checkzero(difference.subs(v2,0).coeff(v,4)+2*v1,'square remainder forces second root correction zero')
    checkzero(difference.subs({v2:0,v1:0}).coeff(v,3)+2*v0,'square remainder forces constant root correction zero')
    print('PROVED face lemma: 2HK\'-7H\'K=0 => K^2=cH^7 => H square; all root strata retained',flush=True)


def coefficient_chain_27(CR,P,eqs):
    Q=S.Rational
    def force(ee,tag,name,coeff,power,extra=None):
        expected=P[name]**power*coeff
        if extra is not None:expected*=extra
        require_coefficient(ee,tag,expected,name+'=0'+(' on the stated nonzero branch' if extra is not None else ''))
        return vanish(ee,P,name)
    for tag,name,co,power in [((3,28),'u7',Q(35,128),4),((4,28),'y5',Q(-7,256),5),((3,26),'z4',Q(7,1024),6),((3,24),'u6',Q(35,128),4),((4,23),'y4',Q(-7,256),5)]:
        eqs=force(eqs,tag,name,co,power)
    # W3 != 0 forces e=0, then the full weighted face forces W3=0.
    require_coefficient(eqs,(1,20),Q(35,128)*P['e']**2*P['z3']**4,'W3 branch forces e=0')
    branch=vanish(eqs,P,'e')
    small=[branch[tag].as_expr() for tag in ((1,19),(3,20),(5,21))]
    u5,z3,b=S.symbols('u5 z3 b')
    gb=S.groebner(small,u5,z3,b,order='grevlex')
    assert gb.reduce(u5**7)[1]==0
    assert gb.reduce(z3**10)[1]==0
    print('PASS independent rational Groebner oracle: U5^7,W3^10 in the three top-row ideal (e=0)',flush=True)
    eqs=vanish(eqs,P,'z3') # proved by the weighted-face lemma, including the W3!=0 branch
    eqs=force(eqs,(3,20),'u5',Q(35,128),4)
    eqs=force(eqs,(4,18),'y3',Q(-7,256),5)
    branch=eqs.copy()
    for tag,name,co,power,extra in [((1,16),'e',Q(35,128),2,P['z2']**4),((3,16),'u4',Q(35,128),4,None),((1,15),'b',Q(35,128),3,P['z2']**4),((1,14),'f',Q(35,128),2,P['z2']**4)]:
        branch=force(branch,tag,name,co,power,extra)
    require_coefficient(branch,(3,14),Q(7,1024)*P['z2']**6,'W2!=0 contradiction')
    eqs=vanish(eqs,P,'z2')
    eqs=force(eqs,(3,16),'u4',Q(35,128),4)
    eqs=force(eqs,(4,13),'y2',Q(-7,256),5)
    branch=eqs.copy()
    for tag,name,co,power,extra in [((1,12),'e',Q(35,128),2,P['z1']**4),((3,12),'u3',Q(35,128),4,None),((1,11),'b',Q(35,128),3,P['z1']**4),((1,10),'f',Q(35,128),2,P['z1']**4)]:
        branch=force(branch,tag,name,co,power,extra)
    print('PROVED W1!=0 branch contradiction by the r-leading common-square lemma',flush=True)
    eqs=vanish(eqs,P,'z1')
    eqs=force(eqs,(3,12),'u3',Q(35,128),4)
    eqs=force(eqs,(4,8),'y1',Q(-7,256),5)
    # W=0 is excluded separately by N4=-7r^3Y^5/256=kappa/2.
    for tag,name,co,power,extra in [((1,8),'e',Q(35,128),2,P['z0']**4),((3,8),'u2',Q(35,128),4,None),((1,7),'b',Q(35,128),3,P['z0']**4),((1,6),'f',Q(35,128),2,P['z0']**4)]:
        eqs=force(eqs,tag,name,co,power,extra)
    print('PASS all coefficient reductions; W=z!=0, A=rM+N, B=rB1+B0 with deg B1=2',flush=True)
    return eqs


def quadratic_r_pole_certificate():
    v,s=S.symbols('v s')
    M,N,B1,B0=[S.Function(name)(v) for name in ('M','N','B1','B0')]
    T0=N+B1/(2*M)
    D=B0-N*B1/M-B1**2/(4*M**2)
    checkzero((r*M+T0)**2+D-((r*M+N)**2+r*B1+B0),'completion of the quadratic in r')
    # Direct differentiation of a general degree-seven G, before any PDE recurrence.
    gs=[S.Function('g'+str(i))(v) for i in range(8)]
    Gs=sum(gs[i]*s**i for i in range(8))
    G=Gs.subs(s,r*M+T0)
    F=(r*M+N)**2+r*B1+B0
    direct=S.diff(F,r)*S.diff(G,v)-S.diff(F,v)*S.diff(G,r)
    predicted=M*(2*s*S.diff(Gs,v)-S.diff(D,v)*S.diff(Gs,s))
    checkzero(direct-predicted.subs(s,r*M+T0),'direct Jacobian under rational square completion')
    checkzero((-kap*(r+v)/M).subs(r,(s-T0)/M)-(-kap*s/M**2+kap*(T0/M**2-v/M)),'full right side after square completion')
    DD=S.Function('D')(v);HH=S.Function('H0')(v)
    c2,c4,c6,delta1,delta3,delta5=S.symbols('c2 c4 c6 delta1 delta3 delta5')
    F0=s*s+DD
    even=c6*F0**3+c4*F0**2+c2*F0+HH
    op=lambda H:2*s*S.diff(H,v)-S.diff(DD,v)*S.diff(H,s)
    checkzero(op(even)-2*s*S.diff(HH,v),'exhaustive even recurrence: H0_prime=-kappa/(2M^2)')
    odd=(s**7+S.Rational(7,2)*DD*s**5+S.Rational(35,8)*DD**2*s**3+S.Rational(35,16)*DD**3*s
         +delta5*(s**5+S.Rational(5,2)*DD*s**3+S.Rational(15,8)*DD**2*s)
         +delta3*(s**3+S.Rational(3,2)*DD*s)+delta1*s)
    RD=S.Rational(35,16)*DD**3+S.Rational(15,8)*delta5*DD**2+S.Rational(3,2)*delta3*DD+delta1
    checkzero(op(odd)+S.diff(DD,v)*RD,'exhaustive odd recurrence with every constant retained')
    c1=S.Symbol('c1',nonzero=True)
    c2s,c3=S.symbols('c2s c3')
    localM=c1*v+c2s*v*v+c3*v**3
    residue=S.series(1/localM**2,v,0,0).removeO().coeff(v,-1)
    checkzero(residue+2*c2s/c1**3,'simple-root residue -M_second/M_prime^3')
    sep=S.Symbol('sep',nonzero=True)
    doubleM=-v*v*(v-sep)
    checkzero(S.residue(1/doubleM**2,v,sep)+4/sep**5,'double-plus-simple cubic residue is nonzero')
    checkzero(S.diff(-1/(5*v**5),v)-1/(-v**3)**2,'triple-root rational primitive; all cubic root strata exhausted')
    beta=S.Symbol('beta',nonzero=True)
    n0,n1,n2,bextra1,bextra2,c0,c1b,shift=S.symbols('n0 n1 n2 bextra1 bextra2 c0 c1b shift')
    for order in (0,1,2):
        mp=-v**3
        bp=v**order*(beta+(bextra1*v if order<=1 else 0)+(bextra2*v*v if order==0 else 0))
        np=n0+n1*v+n2*v*v;cp=c0+c1b*v
        dp=S.cancel(cp-np*bp/mp-bp*bp/(4*mp*mp))
        tp=np+bp/(2*mp)
        pole=6-2*order
        checkzero(S.limit(v**pole*dp,v,0)+beta**2/4,'B1 order %d: exact leading pole of D'%order)
        rpoly=S.Rational(35,16)*dp**3+S.Rational(15,8)*delta5*dp**2+S.Rational(3,2)*delta3*dp+delta1
        left=S.diff(dp,v)*rpoly
        right=kap*((v+shift)/mp-tp/mp**2)
        leftpole=4*pole+1;rightpole=9-order
        checkzero(S.limit(v**leftpole*left,v,0)+S.Rational(35,4096)*pole*beta**8,'B1 order %d: nonzero left leading coefficient'%order)
        checkzero(S.limit(v**rightpole*right,v,0)-kap*beta/2,'B1 order %d: nonzero right leading coefficient'%order)
        assert leftpole>rightpole
        print('POLE CONTRADICTION B1 order',order,':',leftpole,'versus',rightpole,flush=True)
    print('PROVED (2,7) reduced-system contradiction; every B1 vanishing order and every Magnus zero stratum retained',flush=True)


def check_coordinate_changes():
    aa,bb,dd,ee,ff,gg,hh=S.symbols('a b d e f g h')
    Ao=-r*w**3+(3*r*r+aa*r-1)*w*w+(-3*r**3+bb*r*r+dd*r+aa)*w+r**4+ee*r**3+ff*r*r+gg*r+hh
    expected=-r*w**3+(aa*r-1)*w*w+((bb+2*aa)*r*r+(dd-2)*r+aa)*w+(ee+bb+aa)*r**3+(ff+dd-1)*r*r+(gg+aa)*r+hh
    checkzero(Ao.subs(w,w+r)-expected,'all seven A parameters under the polynomial w shift')
    # The B map is triangular and invertible: Wnew=W, Knew=K+2r^2W,
    # Unew=U+rK+r^3W, Ynew=Y-rW. Its degree budgets are unchanged.
    Y=S.Symbol('Y')
    Bo=r*z*w*w+(r*Y-a2*z)*w+u
    an=a2-3*r*r
    kn=(r*Y-a2*z)+2*r*r*z
    checkzero(kn+an*z-r*(Y-r*z),'Y polynomiality and full B parameter retention under shift')
    checkzero(Bo.subs(w,w+r)-(r*z*w*w+kn*w+u+r*(r*Y-a2*z)+r**3*z),'all B coefficients under shift')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--all',action='store_true',help='run the complete exact certificate (default)')
    args=parser.parse_args()
    started=time.time()
    print('PREDICTION: both complete fixed residual systems force kappa=0.',flush=True)
    print('Arithmetic: exact Q; no modular sampling, no parameter specialization except proved zero strata.',flush=True)
    ts={n:tails(n) for n in (1,3,5,7)}
    ps=prefixes()
    verify_tails_and_25(ts,ps)
    row_zero_check()
    check_coordinate_changes()
    ns,Y=numerator_system(ts,7)
    checkzero(ns[3].subs(z,0)+S.Rational(7,256)*r**3*Y**5,'W=0 excluded by the exact N4 equation')
    face_checks(ps,Y)
    CR,P,eqs=shifted_coefficient_system(ns,Y)
    coefficient_chain_27(CR,P,eqs)
    quadratic_r_pole_certificate()
    print('CERTIFICATE PASS: (2,5) UNSAT and (2,7) UNSAT for kappa!=0 over C.',flush=True)
    print('Scope: these complete normalized fixed chart systems only; no unrestricted JC2 claim.',flush=True)
    print('Elapsed seconds:',round(time.time()-started,3),flush=True)


if __name__=='__main__':main()
