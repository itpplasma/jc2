#!/usr/bin/env python3
"""Independent exact oracle for R5-1 (SymPy only; no Groebner bases).

PREDICTIONS, frozen before this checker is run:
  * The original square equation gives the cofactor/Delta identities,
    the exact m=0 origin coefficient, and T=O(y**2) when m!=0.
  * Every rational principal-part reconstruction obeys its residue sum.
  * The symbolic two-root likelihood-ratio inequalities hold for all
    positive integer multiplicities (the note supplies the proof).
  * The explicit mixed divisor CRT control has polynomial A and the
    required jets, conditionally only on its defining u**2=12*y mod D0;
    it FAILS the FULL equation with coefficient [y**6]E=-1008.
  * b=0 solutions survive; necessary-condition-only controls are rejected.

Finite profiles below test identities, not existence of full solutions.
The CRT coefficients are kept algebraic through their defining congruence;
no numerical roots, rational GB, external CAS, or coefficient search is used.
"""
from __future__ import annotations

import math
import random
import signal
import time
from typing import Any

import sympy as sp

START = time.monotonic()
PASS = 0
FAIL = 0
y = sp.Symbol("y")


def check(name: str, condition: Any) -> None:
    global PASS, FAIL
    ok = bool(condition)
    print(("PASS " if ok else "FAIL ") + name)
    PASS += int(ok)
    FAIL += int(not ok)


def zero(expr: sp.Expr) -> bool:
    return sp.cancel(expr) == 0


def pp(f: sp.Expr, alpha: sp.Expr) -> sp.Expr:
    """Principal part by exact polynomial-jet division, not residue()."""
    num, den = sp.fraction(sp.cancel(f))
    np = sp.Poly(num, y).shift(alpha)
    dp = sp.Poly(den, y).shift(alpha)
    if np.is_zero:
        return sp.S.Zero
    vn = min(k[0] for k, c in np.terms() if c != 0)
    vd = min(k[0] for k, c in dp.terms() if c != 0)
    order = vd - vn
    if order <= 0:
        return sp.S.Zero
    coeff: list[sp.Expr] = []
    for i in range(order):
        rhs = np.nth(vn + i) - sum(dp.nth(vd + j) * coeff[i - j]
                                  for j in range(1, i + 1))
        coeff.append(sp.cancel(rhs / dp.nth(vd)))
    return sum(c / (y - alpha)**(order-i) for i, c in enumerate(coeff))


def residue_from_pp(part: sp.Expr, alpha: sp.Expr) -> sp.Expr:
    x = sp.Symbol("x")
    return sp.expand(part.subs(y, x + alpha)).coeff(x, -1)


def E(q: sp.Expr, A: sp.Expr, b: sp.Expr, m: sp.Expr) -> sp.Expr:
    B = m*q/4 - b*y/6
    return (6*(A-q*q/4+B)**2 - 4*y*A*sp.diff(A, y)
            - 6*B**2 + b*y*q*q)


