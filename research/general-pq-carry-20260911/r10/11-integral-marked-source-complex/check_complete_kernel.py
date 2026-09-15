#!/usr/bin/env python3
"""Exact rational controls for note 07's COMPLETE polynomial-kernel theorem.

These do not invert coefficient parameters. Each matrix is a frozen,
smooth, explicit polynomial example; no universal statement is inferred
from its computed rank. The all-degree proof is in note 07.
"""
from __future__ import annotations

from hashlib import sha256
from math import gcd
from pathlib import Path
import json
import sympy as s
from check_integral_marked_complex import COUNTS, equal, require, literal_complex, rectangle, x, y


def main() -> None:
    cat="complete_kernel"
    for a,b,nn in ((2,2,3),(2,2,5),(2,4,3),(2,4,5),(3,3,4),(3,3,7)):
        m=gcd(a,b); U=a//m; V=b//m; r=nn//m
        name=f"a{a}_b{b}_n{nn}"
        require(cat,name+"_coprime",gcd(m,nn)==1)
        P=x+x**a*y**b
        bezout=(1-a*x**(a-1)*y**b)*s.diff(P,x)+s.Rational(a*a,b)*x**(a-2)*y**(b+1)*s.diff(P,y)
        equal(cat,name+"_smooth",bezout,1)
        C=literal_complex(P,rectangle(a,b),rectangle(nn*U,nn*V),source=1)
        N=len(C.columns)
        basis=s.Matrix.hstack(*(C.vector(P**j) for j in range(r+1)))
        require(cat,name+"_kernel_vectors",(C.T*basis).is_zero_matrix)
        require(cat,name+"_independent",basis.rank()==r+1)
        rank=C.T.rank()
        require(cat,name+"_exact_nullity",N-rank==r+1)
        marks=(({(0,0):1},0),({(r*a,r*b):1},1))
        M=literal_complex(P,rectangle(a,b),rectangle(nn*U,nn*V),source=1,marks=marks)
        B=s.Matrix(M.T[-2:,:])
        H=B*basis
        require(cat,name+"_small_mark_rank",H.rank()==2)
        require(cat,name+"_marked_rank_formula",M.T.rank()==rank+H.rank())
        # A source-free translated affine family with its ACTUAL marks is accepted.
        qstar=P**r
        affine=literal_complex(P,rectangle(a,b),rectangle(nn*U,nn*V),source=0,marks=marks)
        require(cat,name+"_affine_homogeneous_family",affine.residual(qstar).is_zero_matrix)
    directory=Path(__file__).resolve().parent
    files=(Path(__file__).name,"check_integral_marked_complex.py")
    print(json.dumps({"status":"PASS","checks":sum(COUNTS.values()),"failures":0,
                      "categories":dict(COUNTS),"sympy_version":s.__version__,
                      "sha256":{name:sha256((directory/name).read_bytes()).hexdigest() for name in files},
                      "scope":"Exact fixed-matrix checks; universal theorem is the written proof, not these samples"},
                     sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
