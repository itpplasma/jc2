#!/usr/bin/env python3
"""Independent exact checks of the (3,4) weighted-collapse/residue proof.

The written proof supplies quantifiers and branch coverage. This script checks
all claimed weighted faces from the full 57-parameter form, the pole identities,
and the final ideal certificate. No repository imports or file writes.
"""
from __future__ import annotations
import sympy as sp

COUNT=0

def same(a,b,name):
    global COUNT
    d=sp.expand(a-b)
    if d != 0:
        d=sp.cancel(d)
    if d != 0:
        raise AssertionError((name,d))
    COUNT+=1

r,w,v=sp.symbols('r w v')
a,b,d,e,f,g,h=sp.symbols('a b d e f g h')
ws=sp.symbols('W0:5'); ys=sp.symbols('Y0:6'); us=sp.symbols('U0:8')
zs=sp.symbols('Z0:9'); xs=sp.symbols('X0:10'); vs=sp.symbols('V0:12')
pol=lambda c: sum(q*r**i for i,q in enumerate(c))
A=-r*w**3+(a*r-1)*w*w+(b*r*r+d*r+a)*w+e*r**3+f*r*r+g*r+h
B=r*pol(ws)*w*w+(r*pol(ys)-(a*r-1)*pol(ws))*w+pol(us)
C=r*pol(zs)*w*w+(r*pol(xs)-(a*r-1)*pol(zs))*w+pol(vs)
F=sp.Poly(sp.expand(A**3+A*B+C),r,w)
zero={}


def face(expr,aw,bw):
    pp=expr if isinstance(expr,sp.Poly) else sp.Poly(sp.expand(expr),r,w)
    terms=[(ij,sp.expand(c.subs(zero))) for ij,c in pp.terms()]
    terms=[(ij,c) for ij,c in terms if c!=0]
    if not terms:
        return -sp.oo,sp.S.Zero
    wt=max(aw*i+bw*j for (i,j),_ in terms)
    return wt,sp.expand(sum(c*v**j for (i,j),c in terms if aw*i+bw*j==wt))


def cut(aw,bw,expected,coeffs,label):
    wt,ff=face(F,aw,bw)
    same(wt,3*(aw+3*bw),label+' weight')
    same(ff,expected,label+' face')
    # The following implication is the written cube-face lemma, not assumed
    # to follow just from these coefficient substitutions.
    for q in coeffs: zero[q]=0


def squarefree_branch(aw,bw,M,kill,label):
    global COUNT
    DD=aw+3*bw
    wa,fa=face(A,aw,bw)
    wb,_=face(B,aw,bw)
    wc,_=face(C,aw,bw)
    same(wa,DD,label+' root weight'); same(fa,M,label+' root face')
    assert wb<2*DD and wc<3*DD
    # W0 != 0 supplies the fixed monomial r*w^2 and hence this lower bound.
    LLmin=aw+2*bw
    assert 3*LLmin-2*DD>0
    assert 3*DD+(3*LLmin-2*DD)-aw-bw>max(aw,bw)
    COUNT+=3
    # All nonzero branch roots are simple; no parameter division is used.
    resultant=sp.resultant(M,sp.diff(M,v),v)
    assert sp.factor(resultant).as_powers_dict().get(kill,0)>0
    COUNT+=1
    zero[kill]=0


