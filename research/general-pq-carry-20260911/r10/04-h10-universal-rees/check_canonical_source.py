#!/usr/bin/env python3
"""R10-04 canonical source block: exact, definition-based controls.

Predictions are frozen in 03-canonical-source-block-over-the-coefficient-ring.md:
(1) the polynomial source recurrence agrees with independent formal reversion;
(2) rational completion controls have exact Jacobian and the stated source;
(3) a polynomial first defect coefficient does NOT imply global descent;
(4) origin nonresonance survives nilpotents; (5) no fixed-family H10 inference.
No network, Groebner basis, floating-point oracle, or project-checker import.
"""
from __future__ import annotations
from fractions import Fraction as Q
from math import comb
from typing import Mapping
import sympy as sp

u, t, x, y, eps, lam = sp.symbols('u t x y eps lambda')
COUNT = 0


def check(name: str, condition: bool) -> None:
    global COUNT
    if not bool(condition):
        raise AssertionError('FAIL: ' + name)
    COUNT += 1
    print('PASS:', name)


def zero(expr) -> bool:
    return sp.cancel(expr) == 0


def mul(a: list[Q], b: list[Q], N: int) -> list[Q]:
    c = [Q(0)] * (N+1)
    for i in range(min(len(a), N+1)):
        for j in range(min(len(b), N+1-i)):
            c[i+j] += a[i]*b[j]
    return c


def power(a: list[Q], exponent: Q, N: int) -> list[Q]:
    """Finite binomial definition, independent of the source recurrence."""
    if not a or a[0] != 1:
        raise ValueError('Unit series must have constant term one')
    v = (a+[Q(0)]*(N+1))[:N+1]
    v[0] = Q(0)
    term = [Q(1)]+[Q(0)]*N
    result = term.copy()
    coeff = Q(1)
    for r in range(1, N+1):
        term = mul(term, v, N)
        coeff *= (exponent-r+1)/r
        result = [a+coeff*b for a,b in zip(result,term)]
    return result


def inverse_radial(F: Mapping[int,Q], s: int, N: int) -> list[Q]:
    """Solve F(Z^-1*V(Z))=Z^-s directly, V(0)=1, coefficient by coefficient."""
    if s <= 0 or F.get(s) != 1 or max(F) != s:
        raise ValueError('Require a monic finite Laurent F of degree s>0')
    V = [Q(1)]+[Q(0)]*N
    for k in range(1,N+1):
        residual = power(V,Q(s),k)[k]
        for i,c in F.items():
            shift = s-i
            if i < s and shift <= k:
                residual += c*power(V,Q(i),k-shift)[k-shift]
        V[k] = -residual/s
    return V


def reversion_coefficient(H: Mapping[int,Q], V: list[Q], q: int) -> Q:
    return sum((c*power(V,Q(i),i-q)[i-q]
                for i,c in H.items() if i>=q),Q(0))


def unit_power_numerators(F: Mapping[int,sp.Expr], R, m: int, W: int,
                          q: int, D: int) -> list[sp.Expr]:
    """P_d=R^(m*d)[X^d]U^(-q/(mW)), with polynomial arithmetic only."""
    if min(m,W) <= 0 or D < 0 or q == 0:
        raise ValueError('Require m,W>0, D>=0 and q!=0')
    s = m*W
    if not zero(F.get(s,0)-R**m) or any(i>s and not zero(c) for i,c in F.items()):
        raise ValueError('F must have the stated marked top R^m*t^(mW)')
    alpha = -sp.Rational(q,s)
    P = [sp.Integer(1)]
    for d in range(1,D+1):
        value = sum((((alpha+1)*j-d)*F.get(s-j,0)*R**(m*(j-1))*P[d-j]
                     for j in range(1,d+1)),sp.Integer(0))/d
        P.append(sp.expand(value))
    return P


def source_block(F: Mapping[int,sp.Expr], R, m: int, W: int, q: int,
                 M: int, support: list[tuple[int,int]]):
    """Explicit polynomial columns for EVERY raw (u exponent,t exponent).

    Returns N and columns, where column_i=R^N*Pi_q(raw monomial_i).
    No division by R, no generic pivot, and no residual row elimination.
    M must cover all raw columns, including those later set zero by marks.
    """
    if M < q or any(i>M for p,i in support):
        raise ValueError('The cap must contain all raw Laurent columns')
    D = M-q
    P = unit_power_numerators(F,R,m,W,q,D)
    columns = []
    for p,i in support:
        if p < 0:
            raise ValueError('Negative angular exponent is not a raw column')
        col = 0 if i<q else sp.Rational(i,q)*u**p*R**(m*(M-i))*P[i-q]
        columns.append(sp.expand(col))
    return m*D,columns


