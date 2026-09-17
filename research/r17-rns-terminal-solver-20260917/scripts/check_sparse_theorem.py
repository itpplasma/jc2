#!/usr/bin/env python3
"""Independent native algebra checks for the unbounded sparse-family proof."""
import argparse
from collections import Counter
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
import time
import sympy as S

ROOT=Path(__file__).resolve().parents[1]
x,y,z,p,c=S.symbols("x y z p c")
counts=Counter()


def check(label, assertion):
    if not bool(assertion):
        raise AssertionError(label)
    counts[label]+=1


def zero(f):
    return S.cancel(S.expand(f))==0


def jac(P,Q):
    return S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x)


def potential_transport():
    f=z**3+2*z+7
    for A,B in [(1,1),(1,2),(2,1),(2,3),(3,2),(4,3)]:
        Z=x**A*y**B
        P=x+f.subs(z,Z)
        # A0 with an actual pole, but y*A0(P,z) an actual polynomial. This
        # tests that no denominator-free representation was assumed initially.
        for A0 in [z/(p-f), p**2*z+3*p+z**2, (p-f)*(p*z+2)]:
            Q=S.cancel(y*A0.subs({p:P,z:Z}, simultaneous=True))
            check("native_Q_is_polynomial", S.denom(Q).is_Number)
            lhs=B*z*(p-f)*S.diff(A0,z)+((p-f)+A*z*S.diff(f,z))*A0
            check("native_parameter_transport", zero(x*jac(P,Q)-lhs.subs({p:P,z:Z},simultaneous=True)))
        C=p**2*z+3*p+z**2
        Q=x*y*C.subs({p:P,z:Z},simultaneous=True)
        lhs=B*z*(p-f)*S.diff(C,z)+((p-f)+(A-B)*z*S.diff(f,z))*C
        check("native_highest_p_operator", zero(jac(P,Q)-lhs.subs({p:P,z:Z},simultaneous=True)))
        check("native_xy_contradiction", jac(P,Q).subs({x:0,y:0})==0)
        # Projection selects y-exponent 1 mod B; differentiation shifts it by -1.
        Q=sum((i+2*j+1)*x**i*y**j for i in range(3) for j in range(2*B+2))
        Q1=S.Add(*(coeff*x**i*y**j for (i,j),coeff in S.Poly(Q,x,y).terms() if j%B==1%B))
        J=jac(P,Q)
        projected=S.Add(*(coeff*x**i*y**j for (i,j),coeff in S.Poly(S.expand(J),x,y).terms() if j%B==0))
        check("character_projection_native", zero(jac(P,Q1)-projected))
        if B==1:
            normalized=Q-Q.subs(y,0).subs(x,P-f.subs(z,0))
            check("B1_target_normalization", normalized.subs(y,0)==0 and zero(jac(P,normalized)-J))
    A,B,k=S.symbols("A B k",positive=True,integer=True)
    check("all_pole_orders_nonzero", (B*k+A).is_positive is True)
    j=S.Symbol("j",nonnegative=True,integer=True)
    check("highest_p_kernel_zero", (B*j+1).is_positive is True)
    check("constant_f_control", jac(x+7,y)==1)
    check("A0_automorphism_control", jac(x+(y**3+2*y+7),y)==1)


def torus_and_degenerate_cases():
    branches=Counter()
    for a in range(2,6):
        for b in range(2,7):
            for i in range(a+1):
                for j in range(1,b+1):
                    if (i,j)==(a,b):
                        continue
                    D=b*i-a*j
                    delta=(a-1)*j-b*(i-1)
                    P=x+x**a*y**b+c*x**i*y**j
                    X=x**(a-1)*y**b
                    Y=x**(i-1)*y**j
                    check("native_torus_gradient_x", zero(S.diff(P,x)-(1+a*X+c*i*Y)))
                    check("native_torus_gradient_y", zero(y*S.diff(P,y)-x*(b*X+c*j*Y)))
                    if D and delta:
                        XX,YY=S.Rational(j,D),-S.Rational(b,D)/c
                        check("critical_constants_x", zero(1+a*XX+c*i*YY))
                        check("critical_constants_y", zero(b*XX+c*j*YY))
                        check("torus_lift_determinant", S.Matrix([[a-1,b],[i-1,j]]).det()==delta)
                        branches["torus_critical"]+=1
                    elif not D:
                        g=gcd(a,b)
                        t=i//(a//g)
                        check("resonant_potential_stratum", i==t*(a//g) and j==t*(b//g) and 1<=t<g)
                        R=x**(a//g)*y**(b//g)
                        check("resonant_native_reconstruction", zero(P-(x+R**g+c*R**t)))
                        branches["resonant_potential"]+=1
                    else:
                        g=gcd(a-1,b)
                        AA,BB=(a-1)//g,b//g
                        t=(i-1)//AA
                        check("signed_homogeneous_stratum", i==1+AA*t and j==BB*t and 1<=t<g)
                        R=x**AA*y**BB
                        check("signed_native_reconstruction", zero(P-x*(1+R**g+c*R**t)))
                        branches["signed_homogeneous"]+=1
            for i in range(2,a+1):
                P=x+x**a*y**b+c*x**i
                check("y0_critical_stratum", S.diff(P,y).subs(y,0)==0 and zero(S.diff(P,x).subs(y,0)-(1+c*i*x**(i-1))))
    return dict(branches)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    started=time.monotonic()
    potential_transport()
    branches=torus_and_degenerate_cases()
    paths=[Path(__file__),ROOT/"02-unbounded-sparse-component-theorem.md"]
    report={"status":"PASS","terminal_verdict":"OPEN","scope":"Exact calibrations of an author-proof unbounded sparse-family theorem; no full RNS exclusion",
            "python":platform.python_version(),"sympy":S.__version__,"wall_seconds":round(time.monotonic()-started,3),
            "assertions_total":sum(counts.values()),"assertions":dict(counts),"sparse_strata":branches,
            "inputs_sha256":{str(q.relative_to(ROOT)):hashlib.sha256(q.read_bytes()).hexdigest() for q in paths}}
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    main()
