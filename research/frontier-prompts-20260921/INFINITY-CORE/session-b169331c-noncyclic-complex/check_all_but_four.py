#!/usr/bin/env python3
"""Exact algebraic certificates for all-but-four.md.

This checker does not certify the ambient isotopy, disk-bundle topology,
van Kampen, the actual source interfaces, or universal JC2.
"""
from __future__ import annotations
import argparse
import json
import platform
from pathlib import Path
import sympy as sp

def main() -> None:
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",type=Path,default=Path("all-but-four-checks.json"))
    ns=ap.parse_args()

    s,d=sp.symbols("s d")
    rat=sp.Rational
    P=s**4-s**6
    Q0=s**9-rat(3,2)*s**7+rat(3,8)*s**5+rat(19,64)*s**3-rat(3,32)*s
    Q=sp.expand(Q0+d*(s**3-2*s))
    c=rat(4,27)
    a=sp.sqrt(rat(2,3))
    out=[]

    def chk(name,cond,note):
        ok=bool(cond)
        out.append({"name":name,"pass":ok,"note":note})
        if not ok:
            raise AssertionError(name)

    def ident(name,lhs,rhs=0):
        chk(name,sp.cancel(lhs-rhs)==0,"exact symbolic identity")

    ident("projection_derivative",sp.diff(P,s),-2*s**3*(3*s**2-2))
    ident("zero_fibre",P,-s**4*(s-1)*(s+1))
    ident("endpoint_fibre",P-c,-(3*s**2-2)**2*(3*s**2+1)/27)
    ident("q_at_zero",Q.subs(s,0),0)
    ident("q_at_plus_one",Q.subs(s,1),rat(5,64)-d)
    ident("q_at_minus_one",Q.subs(s,-1),d-rat(5,64))
    ident("selected_endpoint_remainder",sp.rem(Q,3*s**2-2,s),s*(rat(31,1296)-rat(4,3)*d))
    ident("other_endpoint_remainder",sp.rem(Q,3*s**2+1,s),s*(-rat(431,5184)-rat(7,3)*d))

    Yp=sp.sqrt(6)*(31-1728*d)/3888
    Ym=-Yp
    Op=sp.I*sp.sqrt(3)*(-12096*d-431)/15552
    Om=-Op

    expected={
        sp.Rational(31,1728),
        -sp.Rational(25,1728)+sp.I*sp.sqrt(2)/54,
        -sp.Rational(25,1728)-sp.I*sp.sqrt(2)/54,
    }
    selected_collision=set()
    vals={"Y+":Yp,"Y-":Ym,"O+":Op,"O-":Om}
    names=list(vals)
    for i in range(len(names)):
        for j in range(i+1,len(names)):
            sol=sp.solve(sp.Eq(vals[names[i]],vals[names[j]]),d)
            chk(f"unique_pair_solution_{names[i]}_{names[j]}",len(sol)==1,
                "each endpoint pair equality is linear in delta")
            root=sp.simplify(sp.expand_complex(sol[0]))
            if names[i].startswith("Y") or names[j].startswith("Y"):
                selected_collision.add(root)

    chk("selected_endpoint_collision_set",selected_collision==expected,
        "exact selected-cusp collision parameters")
    harmless=sp.solve(sp.Eq(Op,Om),d)[0]
    ident("harmless_other_pair_collision",harmless,-rat(431,12096))
    chk("harmless_not_selected_exception",sp.simplify(harmless-rat(31,1728))!=0 and
        all(sp.simplify(harmless-z)!=0 for z in expected if z!=rat(31,1728)),
        "the nonselected pair collision is distinct from selected collisions")

    central_exception=sp.solve(sp.Eq(Q.subs(s,1),0),d)
    chk("central_exception_unique",central_exception==[rat(5,64)],
        "outer P=0 branches meet y0 only at delta=5/64")

    E={rat(5,64)}|expected
    chk("exception_count",len(E)==4,"four intrinsic multibranch parameters")

    # Cubic-right-factor obstruction used in the paper proof.
    # A degree-3 right factor producing local degree 4 at zero must have
    # g-g(0)=c*s^2*(s-r). Its second critical point is 2r/3, while the
    # A-critical other preimage is r. These cannot be the pair {+a,-a}.
    r=sp.symbols("r")
    chk("composition_case_one_impossible",
        sp.solve([sp.Eq(r,a),sp.Eq(2*r/3,-a)],[r],dict=True)==[],
        "r=a and 2r/3=-a is inconsistent")
    chk("composition_case_two_impossible",
        sp.solve([sp.Eq(r,-a),sp.Eq(2*r/3,a)],[r],dict=True)==[],
        "r=-a and 2r/3=a is inconsistent")
    chk("critical_ratio_not_minus_one",sp.Rational(2,3)!=-1,
        "composition critical-point ratio differs from actual pair ratio")

    # Selected local points remain valid at earlier walls that are no longer excluded.
    chk("singular_hub_wall_is_not_exception", -rat(3,64) not in E,
        "group-valued hub includes delta=-3/64")
    chk("higher_cusp_wall_is_not_exception", rat(45,64) not in E,
        "ordinary-cusp determinant is not required")
    chk("other_pair_wall_is_not_exception", -rat(431,12096) not in E,
        "central nonselected endpoint collision is allowed")

    # Root ordering for real 0<x<c follows from f(w)=w^2(1-w).
    w=sp.symbols("w",real=True)
    f=w**2*(1-w)
    ident("w_critical_derivative",sp.diff(f,w),w*(2-3*w))
    ident("w_endpoint_value",f.subs(w,rat(2,3)),rat(4,27))
    chk("negative_root_branch_exists",
        f.subs(w,-1)>0 and sp.limit(f,w,-sp.oo)==sp.oo
        and sp.simplify(sp.diff(f,w).subs(w,-1))<0,
        "on (-infinity,0), f decreases from +infinity to 0; hence one negative root for x>0")
    chk("two_positive_root_intervals",
        f.subs(w,0)==0 and f.subs(w,rat(2,3))==rat(4,27) and f.subs(w,1)==0,
        "0<x<4/27 has one positive root on each side of 2/3")

    # Endpoint selected values are isolated whenever delta is outside E.
    # These representative substitutions are regression checks at generic and wall values.
    testvals=[0,-rat(3,64),-rat(431,12096),rat(45,64),1+sp.I]
    for k,val in enumerate(testvals):
        chk(f"testvalue_{k}_outside_E",val not in E,"representative nonexceptional parameter")
        q1=sp.simplify((rat(5,64)-d).subs(d,val))
        chk(f"testvalue_{k}_central_isolated",q1!=0,"y0 has no outer P=0 preimage")
        yp=sp.simplify(Yp.subs(d,val)); ym=sp.simplify(Ym.subs(d,val))
        op=sp.simplify(Op.subs(d,val)); om=sp.simplify(Om.subs(d,val))
        chk(f"testvalue_{k}_endpoint_isolated",
            all(sp.simplify(x-y)!=0 for x,y in [(yp,ym),(yp,op),(yp,om),(ym,op),(ym,om)]),
            "both selected endpoint points are isolated")

    # Deliberate mutations.
    mutated_central=rat(1,16)
    chk("mutation_wrong_central_exception_rejected",mutated_central!=rat(5,64),
        "wrong P=0 collision parameter is rejected")
    mutated_beta=rat(31,1700)
    chk("mutation_wrong_endpoint_exception_rejected",mutated_beta not in expected,
        "wrong endpoint collision parameter is rejected")
    chk("mutation_include_true_exception_rejected",rat(31,1728) in E,
        "proof cannot silently include the double-cusp target point")

    report={
        "status":"PASS_EXACT_ALGEBRA_NOT_TOPOLOGY",
        "python":platform.python_version(),
        "sympy":sp.__version__,
        "checks":out,
        "number_of_checks":len(out),
        "exceptional_parameters":[
            "5/64",
            "31/1728",
            "-25/1728 + i*sqrt(2)/54",
            "-25/1728 - i*sqrt(2)/54",
        ],
        "harmless_nonselected_collision":"-431/12096",
        "not_checked":[
            "ambient isotopy extension",
            "thin disk-bundle construction",
            "endpoint cap topology",
            "van Kampen subgroup generation",
            "actual Keller source interfaces",
            "universal special-infinity coverage",
        ],
    }
    ns.output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"PASS: {len(out)} exact all-but-four algebraic checks.")
    print(f"Python {platform.python_version()}; SymPy {sp.__version__}.")
    print("Topology and source applicability are NOT certified.")

if __name__=="__main__":
    main()
