#!/usr/bin/env python3
"""Exact checks for scalar-tail descent; all code independently written.

Run: python check.py
Requires Python 3 and SymPy. Counts are regression checks, not proof coverage.
Resultants use an explicitly ordered Sylvester determinant.
"""
from __future__ import annotations
from collections import Counter
from pathlib import Path
import hashlib
import json
import math
import sympy as s

COUNTS: Counter[str] = Counter()
t = s.Symbol('t')

def zero(expr, group):
    if s.cancel(s.expand(expr)) != 0:
        raise AssertionError((group, expr))
    COUNTS[group] += 1

def hseries(n, us, alpha, limit):
    h = [s.S.One] + [s.S.Zero] * limit
    for k in range(1, limit + 1):
        h[k] = s.expand(sum(((alpha + 1)*j-k)*us[j-2]*h[k-j]
                            for j in range(2, min(n, k)+1))/k)
    return h

def sylvester_resultant(f, g):
    f, g = s.Poly(f, t), s.Poly(g, t)
    r, q = f.degree(), g.degree()
    rows = []
    for shift in range(q):
        rows.append([0]*shift + f.all_coeffs() + [0]*(q-1-shift))
    for shift in range(r):
        rows.append([0]*shift + g.all_coeffs() + [0]*(r-1-shift))
    return s.Matrix(rows).det(method='domain-ge')

def tail_data(n, m, us, nu):
    A = t**n + sum(us[j-2]*t**(n-j) for j in range(2, n+1))
    ts = [s.S.Zero]*(n-1)
    B = s.S.Zero
    J = s.zeros(n-1)
    for i, val in enumerate(nu):
        if not val:
            continue
        exponent = m-i
        h = hseries(n, us, s.Rational(exponent, n), max(0, exponent+n-1))
        for k in range(max(0, exponent+1)):
            B += val*h[k]*t**(exponent-k)
        for ell in range(1, n):
            idx = exponent+ell
            if idx >= 0:
                ts[ell-1] += val*h[idx]
        # d S / d A times t^(n-j), via a separate exponent series.
        hm = hseries(n, us, s.Rational(exponent-n, n), max(0, exponent+n-3))
        for ell in range(1, n):
            for j in range(2, n+1):
                idx = exponent-j+ell
                if idx >= 0:
                    J[ell-1, j-2] += val*s.Rational(exponent, n)*hm[idx]
    return s.expand(A), s.expand(B), list(map(s.expand, ts)), J.applyfunc(s.expand)

def division_tail(n, A, numerator):
    # Remainder/n t^(n-1) expanded at infinity, retaining n-1 tails.
    rem = s.rem(numerator, s.diff(A, t), t)
    den_us = [s.expand(s.diff(A, t)).coeff(t, n-1-j)/n for j in range(1, n)]
    inv = [s.S.One] + [s.S.Zero]*(n-1)
    for k in range(1, n):
        inv[k] = -sum(den_us[j-1]*inv[k-j] for j in range(1, min(n-1, k)+1))
    return s.Matrix([s.expand(sum(rem.coeff(t, d)*inv[d+ell-(n-1)]/n
                    for d in range(n-1) if 0 <= d+ell-(n-1) < n))
                    for ell in range(1, n)])

def check_factorization(n, m, case):
    us = [s.Rational(((j+2)*(case+3)) % 9 - 4, j+1) for j in range(n-1)]
    nu = [s.S.One] + [s.Rational((i+case) % 5-2, i+1) for i in range(1, m+n-1)]
    A, B, ts, J = tail_data(n, m, us, nu)
    L = s.Matrix.hstack(*(division_tail(n, A, s.diff(B,t)*t**(n-j))
                         for j in range(2,n+1)))
    # E_l is obtained directly from the inverse derivative series.
    inv = [s.S.One] + [s.S.Zero]*(n-1)
    den = [s.diff(A,t).coeff(t,n-1-j)/n for j in range(1,n)]
    for k in range(1,n):
        inv[k] = -sum(den[j-1]*inv[k-j] for j in range(1,min(n-1,k)+1))
    errors = []
    for ell in range(1,n-2):
        E = s.Matrix(n-1,n-1,lambda r,c: inv[r+1-(c+2)-ell]/n
                     if r+1 >= c+2+ell else 0)
        errors.append(E)
    discrepancy = J-L
    for ell,E in enumerate(errors,1):
        discrepancy += ell*ts[ell-1]*E
    for entry in discrepancy:
        zero(entry,'universal_matrix_factorization')
    R = sylvester_resultant(s.diff(A,t),s.diff(B,t))
    zero(n**(n+m-2)*L.det()-R,'ordered_resultant_determinant')
    # Row telescoping compiles actual polynomial cofactors in high tails.
    cofactors=[]
    for ell,E in enumerate(errors,1):
        value=0
        for r in range(n-1):
            M=L.copy()
            for k in range(r):
                M[k,:]=J[k,:]
            M[r,:]=E[r,:]
            value-=ell*M.det()
        cofactors.append(value)
    zero(J.det()-L.det()-sum(ts[l]*cofactors[l] for l in range(len(errors))),
         'determinant_cofactor_compiler')

