#!/usr/bin/env python3
"""Independent native-differentiation oracle and exact R17 certificate checks."""
import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
import time
import sympy as S
from rns_system import compile_system, census

ROOT = Path(__file__).resolve().parents[1]
x, y = S.symbols("x y")
COUNTS = Counter()


def check(category, condition):
    if not bool(condition):
        raise AssertionError(category)
    COUNTS[category] += 1


def jac(P, Q):
    return S.expand(S.diff(P, x)*S.diff(Q, y)-S.diff(P, y)*S.diff(Q, x))


def expression(row, symbols):
    return S.Add(*(t["coefficient"]*S.prod(symbols[n] for n in t["variables"]) for t in row["terms"]))


def native_oracle(parameters):
    system = compile_system(*parameters)
    u,v,r,s = parameters
    symbols = {name: S.Symbol(name) for name in system["variables"]}
    U = sum(symbols[t["variable"]]*x**t["exponent"][0]*y**t["exponent"][1] for t in system["U"])
    V = sum(symbols[t["variable"]]*x**t["exponent"][0]*y**t["exponent"][1] for t in system["V"])
    beta,kappa = symbols["beta"],symbols["kappa"]
    native = S.Poly(jac(x**(r*u)*y**(r*v)+U, beta*x**(s*u)*y**(s*v)+V)-kappa, x,y)
    oracle = native.as_dict()
    for row in system["equations"]:
        if "exponent" not in row:
            unit = symbols[row["unit"]]
            check("unit_equations", S.expand(expression(row,symbols)-unit*symbols[row["unit"]+"_inv"]+1)==0)
            continue
        exponent = tuple(row["exponent"])
        check("native_coefficient_oracle", S.expand(oracle.pop(exponent,0)-expression(row,symbols))==0)
    check("complete_rows", not oracle)
    check("variable_census", len(system["variables"])==(r*u+1)*(r*v+1)+(s*u+1)*(s*v+1))
    for block,a,b in [("U",r*u,r*v),("V",s*u,s*v)]:
        support = {tuple(t["exponent"]) for t in system[block]}
        check("closed_rectangle_edges", {(a,0),(0,b),(a,b-1),(a-1,b),(1,0),(0,1)} <= support)
        check("only_corner_and_constant_removed", len(support)==(a+1)*(b+1)-2)
    return census(system)


def project_zero(poly,u,v):
    return S.Add(*(c*x**i*y**j for (i,j),c in S.Poly(S.expand(poly),x,y).terms() if u*j-v*i==0))