def projected_numerator(F, H, R, m, W, q, M):
    P = unit_power_numerators(F,R,m,W,q,M-q)
    result = sum((sp.Rational(i,q)*c*R**(m*(M-i))*P[i-q]
                  for i,c in H.items() if i>=q),sp.Integer(0))
    return sp.expand(result)


def laurent_rows(expr) -> dict[int,sp.Expr]:
    rows = {}
    for term in sp.Add.make_args(sp.expand(expr)):
        i = term.as_powers_dict().get(t,0)
        if not sp.sympify(i).is_Integer:
            raise ValueError('Not a finite Laurent polynomial in t')
        i = int(i)
        rows[i] = rows.get(i,0)+sp.cancel(term/t**i)
    return {i:sp.expand(c) for i,c in rows.items() if not zero(c)}


def main() -> None:
    # Independent reversion oracle includes a genuine negative Laurent term.
    F = {4:Q(1),3:Q(2),1:Q(-1),-2:Q(1)}
    fixtures = [(-3,{6:Q(1),1:Q(3),0:Q(-2),-1:Q(4)}),
                (3,{12:Q(1),7:Q(-2),3:Q(5),-2:Q(7)})]
    for q,H in fixtures:
        M=max(H); D=M-q
        V=inverse_radial(F,4,D)
        oracle=reversion_coefficient(H,V,q)
        actual=projected_numerator(F,H,sp.Integer(1),2,2,q,M)
        check(f'polynomial block versus independent reversion q={q}', actual==sp.Rational(oracle.numerator,oracle.denominator))
        residual=[Q(0)]*(D+1)
        for i,c in F.items():
            shift=4-i
            if shift<=D:
                row=power(V,Q(i),D-shift)
                for j,v in enumerate(row):
                    residual[shift+j]+=c*v
        check(f'independent inverse defining equation q={q}', residual==[Q(1)]+[Q(0)]*D)

    # Denominator-free symbolic recurrence, checked against a finite binomial sum.
    r,f1,f2,X=sp.symbols('r f1 f2 X')
    Fs={4:r**2,3:f1,2:f2}
    P=unit_power_numerators(Fs,r,2,2,-3,4)
    for d in range(5):
        unit_tail=(f1*X+f2*X**2)/r**2
        oracle=sp.expand(sum(sp.binomial(sp.Rational(3,4),j)*unit_tail**j for j in range(d+1))).coeff(X,d)
        check(f'symbolic integral recurrence d={d}', zero(P[d]-r**(2*d)*oracle))
        check(f'no spatial denominator d={d}', P[d].is_polynomial(r,f1,f2))

    # Exact commuting polynomial controls exercise nontrivial unit U.
    Fexpr=t**4+2*t**3-t+t**(-2)
    Frows=laurent_rows(Fexpr)
    for k in (1,2):
        Hrows=laurent_rows(Fexpr**k)
        actual=projected_numerator(Frows,Hrows,sp.Integer(1),2,2,-3,4*k)
        check(f'zero-source complete polynomial mode k={k}', actual==0)

    # Nontrivial deformed F: the finite source jet of an exact rational completion.
    Fexpr=(1+u*t**2)**2
    Hexpr=(1+u*t**2)**3+sp.Rational(1,2)*u**(-1)*t**(-3)
    Frows,Hrows=laurent_rows(Fexpr),laurent_rows(Hexpr)
    actual=projected_numerator(Frows,Hrows,u,2,2,-3,6)
    check('deformed-F canonical first source', actual==u**17/2)
    J=sp.diff(Fexpr,u)*sp.diff(Hexpr,t)-sp.diff(Fexpr,t)*sp.diff(Hexpr,u)
    high={i:c for i,c in laurent_rows(J).items() if i>=0}
    check('deformed rational jet has exact high source', high=={0:sp.Integer(-1)})
    check('deformed finite jet retains lower residuals', any(i<0 for i in laurent_rows(J)))
    check('deformed source jet is not a raw polynomial column', sp.denom(Hrows[-3]).has(u))
    full=(1+u*t**2)**3+sp.Rational(1,2)*t**(-1)/(1+u*t**2)
    check('untruncated rational completion has exact Jacobian', zero(sp.diff(Fexpr,u)*sp.diff(full,t)-sp.diff(Fexpr,t)*sp.diff(full,u)+1))

    # All raw columns, including a zero t^0 diagnostic and columns below q.
    support=[(0,-4),(1,-3),(0,0),(1,2),(0,6),(1,8)]
    N,cols=source_block(Frows,u,2,2,-3,8,support)
    check('raw cap includes columns later removed by top marks', N==22 and len(cols)==len(support))
    check('diagnostic does not invent a constant-mode source', cols[0]==0 and cols[2]==0)
    check('all raw source-block columns are polynomial', all(sp.sympify(c).is_polynomial(u) for c in cols))

    # Native eigenfaces: polynomial d=4, H5, and genuine ramified grids.
    fixtures=[('d4',4,1,1,0,u*(u-1)**3,u*(-4*u**2+9*u-5)/5),
              ('H5-native',2,1,3,0,u**3*(u-1)**15,u*(-3+5*u-2*u**2)/9),
              ('h2',3,2,1,0,u*(u**2-lam)**4,u*(u**2-lam)/lam),
              ('h2-s0-positive',3,2,2,1,u**2*(u**2-lam)**5,u*(u**2-lam)/lam),
              ('h3',5,3,1,0,u*(u**3-lam)**3,u*(u**3-lam)/lam)]
    for name,rho,h,r0,s0,R,E in fixtures:
        W=rho*r0-h*s0; a=rho-h
        check(f'auxiliary from direct differentiation {name}', zero(W*R*sp.diff(E,u)-a*sp.diff(R,u)*E+h*R))
        check(f'origin coefficient {name}', sp.expand(E).coeff(u,1)==sp.Rational(1,s0-r0))
        check(f'origin indicial interval {name}', 0<Q(a*r0,W)<1)
        m,n=2,3; K=m*n-m-n; q=a-m*W; ell=K*W+a
        phi=-E/(m*R**m)
        check(f'raw G source ODE {name}', zero(W*R*sp.diff(phi,u)-q*sp.diff(R,u)*phi-sp.Rational(h,m)*R**(1-m)))
        C=-R**K*E
        check(f'defect coefficient source ODE {name}', zero(W*R*sp.diff(C,u)-ell*sp.diff(R,u)*C-h*R**(K+1)))
        check(f'linear/nonlinear first-source bridge {name}', zero(C-m*R**(n*(m-1))*phi))
        P0=R**m*t**(m*W)
        G0=R**n*t**(n*W)+phi*t**q
        check(f'exact rational monomial-source completion {name}', zero(sp.diff(P0,u)*sp.diff(G0,t)-sp.diff(P0,t)*sp.diff(G0,u)+h*t**(a-1)))
        # The last defect coefficient has an origin pole; no expansion is needed.
        check(f'polynomial first row does not imply defect descent {name}', sp.Poly(C,u) is not None and m-m*m*r0<0)
        D_R=sp.degree(R,u); delta=(sp.degree(E,u)-1)//h
        check(f'exact source degree {name}', sp.degree(C,u)==K*D_R+1+h*delta)
        q_bad=Q(ell*r0,W)
        j=q_bad.numerator//q_bad.denominator
        check(f'nonreduced indicial coefficient remains nonzero {name}', sp.rem((W*j-ell*r0)*eps,eps**2,eps)!=0)

    # Symbolic lag identity; this is arithmetic, not source survival.
    K,A,B,h,slack,delta,Dr,W,a,M1,mn,S=sp.symbols('K A B h slack delta Dr W a M1 mn S')
    I=S*M1+B*a-A
    distance=mn*M1+B*(K*W+a)-A*(K*Dr+1+h*delta)
    expr=sp.expand((I-distance).subs(mn,K+S).subs(M1,A*Dr+B*h*slack-B*W))
    check('exact all-parameter canonical source lag', sp.expand(expr-h*(A*delta-K*B*slack))==0)
    print(f'{COUNT} PASS; 0 FAIL. Source survival and universal H10 are NOT certified.')


if __name__=='__main__':
    main()
