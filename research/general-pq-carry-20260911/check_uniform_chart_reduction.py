#!/usr/bin/env python3
"""Standalone exact LF checks. No repository imports or file writes."""
import sympy as s
import sys
r,w=s.symbols('r w')
checks=0

def eq(a,b=0,label='identity'):
    global checks
    d=s.cancel(s.expand(a-b))
    if d!=0: raise AssertionError((label,d))
    checks+=1

def jac(a,b):
    return s.expand(s.diff(a,r)*s.diff(b,w)-s.diff(a,w)*s.diff(b,r))

def formal_power(F,n,m=2,extra=5):
    """Independent power-series recurrence at w=infinity, coefficients in C(r)."""
    d=s.degree(F,w)
    lc=s.expand(F).coeff(w,d)
    assert d==3*m and lc==(-r)**m
    cs=[s.Integer(1)]+[s.expand(s.expand(F).coeff(w,d-i)/lc) for i in range(1,d+1)]
    alpha=s.Rational(n,m)
    gs=[s.Integer(1)]
    for k in range(1,3*n+extra+1):
        gs.append(s.expand(sum(((alpha+1)*i-k)*cs[i]*gs[k-i] for i in range(1,min(d,k)+1))/k))
    return {3*n-k:s.expand((-r)**n*g) for k,g in enumerate(gs)}

def stress():
    A=r*(r-w)**3-w**2+1
    B=r*w**2+w+1
    F=s.expand(A*A+B)
    for n in [1,3,5,7,9,11]:
        pp=formal_power(F,n,extra=0)
        poles=[(j,min(s.degree(t,r) if t.is_polynomial(r) else t.as_powers_dict().get(r,0) for t in s.Add.make_args(c))) for j,c in pp.items() if not c.is_polynomial(r)]
        print('root projection',n,'poles',poles,flush=True)
        if poles: print('first nonpolynomial coefficient',pp[poles[0][0]],flush=True)
    print('SymPy',s.__version__,flush=True)


# Generic quotient checks use six independent coefficient symbols; no numeric sampling.
a2,a1,a0,W,K,U=s.symbols('a2 a1 a0 W K U')
AA=-r*w**3+a2*w**2+a1*w+a0
BB=r*W*w**2+K*w+U
CC=-r*W**2*w-2*W*K-a2*W**2
R2=(K+a2*W)**2+r*W*(2*U+a1*W)
R1=r*a0*W**2+a1*a2*W**2+2*a1*W*K+2*K*U
R0=U**2+a0*a2*W**2+2*a0*W*K
SS=R2*w**2+R1*w+R0
Y=(K+a2*W)/r
EE=R2/r
Q3=BB*CC-r*W*EE*w-W*R1-r*Y*EE
Q4=AA*CC**2+2*CC*SS-r*EE**2*w-2*EE*R1-a2*EE**2
Q5=-r**2*W**5*w-r*W**4*(5*K+3*a2*W)


def generic_quotients():
    eq(BB**2-AA*CC,SS,'Sigma identity')
    for bpower,apower,Q,label in [(2,1,CC,'C'),(3,1,Q3,'Q3'),(4,1,Q4,'Q4'),(5,3,Q5,'Q5')]:
        rem=s.Poly(s.expand(BB**bpower-AA**apower*Q),w)
        assert rem.degree()<3*apower,(label,rem.degree())
        print('PASS generic quotient',label,'remainder degree',rem.degree(),flush=True)
    d2=r*(W*R0+Y*R1+EE*(U+a2*Y+a1*W))
    d1=K*R0+(U+a1*W)*R1+r*EE*(a1*Y+a0*W)
    d0=U*R0+a0*W*R1+r*a0*Y*EE
    eq(BB**3-AA*Q3,d2*w**2+d1*w+d0,'Delta3 closed remainder')
    print('PASS generic Delta3 closed forms',flush=True)


