#!/usr/bin/env python3
"""Generate an exact Q[c] mate matrix and Singular polynomial-dual calculation."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path

CASES=[(2,3,2,3,i,j) for i,j in [(1,1),(2,3),(3,2),(1,4),(4,5),(3,6)]]


def make_case(case):
    u,v,r,s,i,j=case
    P=[(r*u,r*v,0),(1,0,0),(0,1,0),(i,j,1)]
    assert len({(a,b) for a,b,_ in P})==4
    basis=[(a,b) for a in range(s*u+1) for b in range(s*v+1) if (a,b)!=(0,0)]
    entries=defaultdict(lambda:defaultdict(lambda:defaultdict(int)))
    for col,(k,l) in enumerate(basis):
        for a,b,power in P:
            coefficient=a*l-b*k
            if coefficient:
                entries[a+k-1,b+l-1][col][power]+=coefficient
    rows=sorted(set(entries)|{(0,0)})
    assert rows[0]==(0,0)
    sparse=[]
    for row,e in enumerate(rows):
        for col,poly in sorted(entries[e].items()):
            coeffs=[poly.get(t,0) for t in (0,1)]
            if any(coeffs):
                sparse.append([row,col,*coeffs])
    return {"parameters":dict(u=u,v=v,r=r,s=s,i=i,j=j),"field":"Q[c]",
            "normalization":"J=1 by scaling Q; constant Q coefficient removed; top Q coefficient not constrained",
            "P_terms":P,"Q_basis":basis,"row_exponents":rows,"matrix_entries":sparse,
            "rows":len(rows),"Q_columns":len(basis),"constant_source_row":0,
            "random_seed":None,"expected_geometry":"empty relaxed mate family; prediction only"}


def singular_input(case):
    lines=["ring R=0,(c),dp;", "short=0;", f"matrix M[{case['rows']}][{case['Q_columns']}];"]
    for row,col,a,b in case["matrix_entries"]:
        lines.append(f"M[{row+1},{col+1}]=({a})+({b})*c;")
    lines += [
        'print("MATRIX_READY");',
        "module N=transpose(M);",
        "module K=syz(N);",
        "matrix KM=K;",
        "ideal F; int j;",
        "for(j=1;j<=ncols(KM);j++){F[j]=KM[1,j];}",
        "ideal G=std(F);",
        'print("SOURCE_IDEAL_BEGIN"); G; print("SOURCE_IDEAL_END");',
        "if(G[1]==1){",
        "  matrix liftone=lift(F,ideal(1));",
        "  vector w=0;",
        "  for(j=1;j<=nrows(liftone);j++){w=w+K[j]*liftone[j,1];}",
        f"  matrix wm[{case['rows']}][1]; int i; int good=1;",
        f"  for(i=1;i<={case['rows']};i++){{wm[i,1]=w[i];}}",
        "  matrix error=transpose(M)*wm;",
        "  for(i=1;i<=nrows(error);i++){if(error[i,1]!=0){good=0;}}",
        '  if(good==0 || w[1]!=1){print("CERTIFICATE_INTERNAL_FAILURE");exit;}',
        '  print("DUAL_BEGIN");',
        f'  for(i=1;i<={case["rows"]};i++){{print(string(i-1)+":"+string(w[i]));}}',
        '  print("DUAL_END"); print("EXACT_ALL_C_NO_MATE");',
        "}else{",
        '  print("PARAMETER_STRATA_REMAIN");',
        "}",
        "quit;",
    ]
    return "\n".join(lines)+"\n"


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case",type=int,choices=range(len(CASES)))
    parser.add_argument("--format",choices=["census","singular","json"],default="census")
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    cases=[make_case(c) for c in CASES] if args.case is None else [make_case(CASES[args.case])]
    if args.format=="singular":
        if len(cases)!=1:
            parser.error("--format singular requires --case")
        text=singular_input(cases[0])
    elif args.format=="json":
        text=json.dumps(cases[0] if len(cases)==1 else cases,indent=2)+"\n"
    else:
        result=[]
        for c in cases:
            result.append({k:c[k] for k in ["parameters","rows","Q_columns","field","normalization","expected_geometry"]})
            result[-1].update(matrix_sha256=hashlib.sha256(json.dumps(c,sort_keys=True).encode()).hexdigest(),
                              input_sha256=hashlib.sha256(singular_input(c).encode()).hexdigest(),
                              entries=len(c["matrix_entries"]),max_parameter_degree=1,
                              all_mate_coefficients_linear=True,rank_drop_strata="retained over Q[c]",
                              saturation_variables=[],expected_Krull_dimension="unknown before calculation")
        text=json.dumps(result,indent=2)+"\n"
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(text)
    else:
        print(text,end="")


if __name__=="__main__":
    main()
