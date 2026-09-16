#!/usr/bin/env python3
"""Exact affine source-plane and coherent mark-homogenization controls.

The auxiliary column scales all mark values together. The literal s=1
normalization is NOT inferred from vanishing of the quotient source.
"""
from __future__ import annotations
from hashlib import sha256
from pathlib import Path
import json
import sympy as s
from check_integral_marked_complex import COUNTS, equal, require, literal_complex, rectangle, x, y, kappa


def source_plane(C):
    c0=s.zeros(C.T.rows,1)
    c1=s.zeros(C.T.rows,1)
    c1[C.jacobian_rows.index((0,0))]=1
    for row in range(len(C.jacobian_rows),C.T.rows):
        c0[row]=C.source[row]
    return c0,c1,C.T.row_join(-c0)


def main() -> None:
    cat="affine_source_pencil"
    for a,b,n in ((2,2,3),(2,4,3),(3,3,4)):
        from math import gcd
        m=gcd(a,b); U=a//m; V=b//m
        P=x+x**a*y**b
        C=literal_complex(P,rectangle(a,b),rectangle(n*U,n*V),
                          marks=(({(n*U,n*V):1},1),))
        c0,c1,Tproj=source_plane(C); r=C.T.rank()
        require(cat,f"actual_corner_c0_{a}_{b}_{n}",C.T.row_join(c0).rank()==r+1)
        require(cat,f"independent_source_plane_{a}_{b}_{n}",C.T.row_join(c0).row_join(c1).rank()==r+2)
        require(cat,f"quotient_source_nonzero_{a}_{b}_{n}",Tproj.row_join(c1).rank()==Tproj.rank()+1)
        require(cat,f"affine_decomposition_{a}_{b}_{n}",C.source==c0+kappa*c1)
    for b in (1,2):
        P=x+x**(b+1)*y
        C=literal_complex(P,rectangle(b+1,1),rectangle(5,3),
                          marks=(({(5,3):1},1),))
        c0,c1,Tproj=source_plane(C)
        require(cat,f"integral_torsion_source_survives_{b}",Tproj.row_join(c1).rank()==Tproj.rank()+1)
    # Nonzero collinear case: exactly kappa=1 satisfies the fixed marks.
    C=literal_complex(x,((1,0),),rectangle(0,1),marks=(({(0,1):1},1),))
    c0,c1,Tproj=source_plane(C)
    require(cat,"normalization_class_nonzero",C.T.row_join(c0).rank()==C.T.rank()+1)
    require(cat,"source_class_nonzero",C.T.row_join(c1).rank()==C.T.rank()+1)
    require(cat,"collinear_case",C.T.row_join(c0).row_join(c1).rank()==C.T.rank()+1)
    require(cat,"quotient_can_lose_normalization",Tproj.row_join(c1).rank()==Tproj.rank())
    require(cat,"fixed_normalization_solution",C.T*C.vector(y)==c0+c1)
    q=C.vector(kappa*y).col_join(s.Matrix([kappa]))
    require(cat,"coherent_scale_variable",Tproj*q==kappa*c1)
    equal(cat,"retained_normalization_equation",q[-1]-1,kappa-1)
    # c1=0 case: the projected source vanishes but no fixed source can work.
    C=literal_complex(x,((1,0),),rectangle(0,2),marks=(({(0,2):1},1),))
    c0,c1,Tproj=source_plane(C)
    require(cat,"zero_source_class_case",C.T.row_join(c1).rank()==C.T.rank())
    require(cat,"still_nonzero_constant_class",C.T.row_join(c0).rank()==C.T.rank()+1)
    lam=s.Matrix([[0,1,-2]])
    require(cat,"full_unnormalizable_annihilator",(lam*C.T).is_zero_matrix)
    equal(cat,"all_kappa_rejected",(lam*C.source)[0],-2)
    directory=Path(__file__).resolve().parent
    files=(Path(__file__).name,"check_integral_marked_complex.py")
    print(json.dumps({"status":"PASS","checks":sum(COUNTS.values()),"failures":0,
                      "categories":dict(COUNTS),"sympy_version":s.__version__,
                      "sha256":{name:sha256((directory/name).read_bytes()).hexdigest() for name in files},
                      "scope":"Exact source-plane controls, including its lost-normalization falsifiers; not universal JC2"},
                     sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
