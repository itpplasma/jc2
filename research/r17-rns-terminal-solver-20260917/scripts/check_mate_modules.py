#!/usr/bin/env python3
"""Independently reconstruct every Q-column and verify polynomial duals."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sympy as S
from mate_module import CASES,make_case,singular_input

x,y,c=S.symbols("x y c")


def native_columns(case):
    p=case["parameters"]
    P=x**(p["r"]*p["u"])*y**(p["r"]*p["v"])+x+y+c*x**p["i"]*y**p["j"]
    expected=[{} for _ in case["Q_basis"]]
    for row,col,a,b in case["matrix_entries"]:
        expected[col][tuple(case["row_exponents"][row])]=a+b*c
    oracles=[]
    for col,(k,l) in enumerate(case["Q_basis"]):
        Q=x**k*y**l
        native=S.Poly(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x),x,y).as_dict()
        assert native==expected[col], (case["parameters"],col)
        oracles.append(native)
    return oracles


def verify_dual(directory,case,oracles):
    # The generated input and matrix must match this committed generator.
    assert (directory/"input.sing").read_text()==singular_input(case)
    stored=json.loads((directory/"matrix.json").read_text())
    assert json.dumps(stored,sort_keys=True)==json.dumps(case,sort_keys=True)
    for line in (directory/"SHA256SUMS").read_text().splitlines():
        digest,name=line.split(maxsplit=1)
        name=name.lstrip(" *")
        assert Path(name).name==name, name
        assert hashlib.sha256((directory/name).read_bytes()).hexdigest()==digest,name
    text=(directory/"singular.out").read_text()
    assert "EXACT_ALL_C_NO_MATE" in text, text[-2000:]
    block=text.split("DUAL_BEGIN\n",1)[1].split("DUAL_END",1)[0]
    weights={}
    for line in block.strip().splitlines():
        number,poly=line.split(":",1)
        assert re.fullmatch(r"[0-9c+*/^() .-]+",poly),poly
        value=S.sympify(poly.replace("^","**"),locals={"c":c})
        polynomial=S.Poly(value,c,domain=S.QQ)
        weights[int(number)]=polynomial.as_expr()
    assert set(weights)==set(range(case["rows"]))
    assert weights[case["constant_source_row"]]==1
    row_index={tuple(e):i for i,e in enumerate(case["row_exponents"])}
    for col,oracle in enumerate(oracles):
        residual=sum(weights[row_index[e]]*value for e,value in oracle.items())
        assert S.Poly(S.expand(residual),c,domain=S.QQ).is_zero,col
    nonzero={i:w for i,w in weights.items() if w!=0}
    return {"parameters":case["parameters"],"status":"EXACT_ALL_C_NO_MATE",
            "scope":"This one-parameter P family and complete prescribed Q rectangle only",
            "Q_columns":case["Q_columns"],"Jacobian_rows":case["rows"],
            "dual_nonzero_rows":len(nonzero),"dual_max_c_degree":max(int(S.degree(w,c)) for w in nonzero.values()),
            "dual":[{"exponent":case["row_exponents"][i],"weight":str(w)} for i,w in nonzero.items()],
            "stdout_sha256":hashlib.sha256(text.encode()).hexdigest()}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--runs",type=Path)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    report={"terminal_verdict":"OPEN","cases":[],"independent_native_columns":0}
    for i,parameters in enumerate(CASES):
        case=make_case(parameters)
        oracles=native_columns(case)
        report["independent_native_columns"]+=len(oracles)
        if args.runs:
            report["cases"].append(verify_dual(args.runs/f"task-{i}",case,oracles))
    report["status"]="PASS"
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report if not args.runs else {k:v for k,v in report.items() if k!="cases"},indent=2))


if __name__=="__main__":
    main()
