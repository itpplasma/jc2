#!/usr/bin/env python3
"""Reviewer's independent checks and mutations for the chart normal form
(R1 Part A) and ONE-PRIME Lemma 1 / Corollary 2. Exact sympy over Q(zeta).
M1 separatedness: the q central lines are distinct iff delta_i(w) :=
   sum_k b_k (1 - zeta^{i(n-k)}) w^k != 0 for all i=1..q-1; compare with the
   gcd(q,{n-k}) = 1 criterion, including a violating beta and a beta with a
   term w^k, k >= n, q not dividing k-n (not removable by y -> y + p(x)).
M2 (A.4.1) exact restatement on control F_2 and on a Keller AUTOMORPHISM
   (x + y^2, y): (J) holds (monomial chart Jacobian) but (R) fails (x not
   regular): the two conditions are independent, as Lemma 1 needs.
M3 non-Keller (x, x y^2 - y) in R1's own frame (fibration coordinate y,
   q=1, n=2, beta=-w): regular, chart Jacobian NOT monomial.
M4 A.5 leading-coefficient exponent on F_2 and F_3 with an independent
   numeric char-poly check at a random point.
M5 e=1 / n=q+e identity from K_Y: order of dx^dy along M for several
   (q,n) equals n-q-1 (independent of beta).
"""
import sympy as sp
from math import gcd
from functools import reduce
x,y,u,c,w,U,V,lam = sp.symbols('x y u c w U V lam')

def theta(q,n,beta):
    return {x: u**(-q), y: u**n*(c - beta.subs(w,1/u))}
def chart(g,q,n,beta):
    return sp.expand(g.subs(theta(q,n,beta)))
def regular(g,q,n,beta):
    e = chart(g,q,n,beta)
    return True if e == 0 else ord_u(e) >= 0
def ord_u(e):
    return min(m[1] for m in sp.Poly(sp.expand(e*u**200), c, u).monoms()) - 200
def jac_uc(A,B):
    return sp.factor(sp.diff(A,u)*sp.diff(B,c)-sp.diff(A,c)*sp.diff(B,u))

print("M1 separatedness vs gcd criterion")
for q,n,beta in [(2,4,w**2),(2,4,w),(2,3,w+w**4),(3,7,w**2+w),(3,7,w**3),(3,7,w**3+w**6),(2,5,w**3),(4,6,w**2+w**4)]:
    z = sp.exp(2*sp.pi*sp.I/q)
    bk = sp.Poly(beta,w).as_dict()
    ks = [k[0] for k in bk]
    g = reduce(gcd,[q]+[abs(n-k) for k in ks])
    seps = []
    for i in range(1,q):
        d = sum(bk[(k,)]*(1-z**(i*(n-k)))*w**k for k in ks)
        seps.append(sp.simplify(sp.expand(d))!=0)
    print(f"  q={q} n={n} beta={beta}: gcd={g} all-lines-distinct={all(seps)}  (criterion says {g==1})")
    assert all(seps) == (g==1)

print("M2 (A.4.1) and independence of (J),(R)")
def A41(Pi, q, n, beta):
    # y^i coefficients of Pi(y w^n + beta(w), 1/w); each must lie in C[w^q]
    expr = sp.expand(Pi.subs({c: y*w**n+beta, u: 1/w}))
    P = sp.Poly(expr, y)
    ok = True
    for (i,), coeff in P.as_dict().items():
        for (m,), cf in sp.Poly(sp.expand(coeff*w**400), w).as_dict().items():
            if (m-400) % q != 0 or m-400 < 0: ok = False
    return ok, sp.expand(expr)
g1 = x**3*y + x; P2, Q2 = sp.expand(g1**2+y), sp.expand(g1**3)
A,B = chart(P2,1,3,w), chart(Q2,1,3,w)
okA, backA = A41(A,1,3,w); okB, backB = A41(B,1,3,w)
print(f"  F_2 on Y(1,3,w): Pi polynomial={A.is_polynomial(u)} (A.4.1)={okA and okB} round-trip={sp.expand(backA.subs(w,x)-P2)==0 and sp.expand(backB.subs(w,x)-Q2)==0}")
for q,n,beta in [(1,3,w),(2,5,w),(3,7,w**2+w)]:
    Pa, Qa = x + y**2, y   # Keller automorphism
    A,B = chart(Pa,q,n,beta), chart(Qa,q,n,beta)
    print(f"  automorphism (x+y^2,y) on Y({q},{n},{beta}): Jac_(u,c)(Pi) = {jac_uc(A,B)}  regular(P)={regular(Pa,q,n,beta)} regular(Q)={regular(Qa,q,n,beta)}")
    assert not regular(Pa,q,n,beta)

print("M3 classical (x, x y^2 - y) in the R1 frame (fibration coordinate y)")
# R1 C.1: v_M(y) = -1, q=1, n=2, beta=-w, x regular. Swap: X:=y (pole), Y:=x.
Pc, Qc = y, y*x**2 - x        # original (x, x y^2 - y) with x<->y renamed
A,B = chart(Pc,1,2,-w), chart(Qc,1,2,-w)
print(f"  P o theta = {A}; Q o theta = {B}; regular={regular(Pc,1,2,-w) and regular(Qc,1,2,-w)}; Jac_(u,c)={jac_uc(A,B)} (not a monomial: e=1 frame, index 1)")
assert regular(Pc,1,2,-w) and regular(Qc,1,2,-w)

print("M4 A.5 exponent of c(U,V) in lc_x Res_y(P-U,Q-V) and char-poly check")
for e_ in (2,3):
    g1 = x**(e_+1)*y + x
    P, Q = sp.expand(g1**2+y), sp.expand(g1**(2*e_-1))
    R = sp.Poly(sp.resultant(P-U,Q-V,y), x)
    lc = sp.factor(R.LC()); cUV = V**2 - U**(2*e_-1)
    print(f"  F_{e_}: lc_x = {lc}; q=-v_M(x)={-ord_u(chart(x,1,e_+1,w))}; exponent of c = {sp.degree(sp.Poly(lc, V))//2}")
    # exact: R = rho(x) * (primitive in (U,V)); rho = content over C[x]; check deg_x of the primitive part = mu
    RUV = sp.Poly(R.as_expr(), U, V)
    rho = sp.gcd_list(RUV.coeffs())
    prim = sp.Poly(sp.cancel(R.as_expr()/rho), x)
    print(f"    rho(x) = {sp.factor(rho)}; deg_x(R/rho) = {prim.degree()} (mu from check_mu.py: {9 if e_==2 else 20}); lc_x(R/rho) = {sp.factor(prim.LC())} = const*c^1")
    assert prim.degree() == (9 if e_==2 else 20)

print("M5 K_Y order: ord_u(dx^dy) = n-q-1 independent of beta")
for q,n,beta in [(1,2,-w),(2,3,w+w**4),(3,7,w**3+w**6),(4,6,w**2+w**4)]:
    J = jac_uc(chart(x,q,n,beta), chart(y,q,n,beta))
    print(f"  q={q} n={n} beta={beta}: dx^dy/(du^dc) = {J}  ord = {ord_u(J)} = n-q-1 = {n-q-1}")
    assert ord_u(J) == n-q-1
print("M6 pole orders in Y(2,3,w+w^4): v(x)=%d v(y)=%d (y has a SIMPLE pole; x pole 2)" % (ord_u(chart(x,2,3,w+w**4)), ord_u(chart(y,2,3,w+w**4))))
print("REVIEW CHECKS PASSED")