def symbolic_controls():
    for n,m in [(2,3),(3,4),(3,5),(4,6)]:
        us=s.symbols('u2:'+str(n+1))
        nu=[s.S.One]+[s.S.Zero]*(m+n-2)
        A,B,ts,J=tail_data(n,m,us,nu)
        direct=s.Matrix(ts).jacobian(us)
        for v in J-direct:
            zero(v,'independent_symbolic_tail_jacobian')
    zero(sylvester_resultant(t+1,t**3+2)-1,'resultant_orientation')
    zero(sylvester_resultant(t**3+2,t+1)+1,'resultant_orientation')

def quartic_sextic():
    a,b,c,lam,mu=s.symbols('a b c lam mu')
    # nu_2 A and nu_6 constants are actual removable target terms.
    nu=[s.S.One,0,0,0,lam,0,0,0,mu]
    A,B,ts,J=tail_data(4,6,[a,b,c],nu)
    D=a*a-4*c
    predicted=[b*(-3*D+8*lam)/16,
               3*D*D/128-3*a*b*b/16-lam*D/8+mu,
               b*(3*a*D-8*lam*a-2*b*b)/32]
    for f,g in zip(ts,predicted): zero(f-g,'quartic_all_parameter_tails')
    zero(b**3+16*ts[2]+8*a*ts[0],'quartic_original_tail_certificate')
    z,C=s.symbols('z C',nonzero=True)
    D3,E2,F1=s.symbols('D3 E2 F1')
    k=D3/(4*z**3)
    u3=F1/z-2*E2*k/z**2+8*k**3
    W=D3**3-4*z**4*D3*E2+8*z**8*F1
    zero(8*z**9*u3-W,'quartic_original_coefficient_adapter')
    zero(512*z**27*(u3**3+8*C*z)-(W**3+4096*C*z**28),
         'quartic_original_coefficient_adapter')

def sextic_nonic():
    a,b,c,d,e,lam,mu=s.symbols('a b c d e lam mu')
    D=t**3+a*t+b; E=c*t*t+d*t+e
    A=s.expand(D*D+E)
    us=[A.coeff(t,6-j) for j in range(2,7)]
    nu=[s.S.One]+[s.S.Zero]*13
    nu[6]=lam;nu[12]=mu
    AA,B,ts,J=tail_data(6,9,us,nu)
    zero(AA-A,'sextic_nonic_adapter')
    zero(ts[3]+a*ts[1]+b*ts[0]+3*c*c*d/16,
         'sextic_nonic_original_tail_certificate')
    zero(ts[4]+a*ts[2]+b*ts[1]-(2*a*c**3-3*c*c*e-2*c*c*lam-3*c*d*d)/16,
         'sextic_nonic_original_tail_certificate')
    subst={b:0,d:0,e:a*c/2-2*lam/3}
    zero(ts[0].subs(subst),'sextic_nonic_branch_reduction')
    zero(ts[1].subs(subst),'sextic_nonic_branch_reduction')
    zero(ts[3].subs(subst),'sextic_nonic_branch_reduction')
    zero(ts[2].subs(subst)-(-c**3+s.Rational(3,2)*a*a*c*c+16*mu-s.Rational(8,3)*lam*lam)/16,
         'sextic_nonic_branch_reduction')
    zero((ts[4]+a*ts[2]).subs(subst)-a*c**3/32,
         'sextic_nonic_branch_reduction')
    # c=0 is excluded without localization: T1 forces d=0 and T5=-a*T3.
    zero(ts[0].subs(c,0)-3*d*d/8,'sextic_nonic_zero_stratum')
    zero((ts[4]+a*ts[2]).subs({c:0,d:0}),'sextic_nonic_zero_stratum')
    ss=s.symbols('ss')
    K=16*mu-s.Rational(8,3)*lam*lam
    expr=(c**3-s.Rational(3,2)*a*a*c*c-K).subs(a,32*ss/c**3)
    zero(c**4*expr-(c**7-K*c**4-1536*ss**2),'sextic_nonic_unit_factorization')


def laurent_resultant_control():
    # Exact normalized non-descent control from the earlier pole-local packet.
    # Its resultant is a Laurent unit although the normalization has poles.
    v=s.symbols('v',nonzero=True)
    W=t*t-v**-2
    A=s.expand(W**2+v*t)
    B=s.expand(W**3+s.Rational(3,2)*v*t*W+s.Rational(3,8)*v*v)
    zero(s.diff(A,v)*s.diff(B,t)-s.diff(A,t)*s.diff(B,v)+s.Rational(3,4)*v*v,
         'laurent_resultant_control')
    zero(sylvester_resultant(s.diff(A,t),s.diff(B,t))-1728*v**5,
         'laurent_resultant_control')


def asymptotic_arithmetic():
    for beta in range(2,15):
        for alpha in range(1,beta):
            if math.gcd(alpha,beta)!=1: continue
            for p in range(1,6):
                for q in range(p+1,7):
                    M=beta*(p+q)-1;L=beta-alpha
                    step=M//math.gcd(M,L)
                    assert step>p+q and math.gcd(step,beta)==1
                    assert (beta*p)%step!=0 and (beta*q)%step!=0
                    COUNTS['balanced_growth_arithmetic']+=1


def main():
    symbolic_controls()
    for n in range(2,7):
        for m in range(n+1,n+4):
            for case in range(2): check_factorization(n,m,case)
    quartic_sextic();sextic_nonic();laurent_resultant_control();asymptotic_arithmetic()
    result={'status':'PASS','assertions':sum(COUNTS.values()),'groups':dict(sorted(COUNTS.items())),
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'evidence_scope':'Exact bounded self-checks; not independent review or unrestricted JC2.'}
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=='__main__':main()