def weighted_collapse():
    M=-v**3
    cut(9,8,M**3+vs[11],[vs[11]],'V11')
    cut(8,7,M**3+xs[9]*v,[xs[9]],'X9')
    cut(7,6,M**3+zs[8]*v*v,[zs[8]],'Z8')
    cut(6,5,M**3+M*us[7],[us[7]],'U7')
    cut(5,4,M**3+M*ys[5]*v,[ys[5]],'Y5')
    cut(9,7,M**3+vs[10],[vs[10]],'V10')
    cut(4,3,M**3+M*ws[4]*v*v+xs[8]*v,[ws[4],xs[8]],'W4 X8')
    cut(7,5,M**3+zs[7]*v*v,[zs[7]],'Z7')
    Me=e-v**3
    cut(3,2,Me**3+Me*us[6]+vs[9],[us[6],vs[9]],'U6 V9')
    squarefree_branch(3,2,Me,e,'e branch')
    cut(8,5,M**3+xs[7]*v,[xs[7]],'X7')
    cut(5,3,M**3+M*ys[4]*v,[ys[4]],'Y4')
    cut(7,4,M**3+zs[6]*v*v,[zs[6]],'Z6')
    cut(9,5,M**3+vs[8],[vs[8]],'V8')
    Mb=-v**3+b*v
    cut(2,1,Mb**3+Mb*(ws[3]*v*v+us[5])+xs[6]*v,
        [ws[3],us[5],xs[6]],'W3 U5 X6')
    squarefree_branch(2,1,Mb,b,'b branch')
    cut(9,4,M**3+vs[7],[vs[7]],'V7')
    cut(7,3,M**3+zs[5]*v*v,[zs[5]],'Z5')
    cut(5,2,M**3+M*ys[3]*v,[ys[3]],'Y3')
    cut(8,3,M**3+xs[5]*v,[xs[5]],'X5')
    Mf=f-v**3
    cut(3,1,Mf**3+Mf*us[4]+vs[6],[us[4],vs[6]],'U4 V6')
    squarefree_branch(3,1,Mf,f,'f branch')
    FF=sp.Poly(F.as_expr().subs(zero),r,w)
    assert FF.degree(r)<=5 and FF.degree(w)==9
    same(FF.coeff_monomial(r**3*w**9),-1,'fixed final endpoint')
    # After absence of r^4,r^5 (first-exposed-edge proof), this coefficient
    # is a cube differing from M(w)^3 by degree <=5.
    Mw=-w**3+a*w*w+d*w+g; Nw=-w*w+a*w+h
    p=sp.Poly(FF.as_expr(),r)
    assert sp.degree(sp.expand(p.nth(3)-Mw**3),w)<=5
    assert sp.degree(sp.expand(p.nth(2)-3*Mw**2*Nw),w)<=5
    global COUNT
    COUNT+=3


def principal_poles():
    global COUNT
    # The four minimal omitted binomial types are below q0. This finite
    # grid checks arithmetic; the inequalities are proved in the note.
    for DD in range(2,10):
        for LL in range(1,2*DD):
            for KK in range(0,3*DD):
                q0=max(3*LL-2*DD,2*KK-2*DD)
                if q0<=0: continue
                assert all(q<q0 for q in
                           (2*LL+KK-3*DD, LL+2*KK-4*DD,4*LL-4*DD,3*KK-5*DD))
                assert max(KK-DD,2*LL-2*DD)<q0
                if 3*LL==2*KK: assert LL+KK-DD>q0
    COUNT+=1
    V,W=sp.symbols('V W')
    E=V*W; H=9*W*W-2*V**3
    same(V**4,(9*W*E-V*H)/2,'tied principal poles force V=0')
    same(W**4,(W*W*H+2*V*E*E)/9,'tied principal poles force W=0')

    # n=5: the first simple pole and the next double pole cannot both vanish.
    E=V**2*W; H=9*W**2-V**3
    same(V**7,9*E**2-V**4*H,'n5 tied poles force V=0')
    same(W**6,(V**2*E**2+H*(9*W**4+W**2*V**3))/81,
         'n5 tied poles force W=0')
    for aw,bw in ((3,2),(2,1),(3,1)):
        assert 5*aw>6*bw
        DD=aw+3*bw
        for LL in range(aw,2*DD):
            if LL%2: continue
            KK=3*LL//2
            if KK>=3*DD: continue
            q=sp.Rational(7,2)*LL-2*DD
            assert q>-DD
            assert 3*DD+q-aw-bw>max(aw,bw)
            assert all(x<q for x in (4*LL-3*DD,LL+2*KK-3*DD,3*KK-4*DD,
                                     3*LL-2*DD,2*KK-2*DD,KK-2*DD))
        COUNT+=1
    same(sp.binomial(sp.Rational(5,3),2),sp.Rational(5,9),'n5 C2 coefficient')
    same(sp.binomial(sp.Rational(5,3),3),-sp.Rational(5,81),'n5 B3 coefficient')
    same(3*sp.binomial(sp.Rational(5,3),3),-sp.Rational(5,27),'n5 B2C coefficient')
    x=sp.symbols('x')
    for k in (1,2,3):
        M=x+x*x; R=x**-k
        DD,qq=sp.symbols('D q',positive=True)
        op=DD*M*sp.diff(R,x)-qq*sp.diff(M,x)*R
        same(sp.limit(x**k*op,x,0),-(k*DD+qq),'principal-pole Euler coefficient')
    # Exact division at a moving root: earlier zero numerator layers leave
    # a simple, not double, first pole from BC/A.
    eps,V0,V1,V2,M0,M1=sp.symbols('eps V0 V1 V2 M0 M1')
    term=sp.series((V0+eps*V1+eps**2*V2)/(M0+eps*M1),eps,0,3).removeO()
    same(sp.expand(term.subs({V0:0,V1:0})).coeff(eps,2),V2/M0,
         'exact proper numerator before next weighted layer')


