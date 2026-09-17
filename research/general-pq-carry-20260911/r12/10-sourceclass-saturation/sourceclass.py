"""Exact polynomial row operations for R12-10; no network or generic pivots."""
from __future__ import annotations
from dataclasses import dataclass
from functools import cached_property, cache
import sympy as sp

z, t, s = sp.symbols('z t s')

@dataclass(frozen=True)
class Contact:
    h: sp.Expr
    k: sp.Expr
    m: int
    n: int
    D: int = 1

    def __post_init__(self):
        if not (1 < self.m < self.n and sp.gcd(self.m, self.n) == 1 and self.D > 0):
            raise ValueError('Invalid coprime contact degrees')
        if self.C == 0 or self.C.has(z):
            raise ValueError('Contact source must be a prescribed nonzero scalar')
        if sp.degree(self.B,z) < 2:
            raise ValueError('Positive obstruction dimension required')

    @cached_property
    def alpha(self): return self.m*self.D
    @cached_property
    def beta(self): return self.n*self.D
    @cached_property
    def S(self): return (self.m+self.n)*self.D
    @cached_property
    def M(self): return self.m*self.n*self.D
    @cached_property
    def C(self):
        return sp.expand(self.beta*sp.diff(self.h,z)*self.k-self.alpha*self.h*sp.diff(self.k,z))
    @cached_property
    def Lambda(self):
        return sp.LC(sp.Poly(self.k,z))**self.m/sp.LC(sp.Poly(self.h,z))**self.n
    @cached_property
    def B(self): return sp.expand(self.k**self.m-self.Lambda*self.h**self.n)
    @cached_property
    def d(self): return int(sp.degree(self.B,z))

    @cache
    def bezout(self):
        """R10's explicit literal-ring certificate B'*I+B*J=1."""
        h,k,m,n,D,C,Lam=self.h,self.k,self.m,self.n,self.D,self.C,self.Lambda
        p,q=-m*D*sp.diff(k,z)/C,n*D*sp.diff(h,z)/C
        L=m+n-2
        A1=sp.expand(sum(sp.binomial(L,i)*p**i*q**(L-i)*h**(i-n)*k**(L-i) for i in range(n,L+1)))
        A2=sp.expand(sum(sp.binomial(L,i)*p**i*q**(L-i)*h**i*k**(n-1-i) for i in range(n)))
        W=sp.expand(A2+A1*k/Lam)
        I=sp.expand(-D*h*W/C)
        J=sp.expand(D*n*sp.diff(h,z)*W/C-A1/Lam)
        if sp.expand(sp.diff(self.B,z)*I+self.B*J-1)!=0:
            raise ArithmeticError('Literal Bezout identity failed')
        return I,J

    @cached_property
    def inverse_Bprime(self):
        I,_=self.bezout()
        return sp.rem(I,self.B,z)

    def divide(self, j: int, r: sp.Expr):
        """Return W,pi_j(r); all leading denominators are prescribed units."""
        if not isinstance(j,int) or j<1:
            raise ValueError("Radial row index must be a positive integer")
        B=self.B; d=self.d; gamma=sp.Rational(self.S-j,self.M)
        W=sp.Integer(0); r=sp.expand(r)
        while r!=0 and sp.degree(r,z)>=d-1:
            ell=int(sp.degree(r,z))-d+1
            unit=sp.LC(sp.Poly(B,z))*(ell+(1-gamma)*d)
            term=sp.LC(sp.Poly(r,z))/unit*z**ell
            W+=term
            r=sp.expand(r-B*sp.diff(term,z)-(1-gamma)*sp.diff(B,z)*term)
        return sp.expand(W),r

    def row(self, j: int, e: sp.Expr, earlier_source: sp.Expr=sp.Integer(0)):
        """Canonical new row (U,V,f,g,r), normalized source remainder r."""
        B=self.B; Bp=sp.diff(B,z); I=self.inverse_Bprime
        U0=sp.rem(sp.expand(e*I),B,z)
        V0,rem=sp.div(sp.expand(e-Bp*U0),self.M*B,z)
        if sp.expand(rem)!=0: raise ArithmeticError('Defect division was not exact')
        W,r=self.divide(j,earlier_source+sp.diff(U0,z)+(self.S-j)*V0)
        U=sp.expand(U0-B*W); V=sp.expand(V0+Bp*W/self.M)
        f=sp.expand(sp.diff(self.h,z)*U+self.alpha*self.h*V)
        g=sp.expand(sp.diff(self.k,z)*U+self.beta*self.k*V)
        return U,V,f,g,r

    def source_projection(self,j:int,e:sp.Expr): return self.row(j,e)[4]
    def sigma(self,r:sp.Expr):
        primitive=sp.integrate(r,z)
        primitive=primitive-primitive.subs(z,0)
        return sp.expand(sp.diff(self.B,z)*primitive)

    def canonical(self, drows:dict[int,sp.Expr], N:int):
        """Finite radial jet, with COMPLETE nonlinear earlier-row products."""
        if not isinstance(N,int) or N<0:
            raise ValueError("Jet order must be a nonnegative integer")
        if any(not isinstance(j,int) or j<1 for j in drows):
            raise ValueError("Defect keys must be positive integers")
        fs,gs,rhos=[self.h],[self.k],[self.C]
        for j in range(1,N+1):
            R=sp.expand(sum((self.beta-j+i)*sp.diff(fs[i],z)*gs[j-i]-(self.alpha-i)*fs[i]*sp.diff(gs[j-i],z) for i in range(1,j)))
            fp=sum(fs[i]*s**i for i in range(j))
            gp=sum(gs[i]*s**i for i in range(j))
            T=sp.expand(gp**self.m-self.Lambda*fp**self.n).coeff(s,j)
            _,_,f,g,r=self.row(j,sp.expand(drows.get(j,0)-T),R/self.C)
            fs.append(f); gs.append(g); rhos.append(sp.expand(self.C*r))
        return fs,gs,rhos
