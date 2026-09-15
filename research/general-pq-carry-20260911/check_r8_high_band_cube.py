#!/usr/bin/env python3
"""Prediction: sharp cubic annihilation exactly when 3r>2d.
Uniform proof certificate is an identity in Q(w,r); finite oracles are separate.
"""
import sympy as s
from check_r8_ten_generator_fitting import build

def symbolic():
    w,r,T,U=s.symbols('w r T U');d=w*w/3;k=6-8*d
    lam=3/(4*(3-2*w)); delta=lambda j:(2*k+4*j)*lam-3
    a1=s.factor((6*lam-s.Rational(3,2))/delta(r))
    a2=s.factor(-((k+4*r)*a1*a1-3*lam-6*a1+s.Rational(9,4))/delta(2*r))
    A=lam*T*T+a1*T*U+a2*U*U;Q=T+U
    DA=d*T*s.diff(A,T)+(d-r)*U*s.diff(A,U)
    E=s.Poly(6*(A-Q*Q/4)**2-4*A*DA,T,U)
    for mon in [(4,0),(3,1),(2,2)]:assert s.cancel(E.coeff_monomial(mon))==0
    want=81*r**3*(3*r+(2*w-3)**2)/(2*(3*r-4*w*w+6*w)**3*(3*r-2*w*w+3*w))
    assert s.cancel(E.coeff_monomial((1,3))-want)==0
    assert s.cancel(delta(r)-3*(r-4*d+2*w)/(3-2*w))==0
    print('PASS exact Q(w,r) original-square identity and scalar pivot formula')
    return want,(w,r)

def main():
    f,(w,r)=symbolic();count=0
    for d in (10,11,12,13,14,17):
        for root in (0,1):
            for rr in range(2*d//3+1,d-1):
                low=tuple(i for i in range(rr,d-3))
                R,X,E,_,_=build(d,root,low)
                q=X[low.index(rr)] if rr in low else X[-3] if rr==d-3 else X[-2]
                row=E[3*rr]
                if rr>d-3:row=row.subs(X[-3],0)
                cf=R.domain.from_sympy(s.cancel(f.subs({w:(-1)**root*s.sqrt(3*d),r:rr})))
                assert cf and row==q**3*cf
                count+=1
    print('PASS',count,'exact high-band rows at both roots, with all higher coordinates retained')
if __name__=='__main__':main()