def rational_endgame():
    s,v=sp.symbols('s v')
    bb=sp.Function('b')(v); cc=sp.Function('c')(v)
    l1,l2=sp.symbols('l1 l2')
    f0=s**3+bb*s+cc
    g0=s**4+(4*bb/3+l2)*s*s+(4*cc/3+l1)*s+2*bb*bb/9+2*l2*bb/3
    i1=4*bb*cc/3+l1*bb+2*l2*cc
    i2=4*bb**3/27+l2*bb*bb/3-2*cc*cc/3-l1*cc
    same(sp.diff(f0,s)*sp.diff(g0,v)-sp.diff(f0,v)*sp.diff(g0,s),
         -sp.diff(i1,v)*s+sp.diff(i2,v),'two exact invariants')
    X,t,H,u1=sp.symbols('X t H u1',nonzero=True)
    u2=t*t*X; v3=-t**3*(1+X); v2=u1*t*(1+X)/X
    kap=-sp.Rational(20,3)*u2*v3
    E=(X+3)*(2*X*X-3); P=X**4+6*X*X+18*X+9
    eq6=sp.Rational(4,27)*u2**3-sp.Rational(2,3)*v3**2+kap*t/6
    same(eq6,2*t**6*E/27,'sixth-order coefficient')
    descent2=H*(3*t*t+u2)+t*u1+v2
    eq5=sp.Rational(4,9)*u2**2*u1-sp.Rational(4,3)*v3*v2+kap*H/5
    same((X+3)*sp.cancel(eq5*9*X/(4*t**4))
         -3*X*(X+1)*sp.cancel(descent2*X/t),u1*P,
         'fifth-order coefficient without dividing X+3')
    U=-sp.Rational(89,1350)*X**3+sp.Rational(107,1350)*X**2-X/2-sp.Rational(259,450)
    V=sp.Rational(89,675)*X**2+sp.Rational(32,135)*X-sp.Rational(209,450)
    same(U*E+V*P,1,'explicit Bezout identity')
    # Independently run Euclidean division, rather than trusting cofactors.
    same(sp.gcd(E,P),1,'Euclidean oracle for the two final equations')
    z,al,HH,tt,beta=sp.symbols('z alpha H t beta')
    u0,u1,u2,v0,v1,v2,v3=sp.symbols('u0 u1 u2 v0 v1 v2 v3')
    U=u2*z*z+u1*z+u0; V=v3*z**3+v2*z*z+v1*z+v0
    T=-z**-2+al/z+HH+tt*z
    fconst=V+T*(U-beta)+T**3
    same(sp.expand(fconst).coeff(z,3),v3+tt*u2+tt**3,'original constant coefficient pole 3')
    same(sp.expand(fconst).coeff(z,2),v2+HH*u2+tt*u1+3*HH*tt**2,
         'original constant coefficient pole 2')
    prod=sp.Poly(U*V,z)
    same(prod.nth(4).subs(u1,0),u2*v2,'nonzero product constant: first implication')
    same(prod.nth(2).subs({u1:0,v2:0}),u2*v0,'nonzero product constant: second implication')
    Tv=-v*v+al*v+HH+tt/v
    primitive=-1/v-al/(2*v*v)+1/(3*v**3)-al/(4*v**4)-HH/(5*v**5)-tt/(6*v**6)
    same(sp.diff(primitive,v),Tv/v**6+(v+al)/v**3,'integrated second invariant')



