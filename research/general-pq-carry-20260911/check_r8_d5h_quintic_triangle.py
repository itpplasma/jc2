#!/usr/bin/env python3
"""Uniform d=5h,r=3h quintic-triangle checker.

PREDICTIONS before execution:
  (1) For 1<=j<=h-2, after the all-index quartic cofactor cancellation,
      the coefficient of u^4 q_(3h+j) is a scalar unit at both roots.
  (2) The final j=h-1 coefficient uses the exceptional b pivot and remains
      a scalar unit at both roots.
  (3) Full corrected residual regressions retain every later q and source c
      and have only the claimed quintic triangular support.

The symbolic load-bearing checks derive the coefficient from the central
recurrence; the fixed-degree regressions reconstruct the original square via
the sibling exact core. No Groebner basis or modular arithmetic.
"""
import sympy as s
from check_r8_ten_generator_fifth_support import build, multipliers


def targeted_coeff(w,j,resonant=False):
    h=w*w/s.Integer(15); d=w*w/s.Integer(3); r=w*w/s.Integer(5)
    sj=r+j; k=6-8*d; lam=s.Rational(3,4)/(3-2*w)
    delta=lambda W:(2*k+4*W)*lam-3
    delta_b=k*lam-s.Rational(3,2)
    q2={(0,0):1,(1,0):2,(0,1):2,(2,0):1,(1,1):2,(0,2):1}
    L={(0,0):lam}
    def wt(e):return e[0]*r+e[1]*sj
    def g(e):return L.get(e,s.Integer(0))
    def q4c(e):
        a,b=e
        if a<0 or b<0 or a+b>4:return s.Integer(0)
        return s.factorial(4)/(s.factorial(a)*s.factorial(b)*s.factorial(4-a-b))
    def l2(e):
        a,b=e; z=0
        for i in range(a+1):
            for q in range(b+1):
                x=(i,q); y=(a-i,b-q)
                if x==(0,0) or y==(0,0):continue
                z+=g(x)*g(y)
        return z
    def lq(e):
        a,b=e; z=0
        for qe,qc in q2.items():
            le=(a-qe[0],b-qe[1])
            if le[0]<0 or le[1]<0 or le==e:continue
            z+=g(le)*qc
        return z
    for e in ((1,0),(0,1),(2,0),(1,1),(3,0),(2,1)):
        W=wt(e)
        H=(k+2*W)*l2(e)-3*lq(e)+s.Rational(3,8)*q4c(e)
        piv=delta_b if resonant and e==(2,1) else delta(W)
        L[e]=s.factor(-s.together(H)/piv)
    l20,l11,l30,l21=L[(2,0)],L[(1,1)],L[(3,0)],L[(2,1)]
    n=5*r+j
    ans=2*(k+2*n)*(l20*l21+l11*l30)-3*(2*l30+l21)
    if resonant:
        # b=[u^2 v]L_(2d-1); n-(2d-1)=2r, so the exact source
        # contribution is b*(-2 L_(2r)+3 Q^2_(2r)/2).
        ans += l21*(-2*l20+s.Rational(3,2))
    return s.factor(s.together(ans))


def symbolic_checks():
    w,j,t,z=s.symbols('w j t z')
    beta=targeted_coeff(w,j,False)
    num,den=map(s.factor,s.fraction(beta))
    P=s.factor(num/(-2025*w*(2*w-3)))
    assert s.cancel(num+2025*w*(2*w-3)*P)==0
    expected_den=2*(7*w-15)**2*(11*w-30)*(17*w-30)**4 \
        *(-15*j+11*w*w-30*w)*(-15*j+14*w*w-30*w) \
        *(-15*j+17*w*w-30*w)
    assert s.cancel(den-expected_den)==0
    # Enlarge 0<=j/h<=1 to x in [0,1], x=t/(1+t), and |w|>=5.
    x=s.symbols('x')
    B=s.Poly(s.expand(5*s.together(P.subs(j,w*w*x/15)
                    .subs(x,t/(1+t))*(1+t)**3)),t,w)
    for W,sgn in ((5+z,1),(-5-z,-1)):
        C=s.Poly(s.expand(B.as_expr().subs(w,W)),t,z)
        assert C.terms() and all(sgn*c>0 for _,c in C.terms())
    print('PASS normal coefficient factor and 48-term sign certificates')

    jr=w*w/15-1
    br=targeted_coeff(w,jr,True)
    nr,dr=map(s.factor,s.fraction(br))
    Pres=s.factor(nr/(-81*w))
    expected=(49722336*w**10-677533700*w**9+3822019800*w**8
      -11274470085*w**7+17028225000*w**6-6008524425*w**5
      -22887569250*w**4+41859230625*w**3-31342747500*w**2
      +10406930625*w-970481250)
    assert s.expand(Pres-expected)==0
    expected_dr=4*(7*w-15)**2*(11*w-30)*(17*w-30)**4 \
      *(13*w*w-30*w+15)*(16*w*w-30*w+15)
    assert s.cancel(dr-expected_dr)==0
    for W in (5+z,-5-z):
        C=s.Poly(s.expand(Pres.subs(w,W)),z)
        assert C.terms() and all(c>0 for _,c in C.terms())
    print('PASS b-resonant final coefficient and both-root sign certificates')


def field_w(d,root,D):
    a=s.sqrt(3*d)
    if a.is_Integer:return D((-1)**root*int(a))
    return D.from_sympy((-1)**root*a)


def full_regression(h,root,oracle=False):
    d=5*h; r=3*h; low=tuple(range(r,d-3))
    R,X,E,b,_=build(d,root,low,oracle=oracle); D=R.domain
    w=field_w(d,root,D); q={}
    for i,x in zip(low,X[:len(low)]):q[i]=x
    q[d-3]=X[-3];q[d-2]=X[-2];c=X[-1]
    positions={x:i for i,x in enumerate(X)}; pr=positions[q[r]]; pc=positions[c]
    for jo in range(1,h):
        n=15*h+jo; hf=multipliers(D,w,d,n); G=E[n]
        for i,x in q.items(): G-=hf(i)*x*E[n-i]
        G-=D(1)/2*hf(d)*c*E[n-d]
        pj=positions[q[r+jo]]; coeff=D.zero
        for mon,co in G.items():
            assert sum(mon)==5 and mon[pc]==0
            offs=[]
            for i,x in q.items():offs += [i-r]*mon[positions[x]]
            assert sum(offs)==jo
            if mon[pr]==4 and mon[pj]==1 and all(mon[k]==0 for k in range(len(mon)) if k not in (pr,pj)):
                coeff+=co
            else:
                assert all(a<jo for a in offs if a>0)
        assert coeff
        print('PASS full triangle h',h,'root',root,'j',jo,'terms',len(G))


def main():
    symbolic_checks()
    for h in (2,3):
        for root in (0,1): full_regression(h,root,oracle=(root==0))
    print('PASS all d=5h quintic-triangle checks')
if __name__=='__main__':main()
