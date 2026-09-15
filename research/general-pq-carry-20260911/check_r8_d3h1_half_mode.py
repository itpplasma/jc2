#!/usr/bin/env python3
"""Checker for r8-d3h1-half-mode-scalar-compression-gpt-5-6-sol-20260916.md.

AUTHOR-PROOF regression:
  * symbolic linearization of the source-c terms is exactly one half of
    the ordinary q_d variation.
  * arithmetic identities used in the scalar compression.

COMPUTATIONAL EVIDENCE only:
  * over split finite fields, the complete compressed scalar ideal is the
    unit ideal for h=3,...,7 at both roots.  This is a falsifier search and
    is NOT promoted to an all-h or characteristic-zero theorem.
"""
from math import comb
import sympy as sp


def invmod(a,p):
    return pow(int(a)%p,-1,p)


def check_half_mode_symbolic():
    L,R=sp.symbols('L R')
    ordinary=-6*L*R+sp.Rational(3,2)*R**3
    explicit=3*L*R-sp.Rational(3,4)*R**3
    actual=ordinary+explicit
    assert sp.expand(actual-sp.Rational(1,2)*ordinary)==0

    # Linear response itself: ordinary q_d coefficient and the actual source
    # coefficient differ by exactly 1/2 after theta^2=d/3.
    th=sp.symbols('th')
    d=3*th**2
    P=12*th**2-6*th
    ordinary_L=-3*th/(P-d)
    actual_L=-1/(2*(3*th-2))
    assert sp.factor(actual_L-sp.Rational(1,2)*ordinary_L)==0
    print('PASS symbolic half-mode linearization')


def scalar_data(h,p,root_index):
    d=3*h+1; r=2*h
    roots=sp.sqrt_mod(3*d,p,all_roots=True)
    assert len(roots)==2
    w=int(roots[root_index]); theta=w*invmod(3,p)%p
    lam=invmod(4*(1-2*theta),p)
    k=(6-8*d)%p
    P=(12*theta*theta-6*theta)%p
    g=(6*(2*theta-1)**2)%p

    mu=[]
    for n in range(2*h+1):
        den=(P-2*r-n)%p
        assert den
        mu.append(((2*r+n+g)%p)*invmod(den,p)%p)

    a0=(r%p)*invmod(P-r,p)%p
    ah1=(d%p)*invmod(P-d,p)%p

    # Reviewed eta formula, evaluated in the same field factor.
    g0=(((16*d-12)%p)*lam-1)%p * invmod(4*(3*d-4),p)%p
    eta=((6-4*d)*g0*g0+(2*d-3)*lam+sp.Rational(3,4)-3*g0)
    eta=(int(sp.Rational(eta).p)*invmod(sp.Rational(eta).q,p))%p \
        if isinstance(eta,sp.Rational) else int(eta)%p
    # The Rational(3,4) path above can be avoided explicitly; recompute to
    # make the modular arithmetic transparent.
    eta=((6-4*d)%p*g0*g0+(2*d-3)%p*lam+3*invmod(4,p)-3*g0)%p
    assert eta

    # Pure quartic coefficient from the one-mode recurrence, valid here
    # because 3r=2d-2 is the ordinary (non-source-resonant) boundary.
    L=[lam]
    for j in range(1,4):
        s1=sum(L[i]*L[j-i] for i in range(1,j))%p
        s2=sum(comb(2,i)*L[j-i] for i in range(1,min(2,j)+1))%p
        b4=comb(4,j)
        num=((k+2*j*r)%p*s1-3*s2+3*invmod(8,p)*b4)%p
        den=((2*k+4*j*r)%p*lam-3)%p
        assert den
        L.append((-num*invmod(den,p))%p)
    Gamma=((k+8*r)%p*(2*L[1]*L[3]+L[2]*L[2])
           -3*(2*L[3]+L[2])+3*invmod(8,p))%p
    assert Gamma

    K=3*invmod(2,p)*pow(a0,3,p)%p
    kappa=8*eta*invmod(3*a0*pow(ah1,2,p),p)%p
    omega=Gamma*invmod(K,p)%p
    assert K and kappa and omega
    return mu,kappa,omega


def scalar_equations(h,p,root_index):
    mu,kappa,omega=scalar_data(h,p,root_index)
    idx=list(range(1,h))+[h+1]
    syms=sp.symbols(' '.join('s%d'%j for j in idx))
    if not isinstance(syms,tuple): syms=(syms,)
    s={0:sp.Integer(1)}
    for j,v in zip(idx,syms): s[j]=v
    z=sp.symbols('z')
    S=sp.expand(sum(v*z**j for j,v in s.items()))
    S2=sp.expand(S*S)
    MS2=sum(mu[n]*S2.coeff(z,n)*z**n for n in range(2*h+1))
    F=sp.expand(S*MS2)
    eq=[sp.expand(F.coeff(z,2)+kappa*s[h+1]**2)]
    eq += [sp.expand(F.coeff(z,n)) for n in range(3,2*h)]
    eq += [sp.expand(F.coeff(z,2*h)+omega)]
    return syms,eq


def split_prime(h):
    for p in (30071,30089,30103,30113,30119,30133,30139,30161,30169,30181):
        if sp.isprime(p) and len(sp.sqrt_mod(3*(3*h+1),p,all_roots=True))==2:
            return p
    raise AssertionError('no listed split prime')


def finite_scout():
    records=[]
    for h in range(3,8):
        p=split_prime(h)
        for root in (0,1):
            syms,eq=scalar_equations(h,p,root)
            G=sp.groebner(eq,*syms,modulus=p,order='grevlex')
            unit=(len(G.polys)==1 and G.polys[0].total_degree()==0)
            assert unit
            records.append((h,p,root))
    print('PASS finite scalar unit scouts:',records)


def main():
    check_half_mode_symbolic()
    finite_scout()
    print('PASS all half-mode checker regressions')


if __name__=='__main__':
    main()