def tail_closed(n,ell):
    """Finite multinomial formula; independent of formal_power recurrence."""
    out=0
    for k in range((n+1)//2,(3*n+ell)//4+1):
        e=2*k-n
        if e<=0: continue
        for v2 in range(k+1):
            for v1 in range(k-v2+1):
                v0=k-v2-v1
                d=2*v2+v1+ell-3*e
                if d<0: continue
                bc=s.factorial(k)/s.factorial(v0)/s.factorial(v1)/s.factorial(v2)*U**v0*K**v1*(r*W)**v2
                ac=0
                for u3 in range(d//3+1):
                    for u2 in range((d-3*u3)//2+1):
                        u1=d-3*u3-2*u2
                        nn=u1+u2+u3
                        ac+=s.ff(-e,nn)/s.factorial(u1)/s.factorial(u2)/s.factorial(u3)*(-a2/r)**u1*(-a1/r)**u2*(-a0/r)**u3
                out+=s.binomial(s.Rational(n,2),k)*bc*(-r)**(-e)*ac
    return s.expand(out)


def residuals_from_tail(F,tails):
    fp=s.Poly(F,w)
    return [s.expand(sum((i-row-1)*s.diff(fp.nth(i),r)*tails[i-row-1]+i*fp.nth(i)*s.diff(tails[i-row-1],r) for i in range(row+2,7))) for row in range(5)]


def check_small_symbolic():
    preds={1:AA,3:AA**3+s.Rational(3,2)*AA*BB+s.Rational(3,8)*CC,
           5:AA**5+s.Rational(5,2)*AA**3*BB+s.Rational(15,8)*AA*BB**2+s.Rational(5,16)*Q3,
           7:AA**7+s.Rational(7,2)*AA**5*BB+s.Rational(35,8)*AA**3*BB**2+s.Rational(35,16)*AA*BB**3+s.Rational(35,128)*Q4-s.Rational(7,256)*Q5}
    # Parameter a is retained symbolically; this is a symbolic family check,
    # while the generic quotient identities above have all coefficient symbols.
    a=s.symbols('a')
    subs={a2:3*r**2+a*r-1,a1:-3*r**3+2*r+a,a0:r**4-r**2+1,
          W:r+1,K:1+r**2,U:r**3+a}
    A=s.expand(AA.subs(subs)); B=s.expand(BB.subs(subs)); F=s.expand(A*A+B)
    for n in [1,3,5,7]:
        coeff=formal_power(F,n,extra=5)
        P=s.expand(preds[n].subs(subs))
        eq(P,sum(coeff[j]*w**j for j in range(3*n+1)),f'n={n} positive part')
        tails={ell:s.expand(tail_closed(n,ell).subs(subs)) for ell in range(1,6)}
        for ell in range(1,6): eq(tails[ell],coeff[-ell],f'n={n} multinomial tail {ell}')
        J=jac(F,P)
        rows=residuals_from_tail(F,tails)
        eq(J,sum(rows[i]*w**i for i in range(5)),f'n={n} all Jacobian rows')
        print('PASS n=',n,'independent series, quotient, five tails, full Jacobian',flush=True)
    print('checks:',checks,flush=True)

jets=s.symbols('da2 da1 da0 dW dK dU')

def drjet(expr):
    return s.diff(expr,r)+sum(s.diff(expr,v)*dv for v,dv in zip((a2,a1,a0,W,K,U),jets))

def jacjet(a,b):
    return s.expand(drjet(a)*s.diff(b,w)-s.diff(a,w)*drjet(b))

def tail_recurrence_generic(n,ell):
    """Independent inverse-polynomial recurrence for each rational binomial term."""
    out=0
    for k in range((n+1)//2,(3*n+ell)//4+1):
        e=2*k-n
        if e<=0: continue
        num=s.Poly(s.expand(BB**k),w)
        den=s.Poly(s.expand(AA**e),w)
        dd=3*e
        L=2*k+ell-dd
        inv=[1/den.nth(dd)]
        for j in range(1,L+1):
            inv.append(s.expand(-sum(den.nth(dd-i)*inv[j-i] for i in range(1,min(j,dd)+1))/den.nth(dd)))
        out+=s.binomial(s.Rational(n,2),k)*sum(num.nth(v)*inv[v+ell-dd] for v in range(max(0,dd-ell),2*k+1))
    return s.expand(out)

def generic_residual_verification():
    F=AA**2+BB
    JAB=jacjet(AA,BB)
    expressions={1:-JAB,
                 3:-s.Rational(3,2)*BB*JAB+s.Rational(3,8)*jacjet(F,CC),
                 5:-s.Rational(15,8)*BB**2*JAB+s.Rational(5,16)*jacjet(F,Q3),
                 7:-s.Rational(35,16)*BB**3*JAB+s.Rational(35,128)*jacjet(F,Q4)-s.Rational(7,256)*jacjet(F,Q5)}
    fp=s.Poly(s.expand(F),w)
    for n in [1,3,5,7]:
        tails={ell:tail_closed(n,ell) for ell in range(1,6)}
        for ell in range(1,6): eq(tails[ell],tail_recurrence_generic(n,ell),f'generic n={n} tail {ell}')
        rows=[s.expand(sum((i-row-1)*drjet(fp.nth(i))*tails[i-row-1]+i*fp.nth(i)*drjet(tails[i-row-1]) for i in range(row+2,7))) for row in range(5)]
        eq(expressions[n],sum(rows[i]*w**i for i in range(5)),f'generic n={n} full residual Jacobian')
        print('PASS all six coefficient symbols and all six derivative jets n=',n,flush=True)
    # Closed first tail for n=5, including all lower odd constants.
    l3,l1=s.symbols('lambda3 lambda1')
    d2=r*(W*R0+Y*R1+EE*(U+a2*Y+a1*W))
    eq(tail_closed(5,1)+l3*tail_closed(3,1)+l1*tail_closed(1,1),
       -s.Rational(5,16)*d2/r+s.Rational(5,128)*r*W**4-s.Rational(3,8)*l3*R2/r-l1*W/2,
       'n=5 mixed first tail')
    print('PASS n=5 mixed first tail; generic checks',checks,flush=True)

def require(condition,label):
    global checks
    if not condition: raise AssertionError(label)
    checks+=1

def descent(P,label):
    pp=s.Poly(s.expand(P),r,w)
    t=s.symbols('t')
    for h in range(1,s.degree(P,w)+1):
        phi=sum(c*t**i for (i,j),c in pp.terms() if j-i==h)
        for ell in range((h+1)//2):
            eq(s.diff(phi,t,ell).subs(t,-1),0,label+f' descent {h},{ell}')

def support(P,j,label):
    pp=s.Poly(s.expand(P),r,w)
    require(pp.total_degree()==4*j,label+' total degree')
    require(s.degree(P,w)==3*j,label+' w degree')
    top=sum(c*r**i*w**k for (i,k),c in pp.terms() if i+k==4*j)
    eq(top,(r*(r-w)**3)**j,label+' top form')
    eq(s.expand(P).coeff(w,3*j),(-r)**j,label+' top row')
    descent(P,label)

def n5_obstruction():
    A=r*(r-w)**3-(w-r)**2
    B=r*(w-r)+s.Rational(1,3)
    F=s.expand(A*A+B)
    G=s.expand(A**5+s.Rational(5,2)*A**3*B+s.Rational(15,8)*A*B**2-s.Rational(5,16)*r**2-s.Rational(5,24)*A)
    support(F,2,'n5 obstruction F'); support(G,5,'n5 obstruction G')
    eq(jac(F,G),s.Rational(5,8)*r**2,'n5 obstruction exact full Jacobian')
    ss=s.expand(B**2) # W=0 makes C=0.
    eq(ss.coeff(w,2),r**2,'n5 obstruction nonzero R2')
    # Degree/drop and zero strata are direct checks, not saturations.
    require(ss.coeff(w,2)!=0,'R2 is retained nonzero polynomial')
    print('PASS n=5 obstruction: all structural hypotheses, J=5r^2/8, R2=r^2',flush=True)

def m3_checks():
    b=s.symbols('b')
    A=r*(r-w)**3-(w-r)**2
    F=s.expand(A**3+b)
    G=s.expand(A**4+s.Rational(4,3)*b*A)
    support(F,3,'m3 resonant F'); support(G,4,'m3 resonant G')
    eq(jac(F,G),0,'m3 composition J=0 for all b')
    cs=formal_power(F,4,m=3,extra=8)
    eq(sum(cs[j]*w**j for j in range(13)),G,'m3 n4 root projection')
    eq(cs[-6],2*b**2/(9*r**2),'m3 retained index-six resonance')
    eq(cs[-3],0,'m3 index-three zero stratum retained')
    B1=r*w**2+w
    F=s.expand(A**3+A*B1+1)
    cs=formal_power(F,4,m=3,extra=8)
    G=s.expand(sum(cs[j]*w**j for j in range(13)))
    support(F,3,'m3 two-digit F'); support(G,4,'m3 two-digit G')
    eq(G,A**4+s.Rational(4,3)*A**2*B1+s.Rational(4,3)*A+s.Rational(2,9)*B1**2-s.Rational(4,81)*r,'m3 explicit binomial remainder formula')
    eq(jac(F,G).coeff(w,7),s.Rational(8,27)*r**2*(21*r**2+5),'m3 two-digit failed residual row seven')
    fp=s.Poly(F,w)
    rows=[s.expand(sum((i-row-1)*s.diff(fp.nth(i),r)*cs[-(i-row-1)]+i*fp.nth(i)*s.diff(cs[-(i-row-1)],r) for i in range(row+2,10))) for row in range(8)]
    eq(jac(F,G),sum(rows[i]*w**i for i in range(8)),'m3 all eight residual rows')
    print('PASS m=3 resonances, two independent digits, eight residual rows',flush=True)

def forced_tail_checks():
    kap,a=s.symbols('kappa a')
    aa2=3*r**2+a*r-1
    for m in [2,3]:
        D=3*m
        ft=(-r)**m
        fm=m*(-r)**(m-1)*aa2
        q=(-1)**(m+1)*kap/(m*r**(m-1))
        h=(s.Rational(15*m-9,5)*r+s.Rational(2*m-1,2)*a-s.Rational(m-1,1)/r)
        row1=(D-2)*s.diff(ft,r)*q+D*ft*s.diff(q,r)
        row0=(D-2)*s.diff(fm,r)*q+(D-1)*fm*s.diff(q,r)+(D-1)*s.diff(ft,r)*q*h+D*ft*s.diff(q*h,r)
        eq(row1,-kap,f'm={m} forced row 1')
        eq(row0,0,f'm={m} forced row 0')
    print('PASS general forced-tail coefficients at m=2,3',flush=True)

def hostile_controls():
    alpha=s.symbols('alpha')
    for N in range(5):
        SN=w*(1-(-r*w)**(N+1))
        F=r**8+alpha*SN; G=r**9+s.Rational(9,8)*alpha*r*SN
        kap=s.Rational(9,8)*alpha**2
        target=-kap*(w+(N+3)*(-1)**N*r**(N+1)*w**(N+2)+(N+2)*r**(2*N+2)*w**(2*N+3))
        eq(jac(F,G),target,f'max full determinant N={N}')
        descent(F,f'max F N={N}'); descent(G,f'max G N={N}')
        eq(s.expand(F).coeff(w,1).coeff(r,7),0,f'max missing H2 coefficient N={N}')
    H=r**4-3*r**3*w+3*r**2*w**2-3*r**2-r*w**3+6*r*w-w**2+3
    h=r**4-3*r**2+3
    f=h**2; g=h**3+r**3
    uu=s.cancel(s.diff(f,r)/r); vv=s.cancel(s.diff(g,r)/r)
    ac=s.expand((1-s.Rational(3,4)*r)*uu-s.expand(H**2).coeff(w,1))
    bc=s.expand((1-s.Rational(3,4)*r)*vv-s.expand(H**3).coeff(w,1))
    E=-(144*r**5-115*r**4-432*r**3+276*r**2+216*r-117)/4
    DD=-s.Rational(3,32)*(960*r**9-860*r**8-5760*r**7+4704*r**6+13824*r**5-9996*r**4-15552*r**3+9504*r**2+5169*r-3108)
    def lift1(v): return v*w+v.subs(r,0)*r*w**2
    def lift2(v): return v*w**2+(v.subs(r,0)*r+s.diff(v,r).subs(r,0)*r**2)*w**3
    F=s.expand(H**2+lift1(ac)+lift2(E))
    G=s.expand(H**3+r**3+lift1(bc)+lift2(DD))
    support(F,2,'near Keller F'); support(G,3,'near Keller G')
    J=jac(F,G)
    eq(J.coeff(w,0),0,'near Keller row zero')
    eq(J.coeff(w,1),108,'near Keller row one')
    eq(J.coeff(w,2).subs(r,0),-s.Rational(1683,8),'near Keller first low defect')
    for row in [12,13,14]: eq(J.coeff(w,row),0,f'near Keller row {row}')
    require(J.coeff(w,11)!=0,'near Keller fails used high row 11')
    print('Near Keller J11 =',s.factor(J.coeff(w,11)),flush=True)
    tau=s.symbols('tau')
    relation=6*tau**2-5*tau+324
    C=20*r**4-54*r**2+30+tau*uu
    D2=9*(r**2-1)*(6*r**2-11)*h+tau*vv
    A3=(30-36*tau)*r+36*r**2
    B3=(297-162*tau)*r+(162+3*tau)*r**2
    F=s.expand(f+uu*w+C*w**2+A3*w**3)
    G=s.expand(g+vv*w+D2*w**2+B3*w**3)
    descent(F,'extreme F'); descent(G,'extreme G')
    J=jac(F,G)
    eq(J.coeff(w,0),0,'extreme row zero')
    eq(J.coeff(w,1),108,'extreme row one')
    eq(J.coeff(w,5),54*r**2*relation,'extreme top row both roots')
    eq(J.coeff(w,2).subs(r,0),36*(9*tau-5),'extreme first failed row')
    require(s.gcd(relation,9*tau-5)==1,'both quadratic roots retain nonzero row2 defect')
    require(s.degree(F,w)==3,'extreme fails prescribed w-degree 6')
    print('PASS all three named hostile controls, both extreme roots retained',flush=True)

def n3_certificate():
    F=AA**2+BB
    P3=AA**3+s.Rational(3,2)*AA*BB+s.Rational(3,8)*CC
    J=jacjet(F,P3)
    eq(J,s.Rational(3,8)*(jacjet(BB,CC)-2*jacjet(AA,SS)),'n3 snapshot exact bracket identity')
    eq(J.coeff(w,4),-s.Rational(3,4)*(3*r*drjet(R2)-2*R2),'n3 row4 Euler')
    eq(J.coeff(w,3),-s.Rational(3,4)*(3*r*drjet(R1)-R1+2*jets[0]*R2-2*a2*drjet(R2)),'n3 row3 Euler with all terms')
    gap=6*drjet(R0)-drjet(r*W**3)
    eq(J.coeff(w,2),s.Rational(3,8)*(-r*gap-2*jets[0]*R1+4*a2*drjet(R1)-4*jets[1]*R2+2*a1*drjet(R2)),'n3 row2 with all terms')
    DD=W**2*(3*K+2*a2*W)
    eq(8*J.coeff(w,1),3*r*drjet(DD)+DD+2*a2*gap-12*jets[2]*R2-6*jets[1]*R1+6*a1*drjet(R1),'n3 row1 exact reduction syzygy')
    z,a,b,d=s.symbols('z a b d')
    L=r+a/3
    aa2=3*r*L-1
    aa1=-3*r**3+b*r**2+d*r+a
    kk=z*(1-2*r*L)
    uu=-z*(aa1+r*L**2)/2
    aa0=L**2-2*r*L**3-aa1*L
    subst={W:z,K:kk,U:uu,a2:aa2,a1:aa1,a0:aa0}
    eq(R2.subs(subst),0,'n3 solved R2')
    eq(R1.subs(subst),0,'n3 solved R1')
    T=s.expand(aa1+3*r*L**2-2*L)
    eq(R0.subs(subst),z**2*T**2/4,'n3 residual square')
    eq(T,(b+2*a)*r**2+(d+a**2/3-2)*r+a/3,'n3 exact quadratic T')
    eq(6*s.diff(z**2*T**2/4,r)-z**3,z**2*(3*T*s.diff(T,r)-z),'n3 final differential obstruction')
    eq(DD.subs(subst),z**3,'n3 constant D')
    t0,t1,t2,eta=s.symbols('t0 t1 t2 eta')
    E0=3*t0*t1-z; E1=6*t0*t2+3*t1**2; E2=9*t1*t2
    rhs=9*t0**3*t1*E1-6*t0**4*E2-E0*(9*t0**2*t1**2+3*t0*t1*z+z**2)
    eq(rhs,z**3,'n3 explicit residual certificate')
    E4=eta*z-1
    eq(eta**3*rhs-E4*((eta*z)**2+eta*z+1),1,'n3 nonzero-z certificate')
    print('PASS complete n=3 certificate and all upstream residual syzygies',flush=True)

def source_witness_and_uniform_identity():
    x,y=s.symbols('x y')
    R=x*y**3-y; V=x*y**2
    Axy=R**4+(2-3*V)*R**2+3*V**2-4*V+1-x
    Bxy=V-R**2-s.Rational(2,3)
    sub={x:w**2*(1+r*w),y:1/w}
    eq(Axy.subs(sub,simultaneous=True),r*(r-w)**3-(w-r)**2,'n5 original A substitution')
    eq(Bxy.subs(sub,simultaneous=True),r*(w-r)+s.Rational(1,3),'n5 original B substitution')
    def jxy(a,b): return s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x)
    Fxy=Axy**2+Bxy
    # Product-rule expansion of the full displayed Q, independently in x,y.
    Jxy=-(s.Rational(15,8)*Bxy**2-s.Rational(5,24))*jxy(Axy,Bxy)-s.Rational(5,16)*jxy(Fxy,R**2)
    eq(Jxy,-s.Rational(5,8)*y*R**2,'n5 original full Jacobian')
    m,a=s.symbols('m a')
    A2=3*r**2+a*r-1
    hm=(15*m-9)*r/5+(2*m-1)*a/2-(m-1)/r
    eq(3*r*s.diff(hm,r)+2*hm,(3*m-2)*s.diff(A2,r)+(1-m)*A2/r,'forced coefficient for symbolic arbitrary m')
    print('PASS original-plane n5 oracle and symbolic-m forced coefficient',flush=True)


def main():
    generic_quotients()
    generic_residual_verification()
    check_small_symbolic()
    n3_certificate()
    n5_obstruction()
    forced_tail_checks()
    m3_checks()
    hostile_controls()
    source_witness_and_uniform_identity()
    independent_projection_deformation()
    print(f'PASS: {checks} exact checks; Python/SymPy {s.__version__}.')
    print('Scope: identities, n=3 certificate, and scoped controls. No arbitrary-odd-n or JC2 proof.')



def independent_projection_deformation():
    tau=s.symbols('tau')
    A=r*(r-w)**3-(w-r)**2
    F=s.expand(A**3+tau*w**5*(1+r*w)**3)
    support(F,3,'independent m3 input')
    for n in [1,4]:
        cs=formal_power(F,n,m=3,extra=0)
        P=s.expand(sum(cs[j]*w**j for j in range(3*n+1)))
        support(P,n,f'independent m3 projection {n}')
    print('PASS independent original-polynomial deformation, all symbolic tau',flush=True)

if __name__=='__main__':
    main()
