#!/usr/bin/env python3
"""Independent native row oracles, complete compiler, and exceptional strata."""
import argparse
from collections import Counter
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
import time
import sympy as S
from edge_system import build,constant_pivots,census,document,x,y,beta,kappa
from rns_system import compile_system

ROOT=Path(__file__).resolve().parents[1]
counts=Counter()


def check(label,condition):
    if not bool(condition):
        raise AssertionError(label)
    counts[label]+=1


def zero(f):
    return S.cancel(S.expand(f))==0


def native(P,Q):
    return S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x)


def identities():
    c,d=S.symbols("c d")
    for u,r,s,a in [(1,2,3,y**2+2*y+3),(2,2,3,y**3+y+1),
                    (2,2,3,(y**2+1)**2),(3,3,4,y**2+1),
                    (3,3,5,(y+1)**3),(2,2,5,y**3+1)]:
        A,B=r*u,s*u
        p1,p2,q1,q2=y**3+2*y+1,y**2+3,c*y**4+1,d*y**3+y
        P=x**A*a**r+x**(A-1)*p1+x**(A-2)*p2
        Q=beta*x**B*a**s+x**(B-1)*q1+x**(B-2)*q2
        rows=S.Poly(S.expand(native(P,Q)),x)
        d1=r*q1-beta*s*a**(s-r)*p1
        expected=a**(r-1)*(u*a*S.diff(d1,y)-(s*u-1)*S.diff(a,y)*d1)
        check("first_row_independent_native",zero(rows.nth(A+B-2)-expected))
        R1=q1-beta*S.Rational(s,r)*a**(s-r)*p1
        R2=q2-beta*S.Rational(s,r)*a**(s-r)*p2-beta*S.Rational(s*(s-r),2*r*r)*a**(s-2*r)*p1**2
        op=lambda z,k: u*a*S.diff(z,y)-(s*u-k)*S.diff(a,y)*z
        expected=r*a**(r-1)*op(R2,2)+(r*u-1)*p1*S.diff(R1,y)-(s*u-1)*S.diff(p1,y)*R1
        check("second_row_independent_native",zero(rows.nth(A+B-3)-expected))
        T2=R2-S.Rational(s*u-1,r*u)*a**(-r)*p1*R1
        # Off-shell identity retains the first-row residual, not just its zero.
        correction=expected-r*a**(r-1)*op(T2,2)
        corrected=(S.Rational(r+s)-S.Rational(2,u))*p1/a*op(R1,1)
        check("second_row_off_shell_kernel",zero(correction-corrected))
    for u in range(1,5):
        for r,s in [(2,3),(3,4),(3,5),(2,5)]:
            t=y**2+y+1
            a=t**u
            R1=c*t**(s*u-1)
            check("first_power_kernel_retained",zero(u*a*S.diff(R1,y)-(s*u-1)*S.diff(a,y)*R1))
            check("first_kernel_correction_polynomial",zero(a**(-r)*R1-c*t**(u*(s-r)-1)))
            g=gcd(u,2)
            a=t**(u//g)
            T2=d*t**((s*u-2)//g)
            check("second_power_kernel_retained",zero(u*a*S.diff(T2,y)-(s*u-2)*S.diff(a,y)*T2))
    # Full symbolic first lower row need not saturate p1.
    u,r,s=2,2,3
    a=y**3+y+1
    p1=y+1
    q1=S.Rational(s,r)*a**(s-r)*p1
    check("first_row_unsaturated_control",S.rem(p1,a,y)!=0 and zero(u*a*S.diff(r*q1-s*a**(s-r)*p1,y)-(s*u-1)*S.diff(a,y)*(r*q1-s*a**(s-r)*p1)))
    # A repeated root passes the next row but defeats full divisibility too.
    a=(y**2+1)**2
    p1=y**2+1
    P=x**4*a**2+x**3*p1+x+y+y**2
    Q=x**6*a**3+S.Rational(3,2)*x**5*a*p1+S.Rational(3,8)*x**4+y
    J=S.Poly(S.expand(native(P,Q)),x)
    check("repeated_root_partial_rows",all(J.nth(k)==0 for k in (7,8,9)))
    check("repeated_root_exact_nondivisibility",S.rem(p1,a,y)!=0 and S.rem(p1**2,a,y)==0)
    check("partial_control_not_a_Keller_pair",not zero(J.as_expr()-1) and J.as_expr().subs({x:0,y:0})==1)
    check("partial_control_full_rectangles",S.Poly(P,x,y).degree(x)==4 and S.Poly(P,x,y).degree(y)==8 and
          S.Poly(Q,x,y).degree(x)==6 and S.Poly(Q,x,y).degree(y)==12)


def compiler_oracle(parameters):
    system=build(*parameters)
    raw=compile_system(*parameters)
    pd=S.Poly(system["P"],x,y).as_dict()
    qd=S.Poly(system["Q"],x,y).as_dict()
    substitutions={entry["variable"]:pd.get(tuple(entry["exponent"]),0) for entry in raw["U"]}
    substitutions.update({entry["variable"]:qd.get(tuple(entry["exponent"]),0) for entry in raw["V"]})
    substitutions.update({name:S.Symbol(name) for name in ("beta","kappa","beta_inv","kappa_inv")})
    expected={}
    for row in raw["equations"]:
        value=sum(term["coefficient"]*S.prod(substitutions[name] for name in term["variables"]) for term in row["terms"])
        label=f"J_{row['exponent'][0]}_{row['exponent'][1]}" if "exponent" in row else "unit_"+row["unit"]
        value=S.expand(value)
        if value!=0:
            expected[label]=value
        check("complete_native_vs_sparse_row",zero(value-system["rows"].get(label,0)))
    check("complete_row_set",set(expected)==set(system["rows"]))
    u,v,r,s=parameters
    expected_count=(r*u+1)*(r*v+1)+(s*u+1)*(s*v+1)-(r+s-1)*(u+v)-2
    check("centered_variable_count",len(system["variables"])==expected_count)
    for root,z,degree in [(system["a"],y,v),(system["b"],x,u)]:
        check("centered_monic_roots",S.Poly(root,z).LC()==1 and S.Poly(root,z).nth(degree-1)==0)
    reduced=constant_pivots(system)
    replay=dict(system["rows"])
    for step in reduced["pivots"]:
        z=step["variable"]
        check("rational_constant_pivot",step["rational_pivot"].is_Rational and step["rational_pivot"]!=0)
        check("pivot_source_reconstruction",zero(replay[step["source_row"]]-step["source_equation"]))
        check("pivot_equation_exact",zero(step["source_equation"].subs(z,step["replacement"])))
        replay={name:S.expand(expr.subs(z,step["replacement"])) for name,expr in replay.items()}
        replay={name:expr for name,expr in replay.items() if expr!=0}
    check("pivot_replay_complete",set(replay)==set(reduced["rows"]) and all(zero(replay[k]-reduced["rows"][k]) for k in replay))
    return reduced


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    parser.add_argument("--systems",type=Path)
    args=parser.parse_args()
    started=time.monotonic()
    identities()
    reports=[]
    for labels in [(1,2,2,3),(2,3,2,3),(2,4,2,3),(1,2,3,4)]:
        system=compiler_oracle(labels)
        reports.append(census(system))
        if args.systems:
            args.systems.mkdir(parents=True,exist_ok=True)
            filename="edge-"+"-".join(map(str,labels))+".json"
            (args.systems/filename).write_text(json.dumps(document(system),indent=2)+"\n")
    files=[Path(__file__),ROOT/"scripts/edge_system.py",ROOT/"scripts/rns_system.py",
           ROOT/"07-coupled-row-working-packet.md",ROOT/"08-complete-edge-and-second-row-elimination.md"]
    report={"status":"PASS","terminal_verdict":"OPEN","assertions_total":sum(counts.values()),"assertions":dict(counts),
            "python":platform.python_version(),"sympy":S.__version__,"wall_seconds":round(time.monotonic()-started,3),
            "censuses":reports,"inputs_sha256":{str(q.relative_to(ROOT)):hashlib.sha256(q.read_bytes()).hexdigest() for q in files}}
    if args.output:
        args.output.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    main()
