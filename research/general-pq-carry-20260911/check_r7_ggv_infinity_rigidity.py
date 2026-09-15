#!/usr/bin/env python3
"""Exact oracle for R7 T-only infinity rigidity, both m strata.

Frozen predictions (before this checker is executed):
* the two independent-jet identities below vanish;
* original-square high-row fixtures recover q and m for both theta signs;
* the horizontal-square oracle agrees with the half-connection recurrence;
* T48 forces q_1=92 mod 1009 (69 mod 1013);
  T243 forces q_1=661 mod 1009 (56 mod 1013);
* the genuine b=0 family survives, but a residual-only relaxation does not;
* finite computations check identities/explicit profiles, NOT all-d emptiness.
No Groebner bases, numerical roots, or reality assumptions. 55-second cap.
"""
from __future__ import annotations

from fractions import Fraction
import signal
import time
from typing import Any

import sympy as s

Y, t = s.symbols("y t")
COUNT = 0
START = time.perf_counter()


def check(label: str, condition: Any) -> None:
    global COUNT
    if not bool(condition):
        print("FAIL", label, flush=True)
        raise AssertionError(label)
    COUNT += 1
    print("PASS", label, flush=True)


def zero(label: str, expression: Any) -> None:
    check(label, s.cancel(expression) == 0)


def timeout_handler(*_: Any) -> None:
    raise TimeoutError("55-second checker cap")


def cv(value: Any, prime: int | None = None) -> Any:
    num, den = map(int, s.fraction(value))
    if prime is None:
        return Fraction(num, den)
    return num * pow(den, -1, prime) % prime


def norm(value: Any, prime: int | None = None) -> Any:
    return value if prime is None else value % prime


def divide(value: Any, denominator: Any, prime: int | None = None) -> Any:
    if prime is None:
        return value / denominator
    return value * pow(int(denominator), -1, prime) % prime


def rational_series(expression: Any, order: int,
                    prime: int | None = None) -> list[Any]:
    """Taylor coefficients of a rational function regular at t=0.

    Exact Fraction arithmetic, or reduction at a specified good prime.
    This helper intentionally accepts rational-number coefficients only.
    """
    numerator, denominator = map(lambda p: s.Poly(p, t),
                                 s.fraction(s.cancel(expression)))
    aa = [cv(numerator.nth(i), prime) for i in range(order + 1)]
    bb = [cv(denominator.nth(i), prime) for i in range(order + 1)]
    if not bb[0]:
        raise ValueError("The Taylor denominator is not a unit")
    result: list[Any] = []
    for i in range(order + 1):
        rhs = aa[i] - sum(bb[j] * result[i-j] for j in range(1, i+1))
        result.append(divide(rhs, bb[0], prime))
    return result


def infinity_coefficients(T: Any, d: int, theta: Any,
                          prime: int | None = None) -> list[Any]:
    """Coefficients u[n] of U=y^d sum u[n] y^-n, through n=d."""
    tau = s.cancel(T.subs(Y, 1/t) / t)
    R = 1 - 2*tau
    G = s.cancel(t*s.diff(R, t)/(2*R) + d - 3*tau**2)
    g = rational_series(G, d, prime)
    if g[0] != 0 or s.cancel(theta**2 - s.Rational(d, 3)) != 0:
        raise ValueError("Incompatible infinity exponent")
    u = [cv(1, prime)]
    for n in range(1, d+1):
        u.append(divide(sum(g[j]*u[n-j] for j in range(1, n+1)),
                        n, prime))
    return u


