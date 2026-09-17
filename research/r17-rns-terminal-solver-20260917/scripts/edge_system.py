#!/usr/bin/env python3
"""Complete centered RNS edge substitution and reversible constant pivots."""
import argparse
from collections import Counter
import hashlib
import json
from math import gcd
from pathlib import Path
import sympy as S

x, y = S.symbols("x y")
beta, kappa, beta_inv, kappa_inv = S.symbols("beta kappa beta_inv kappa_inv")


def build(u, v, r, s, centered=True):
    if min(u,v) < 1 or u == v or not 1 < r < s or gcd(r,s) != 1:
        raise ValueError("invalid RNS labels")
    ar = [S.Symbol(f"a_{j}") for j in range(v) if not centered or j != v-1]
    br = [S.Symbol(f"b_{i}") for i in range(u) if not centered or i != u-1]
    a = y**v + sum(z*y**int(str(z).split("_")[1]) for z in ar)
    b = x**u + sum(z*x**int(str(z).split("_")[1]) for z in br)
    ps = {(i,j):S.Symbol(f"p_{i}_{j}") for i in range(r*u) for j in range(r*v) if (i,j)!=(0,0)}
    qs = {(i,j):S.Symbol(f"q_{i}_{j}") for i in range(s*u) for j in range(s*v) if (i,j)!=(0,0)}
    P = S.expand(x**(r*u)*a**r+y**(r*v)*b**r-x**(r*u)*y**(r*v)+sum(z*x**i*y**j for (i,j),z in ps.items()))
    Q = S.expand(beta*(x**(s*u)*a**s+y**(s*v)*b**s-x**(s*u)*y**(s*v))+sum(z*x**i*y**j for (i,j),z in qs.items()))
    variables = list(ps.values())+list(qs.values())+ar+br+[beta,kappa,beta_inv,kappa_inv]
    jac = S.Poly(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x)-kappa,x,y)
    rows = {f"J_{i}_{j}":S.expand(c) for (i,j),c in sorted(jac.as_dict().items()) if c != 0}
    rows["unit_beta"] = beta*beta_inv-1
    rows["unit_kappa"] = kappa*kappa_inv-1
    return {"parameters":dict(u=u,v=v,r=r,s=s),"centered":centered,
            "a":a,"b":b,"P":P,"Q":Q,"variables":variables,"rows":rows}


def pivot_key(variable):
    name = str(variable)
    if name.startswith("q_"):
        return (0,name)
    if name.startswith("p_"):
        return (1,name)
    if name == "kappa":
        return (2,name)
    return (3,name)


def constant_pivots(system):
    """Only solve c*z+f=0 for nonzero RATIONAL c, never a parameter pivot."""
    rows = dict(system["rows"])
    variables = list(system["variables"])
    steps = []
    while True:
        choice = None
        for name,expr in rows.items():
            for z in sorted(expr.free_symbols,key=pivot_key):
                coefficient = expr.coeff(z)
                if coefficient.is_Rational and coefficient != 0:
                    tail = expr-coefficient*z
                    if z not in tail.free_symbols:
                        candidate = (pivot_key(z),name,z,coefficient,tail)
                        if choice is None or candidate[0] < choice[0]:
                            choice = candidate
                        break
        if choice is None:
            break
        _,name,z,coefficient,tail = choice
        replacement = S.expand(-tail/coefficient)
        steps.append({"variable":z,"replacement":replacement,"rational_pivot":coefficient,"source_row":name,"source_equation":rows[name]})
        del rows[name]
        rows = {key:S.expand(expr.xreplace({z:replacement})) if z in expr.free_symbols else expr
                for key,expr in rows.items()}
        rows = {key:expr for key,expr in rows.items() if expr != 0}
        variables.remove(z)
    return {**system,"variables":variables,"rows":rows,"pivots":steps}


def text(expr):
    return str(expr).replace("**","^")


def document(system):
    return {"schema":"jc2-rns-centered-edge-v1", "field":"Q; complex solutions by base extension",
            "parameters":system["parameters"],"centered":system["centered"],
            "variables":list(map(str,system["variables"])),
            "a":text(system["a"]),"b":text(system["b"]),"P":text(system["P"]),"Q":text(system["Q"]),
            "equations":[{"row":key,"polynomial":text(expr)} for key,expr in system["rows"].items()],
            "pivots":[{key:text(value) if isinstance(value,S.Basic) else value for key,value in step.items()}
                      for step in system.get("pivots",[])]}


def census(system):
    p = system["parameters"]
    u,v,r,s = (p[k] for k in ("u","v","r","s"))
    original = (r*u+1)*(r*v+1)+(s*u+1)*(s*v+1)
    degrees = {name:int(S.Poly(expr,*system["variables"]).total_degree()) for name,expr in system["rows"].items()}
    serialized = json.dumps(document(system),sort_keys=True,separators=(",",":")).encode()
    return {"parameters":p,"baseline_variables":original,
            "edge_variables_before_pivots":original-(r+s-1)*(u+v)-(2 if system["centered"] else 0),
            "surviving_variables":len(system["variables"]),"equations":len(system["rows"]),
            "equation_degree_distribution":dict(sorted(Counter(degrees.values()).items())),
            "linear_rows":[name for name,degree in degrees.items() if degree==1],
            "constant_pivots":len(system.get("pivots",[])),
            "saturation_variables":[str(z) for z in (beta_inv,kappa_inv) if z in system["variables"]],
            "expected_Krull_dimension":"unknown", "system_sha256":hashlib.sha256(serialized).hexdigest(),
            "scope":"complete RNS after explicit source/target translations and reversible rational-constant pivots"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parameters",type=int,nargs=4)
    parser.add_argument("--no-pivots",action="store_true")
    parser.add_argument("--uncentered",action="store_true")
    parser.add_argument("--output",type=Path)
    args = parser.parse_args()
    system = build(*args.parameters,centered=not args.uncentered)
    if not args.no_pivots:
        system = constant_pivots(system)
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(document(system),indent=2)+"\n")
    print(json.dumps(census(system),indent=2))


if __name__=="__main__":
    main()