def collapsed_family_checks():
    # Two moments of the highest mode on a depressed cubic. The written
    # Wronskian lemma, rather than this finite range, handles arbitrary n.
    from math import gcd
    x,z,B,C=sp.symbols('x z B C')
    for n in range(4,15):
        if gcd(3,n)!=1: continue
        tails=[]
        for ell in (1,2):
            val=0
            for i in range((n+ell)//2+1):
                jnum=n+ell-2*i
                if jnum<0 or jnum%3: continue
                j=jnum//3
                val+=sp.binomial(sp.Rational(n,3),i+j)*sp.binomial(i+j,i)*B**i*C**j
            tails.append(sp.expand(val))
        gb=sp.groebner(tails,B,C)
        # The nilpotence orders are allowed to depend on n in this oracle.
        for var in (B,C):
            assert any(gb.reduce(var**k)[1]==0 for k in range(1,n+3)),(n,var)
        global COUNT
        COUNT+=2
        # A regular T gives pole(B)=ell, pole(C)<=ell. In odd n the
        # pure B term of tau1 cannot have the forced order five.
        if n%2:
            assert all(ell*(n+1)//2 != 5 for ell in (1,2,3))
            COUNT+=1
        else:
            for ell in (1,2,3):
                assert ell*n//2<5 or ell*(n+2)//2>5
            COUNT+=1
    # The n=5 exceptional-looking top coefficients are already incompatible.
    same(sp.binomial(sp.Rational(5,3),2),sp.Rational(5,9),'n5 first cubic coefficient')
    # Wronskian proof checked directly on independent non-power polynomials.
    for m in (2,3,4):
        ff=x**m+x+1
        for n in range(m+1,m+7):
            if gcd(m,n)!=1: continue
            eps=sp.expand(ff.subs(x,1/z)*z**m-1)
            expansion=sp.expand(z**(-n)*sum(sp.binomial(sp.Rational(n,m),k)*eps**k
                                          for k in range(n+m+1)))
            pp=sum(expansion.coeff(z,j)*x**(-j) for j in range(-n,1))
            ell=next(j for j in range(1,m) if expansion.coeff(z,j)!=0)
            ww=sp.Poly(sp.expand(m*ff*sp.diff(pp,x)-n*sp.diff(ff,x)*pp),x)
            same(ww.degree(),m-ell-1,'finite no-gap degree')
            same(ww.LC(),m*(n+ell)*expansion.coeff(z,ell),'finite no-gap leading coefficient')


def main():
    weighted_collapse()
    principal_poles()
    rational_endgame()
    collapsed_family_checks()
    print(f'PASS: {COUNT} exact face, support, differential and ideal checks.')
    print('Author-proof scope: (3,4) with scalar input, (3,5) without it; uniform collapsed m=3 endgame.')
    print('No claim of an independent mathematical audit or general-m emptiness.')

if __name__=='__main__': main()
