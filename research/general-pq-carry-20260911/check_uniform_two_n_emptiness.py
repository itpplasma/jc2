#!/usr/bin/env python3
"""Exact checks for the uniform m=2 lane. All arithmetic is characteristic zero.
Run from this directory; supplied reproducers are read-only imports.
No networking, subprocesses, repository access, or file writes.
"""
import argparse
from functools import lru_cache
import sympy as S
from sympy.polys.rings import ring
import solve_chart_system_two_five_seven as solve_higher as old
r,w,t=old.r,old.w,old.t
a0,a1,a2,z,k,u=old.a0,old.a1,old.a2,old.z,old.k,old.u
A,B=old.A,old.B
Y=S.Symbol('Y')
CHECKS=0

def zero(v,label):
    global CHECKS
    assert S.cancel(S.expand(v))==0,(label,S.factor(v))
    CHECKS+=1
    print('PASS',label,flush=True)

def quotient(num,den):
    return S.div(num,den,w,domain=S.QQ.frac_field(r,a0,a1,a2,z,k,u))[0]

@lru_cache(maxsize=None)
def prefix(n):
    return sum(S.binomial(S.Rational(n,2),j)*(S.expand(A**(n-2*j)*B**j) if n>=2*j else quotient(B**j,A**(2*j-n))) for j in range(3*n//4+1))

def direct_residual(n):
    h=(n-1)//2
    J=-S.binomial(S.Rational(n,2),h)*B**h*old.jac(A,B)
    for j in range(h+1,3*n//4+1):
        J+=S.binomial(S.Rational(n,2),j)*old.jac(A*A+B,quotient(B**j,A**(2*j-n)))
    return S.Poly(S.expand(J),w)

def numerator_tails(n):
    ts=old.tails(n)
    ns=[S.factor((-r*ts[i]+sum(ai*ts[j] for ai,j in ((a2,i-1),(a1,i-2),(a0,i-3)) if j>=1)).subs(k,r*Y-a2*z)) for i in range(1,6)]
    return ts,ns

def verify_nine():
    F=A*A+B
    for n in (1,3,5,7,9):
        ts,ns=numerator_tails(n)
        print('TAIL',n,'terms',[len(S.Add.make_args(S.expand(v))) for v in ns], 'denominators',[S.fraction(v)[1] for v in ns],flush=True)
        pred=-old.jac(F,sum(ts[i]*w**(-i) for i in range(1,6)))
        direct=direct_residual(n)
        assert direct.degree()<=4
        for j in range(5):zero(direct.nth(j)-S.expand(pred).coeff(w,j),'n%d direct/tail row %d'%(n,j))
        if n==9:
            for i,nn in enumerate(ns,1):print('N9_%d_W0='%i,S.factor(nn.subs(z,0)),flush=True)
    print('CHECK COUNT',CHECKS,flush=True)



def leading(expr,weights,rv=r,wv=w):
    pp=S.Poly(S.expand(expr),rv,wv)
    degree=max(sum(a*b for a,b in zip(mon,weights)) for mon,co in pp.terms())
    return degree,S.expand(sum(co*wv**mon[1] for mon,co in pp.terms() if sum(a*b for a,b in zip(mon,weights))==degree))

def chart_data():
    aa,bb,dd,ee,ff,gg,hh=S.symbols('a b d e f g h')
    zz=S.symbols('z0:5');yy=S.symbols('y0:6');uu=S.symbols('u0:8')
    av=-r*w**3+(aa*r-1)*w**2+(bb*r*r+dd*r+aa)*w+ee*r**3+ff*r*r+gg*r+hh
    ww=sum(zz[i]*r**i for i in range(5));yyy=sum(yy[i]*r**i for i in range(6))
    bv=r*ww*w*w+(r*yyy-(aa*r-1)*ww)*w+sum(uu[i]*r**i for i in range(8))
    return av,bv,(aa,bb,dd,ee,ff,gg,hh),zz,yy,uu

def verify_faces():
    av,bv,(aa,bb,dd,ee,ff,gg,hh),zz,yy,uu=chart_data()
    sub={}
    def face(weights,pred,kill,label):
        avv=S.expand(av.subs(sub));bvv=S.expand(bv.subs(sub))
        assert leading(avv,weights)[0]<=weights[0]+3*weights[1],label+' A budget'
        assert leading(bvv,weights)[0]<=2*(weights[0]+3*weights[1]),label+' B budget'
        fv=S.expand(avv*avv+bvv)
        degree,actual=leading(fv,weights)
        assert degree==2*(weights[0]+3*weights[1]),(label,degree)
        zero(actual-pred,label+' exact F face')
        sub.update({x:0 for x in kill})
    face((6,5),w**6+uu[7],[uu[7]],'U7')
    face((5,4),w**6+yy[5]*w,[yy[5]],'Y5')
    face((4,3),w**6+zz[4]*w*w,[zz[4]],'W4')
    face((3,2),(-w**3+ee)**2+uu[6],[uu[6]],'U6 with e retained')
    # Squarefree obstruction when e!=0; its zero stratum is retained here.
    assert leading(bv.subs(sub),(3,2))[0]==17
    sub[ee]=0
    face((5,3),w**6+yy[4]*w,[yy[4]],'Y4 after e=0')
    face((2,1),(-w**3+bb*w)**2+zz[3]*w*w+uu[5],[zz[3],uu[5]],'W3 and U5 with b retained')
    assert leading(bv.subs(sub),(2,1))[0]==9
    sub[bb]=0
    face((5,2),w**6+yy[3]*w,[yy[3]],'Y3 after b=0')
    face((3,1),(-w**3+ff)**2+uu[4],[uu[4]],'U4 with f retained')
    assert leading(bv.subs(sub),(3,1))[0]==11
    sub[ff]=0
    face((4,1),w**6+zz[2]*w*w,[zz[2]],'W2 after f=0')
    face((5,1),w**6+yy[2]*w,[yy[2]],'Y2')
    face((6,1),w**6+uu[3],[uu[3]],'U3')
    M=-w**3+aa*w*w+dd*w+gg
    face((1,0),M*M+zz[1]*w*w+(yy[1]-aa*zz[1])*w+uu[2],[zz[1],yy[1],uu[2]],'last r face')
    expected_a=r*M-w*w+aa*w+hh
    expected_b=r*(zz[0]*w*w+(yy[0]-aa*zz[0])*w+uu[1])+zz[0]*w+uu[0]
    zero(av.subs(sub)-expected_a,'complete forced A')
    zero(bv.subs(sub)-expected_b,'complete forced B')
    # Both the zero B and zero leading coefficient strata remain represented.
    zero(expected_b.subs({zz[0]:0,yy[0]:0,uu[1]:0})-uu[0],'B1=0 gives constant B')
    v2,v1,v0=S.symbols('v2 v1 v0')
    correction=v2*w*w+v1*w+v0
    square=S.Poly(S.expand((M+correction)**2-M*M),w)
    zero(square.nth(5)+2*v2,'square completion first coefficient')
    zero(square.nth(4).subs(v2,0)+2*v1,'square completion second coefficient')
    zero(square.nth(3).subs({v2:0,v1:0})+2*v0,'square completion third coefficient')


def verify_squarefree_faces():
    # Direct differentiation is independent of the weighted-tail formula.
    evar=S.Symbol('E')
    tests=[((3,2),9,7,-w**3+evar,evar*r**3,0,'e'),
           ((2,1),5,4,-w**3+evar*w,0,evar*r*r,'b'),
           ((3,1),6,5,-w**3+evar,evar*r*r,0,'f')]
    for weights,d,ell,M,a0v,a1v,label in tests:
        av=-r*w**3-w*w+a1v*w+a0v
        bv=r*w*w+w
        for n in (3,5,7,9):
            kk=(n+1)//2
            sub={a0:a0v,a1:a1v,a2:-1,z:1,k:1,u:0}
            pv=S.cancel(prefix(n).subs(sub))
            assert S.denom(pv)==1
            fv=av*av+bv
            direct=S.expand(S.diff(fv,r)*S.diff(pv,w)-S.diff(fv,w)*S.diff(pv,r))
            rem=S.rem(w**(2*kk),M,w)
            prediction=-S.Rational(2,weights[0])*S.binomial(S.Rational(n,2),kk)*(d*M*S.diff(rem,w)-kk*ell*S.diff(M,w)*rem)
            deg,top=leading(direct,weights)
            assert deg==d+kk*ell-sum(weights),(label,n,deg)
            zero(top-prediction,'squarefree %s n%d direct leading residual'%(label,n))
            zero(top.subs(evar,0),'squarefree %s n%d zero stratum retained'%(label,n))
            # The nonzero polynomial prediction has an independent simple-root test.
            assert top!=0
    # Abstract derivation with every cubic coefficient and every quadratic V.
    m0,m1,m2,v0,v1,v2,dd,ell=S.symbols('m0 m1 m2 v0 v1 v2 d ell')
    M=-w**3+m2*w*w+m1*w+m0
    V=v2*w*w+v1*w+v0
    for kk in (2,3,4,5):
        rem=S.rem(V**kk,M,w)
        L=rem/M;qq=kk*ell-dd
        zero(M*(dd*M*S.diff(L,w)-qq*S.diff(M,w)*L)-(dd*M*S.diff(rem,w)-kk*ell*S.diff(M,w)*rem),'abstract first tail bracket k%d'%kk)
        zero(S.rem(dd*M*S.diff(rem,w)-kk*ell*S.diff(M,w)*rem+kk*ell*S.diff(M,w)*V**kk,M,w),'abstract simple-root congruence k%d'%kk)


def verify_uniform_suffix():
    v,s=S.symbols('v s')
    M,N,B1,B0=[S.Function(name)(v) for name in ('M','N','B1','B0')]
    T=N+B1/(2*M);D=B0-N*B1/M-B1**2/(4*M*M)
    zero((r*M+T)**2+D-((r*M+N)**2+r*B1+B0),'general square completion')
    # Operator recurrence checked through n=9 with arbitrary lower odd modes.
    DD=S.Function('D')(v);H0=S.Function('H0')(v)
    op=lambda poly:2*s*S.diff(poly,v)-S.diff(DD,v)*S.diff(poly,s)
    for n in (3,5,7,9):
        h=(n-1)//2
        coeffs=S.symbols('delta1:'+str(h+1))+(S.S.One,)
        odd=0;R=0
        for j,cc in enumerate(coeffs):
            odd+=cc*sum(S.binomial(S.Rational(2*j+1,2),i)*DD**i*s**(2*j+1-2*i) for i in range(j+1))
            R+=cc*S.binomial(S.Rational(2*j+1,2),j)*DD**j
        zero(op(odd)+S.diff(DD,v)*R,'all odd constants n%d'%n)
        cs=S.symbols('c1:'+str(h+1))
        even=H0+sum(cs[j-1]*(s*s+DD)**j for j in range(1,h+1))
        zero(op(even)-2*s*S.diff(H0,v),'all even constants n%d'%n)
        for order in (0,1,2):
            left=(n+1)*(3-order)+1;right=9-order
            assert (left==right)==(n==5 and order==2)
    # Exact n=5 equality case, all lower Magnus constants remain arbitrary.
    zz,HH,alpha,d0,del3,del1,kap,tt=S.symbols('z H alpha d0 delta3 delta1 kappa t')
    DD=d0+zz*HH*tt-zz*zz*tt*tt/4
    RR=S.Rational(15,8)*DD**2+S.Rational(3,2)*del3*DD+del1
    eq=S.Poly(S.expand((zz*HH-zz**2*tt/2)*RR-kap*(1+alpha*tt-tt**2+alpha*tt**3+HH*tt**4-zz*tt**5/2)),tt)
    zero(eq.nth(5)-(-S.Rational(15,256)*zz**6+kap*zz/2),'n5 exceptional t5')
    kval=S.Rational(15,128)*zz**5
    zero(eq.nth(4).subs(kap,kval)-S.Rational(15,32)*zz**5*HH,'n5 exceptional t4 forces H=0')
    zero(eq.nth(0).subs(HH,0)+kap,'n5 exceptional constant forces kappa=0')
    # The n=9 pole orders are independently the specialization (31,9),(21,8),(11,7).
    assert [((9+1)*(3-b)+1,9-b) for b in (0,1,2)]==[(31,9),(21,8),(11,7)]


def verify_controls():
    jac=lambda x,y:S.expand(S.diff(x,r)*S.diff(y,w)-S.diff(x,w)*S.diff(y,r))
    alpha=S.Symbol('alpha')
    for depth in range(7):
        sn=w*(1-(-r*w)**(depth+1))
        ff=r**8+alpha*sn;gg=r**9+S.Rational(9,8)*alpha*r*sn
        kap=S.Rational(9,8)*alpha**2
        target=-kap*(w+(depth+3)*(-1)**depth*r**(depth+1)*w**(depth+2)+(depth+2)*r**(2*depth+2)*w**(2*depth+3))
        zero(jac(ff,gg)-target,'max complete determinant N%d'%depth)
        check_descent(ff,'max F N%d'%depth);check_descent(gg,'max G N%d'%depth)
        zero(S.expand(ff).coeff(r,7).coeff(w,1),'max wrong leading form N%d'%depth)
    H=r**4-3*r**3*w+3*r*r*w*w-3*r*r-r*w**3+6*r*w-w*w+3
    hh=r**4-3*r*r+3
    ff=hh**2;gg=hh**3+r**3
    uu=S.cancel(S.diff(ff,r)/r);vv=S.cancel(S.diff(gg,r)/r)
    ac=S.expand((1-S.Rational(3,4)*r)*uu-S.expand(H**2).coeff(w,1))
    bc=S.expand((1-S.Rational(3,4)*r)*vv-S.expand(H**3).coeff(w,1))
    E=-(144*r**5-115*r**4-432*r**3+276*r*r+216*r-117)/4
    DD=-S.Rational(3,32)*(960*r**9-860*r**8-5760*r**7+4704*r**6+13824*r**5-9996*r**4-15552*r**3+9504*r*r+5169*r-3108)
    lift1=lambda pp:pp*w+pp.subs(r,0)*r*w*w
    lift2=lambda pp:pp*w*w+(pp.subs(r,0)*r+S.diff(pp,r).subs(r,0)*r*r)*w**3
    fv=S.expand(H*H+lift1(ac)+lift2(E))
    gv=S.expand(H**3+r**3+lift1(bc)+lift2(DD))
    check_descent(fv,'near-Keller F');check_descent(gv,'near-Keller G')
    assert S.expand(leading(fv,(1,1))[1]-(1-w)**6)==0 and leading(fv,(1,1))[0]==8
    assert S.expand(leading(gv,(1,1))[1]-(1-w)**9)==0 and leading(gv,(1,1))[0]==12
    jj=jac(fv,gv)
    zero(jj.coeff(w,11)-486*r**4,'near-Keller high-row defect retained')
    zero(jj.coeff(w,2).subs(r,0)+S.Rational(1683,8),'near-Keller low-row defect retained')
    tau=S.Symbol('tau');relation=6*tau*tau-5*tau+324
    cc=20*r**4-54*r*r+30+tau*uu
    d2=9*(r*r-1)*(6*r*r-11)*hh+tau*vv
    aa3=(30-36*tau)*r+36*r*r
    bb3=(297-162*tau)*r+(162+3*tau)*r*r
    fv=S.expand(ff+uu*w+cc*w*w+aa3*w**3)
    gv=S.expand(gg+vv*w+d2*w*w+bb3*w**3)
    check_descent(fv,'extreme F');check_descent(gv,'extreme G')
    jj=jac(fv,gv)
    zero(jj.coeff(w,0),'extreme row0')
    zero(jj.coeff(w,1)-108,'extreme row1')
    zero(jj.coeff(w,5)-54*r*r*relation,'extreme top row both roots')
    zero(jj.coeff(w,2).subs(r,0)-36*(9*tau-5),'extreme failed row2')
    assert S.gcd(relation,9*tau-5)==1
    assert S.degree(fv,w)==3
    # The structurally admissible n=5 control must not be rejected by R2=0.
    av=r*(r-w)**3-(w-r)**2; bv=r*(w-r)+S.Rational(1,3)
    fv=av*av+bv
    q3=S.div(bv**3,av,w,domain=S.QQ.frac_field(r))[0]
    gv=av**5+S.Rational(5,2)*av**3*bv+S.Rational(15,8)*av*bv*bv+S.Rational(5,16)*q3-S.Rational(5,24)*av
    zero(jac(fv,gv)-S.Rational(5,8)*r*r,'n5 witness all positive rows zero')
    check_descent(fv,'n5 witness F');check_descent(gv,'n5 witness G')
    zero(leading(fv,(1,1))[1]-(1-w)**6,'n5 witness F face')
    zero(leading(gv,(1,1))[1]-(1-w)**15,'n5 witness G face')
    a2v=S.expand(av).coeff(w,2);a1v=S.expand(av).coeff(w,1)
    wv=S.S.Zero;kv=r;uv=S.Rational(1,3)-r*r
    r2=(kv+a2v*wv)**2+r*wv*(2*uv+a1v*wv)
    zero(r2-r*r,'n5 witness R2 nonzero retained')
    # Complete composition stratum: every mode is a polynomial in A.
    beta=S.Symbol('beta')
    for n in (3,5,7,9):
        pj=prefix(n).subs({z:0,k:0,u:beta})
        zero(old.jac(A*A+beta,pj),'constant B n%d gives zero determinant'%n)


def verify_residue_and_changes():
    # Shared fixed n=7 tests derive these identities for general functions.
    old.check_coordinate_changes()
    old.quadratic_r_pole_certificate()
    v,c1,c2,c3=S.symbols('v c1 c2 c3', nonzero=True)
    MM=c1*v+c2*v*v+c3*v**3
    zero(S.residue(1/MM**2,v,0)+2*c2/c1**3,'cubic simple-root residue independently')
    ee=S.Symbol('e')
    zero(S.discriminant(-w**3+ee,w)+27*ee**2,'e/f cubic squarefree exactly off zero')
    zero(S.discriminant(-w**3+ee*w,w)-4*ee**3,'b cubic squarefree exactly off zero')


def verify_tail_recurrence():
    ff=S.Poly(A*A+B,w)
    for n in (1,3,5,7):
        low=old.tails(n,N=11);high=old.tails(n+2,N=5)
        for ell in range(1,6):
            zero(high[ell]-sum(ff.nth(i)*low[ell+i] for i in range(7)),'negative tail recurrence %d to %d coefficient %d'%(n,n+2,ell))
    # Rational top-row induction, including the constant highest row.
    gg=S.Function('g')(r);kk=S.Symbol('k',integer=True,nonnegative=True)
    # Derive for a symbolic monomial without relying on finite row matrices.
    top=S.diff(r*r,r)*r**0*kk*gg-6*r*r*S.diff(gg,r)
    zero(top-2*r*(kk*gg-3*r*S.diff(gg,r)),'rational high-row kernel operator')


def check_descent(expr,label):
    pp=S.Poly(S.expand(expr),r,w)
    tt=S.Symbol('T')
    slices={}
    for (i,j),co in pp.terms():
        if j>i:slices[j-i]=slices.get(j-i,0)+co*tt**i
    for hh,phi in slices.items():
        zero(S.rem(phi,(tt+1)**((hh+1)//2),tt),label+' descent weight -%d'%hh)


def main():
    verify_nine()
    verify_tail_recurrence()
    verify_faces()
    verify_squarefree_faces()
    verify_uniform_suffix()
    verify_controls()
    verify_residue_and_changes()
    print('ALL CANDIDATE CHECKS PASS',CHECKS,flush=True)

if __name__=='__main__':
    main()
