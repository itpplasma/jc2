#!/usr/bin/env python3
"""Exact native checks for notes 09--10. Finite checks calibrate symbolic proofs only."""
from collections import Counter
import argparse
import json
import platform
import time
from pathlib import Path
import sympy as S

x,y=S.symbols("x y")
counts=Counter()


def check(label,condition):
    if not bool(condition):
        raise AssertionError(label)
    counts[label]+=1


def zero(expr):
    return S.cancel(S.expand(expr))==0


def native(P,Q):
    return S.expand(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x))


def third_row_tuple(u,r,s):
    beta=S.Rational(7,5)
    a=y**3+2*y+2
    p1=y**2+3*y+1
    p2=y**3-y+2
    p3=y**2+5
    q1=2*y**3+y+1
    q2=y**4+3*y**2+2
    q3=y**3-2*y+4
    A,B=r*u,s*u
    P=x**A*a**r+x**(A-1)*p1+x**(A-2)*p2+x**(A-3)*p3
    Q=beta*x**B*a**s+x**(B-1)*q1+x**(B-2)*q2+x**(B-3)*q3
    J=S.Poly(native(P,Q),x)

    R1=q1-beta*S.Rational(s,r)*a**(s-r)*p1
    R2=(q2-beta*S.Rational(s,r)*a**(s-r)*p2
        -beta*S.Rational(s*(s-r),2*r*r)*a**(s-2*r)*p1**2)
    R3=(q3-beta*S.Rational(s,r)*a**(s-r)*p3
        -beta*S.Rational(s*(s-r),r*r)*a**(s-2*r)*p1*p2
        -beta*S.Rational(s*(s-r)*(s-2*r),6*r**3)*a**(s-3*r)*p1**3)

    delta1=p1/(r*a**r)
    delta2=p2/(r*a**r)-S.Rational(r-1,2*r*r)*p1**2/a**(2*r)
    lam1=S.Rational(s*u-1,u)
    lam2=S.Rational(s*u-2,u)
    T1=R1
    T2=R2-lam1*delta1*R1
    T3=R3-lam2*delta1*T2-(lam1*delta2+lam1*(lam1-1)/2*delta1**2)*R1
    L=lambda T,j: u*a*S.diff(T,y)-(s*u-j)*S.diff(a,y)*T
    L1,L2,L3=L(T1,1),L(T2,2),L(T3,3)

    row2=r*a**(r-1)*(L2+(S.Rational(r+s)-S.Rational(2,u))*delta1*L1)
    row3=r*a**(r-1)*(
        L3+(S.Rational(r+s)-S.Rational(3,u))*delta1*L2
        +((S.Rational(r+s)-S.Rational(3,u))*delta2
          +S.Rational(1,2)*(S.Rational(r+s)-S.Rational(3,u))
           *(S.Rational(r+s)-1-S.Rational(1,u))*delta1**2)*L1)
    check("second_row_correct_offshell",zero(J.nth(A+B-3)-row2))
    check("third_row_native",zero(J.nth(A+B-4)-row3))

    actual_correction=J.nth(A+B-3)-r*a**(r-1)*L2
    corrected=(S.Rational(r+s)-S.Rational(2,u))*p1/a*L1
    stale=(2*r*u-2)*p1/a*L1
    check("second_row_corrected_coefficient",zero(actual_correction-corrected))
    check("second_row_stale_coefficient_falsified",not zero(actual_correction-stale))


def hostile_repeated_root():
    u,r,s=2,2,3
    a=(y**2+1)**2
    p1=y**2+1
    p2=S.Integer(0)
    q1=S.Rational(3,2)*a*p1
    q2=S.Rational(3,8)
    R1=S.cancel(q1-S.Rational(3,2)*a*p1)
    R2=S.cancel(q2-S.Rational(3,2)*a*p2-S.Rational(3,8)*a**-1*p1**2)
    T2=S.cancel(R2-S.Rational(5,4)*a**-2*p1*R1)
    R3=S.cancel(-S.Rational(3,4)*a**-1*p1*p2+S.Rational(1,16)*a**-3*p1**3)
    T3=S.cancel(R3-a**-2*p1*T2
                -(S.Rational(5,4)*a**-2*p2+S.Rational(5,32)*a**-4*p1**2)*R1)
    check("hostile_R1_zero",R1==0)
    check("hostile_T2_zero",T2==0)
    check("hostile_T3_exact_pole",zero(T3-1/(16*(y**2+1)**3)))