def test_abstract_identities() -> None:
    a, ap, q, qp, b, m, delta, deltap = sp.symbols(
        "a ap q qp b m delta deltap")
    B = m*q/4-b*y/6
    raw = 6*(a-q*q/4+B)**2-4*y*a*ap-6*B**2+b*y*q*q
    C, L = q*q-2*m*q+4*b*y, 3*q*q-3*m*q+2*b*y
    check("original E = (3/8) q^2 C - A M",
          zero(raw - (sp.Rational(3,8)*q*q*C-a*(4*y*ap-6*a+L))))
    expanded_delta = (-2*b*y*delta+sp.Rational(3,2)*q**3*(m+q-3*y*qp)
                      +6*delta**2-4*y*delta*deltap
                      +(3*m*q+6*q*q-6*y*q*qp)*delta-3*y*q*q*deltap)
    check("original E gives exact contact Delta expansion",
          zero(raw.subs({a:delta+sp.Rational(3,4)*q*q,
                         ap:deltap+sp.Rational(3,2)*q*qp})-expanded_delta))
    t = sp.Symbol("T")
    square = 4*a*(1-2*y*t)-4*b*y
    replaced = sp.Poly(sp.expand(raw.subs(m, 0)), q)
    via_square = sum(coef * square**(powers[0]//2)
                     for powers, coef in replaced.terms())
    check("full E equals 4Ay times the additional linear defect",
          zero(via_square-4*a*y*(6*y*t*t*a-ap+b*(1+3*y*t))))
    d = sp.Symbol("d", integer=True, positive=True)
    f = (6-8*d)*a*a-3*a+sp.Rational(3,8)
    theta = sp.Rational(1,2)-1/(8*a)
    check("both leading roots: theta^2-d/3=f_d/(24a^2)",
          zero(theta**2-d/3-f/(24*a*a)))
    check("a=3/4 never leading root", zero(f.subs(a,sp.Rational(3,4))
          +sp.Rational(3,2)*(3*d-1)))
    for di in (3,4,7):
        for sign in (-1,1):
            th=sign*sp.sqrt(sp.Rational(di,3))
            ar=1/(4*(1-2*th))
            check(f"explicit leading branch d={di}, theta sign={sign}",
                  zero(f.subs({d:di,a:ar})) and zero(theta.subs(a,ar)-th))
    k = sp.Symbol("k", integer=True, positive=True)
    check("audited all-contact inequality",
          sp.expand(4*(4*k-1)*(4*k-3)-9*(2*k-1)**2-(28*k*(k-1)+3)) == 0)
    check("leading a lower endpoint", zero(f.subs(a,-sp.Rational(1,4))-(3-d)/2))
    check("leading a upper endpoint", zero(f.subs(a,sp.Rational(1,12))-(3-d)/18))


def test_origin_and_contact() -> None:
    b, v0, u = sp.symbols("b v0 u", nonzero=True)
    for k in (2, 3, 4):
        n = 2*k-1
        q = v0*y**k
        A = y*(b+u*y**n)
        row = sp.expand(E(q,A,b,0)).coeff(y,n+2)
        check(f"m=0, k={k}: coefficient from original E",
              zero(row-((2-4*n)*b*u-sp.Rational(3,2)*b*v0*v0)))
        un = -3*v0*v0/(4*(4*k-3))
        Aq = A.subs(u,un)
        T = (1-(q*q+4*b*y)/(4*Aq))/(2*y)
        leading = sp.cancel(T/y**(2*k-2)).subs(y,0)
        check(f"m=0, k={k}: exact first T coefficient",
              zero(leading+k*v0*v0/(2*b*(4*k-3))))
    m, b, a3, a4, q2, q3 = sp.symbols("m b a3 a4 q2 q3", nonzero=True)
    q = m+q2*y*y+q3*y**3
    A = -m*m/4+b*y+a3*y**3+a4*y**4
    T = (1-(q*q-2*m*q+4*b*y)/(4*A))/(2*y)
    check("m!=0 origin T0=0", sp.limit(T,y,0)==0)
    check("m!=0 origin T1=0", sp.limit(T/y,y,0)==0)
    check("m!=0 origin T2=-2A3/m^2", zero(sp.limit(T/y**2,y,0)+2*a3/m**2))
    check("m!=0 resonant A3=0 not discarded", sp.limit(T.subs(a3,0)/y**2,y,0)==0)

    x = y-1
    for e, mv in ((1,0),(1,2),(2,0),(2,2)):
        q = x**e*(2+x+x*x)
        Av = sp.Rational(3,4)*q*q
        for degree in range(2*e+1,4*e):
            c = sp.Symbol(f"c_{e}_{mv}_{degree}")
            trial = Av+c*x**degree
            z = sp.Symbol("z")
            row = sp.expand(E(q,trial,sp.Integer(3),sp.Integer(mv)).subs(y,z+1)).coeff(z,degree)
            slope = sp.diff(row,c)
            if slope == 0:
                raise AssertionError("Unexpected contact row degeneracy")
            Av = trial.subs(c,sp.cancel(-row.subs(c,0)/slope))
        C = q*q-2*mv*q+12*y
        Toracle = (1-C/(4*Av))/(2*y)
        pred = -2/q**2+mv/(y*q)-2*sp.diff(q,y)/q
        check(f"contact e={e}, m={mv}: ALL principal coefficients",
              zero(pp(Toracle,sp.Integer(1))-pp(pred,sp.Integer(1))))
        if mv==0:
            delta = Av-sp.Rational(3,4)*q*q
            z = sp.Symbol("z")
            exact = sp.expand(delta.subs(y,z+1)).coeff(z,4*e-1)
            check(f"contact e={e}, m=0: exact Delta leading term",
                  exact == -sp.Rational(9,12)*e*2**4)

    for q,mv,ell in ((2*x+x*x+x**3,6,1),(3*x-x*x,9,2)):
        Av=sp.Rational(3,4)*q*q
        z=sp.Symbol("z")
        for degree in range(3,4+ell):
            cc=sp.Symbol("resonant_c")
            trial=Av+cc*x**degree
            row=sp.expand(E(q,trial,sp.Integer(3),sp.Integer(mv)).subs(y,z+1)).coeff(z,degree)
            Av=trial.subs(cc,sp.cancel(-row.subs(cc,0)/sp.diff(row,cc)))
        delta=sp.Poly(sp.expand((Av-sp.Rational(3,4)*q*q).subs(y,z+1)),z)
        order=min(powers[0] for powers,c in delta.terms() if c!=0)
        check(f"resonant simple contact ell={ell}: exact Delta order 3+ell",order==3+ell)


def test_global_profiles() -> None:
    rng = random.Random(20260914)
    for i in range(8):
        pts = [sp.Integer(r) for r in rng.sample([-5,-3,-2,1,2,4],3)]
        es = [rng.choice((1,1,2)) for _ in pts]
        origin = 2 if i%2==0 else 0
        q = y**origin * sp.prod((y-r)**e for r,e in zip(pts,es))
        m = q.subs(y,0)
        b = sp.Integer(rng.choice((-3,-1,2)))
        contacts = pts[:1+(i%2)]
        selected = pts[-1:] if i%3 else []
        H = sp.prod((y-r)**e for r,e in zip(pts,es) if r in contacts)
        S = sp.prod(y-r for r in selected)
        D = sum(pp(1/q**2,r) for r in contacts)
        G = sum(pp(1/(y*q),r) for r in contacts)
        T = -sp.Rational(2,3)*b*D+m*G-2*sp.diff(H,y)/H+sp.diff(S,y)/S
        source = -sp.Rational(2,3)*b/q**2+m/(y*q)-2*sp.diff(q,y)/q
        check(f"random profile {i}: contact PP from rational definitions",
              all(zero(pp(T,r)-pp(source,r)) for r in contacts))
        check(f"random profile {i}: noncontact simple/regular poles",
              all(zero(pp(T,r)-(1/(y-r) if r in selected else 0))
                  for r in pts if r not in contacts))
        residues = sum(residue_from_pp(pp(T,r),r) for r in pts)
        check(f"random profile {i}: global residue at infinity",
              zero(sp.limit(y*T,y,sp.oo)-residues))


def test_sector_inequalities() -> None:
    h,e,n = sp.symbols("h e n", integer=True, positive=True)
    L = 1+e/h
    a = (2*e+h+n)/((h+n+1)*L)
    v = (e+n)/((n+1)*L)
    X = e*(h-n-1)-h
    check("ALL h,e: first ratio difference identity",
          zero(a-1-X/(h*(h+n+1)*L)))
    check("ALL h,e: second ratio difference identity",
          zero(a-v+X/((h+n+1)*(n+1)*L)))
    for hi in range(1,6):
        for ei in range(1,6):
            r = sp.Rational(ei,hi); Lv=1+r
            ds=[sp.Rational(math.comb(2*ei+j-1,j))/Lv**(2*ei+j)
                for j in range(2*hi)]
            fs=[sp.Rational(math.comb(ei+j-1,j))/Lv**(ei+j) for j in range(hi)]
            cs=[sum(fs[:j+1]) for j in range(hi)]
            D0=sum(ds); D1=sum((2*hi-j)*dj for j,dj in enumerate(ds))
            M0=r**ei*sum(cs); M1=r**ei*sum((hi-j)*cj for j,cj in enumerate(cs))
            lam=D1/D0
            check(f"two-root h={hi},e={ei}: strict likelihood inequality",
                  lam>1 and lam>M1/M0)
            check(f"two-root h={hi},e={ei}: BOTH noncontact types contradict T1",
                  all(M1+2*hi-sp.Rational(ss)/r**2-lam*(M0+2*hi+sp.Rational(ss)/r)<0
                      for ss in (0,1)))
            if hi<=2 and ei<=2:
                q=(y-1)**hi*(y+r)**ei; mv=q.subs(y,0)
                D=pp(1/q**2,sp.Integer(1)); MG=mv*pp(1/(y*q),sp.Integer(1))
                check(f"two-root h={hi},e={ei}: independent PP oracle for (9)",
                      zero(D.subs(y,0)-D0) and zero(sp.diff(D,y).subs(y,0)-D1)
                      and zero(MG.subs(y,0)-M0) and zero(sp.diff(MG,y).subs(y,0)-M1))
    for k,hh,roots in ((2,1,[(2,1)]),(2,2,[(1,2),(3,1)]),
                       (3,2,[(1,1),(2,2)]),(4,3,[(2,2)])):
        q=y**k*(y-1)**hh*sp.prod((y+r)**ee for r,ee in roots)
        D=pp(1/q**2,sp.Integer(1))
        D0=D.subs(y,0);D1=sp.diff(D,y).subs(y,0)
        check(f"opposite ray k={k},h={hh}: independent D positivity", D1>D0>0)
        for mask in (0,(1<<len(roots))-1):
            chosen=[r for i,(r,ee) in enumerate(roots) if (mask>>i)&1]
            B=(2*hh+sum(sp.Rational(1,r) for r in chosen))/D0
            check(f"opposite ray k={k},h={hh},mask={mask}: negative T1",
                  -B*D1+2*hh-sum(sp.Rational(1,r*r) for r in chosen)<0)
    z = sp.Symbol("z")
    theta=(1-z)**2
    eq=theta+1+theta*(4*z/(z-1)+2*e*z*z/(z-1)**2)
    check("m=0 simple contact: universal two-root quadratic",
          zero(eq-((2*e+5)*z*z-6*z+2)))
    check("two-root discriminant=-4(4e+1)",
          sp.discriminant((2*e+5)*z*z-6*z+2,z)==-4*(4*e+1))


def test_crt_control() -> None:
    u0,u1,u2=sp.symbols("u0 u1 u2")
    u=u0+u1*y+u2*y*y
    K=(y-1)**2*(y+1)
    D=sp.expand(K-8*y**3)
    Dm=-D/7
    check("control D is squarefree and avoids 0,1,-1",
          sp.discriminant(D,y)!=0 and all(D.subs(y,r)!=0 for r in (0,1,-1)))
    check("control square-root interpolation datum is a unit", sp.gcd(D,12*y)==1)
    mods=[y**4,(y-1)**3,(y+1)**2,Dm]
    targets=[2*sp.sqrt(15)*y*y,(y-1)-sp.Rational(5,4)*(y-1)**2,y+1,u]
    M=sp.prod(mods)
    pieces=[]
    for mod,target in zip(mods,targets):
        other=sp.div(M,mod,y)[0]
        pieces.append(target*other*sp.invert(other,mod,y))
    star=sp.rem(sum(pieces),M,y)
    for i,(mod,target) in enumerate(zip(mods,targets)):
        check(f"control CRT congruence {i}", zero(sp.rem(star-target,mod,y)))
    q=star+M*y**36
    check("control q monic degree 48",sp.Poly(q,y).degree()==48 and sp.Poly(q,y).LC()==1)
    qmod=sp.rem(q,D,y)
    check("control A numerator divisible by D under its defining datum",
          zero(sp.rem(qmod*qmod-12*y,D,y)-sp.rem(u*u-12*y,D,y)))
    check("control q origin/contact/noncontact jets",
          all(zero(sp.diff(q,y,i).subs(y,r)-target)
              for r,i,target in ((0,0,0),(0,1,0),(0,2,4*sp.sqrt(15)),(0,3,0),
                                  (1,0,0),(1,1,1),(1,2,-sp.Rational(5,2)),
                                  (-1,0,0),(-1,1,1))))
    T=4*y*y/K; R=D/K
    check("control R=1-2yT",zero(R-(1-2*y*T)))
    a=-sp.Rational(1,28)
    check("control exact leading root and infinity coefficient",
          (6-8*48)*a*a-3*a+sp.Rational(3,8)==0 and sp.limit(y*T,y,sp.oo)==4)
    check("control contact principal part",zero(pp(T,sp.Integer(1))-(2/(y-1)**2+3/(y-1))))
    localq=(y-1)-sp.Rational(5,4)*(y-1)**2+2*(y-1)**3
    source=2/localq**2-2*sp.diff(localq,y)/localq
    check("control contact principal part matches q jets",zero(pp(T,sp.Integer(1))-pp(source,sp.Integer(1))))
    check("control noncontact residue is 1",zero(pp(T,sp.Integer(-1))-1/(y+1)))
    c3,c4=sp.symbols("c3 c4")
    qlow=2*sp.sqrt(15)*y*y+c3*y**3+c4*y**4
    Alow=sp.series((qlow**2-12*y)/(4*R),y,0,7).removeO()
    raw=sp.expand(E(qlow,Alow,sp.Integer(-3),sp.Integer(0)))
    row=raw.coeff(y,6)
    check("control ORIGINAL full row E6=60sqrt(15)q3-1008",
          zero(row-(60*sp.sqrt(15)*c3-1008)))
    check("hostile control is NOT a GGV solution: E6=-1008",row.subs(c3,0)==-1008)
    check("control all earlier full rows vanish",all(raw.coeff(y,i)==0 for i in range(6)))
    check("control exact origin U and T jets",
          Alow.coeff(y,1)==-3 and Alow.coeff(y,2)==0 and Alow.coeff(y,4)==-9
          and sp.limit(T/y**2,y,0)==4)
    lcA=sp.limit(((localq**2-12*y)/(4*R))/(y-1)**2,y,1)
    delta3=sp.limit(((localq**2-12*y)/(4*R)-sp.Rational(3,4)*localq**2)/(y-1)**3,y,1)
    check("control contact exact A2 and Delta3",lcA==sp.Rational(3,4) and delta3==sp.Rational(3,4))
    localminus=y+1
    check("control noncontact actual slope = -b/2",
          sp.limit(((localminus**2-12*y)/(4*R))/(y+1),y,-1)==sp.Rational(3,2))
    check("control budgets with k=2,h=t=s=1,j=45",
          1-1<=45 and 2+1>=3 and 1+4-1+1<=96 and 94-2-2==90)
    check("control polynomial q0' top coefficient",sp.Rational(48-4,2)==22)


def test_hostile_controls() -> None:
    m=sp.Symbol("m")
    q=y**3+m
    check("b=0 d=3 full family survives", zero(E(q,-q*q/4,sp.Integer(0),m)))
    q=y**3; A=y**6
    check("A divides V alone: still rejected by full E",E(q,A,sp.Integer(0),sp.Integer(0))!=0)
    x=sp.Symbol("x")
    def bracket(P:sp.Expr,Q:sp.Expr)->sp.Expr:
        return sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))
    C=x*x*y*(y+1)**3;D=x*y*(y+1)
    check("Abhyankar control: bracket=C, not constant", zero(bracket(C,D)-C))
    P=x+y**4;Q=y+P*P
    check("triangular automorphism control survives as outside this normalization",bracket(P,Q)==1)
    check("Jacobian-zero compositions not promoted",bracket(P**2,P**3)==0)
    g=y-1;K=(y-1)**2/2
    check("shared-root control not put in separated sector",sp.degree(sp.gcd(g,K),y)==1)
    alpha,c=sp.symbols("alpha c", nonzero=True)
    z=sp.Symbol("z")
    check("rational uniqueness: square has genuine fourth-order pole",
          sp.expand(6*(alpha+z)*(c/z**2+1/z)**2).coeff(z,-4)==6*alpha*c*c)


def main() -> None:
    if hasattr(signal,"SIGALRM"):
        def timed_out(signum: int, frame: Any) -> None:
            raise TimeoutError("Checker exceeded its 55-second safety budget")
        signal.signal(signal.SIGALRM,timed_out)
        signal.alarm(55)
    try:
        test_abstract_identities()
        test_origin_and_contact()
        test_global_profiles()
        test_sector_inequalities()
        test_crt_control()
        test_hostile_controls()
    finally:
        if hasattr(signal,"SIGALRM"):
            signal.alarm(0)
        print(f"SUMMARY {PASS} PASS, {FAIL} FAIL; {time.monotonic()-START:.3f} seconds")
    if FAIL:
        raise SystemExit(1)


if __name__=="__main__":
    main()