def horizontal_square_oracle(T: Any, d: int, theta: Any,
                             prime: int | None = None) -> list[Any]:
    """Independent route: H'=6yT^2 H, then U^2=4a R H.

    It does NOT form G or use the half-connection logarithmic derivative.
    """
    tau = s.cancel(T.subs(Y, 1/t) / t)
    potential = rational_series(6*tau**2, d, prime)
    h = [cv(1, prime)]
    for n in range(1, d+1):
        h.append(divide(-sum(potential[j]*h[n-j]
                             for j in range(1, n+1)), n, prime))
    rr = rational_series((1-2*tau)/(1-2*theta), d, prime)
    square = [norm(sum(rr[j]*h[n-j] for j in range(n+1)), prime)
              for n in range(d+1)]
    u = [cv(1, prime)]
    for n in range(1, d+1):
        u.append(divide(square[n]-sum(u[j]*u[n-j] for j in range(1, n)),
                        2, prime))
    return u


def from_fraction(x: Any) -> Any:
    return s.Rational(x.numerator, x.denominator)


def candidate_q(T: Any, d: int, theta: Any) -> tuple[Any, Any, list[Any]]:
    u = infinity_coefficients(T, d, theta)
    m = -theta*from_fraction(u[d])/(1-2*theta)
    q = sum(from_fraction(u[n])*Y**(d-n) for n in range(d)) + m
    return s.expand(q), s.cancel(m), u


def original_square(q: Any, A: Any, m: Any, b: Any) -> Any:
    B0 = m*q/4-b*Y/6
    return s.Poly(s.expand(6*(A-q*q/4+B0)**2-4*Y*A*s.diff(A,Y)
                          -6*B0*B0+b*Y*q*q), Y)


def beta_candidate(T: Any, q: Any, m: Any) -> Any:
    R = 1-2*Y*T
    J = 2*Y*s.diff(T,Y)+T+2*Y*T*T
    Astar = s.cancel((q*q-2*m*q)/(4*R))
    Psi = s.diff(Astar,Y)-6*Y*T*T*Astar+s.Rational(3,2)*m*q*T
    return s.cancel(-R*R*Psi/(Y*J))


def high_row_fixture(d: int, theta: int, m: int, q1: int = 0) -> None:
    """Build high rows from ORIGINAL E, independently of T and U.

    These are intentionally NOT full solutions. They test the infinity
    theorem using a larger locus on which exactly the needed rows hold.
    """
    b = s.Integer(7)
    a = s.Rational(1, 4)/(1-2*theta)
    q = Y**d+2*Y**(d-1)+3*Y**2+q1*Y+m
    A = a*Y**(2*d)
    for j in range(2*d-1, d-1, -1):
        coefficient = original_square(q,A,m,b).nth(2*d+j)
        pivot = (12-8*d-4*j)*a-3
        if pivot == 0:
            raise AssertionError("Unexpected high-row pivot")
        A -= coefficient/pivot*Y**j
    A += -s.Rational(m*m, 4)+b*Y
    E = original_square(q,A,m,b)
    check(f"high original E rows d={d}, theta={theta}, m={m}, q1={q1}",
          all(E.nth(i) == 0 for i in range(3*d,4*d+1)))
    check(f"fixture is NOT a full solution d={d}, theta={theta}, m={m}",
          not E.is_zero)
    T = s.cancel((1-(q*q-2*m*q+4*b*Y)/(4*A))/(2*Y))
    qt, mt, u = candidate_q(T,d,theta)
    zero(f"recover q d={d}, theta={theta}, m={m}, q1={q1}", qt-q)
    zero(f"recover m d={d}, theta={theta}, m={m}", mt-m)
    check(f"independent horizontal square d={d}, theta={theta}, m={m}",
          u == horizontal_square_oracle(T,d,theta))
    check(f"retain marked linear coefficient {q1}",
          from_fraction(u[d-1]) == q1)


