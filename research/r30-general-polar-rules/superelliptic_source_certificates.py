#!/usr/bin/env python3
"""Source-linked dual and torsion controls for the displayed superelliptic family.

P=y^(r*n)*(x*y^(b+1)+q(y))^r+r*d*(x*y^(b+1)+q(y)).
The arbitrary-rank/all-parameter proof is in the companion AUTHOR note.
This is not a classifier for arbitrary RNS sources.
"""
from __future__ import annotations
from dataclasses import dataclass
import sympy as s

x, y, p, T = s.symbols("x y p T")


@dataclass
class Source:
    r: int
    n: int
    b: int
    d: s.Expr
    q: s.Expr

    def __post_init__(self):
        if any(not isinstance(v, int) for v in (self.r, self.n, self.b)):
            raise ValueError("Require integer r,n,b")
        if self.r < 2 or self.n < 1 or self.b < 1:
            raise ValueError("Require r>=2,n>=1,b>=1")
        self.d = s.sympify(self.d)
        self.q = s.Poly(self.q, y, domain=s.QQ).as_expr()
        if not self.d.is_Rational or self.d == 0:
            raise ValueError("Reference implementation requires d in QQ nonzero")
        if s.diff(self.q,y).subs(y,0) == 0:
            raise ValueError("q'(0)=0 gives a critical line; not a submersion")

    @property
    def W(self):
        return x*y**(self.b+1)+self.q

    @property
    def P(self):
        return s.expand(y**(self.r*self.n)*self.W**self.r+self.r*self.d*self.W)

    @property
    def native_T(self):
        return s.expand(y**(self.r*self.n)*self.W**(self.r-1))

    @property
    def fiber_value(self):
        return self.r*self.d*self.q.subs(y,0)

    @property
    def exponent(self):
        return s.Rational(self.b,self.n)

    @property
    def rationally_exact(self):
        return self.b % self.n == 0 and (self.b//self.n) % self.r != 0

    def jac(self,F):
        return s.cancel(s.diff(self.P,x)*s.diff(F,y)-s.diff(self.P,y)*s.diff(F,x))

    def L(self,H):
        return s.cancel(T*(T+self.r*self.d)*s.diff(H,T)-self.exponent*(T+self.d)*H)

    def project(self,G,character=0):
        """Coefficient of y^character under the exact cyclic source-field action.

        The returned rational function is over QQ(p)(T). No artificial source
        coefficients are discarded. character=-b is used for primitives.
        """
        D=self.r*self.n
        F=T*(T+self.r*self.d)**(self.r-1)/p**(self.r-1)
        Xnum=p/(T+self.r*self.d)-self.q
        answer=0
        for (i,j),c in s.Poly(s.expand(G),x,y).terms():
            numerator=s.Poly(s.expand(Xnum**i),y)
            for (h,),v in numerator.terms():
                exponent=h+j-i*(self.b+1)
                if (exponent-character)%D == 0:
                    answer += c*v*F**((exponent-character)//D)
        return s.cancel(answer)

    def polar_reduce(self,g):
        """Eliminate poles at T=0,-r*d exactly; retain the polynomial class."""
        residual=s.cancel(g)
        primitive=s.Integer(0)
        for center in [s.Integer(0),-self.r*self.d]:
            num,den=s.fraction(residual)
            def order(poly):
                u=s.Symbol("_u")
                pol=s.Poly(s.expand(poly.subs(T,u+center)),u)
                if pol.is_zero:
                    return s.oo
                return min(m[0] for m,c in pol.terms())
            pole=max(0,int(order(den)-order(num))) if num != 0 else 0
            for m in range(pole,0,-1):
                u=T-center
                coeff=s.cancel(residual*u**m).subs(T,center)
                if coeff == 0:
                    continue
                diagonal=(self.d*(-self.r*m-self.exponent) if center == 0 else
                          self.d*(self.r*m+self.exponent*(self.r-1)))
                assert diagonal != 0
                h=s.cancel(coeff/diagonal)*u**(-m)
                primitive+=h
                residual=s.cancel(residual-self.L(h))
        s.Poly(residual,T)  # reject any unaccounted pole rather than erase it
        assert s.cancel(g-self.L(primitive)-residual) == 0
        return s.cancel(primitive),s.expand(residual)

    def dual(self,G):
        """Canonical nonzero dual in the nonexact regimes only."""
        if self.rationally_exact:
            raise ValueError("Rationally exact sector uses the torsion certificate")
        _,g=self.polar_reduce(self.project(G))
        pol=s.Poly(g,T)
        if pol.is_zero:
            return s.Integer(0)
        degree=pol.degree()
        q=self.exponent
        moments=[s.Integer(1)]
        cutoff=(int(q)//self.r if q.q==1 else None)
        for j in range(degree):
            if cutoff is not None and j>=cutoff:
                moments.append(s.Integer(0))
            else:
                assert j-q != 0
                moments.append(s.cancel(self.d*(q-self.r*j)/(j-q)*moments[-1]))
        return s.cancel(sum(pol.coeff_monomial(T**j)*moments[j] for j in range(degree+1)))

    def rational_time(self):
        """Return exact original-source time and minimal annihilator if it exists."""
        if not self.rationally_exact:
            raise ValueError("No rational time in this integer sector")
        k=self.b//self.n
        coefficient=-1/(s.Integer(self.b)*self.r*self.d)
        H=coefficient
        for j in range(1,k+1):
            coefficient=s.cancel(coefficient*(k-j+1)/(self.d*(self.r*j-k)))
            H+=coefficient*T**j
        assert s.cancel(self.r*self.n*self.L(H)-1)==0
        R=s.cancel(H.subs(T,self.native_T)/y**self.b)
        ann=(p-self.fiber_value)**self.b
        lead=-((self.r*self.d*s.diff(self.q,y).subs(y,0))**self.b)/(self.b*self.r*self.d)
        return {"time":R,"H":s.expand(H),"annihilator":s.expand(ann),"leading_fiber_pole":s.cancel(lead)}