def global_repeated_family():
    # Requested nonmonomial global roots a=(y^2+1)^m, u=1,2,3, m=2,...,8.
    # Choose the smallest p1 valuation allowed by row 2 and force R1=T2=0.
    # The fourth highest native row then fails exactly by the T3 pole.
    f=y**2+1
    for u in (1,2,3):
        for m in range(2,9):
            n=(m+1)//2
            a=f**m
            p1=f**n
            q1=S.Rational(3,2)*a*p1
            q2=S.cancel(S.Rational(3,8)*a**-1*p1**2)
            check("global_repeated_q2_polynomial",S.Poly(q2,y).is_univariate)
            A,B=2*u,3*u
            P=x**A*a**2+x**(A-1)*p1
            Q=x**B*a**3+x**(B-1)*q1+x**(B-2)*q2
            J=S.Poly(native(P,Q),x)
            check("global_repeated_first_three_native_rows",
                  all(zero(J.nth(k)) for k in (A+B-1,A+B-2,A+B-3)))
            check("global_repeated_fourth_row_obstruction",not zero(J.nth(A+B-4)))
            T3=S.cancel(S.Rational(1,16)*a**-3*p1**3)
            check("global_repeated_T3_has_pole",S.degree(S.denom(T3),y)>0)


def valuation_checks():
    # Exhaustive integer calibrations of the strict inequalities used in note 09.
    # The proof itself is symbolic and unbounded.
    for u in range(1,8):
        for m in range(1,10):
            for n in range((m+1)//2,m):
                check("p1p2_above_cubic",3*(n-m)<n-m)
                check("T2_channel_above_cubic",4*m-S.Rational(2*m,u)-2*n>0)
                check("R1_channel_above_cubic",2*m-S.Rational(m,u)-n>0)


def endpoint_controls():
    # For a=y^m, m!=u, note 10 gives an exact rational endpoint solution.
    # At m=u the same monomial ansatz is resonant and the forcing is nonzero.
    kappa=S.Rational(11,7)
    for u in range(1,6):
        for r in range(2,6):
            N=u*(r+3)-1
            for m in range(1,7):
                a=y**m
                if m==u:
                    T=y**(1-r*m)
                    lhs=u*a*S.diff(T,y)+(r*u-1)*S.diff(a,y)*T
                    check("endpoint_resonance_zero_lhs",zero(lhs))
                    continue
                T=kappa/S.Rational(r*(u-m))*y**(1-r*m)
                lhs=u*a*S.diff(T,y)+(r*u-1)*S.diff(a,y)*T
                rhs=kappa/(r*a**(r-1))
                check("endpoint_monomial_control",zero(lhs-rhs))
                check("endpoint_index_positive",N>3*u)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    started=time.monotonic()
    for params in [(2,2,3),(3,3,4),(2,3,5),(3,2,5),(1,3,4)]:
        third_row_tuple(*params)
    hostile_repeated_root()
    global_repeated_family()
    valuation_checks()
    endpoint_controls()
    report={
        "status":"PASS",
        "terminal_verdict":"OPEN",
        "scope":"native third-row identities, repeated-root valuation/global-root calibration, and endpoint controls; symbolic all-j proof is in notes 09-10",
        "python":platform.python_version(),
        "sympy":S.__version__,
        "assertions_total":sum(counts.values()),
        "assertions":dict(counts),
        "wall_seconds":round(time.monotonic()-started,3),
    }
    if args.output:
        args.output.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    main()