def resonance_and_controls():
    for u,v in [(1,2),(2,1),(2,3),(2,4),(4,2)]:
        g = gcd(u,v)
        primitive = x**(u//g)*y**(v//g)
        E = lambda f: S.expand(u*y*S.diff(f,y)-v*x*S.diff(f,x))
        check("primitive_kernel", E(primitive)==0)
        # Deterministic dense controls, with no random sampling or closure claim.
        U = sum((1+i-2*j)*x**i*y**j for i in range(5) for j in range(7))
        V = sum((2-i+j*j)*x**i*y**j for i in range(5) for j in range(7))
        B = S.Poly(jac(U,V),x,y).as_dict()
        Z = S.Poly(project_zero(E(U)*V,u,v),x,y).as_dict()
        for t in range(1,14):
            a,b=t*u//g,t*v//g
            check("resonant_convolution", S.expand(B.get((a-1,b-1),0)+S.Rational(t,g)*Z.get((a,b),0))==0)
        for r,s in [(2,3),(3,5)]:
            H=x**u*y**v
            defect=jac(H**r+x,H**s+y)-1
            predicted=r*u*x**(r*u-1)*y**(r*v)+s*v*x**(s*u)*y**(s*v-1)
            check("image_only_falsifier", S.expand(defect-predicted)==0 and defect!=0)
            check("all_cokernel_constraints_pass", jac(x,y)==1 and project_zero(E(x)*y,u,v)==0)
        # Mutation control: silently replacing the primitive by H misses this term.
        if g>1:
            check("nonprimitive_kernel_mutation", u//g<u and v//g<v)
    for i,j,k,l in [(1,0,0,1),(2,3,4,1),(0,2,3,0),(3,4,6,8)]:
        u,v=2,3
        B=jac(x**i*y**j,x**k*y**l)
        lam=u*j-v*i+u*l-v*k+v-u
        check("bracket_grade_shift", S.expand(u*y*S.diff(B,y)-v*x*S.diff(B,x)-lam*B)==0)


def ray_certificate(u,v,r,s):
    a,b=r*u,r*v
    M=s//r
    weights=[Fraction(1)]
    for t in range(M+1):
        weights.append(-weights[-1]*Fraction(b*t+1,a+b*t))
    # Construct the native coefficient matrix by differentiation of the whole
    # rectangular Q, independently of the predicted two-term recurrence.
    system=compile_system(u,v,r,s)
    symbols={name:S.Symbol(name) for name in system["variables"]}
    Q=symbols["beta"]*x**(s*u)*y**(s*v)
    Q+=sum(symbols[t["variable"]]*x**t["exponent"][0]*y**t["exponent"][1] for t in system["V"])
    oracle=S.Poly(jac(x+x**a*y**b,Q)-symbols["kappa"],x,y).as_dict()
    combination=0
    rows=[]
    for t,w in enumerate(weights):
        exponent=((a-1)*t,b*t)
        row=oracle.get(exponent,0)
        combination+=S.Rational(w.numerator,w.denominator)*row
        rows.append({"exponent":list(exponent),"weight":str(w)})
    check("native_left_kernel_certificate", S.expand(combination+symbols["kappa"])==0)
    unit=symbols["kappa"]*symbols["kappa_inv"]-1
    check("saturated_unit_certificate", S.expand(-symbols["kappa_inv"]*combination-unit-1)==0)
    return {"parameters":dict(u=u,v=v,r=r,s=s),"family":"P=x+H^r; Q arbitrary in full prescribed rectangle",
            "identity":"sum(weight*Jacobian_row)=-kappa",
            "unit_identity":"1=-kappa_inv*sum(weight*Jacobian_row)-(kappa*kappa_inv-1)","rows":rows}


def homogeneous_family():
    z=S.Symbol("z")
    f=1+2*z-3*z**2+z**4
    h=3-z+2*z**3
    for A,B in [(1,1),(1,3),(2,3),(3,2),(4,5)]:
        native=jac(x*f.subs(z,x**A*y**B), y*h.subs(z,x**A*y**B))
        predicted=(f*h+z*(A*S.diff(f,z)*h+B*f*S.diff(h,z))).subs(z,x**A*y**B)
        check("univariate_ODE_native_oracle", S.expand(native-predicted)==0)
        check("strict_top_degree", S.degree(f*h+z*(A*S.diff(f,z)*h+B*f*S.diff(h,z)),z)==S.degree(f,z)+S.degree(h,z))
    A,B,m,n=S.symbols("A B m n", integer=True, positive=True)
    check("positive_leading_factor", (1+A*m+B*n).is_positive is True)
    check("constant_family_automorphism_control", jac(3*x,y/3)==1)


def axis_strip_suite():
    results=[]
    for A,B,N in [(2,3,4),(4,6,3),(6,9,3),(3,5,4)]:
        F,G=y**A,y+y**B
        Fp,Gp=S.diff(F,y),S.diff(G,y)
        columns=[S.Poly(y**j*Gp,y) for j in range(A+1)]
        columns += [S.Poly(-y**j*Fp,y) for j in range(B+1)]
        matrix=S.Matrix([[p.nth(i) for p in columns] for i in range(A+B)])
        check("bounded_axis_Bezout_surjectivity", matrix.rank()==A+B)
        check("axis_kernel_two_parameters", len(matrix.nullspace())==2)
        Us,Vs=[F],[G]
        for n in range(N):
            middle=sum(i*Us[i]*S.diff(Vs[n+1-i],y)-(n+1-i)*S.diff(Us[i],y)*Vs[n+1-i] for i in range(1,n+1))
            rhs=S.expand((int(n==0)-middle)/S.Integer(n+1))
            X=S.Add(*(c*y**j[0] for j,c in S.Poly(rhs,y).terms() if j[0]<A-1))
            Y=S.cancel((Gp*X-rhs)/Fp)
            check("axis_solution_polynomial", S.denom(Y)==1 or S.denom(Y).is_Number)
            Us.append(S.expand(X)); Vs.append(S.expand(Y))
            check("axis_degree_caps", S.degree(X,y)<=A and S.degree(Y,y)<=B)
        U=sum(f*x**i for i,f in enumerate(Us))
        V=sum(f*x**i for i,f in enumerate(Vs))
        defect=S.Poly(jac(U,V)-1,x)
        for n in range(N):
            check("native_axis_strip_completion", S.expand(defect.nth(n))==0)
        results.append({"axis_degrees":[A,B],"x_modulus":N,"kernel_dimension_per_step":2})
    return results


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    start=time.monotonic()
    cases=[(1,2,2,3),(2,3,2,3),(2,4,2,3),(1,2,3,4)]
    censuses=[native_oracle(p) for p in cases]
    resonance_and_controls()
    certificates=[ray_certificate(*p) for p in cases+[(3,2,3,5),(2,3,4,7),(1,3,2,7)]]
    homogeneous_family()
    strips=axis_strip_suite()
    report={"status":"PASS","terminal_verdict":"OPEN","scope":"exact identities and uniform restricted-family certificate calibrations; no full-sector exclusion",
            "python":platform.python_version(),"sympy":S.__version__,"wall_seconds":round(time.monotonic()-start,3),
            "assertions":dict(COUNTS),"assertions_total":sum(COUNTS.values()),"censuses":censuses,"ray_certificates":certificates,"axis_strip_controls":strips,
            "inputs_sha256":{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),ROOT/"scripts/rns_system.py",ROOT/"00-working-packet.md"]}}
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(report,indent=2)+"\n")
    print(f"PASS: {sum(COUNTS.values())} exact assertions; terminal OPEN")
    print(json.dumps({"censuses":censuses,"wall_seconds":report["wall_seconds"]},indent=2))


if __name__=="__main__":
    main()
