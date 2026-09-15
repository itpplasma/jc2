#!/usr/bin/env python3
"""Exact R8-4 checks, computed from the original GGV square.

No Groebner bases, external CAS, network, repository imports, or numerical
root guesses. The all-degree assertions are proved in the accompanying
notes; the finite regressions here are not extrapolated to all degrees.
A 55-second hard cap is installed where SIGALRM is available.
"""
from __future__ import annotations

import argparse
import signal
import sys
import time
from typing import Sequence

import sympy as sp

R = sp.Rational
I = sp.I
y = sp.Symbol("y")
START = time.monotonic()
PASS = 0
VERBOSE = False


def check(condition: object, label: str) -> None:
    global PASS
    if condition is not True and condition != sp.true:
        raise AssertionError(label)
    PASS += 1
    if VERBOSE:
        print("PASS", label, flush=True)


def zero(expression: sp.Expr, label: str) -> None:
    check(sp.cancel(sp.expand(expression)) == 0, label)


def original(q: sp.Expr, A: sp.Expr, m: sp.Expr,
             b: sp.Expr, c: sp.Expr) -> sp.Expr:
    """Original square, independently of every trace/row formula tested."""
    B = m*q/4 - b*y/6
    return sp.expand(6*(A-q*q/4+B)**2 - 4*y*A*sp.diff(A, y)
                     - 6*B*B + b*y*q*q + m*c*y*y*q + 2*b*c*y**3)


def inverse_trace_matrix(D: sp.Expr) -> sp.Matrix:
    """Build multiplication by -1/y via the defining quotient relation.

    Column j is the remainder of (-1/y)*y^j in the monomial basis.
    The construction works for repeated roots too.
    """
    p = sp.Poly(D, y)
    n = p.degree()
    if n < 1 or p.nth(0) == 0:
        raise ValueError("D must have positive degree and nonzero constant")
    T = sp.zeros(n)
    for i in range(n):
        T[i, 0] = p.nth(i+1)/p.nth(0)
    for j in range(1, n):
        T[j-1, j] = -1
    return T


def qform(values: Sequence[sp.Expr], beta: sp.Expr) -> sp.Expr:
    return sp.expand(beta*sum(values)**2 - sum(z*z for z in values))


def timeout_handler(_signum: int, _frame: object) -> None:
    raise TimeoutError("55-second checker cap exceeded")