def main() -> None:
    if hasattr(signal, "SIGALRM"):
        signal.signal(signal.SIGALRM, timeout_handler)
        signal.alarm(55)

    # Independent-jet square syzygy: no assumed differential equation.
    y,q,qp,A,Ap,m,b,T,Tp = s.symbols("y q qp A Ap m b T Tp")
    R=1-2*y*T
    B0=m*q/4-b*y/6
    E=6*(A-q*q/4+B0)**2-4*y*A*Ap-6*B0*B0+b*y*q*q
    K=q*q-2*m*q+4*b*y-4*A*R
    F=Ap-6*y*T*T*A-b*(1+3*y*T)+s.Rational(3,2)*m*q*T
    zero("full square syzygy with independent jets",
         E+4*A*y*F-(s.Rational(3,8)*q*q+s.Rational(3,2)*A*(R-2))*K)
    J=2*y*Tp+T+2*y*T*T
    derivative_y_over_R=(R-y*(-2*T-2*y*Tp))/(R*R)
    zero("coefficient of b equals y J / R^2",
         derivative_y_over_R-6*y*T*T*y/R-(1+3*y*T)-y*J/(R*R))
    beta,psi=s.symbols("beta psi")
    zero("constant b residual sign",
         (psi+b*y*J/R**2).subs(psi,-beta*y*J/R**2)
         -(b-beta)*y*J/R**2)
    th,dd=s.symbols("theta d")
    zero("infinity obstruction coefficient", (y*J).subs({T:th/y,Tp:-th/y**2})
         -th*(2*th-1))
    zero("m recovery from the y^d coefficient",
         (2*s.Symbol("u0")+2*(1-2*th)*m/th).subs(
             m,-th*s.Symbol("u0")/(1-2*th)))

    # Independent polynomial numerator for beta: D cancels completely.
    p,pp,n,np = s.symbols("P Pprime N Nprime")
    D=p-2*y*n; Dp=pp-2*n-2*y*np
    W=q*q-2*m*q; Wp=2*(q-m)*qp
    Xi=p*((Wp*p+W*pp)*D-W*p*Dp)-6*y*n*n*W*D+6*m*q*n*D*D
    Ast=W*p/(4*D)
    Astp=((Wp*p+W*pp)*D-W*p*Dp)/(4*D*D)
    Psi=Astp-6*y*n*n*Ast/(p*p)+s.Rational(3,2)*m*q*n/p
    zero("cleared beta numerator from independent jets",4*D*D*p*Psi-Xi)
    QJ=2*y*(np*p-n*pp)+n*p+2*y*n*n
    zero("D cancels from the global beta denominator",
         -D*D/p**2*Psi/(y*QJ/p**2)+Xi/(4*y*p*QJ))

    for theta in (1,-1):
        P=(Y-1)**2*(Y+1); N=theta*Y**2; D=P-2*Y*N
        qt,mt,_=candidate_q(N/P,3,theta)
        W=qt*qt-2*mt*qt
        Xi=P*((s.diff(W,Y)*P+W*s.diff(P,Y))*D-W*P*s.diff(D,Y)) \
            -6*Y*N*N*W*D+6*mt*qt*N*D*D
        check(f"reduced numerator degree at both signs theta={theta}",
              s.Poly(s.expand(Xi),Y).degree()<=3*3+3-2)

    for d,theta in ((3,1),(3,-1),(12,2),(12,-2)):
        for mm in (0,2):
            high_row_fixture(d,theta,mm)
    high_row_fixture(3,1,2,3)

    # Original large-degree CRT profiles: exact good-prime coefficient tests.
    expected={(48,1009):92,(48,1013):69,(243,1009):661,(243,1013):56}
    for d,theta,root in ((48,4,-1),(243,9,s.Rational(1,4))):
        profile=theta*Y**2/((Y-1)**2*(Y-root))
        for prime in (1009,1013):
            check(f"good prime p={prime}, d={d}",
                  s.isprime(prime) and prime>d and (2*theta*(1-2*theta))%prime!=0)
            u=infinity_coefficients(profile,d,theta,prime)
            v=horizontal_square_oracle(profile,d,theta,prime)
            check(f"independent CRT oracle d={d}, p={prime}",u==v)
            check(f"CRT marked obstruction d={d}, p={prime}: {u[d-1]}",
                  u[d-1]==expected[d,prime] and u[d-1]!=0)
        if d==48:
            exact=infinity_coefficients(profile,d,theta)
            check("T48 obstruction is nonzero over Q",exact[d-1]!=0)
            check("T48 exact-to-modular comparison",
                  cv(from_fraction(exact[d-1]),1009)==92)

    # A genuine normalized family with b=0: all T-input assumptions hold.
    for mm in (1,2):
        q=Y**3+mm
        A=-q*q/4
        profile=Y**2/(Y**3+mm)
        qt,mt,_=candidate_q(profile,3,1)
        zero(f"genuine nonzero-m b=0 square m={mm}",original_square(q,A,mm,0).as_expr())
        zero(f"genuine family q recovered m={mm}",qt-q)
        zero(f"genuine family m recovered m={mm}",mt-mm)
        zero(f"genuine family beta is zero m={mm}",beta_candidate(profile,qt,mt))
        check(f"marked and proper hypotheses of genuine family m={mm}",
              s.limit(profile/Y**2,Y,0)==s.Rational(1,mm)
              and s.limit(Y*profile,Y,s.oo)==1)

    # Both homogeneous leading roots survive when b=0.
    for theta in (1,-1):
        q=Y**3; A=q*q/(4*(1-2*theta))
        zero(f"homogeneous original square theta={theta}",original_square(q,A,0,0).as_expr())
        qt,mt,_=candidate_q(theta/Y,3,theta)
        zero(f"homogeneous q recovered theta={theta}",qt-q)
        zero(f"homogeneous beta is zero theta={theta}",beta_candidate(theta/Y,qt,mt))

    # This control has the normalized source jets, but fails the full equation.
    q=Y**3+2
    A=-1+7*Y+Y**6
    profile=s.cancel((1-(q*q-4*q+28*Y)/(4*A))/(2*Y))
    R=1-2*Y*profile
    J=2*Y*s.diff(profile,Y)+profile+2*Y*profile**2
    beta=beta_candidate(profile,q,2)
    EE=original_square(q,A,2,7).as_expr()
    zero("beta discrepancy reproduces the ORIGINAL residual",
         EE+4*A*Y**2*J/R**2*(7-beta))
    check("local normalization is not full E=0",EE!=0 and s.cancel(beta-7)!=0)

    mm,bb=s.symbols("m b")
    zero("degree-zero arbitrary-b family survives outside d>=3",
         original_square(mm,-mm**2/4+bb*Y,mm,bb).as_expr())
    controlT=-1/(2*(Y-1)); V=Y-1
    zero("inhomogeneous rational solution exists outside marked hypotheses",
         s.diff(V,Y)-6*Y*controlT**2*V-1-3*Y*controlT)
    check("A divides q^4 does not imply the square equation",
          original_square(Y**3,Y**6,0,0).as_expr()!=0)

    # Finite tests of the valuation inequalities, not the uniform proof.
    for pole_order in range(1,5):
        for candidate_pole in range(1,4):
            check(f"potential dominates a rational pole r={pole_order}, s={candidate_pole}",
                  2*pole_order+candidate_pole>candidate_pole+1
                  and 2*pole_order+candidate_pole>pole_order)

    x,y=s.symbols("x y")
    def jac(P: Any,Q: Any) -> Any:
        return s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))
    C=x*x*y*(y+1)**3; D=x*y*(y+1)
    zero("Abhyankar control: bracket is C, no scalar transfer",jac(C,D)-C)
    P=x+y**3; Q=y+P**2
    zero("triangular automorphism control survives",jac(P,Q)-1)
    V=x+y*y
    zero("Jacobian-zero composition control survives",jac(V**2,V**3))
    elapsed=time.perf_counter()-START
    check("standalone run under 55 seconds",elapsed<55)
    if hasattr(signal,"SIGALRM"):
        signal.alarm(0)
    print(f"SUMMARY {COUNT} PASS, 0 FAIL; {elapsed:.3f} seconds",flush=True)
    print("AUTHOR PROOF only. No all-d emptiness, independent review, or repository gate claimed.")


if __name__=="__main__":
    main()
