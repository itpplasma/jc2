#!/usr/bin/env python3
"""Exact checker for r8-d3h1-zero-slope-exclusion-gpt-5-6-sol-20260916.md.

The all-h proof for h>=4 is parity plus the previously proved positive
inverse theorem. This checker verifies the algebraic decimation identities
and reconstructs the sole h=3 base certificate in Q(theta), theta^2=10/3.
No finite-degree result is promoted to uniformity.
"""
import sympy as s


def generic_decimation():
    y=s.symbols('y')
    a,z=s.symbols('a z')
    n0,n1,n2,n3=s.symbols('n0 n1 n2 n3')
    T=1+a*y+z*y**2
    T2=s.expand(T*T)
    N=sum(n*T2.coeff(y,j)*y**j for j,n in enumerate((n0,n1,n2,n3)))
    G=s.expand(T*N)
    g1=s.factor(G.coeff(y,1))
    g2=s.factor(G.coeff(y,2))
    g3=s.factor(G.coeff(y,3))
    assert g1==a*(n0+2*n1)
    assert s.expand(g2-((n2+2*n1)*a**2+(n0+2*n2)*z))==0
    assert s.expand(g3-(n2*a**3+2*(n1+n2+n3)*a*z))==0
    print('PASS generic decimated coefficients F2,F4,F6')


def reduce_quadratic_fraction(expr,theta):
    mod=s.Poly(3*theta**2-10,theta)
    num,den=s.fraction(s.cancel(expr))
    rn=s.rem(s.Poly(s.expand(num),theta),mod).as_expr()
    rd=s.rem(s.Poly(s.expand(den),theta),mod).as_expr()
    pn=s.Poly(rn,theta); pd=s.Poly(rd,theta)
    na,nb=pn.nth(0),pn.nth(1)
    da,db=pd.nth(0),pd.nth(1)
    q=s.Rational(10,3)
    nd=s.factor(da**2-q*db**2)
    assert nd!=0
    c0=s.factor((na*da-nb*db*q)/nd)
    c1=s.factor((nb*da-na*db)/nd)
    return c0,c1


def h3_certificate():
    th=s.symbols('theta')
    d=s.Integer(10); r=s.Integer(6)
    P=12*th**2-6*th
    g=6*(2*th-1)**2
    mu=lambda n:s.factor((2*r+n+g)/(P-2*r-n))
    nu=[mu(0),mu(2),mu(4),mu(6)]

    A=s.factor(nu[0]+2*nu[1])
    C=s.factor((nu[2]+2*nu[1])/(nu[0]+2*nu[2]))
    D=s.factor(nu[2]-2*C*(nu[1]+nu[2]+nu[3]))

    lam=1/(4*(1-2*th)); k=6-8*d
    g0=s.factor(((16*d-12)*lam-1)/(4*(3*d-4)))
    eta=s.factor((6-4*d)*g0**2+(2*d-3)*lam+s.Rational(3,4)-3*g0)

    L=[lam]
    for j in range(1,4):
        quad=sum(L[i]*L[j-i] for i in range(1,j))
        q2=sum(s.binomial(2,i)*L[j-i] for i in range(1,min(2,j)+1))
        num=(k+2*j*r)*quad-3*q2+s.Rational(3,8)*s.binomial(4,j)
        den=(2*k+4*j*r)*lam-3
        assert den!=0
        L.append(s.factor(-num/den))
    Gamma=s.factor((k+8*r)*(2*L[1]*L[3]+L[2]**2)
                   -3*(2*L[3]+L[2])+s.Rational(3,8))

    a0=s.factor(r/(P-r)); ad=s.factor(d/(P-d))
    K=s.factor(s.Rational(3,2)*a0**3)
    kappa=s.factor(8*eta/(3*a0*ad**2))
    omega=s.factor(Gamma/K)
    H=s.cancel(omega-D*A/(kappa*C**2))
    c0,c1=reduce_quadratic_fraction(H,th)

    C0=s.Integer(367108927319329893935577595)
    C1=s.Integer(118699421723742295904104731)
    D0=s.Integer(81544371235201892368950872)
    assert c0==-s.Rational(C0,D0)
    assert c1==-s.Rational(C1,D0)

    norm3=s.expand(3*C0**2-10*C1**2)
    expected=s.Integer(263411366377138870857609760970203162593193772632128465)
    assert norm3==expected and norm3!=0
    print('PASS h=3 exact compatibility element and nonzero quadratic norm')


def multiplier_regression():
    # Arithmetic check of the scalar inequalities used uniformly. The proof
    # is the displayed closed formula; this loop is only a regression.
    for h in range(3,31):
        for sign in (-1,1):
            th=sign*s.sqrt(s.Rational(3*h+1,3))
            P=12*th**2-6*th
            g=6*(2*th-1)**2
            B=P-4*h
            vals=[s.N((4*h+n+g)/(B-n),30) for n in range(0,2*h+1)]
            assert vals[0]>0
            assert all(vals[n]>vals[0] for n in range(1,len(vals)))
    print('PASS finite multiplier inequality regressions')


def main():
    generic_decimation()
    h3_certificate()
    multiplier_regression()
    print('PASS all zero-slope checker regressions')


if __name__=='__main__':
    main()