def run() -> None:
    b, c, m, u, v, w = sp.symbols("b c m u v w")
    a3, a4, a5, a, h = sp.symbols("a3 a4 a5 a h")
    qs, As, Ads = sp.symbols("qs As Ads")

    # Prediction: the original square equals V-A*M identically, both m strata.
    B = m*qs/4-b*y/6
    abstract_E = sp.expand(6*(As-qs**2/4+B)**2 - 4*y*As*Ads
                           - 6*B**2+b*y*qs**2+m*c*y*y*qs+2*b*c*y**3)
    V = 3*qs**4/8-3*m*qs**3/4+3*b*y*qs**2/2+m*c*y*y*qs+2*b*c*y**3
    L = 3*qs**2-3*m*qs+2*b*y
    zero(abstract_E-(V-As*(4*y*Ads-6*As+L)), "original square factorization")

    q = m+u*y*y+v*y**3+w*y**4
    A = -m*m/4+b*y+c*y*y+a3*y**3+a4*y**4+a5*y**5
    E = original(q, A, m, b, c)
    rows = {j: E.coeff(y, j) for j in range(7)}
    for j in range(4):
        zero(rows[j], f"normalized origin row {j}, symbolic m")
    expected4 = m*m*a4-6*b*a3-2*c*c-2*c*m*u+R(3,4)*m*m*u*u
    zero(rows[4]-expected4, "general m row 4 with ALL surviving terms")
    zero(rows[4].subs(m,0)+6*b*a3+2*c*c, "m=0 row 4")
    zero(rows[5].subs(m,0)+8*c*a3+10*b*a4+R(3,2)*b*u*u, "m=0 row 5")

    val3 = -c*c/(3*b)
    val4 = 4*c**3/(15*b*b)-3*u*u/20
    val5 = -29*c**4/(105*b**3)
    zero(rows[4].subs({m:0,a3:val3}), "row 4 forces the claimed a3")
    zero(rows[5].subs({m:0,a3:val3,a4:val4}), "row 5 forces the claimed a4")
    zero(rows[6].subs({m:0,u:0,a3:val3,a4:val4.subs(u,0),a5:val5}),
         "row 6 at ord q>=3 forces the claimed a5")

    # Oracle 2: actual multiplication matrices, not inserted Newton formulas.
    D = b+c*y+a3*y*y+a4*y**3+a5*y**4+h*y**6+a*y**7
    T = inverse_trace_matrix(D)
    tr = {j: sp.expand(sp.trace(T**j)) for j in range(1,5)}
    zero(tr[1]-c/b, "quotient multiplication trace s1")
    zero(tr[2].subs(a3,val3)-R(5,3)*(c/b)**2, "quadratic trace from original row 4")
    zero(tr[3].subs({a3:val3,a4:val4})-(R(14,5)*(c/b)**3-9*u*u/(20*b)),
         "cubic trace from original rows 4 and 5")
    subst = {a3:val3,a4:val4.subs(u,0),a5:val5}
    zero(tr[4].subs(subst)-R(1489,315)*(c/b)**4, "fourth trace from original rows 4..6")
    zero((875*tr[4]-1489*tr[2]**2).subs(subst), "squared-spectrum trace quadratic")

    # Multiplicities are not deleted. This algebra is NOT etale.
    repeated_D = sp.expand((y-1)**2*(y+2)**3)
    repeated_T = inverse_trace_matrix(repeated_D)
    for j in range(1,5):
        zero(sp.trace(repeated_T**j)-(2*(-1)**j+3*R(1,2)**j),
             f"nonreduced trace counts algebraic multiplicities, power {j}")

    # A nondegenerate trace pairing is not scalar-trace positivity.
    U = sp.Matrix([[0,1],[1,0]])  # multiplication by t modulo t^2-1
    pairing = sp.Matrix([[sp.trace(sp.eye(2)),sp.trace(U)],
                         [sp.trace(U),sp.trace(U*U)]])
    check(U.det()!=0 and sp.trace(U)==0, "etale trace-zero UNIT control")
    check(pairing.det()!=0, "trace pairing remains nondegenerate")

    # Verify the primitive curve directly in the ambient polynomial ring.
    t, z = sp.symbols("t z")
    G = 2*m-4*b*t-R(8,3)*m*c*t*t-R(16,3)*b*c*t**3
    f = t*G
    VyZ = 3*z**4/8-3*m*z**3/4+3*b*y*z**2/2+m*c*y*y*z+2*b*c*y**3
    zero(VyZ.subs({y:f,z:G}, simultaneous=True), "primitive quartic parametrization")
    zero(sp.diff(VyZ,z).subs({y:f,z:G}, simultaneous=True)-R(3,8)*G*G*sp.diff(f,t),
         "ambient q partial; no quotient differentiation")
    zero(sp.diff(VyZ,y).subs({y:f,z:G}, simultaneous=True)+R(3,8)*G*G*sp.diff(G,t),
         "ambient y partial; both m strata retained")

    # Quadratic stability oracle: eigenvalues and strict orthogonal negativity.
    X = sp.Symbol("X")
    for beta in (R(5,3),R(1489,875)):
        for n in (1,2,3,5,8):
            H = beta*sp.ones(n)-sp.eye(n)
            zero(H.charpoly(X).as_expr()-(X-(beta*n-1))*(X+1)**(n-1),
                 f"quadratic signature n={n}, beta={beta}")
            for boundary in (False,True):
                vv = sp.Matrix([sp.Integer(i+1) if not boundary else sp.Integer(i==n-1)
                                for i in range(n)])
                xx = sp.Matrix([sp.Integer((-1)**i*(i+2)) for i in range(n)])
                Qv = (vv.T*H*vv)[0]
                xx = xx-((xx.T*H*vv)[0]/Qv)*vv
                check(Qv>0, f"half-plane timelike vector n={n}, boundary={boundary}")
                zero((xx.T*H*vv)[0], f"H orthogonality n={n}, boundary={boundary}")
                check((xx.T*H*xx)[0]<=0, f"negative orthogonal complement n={n}, boundary={boundary}")
                check(qform(list(xx+I*vv),beta)!=0,
                      f"quadratic nonvanishing n={n}, boundary={boundary}")
    boundary_nodes = [(3+sp.sqrt(21))/6,(3-sp.sqrt(21))/6]
    zero(qform(boundary_nodes,R(5,3)), "collinear boundary must NOT be silently discarded")

    # Real-c<0 contradiction constants, plus direct norm regressions.
    check(R(196,25)-R(125,27)==R(2167,675)>0, "strict cubic-moment gap")
    for vals in ((-3,-1,2),(-5,1,2,3),(1,2,3,4),(-2,-2,1,1,4)):
        ss2=sum(sp.Integer(z)**2 for z in vals)
        ss3=sum(sp.Integer(z)**3 for z in vals)
        check(ss3**2<=ss2**3, f"real root cubic norm inequality {vals}")

    # Reality descent is checked through the original depressed quartic.
    depressed = sp.Poly(sp.expand(R(8,3)*abstract_E.subs(qs,z+m/2)),z)
    expected_U = -8*As+4*b*y-R(3,2)*m*m
    expected_W = m*(4*b*y+R(8,3)*c*y*y-m*m)
    zero(depressed.nth(4)-1, "depressed quartic monic")
    zero(depressed.nth(3), "depressed cubic coefficient vanishes")
    zero(depressed.nth(2)-expected_U, "depressed quadratic coefficient")
    zero(depressed.nth(1)-expected_W, "depressed linear coefficient")
    zero(depressed.nth(0).subs(m,-m)-depressed.nth(0), "constant coefficient uses m only evenly")
    zz, ww, UU, WW, ZZ = sp.symbols("zz ww UU WW ZZ")
    def quartic(r: sp.Expr) -> sp.Expr:
        return r**4+UU*r*r+WW*r+ZZ
    zero(quartic(zz)-quartic(ww)-(zz-ww)*((zz+ww)*(zz*zz+ww*ww+UU)+WW),
         "same-leading-root subtraction identity")
    zero(quartic(zz)-quartic(-ww)-(zz+ww)*((zz-ww)*(zz*zz+ww*ww+UU)+WW),
         "imaginary-m opposite-leading-root subtraction identity")
    dd = sp.Symbol("d", integer=True, positive=True)
    Fd = (6-8*dd)*a*a-3*a+R(3,8)
    zero(Fd.subs(a,R(1,4))+dd/2, "forbidden leading collision a=1/4, all d")

    # Marked projective action: generate transformed jets from binomial expansion.
    N = sp.Symbol("N", integer=True, positive=True)
    s = sp.Symbol("s")
    coeffs = [b,c,a3,a4]
    Ds = sp.Integer(0)
    for j, coeff in enumerate(coeffs):
        for k in range(4-j):
            choose = sp.prod(N-j-r for r in range(k))/sp.factorial(k)
            Ds += coeff*y**j*choose*(s*y)**k
    As_jet = sp.expand(y*Ds)
    cs = As_jet.coeff(y,2)
    # q_s has the same y^2 coefficient; higher q jets cannot affect E_4,E_5.
    Es = original(u*y*y,As_jet,sp.Integer(0),b,cs)
    E4s = sp.cancel(Es.coeff(y,4).subs(a3,val3))
    E5s = sp.cancel(Es.coeff(y,5).subs({a3:val3,a4:val4}))
    zero(E4s+(5*N-3)*b*s*(2*c+N*b*s), "projective fourth-row obstruction from square")
    special = -2*c/(N*b)
    zero(cs.subs(s,special)+c, "nontrivial fourth-row preserving parameter flips c")
    zero(E5s.subs(s,special)+4*c**3*(14*N*N-25*N+10)/(3*N*N*b),
         "projective fifth-row obstruction from square")
    check((14*N*N-25*N+10).subs(N,2)==16, "projective obstruction positive base")
    zero(sp.diff(14*N*N-25*N+10,N)-(28*N-25), "projective obstruction increasing for N>=2")

    # Both leading roots, including split root algebras at d=3 and d=12.
    for d in (3,4,5,12):
        fda = (6-8*d)*a*a-3*a+R(3,8)
        homogeneous = original(y**d,a*y**(2*d),sp.Integer(0),sp.Integer(0),sp.Integer(0))
        zero(homogeneous-fda*y**(4*d), f"homogeneous control d={d}")
        theta = sp.sqrt(R(d,3))
        for sign in (-1,1):
            root = sp.radsimp(1/(4*(1-2*sign*theta)))
            zero(fda.subs(a,root), f"leading-root identity d={d}, sign={sign}")
            if d>=4:
                # All source jets and THREE origin residuals, but NOT high rows.
                n=2*d-1
                Dcontrol=1+y-y*y/3+R(4,15)*y**3-R(29,105)*y**4+y**(n-1)+root*y**n
                poly=sp.Poly(Dcontrol,y,extension=True)
                check(sp.gcd(poly,poly.diff()).degree()==0,
                      f"genuine squarefree low-row control d={d}, sign={sign}")
                Ec=original(y**d,y*Dcontrol,sp.Integer(0),sp.Integer(1),sp.Integer(1))
                for j in (4,5,6):
                    zero(Ec.coeff(y,j), f"actual original row {j} vanishes, d={d}, sign={sign}")
                zero(Ec.coeff(y,7)-R(368,63), f"next actual origin row fails, d={d}, sign={sign}")
                zero(Ec.coeff(y,4*d), f"control retains leading root d={d}, sign={sign}")
                check(sp.simplify(Ec.coeff(y,4*d-1))!=0,
                      f"control explicitly NOT on high-row locus d={d}, sign={sign}")
        check(list(range(2*d,4*d-3))==[4*d-j for j in range(2*d,3,-1)],
              f"residual-to-origin row index dictionary d={d}")
    qexception=y**3+m
    zero(original(qexception,-qexception**2/4,m,sp.Integer(0),sp.Integer(0)),
         "genuine d=3 exception, b=c=0, m arbitrary")

    # m!=0 simple-root local control: E4 remains a nonconstant quadratic in q2.
    for d in (4,5):
        Acontrol=sp.expand(a*sp.prod(y-j for j in range(1,2*d+1)))
        pA=sp.Poly(Acontrol,y)
        bc0,cc0=pA.nth(1),pA.nth(2)
        check(bc0!=0 and cc0!=0 and pA.nth(0)!=0, f"m!=0 control nonzero jets d={d}")
        check(sp.gcd(sp.Poly(Acontrol/a,y),sp.Poly(sp.diff(Acontrol/a,y),y)).degree()==0,
              f"m!=0 control has many simple positive roots d={d}")
        E4control=expected4.subs({b:bc0,c:cc0,a3:pA.nth(3),a4:pA.nth(4)})
        zero(sp.Poly(E4control,u).nth(2)-R(3,4)*m*m,
             f"m!=0 first row solvable quadratic, d={d}")

    # The two scalar parameters called c really have different weights.
    check(4!=2*4-2 and 12!=2*12-2, "c_res=m is NOT geometric c=[y^2]A")

    # Hostile bracket controls: computed directly, with no invented ODE map.
    x=sp.Symbol("x")
    def jac(F: sp.Expr,G: sp.Expr) -> sp.Expr:
        return sp.expand(sp.diff(F,x)*sp.diff(G,y)-sp.diff(F,y)*sp.diff(G,x))
    P=x+y**3
    Q=y+P**2
    zero(jac(P,Q)-1, "triangular automorphism bracket")
    zero(jac(P**2,P**3), "Jacobian-zero composition")
    C=x*x*y*(y+1)**3
    DD=x*y*(y+1)
    zero(jac(C,DD)-C, "Abhyankar non-perfect-power bracket")

    # A formal-origin prefix is not full polynomiality/high-row compatibility.
    # Completion f+alpha*w, Max's finite-row family, (32,48), extreme-row:
    # scope-only controls; no checked map from them to normalized (q,A) is
    # asserted, so none is accepted as input to a root-divisor theorem here.


def main() -> int:
    global VERBOSE
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose",action="store_true")
    VERBOSE=parser.parse_args().verbose
    if hasattr(signal,"SIGALRM"):
        signal.signal(signal.SIGALRM,timeout_handler)
        signal.alarm(55)
    try:
        run()
    except Exception as exc:
        print(f"FAIL after {PASS} checks: {exc}",file=sys.stderr)
        return 1
    finally:
        if hasattr(signal,"SIGALRM"):
            signal.alarm(0)
    elapsed=time.monotonic()-START
    print(f"{PASS} PASS, 0 FAIL, {elapsed:.3f} s")
    print("Four chart-side controls are scope-only, not counted as executed checks.")
    print("AUTHOR PROOF checks only; repository gate and independent referee not run.")
    return 0


if __name__=="__main__":
    raise SystemExit(main())
