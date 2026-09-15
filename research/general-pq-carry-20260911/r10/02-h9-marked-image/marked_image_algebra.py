"""Exact finite algebra for R10-02. No network operations.
Finite computations do not prove universal H9. Requires SymPy.
Proofs and scope: notes 001--005 in this directory.
"""
from __future__ import annotations
from collections import defaultdict
from dataclasses import dataclass
from itertools import product
from math import comb
from typing import Iterable
import sympy as sp

Triple = tuple[int, int, int]
Pair = tuple[int, int]
x, y, t, z, beta = sp.symbols('x y t z beta')


def normal_basis(I: int, J: int, d: int) -> list[Triple]:
    if min(I, J) < 0 or d < 1:
        raise ValueError('Nonnegative rectangle bounds and d>=1 required')
    return [(a, b, j) for j in range(min(I, J // d) + 1)
            for a in range(I-j+1) for b in range(J-d*j+1)
            if a == 0 or b < d]


def reduce_normal(A: int, B: int, J: int, d: int) -> dict[Triple, int]:
    if min(A, B, J) < 0 or d < 1:
        raise ValueError('A nonzero term must have nonnegative exponents')
    r = min(A, B // d)
    return {(A-r, B-d*r, J+k): comb(r, k) for k in range(r+1)}


def source_coefficients(v: Triple, d: int, center=0) -> dict[Pair, sp.Expr]:
    """Expand (x-center)^a y^b ((x-center)y^d-1)^j exactly."""
    a, b, j = v
    out = defaultdict(lambda: sp.S.Zero)
    for k in range(j+1):
        for i in range(a+k+1):
            out[i, b+d*k] += (comb(j,k)*(-1)**(j-k)*comb(a+k,i)
                                *(-sp.sympify(center))**(a+k-i))
    return {p: sp.expand(c) for p,c in out.items() if c != 0}


def source_expression(v: Triple, d: int, center=0) -> sp.Expr:
    return sum(c*x**i*y**j for (i,j),c in source_coefficients(v,d,center).items())


def bracket_structure(v: Triple, w: Triple, d: int) -> dict[Triple, int]:
    a,b,j = v
    c,e,k = w
    out = defaultdict(int)
    terms = [(a*e-b*c, a+c-1, b+e-1, j+k),
             (k*(d*a-b)-j*(d*c-e), a+c, b+e+d-1, j+k-1)]
    for scalar,A,B,J in terms:
        if scalar:
            for idx,coef in reduce_normal(A,B,J,d).items():
                out[idx] += scalar*coef
    return {idx:coef for idx,coef in out.items() if coef}


def weight(v: Triple, d: int, H: int, R: int) -> int:
    a,b,j=v
    return H*(d*a-b)-(d*H-R)*j


def laurent_table(expr: sp.Expr, variables=(t,z)) -> dict[tuple[int,...],sp.Expr]:
    """Reject hidden variable-dependent denominators; keep all Laurent rows."""
    out = defaultdict(lambda: sp.S.Zero)
    for term in sp.Add.make_args(sp.expand(expr)):
        powers=term.as_powers_dict()
        exponents=[]
        coefficient=term
        for var in variables:
            e=powers.get(var,sp.S.Zero)
            if not e.is_Integer:
                raise ValueError(f'Nonintegral exponent {e} for {var}')
            exponents.append(int(e))
            coefficient /= var**e
        coefficient=sp.cancel(coefficient)
        if any(coefficient.has(var) for var in variables):
            raise ValueError('Expression is not a finite Laurent polynomial')
        out[tuple(exponents)] += coefficient
    return {p:sp.expand(c) for p,c in out.items() if sp.expand(c)!=0}


def affine_decode(P: sp.Expr, support: Iterable[Pair], A: sp.Expr,
                  L=1, C=1, H=1, R=1, delta=0) -> dict[Pair,sp.Expr]:
    support=list(support)
    C=sp.sympify(C)
    inv=sp.expand(t**(-delta)*P.subs(z,(x-A)/(L*t**R)))
    rows=laurent_table(inv,(x,t))
    return {(i,j):sp.cancel(rows.get((i,-H*j),0)/C**j) for i,j in support}


def affine_encode(coefficients: dict[Pair,sp.Expr], A: sp.Expr,
                  L=1,C=1,H=1,R=1,delta=0) -> sp.Expr:
    return sp.expand(t**delta*sum(v*(A+L*t**R*z)**i*(C*t**(-H))**j
                                 for (i,j),v in coefficients.items()))


@dataclass
class LinearFibre:
    r: int
    lower: list[Triple]
    top: dict[Triple,sp.Expr]
    free_columns: list[int]
    particular_constant: sp.Matrix
    particular_beta: sp.Matrix
    nullspace: sp.Matrix
    matrix: sp.Matrix
    rhs: sp.Matrix
    source_rows: list[Pair]

    def verify(self) -> bool:
        return (self.matrix*self.particular_constant == self.rhs[:,0]
                and self.matrix*self.particular_beta == self.rhs[:,1]
                and self.matrix*self.nullspace == sp.zeros(self.matrix.rows,
                                                          self.nullspace.cols))


def literal_control_fibre(r: int) -> LinearFibre:
    """All LINEAR marks explicitly listed by the R9-02 control.
    No extra GGV assumptions are claimed. The full Jacobian remains separate.
    """
    if r not in (3,4):
        raise ValueError('This literal control has r=3 or r=4 only')
    d,H,R,center=4,4,11,1
    bs=normal_basis(4*r,12*r,d)
    lower=[v for v in bs if weight(v,d,H,R)<r]
    h=({9:sp.S.One,5:sp.S.One,1:beta} if r==3 else
       {12:sp.S.One,8:sp.Rational(4,3),
        4:sp.Rational(2,9)+4*beta/3,0:4*beta/9-sp.Rational(4,81)})
    top={v:h.get(v[2],sp.S.Zero) for v in bs if weight(v,d,H,R)==r}
    fixed=defaultdict(lambda:sp.S.Zero)
    for v,coef in top.items():
        for ij,s in source_coefficients(v,d,center).items():
            fixed[ij] += coef*s
    face={(r+k,4*k):sp.Integer(comb(3*r,k)*(-1)**(3*r-k))
          for k in range(3*r+1)}
    targets={}
    for i,j in product(range(4*r+1),range(12*r+1)):
        conditions=[]
        if 4*i-j>4*r:
            conditions.append(sp.S.Zero)
        if 4*i-j==4*r:
            conditions.append(face.get((i,j),sp.S.Zero))
        if j==12*r:
            conditions.append(sp.S.One if i==4*r else sp.S.Zero)
        if j-2*i>4*r or (j-2*i==4*r and (i,j)!=(4*r,12*r)):
            conditions.append(sp.S.Zero)
        if conditions:
            if any(c!=conditions[0] for c in conditions):
                raise AssertionError('Conflicting original marking targets')
            targets[i,j]=conditions[0]
    rows=sorted(targets)
    columns=[source_coefficients(v,d,center) for v in lower]
    M=sp.Matrix([[col.get(ij,0) for col in columns] for ij in rows])
    residual=[sp.expand(targets[ij]-fixed[ij]) for ij in rows]
    rhs=sp.Matrix([[e.subs(beta,0),e.coeff(beta)] for e in residual])
    if any(sp.expand(e-a-b*beta)!=0 for e,(a,b) in zip(residual,rhs.tolist())):
        raise AssertionError('Unexpected nonlinear beta in linear marking rows')
    red,pivots=M.row_join(rhs).rref()
    n=len(lower)
    if any(p>=n for p in pivots):
        raise AssertionError('Literal control linear marks became inconsistent')
    free=[j for j in range(n) if j not in pivots]
    p0,pb=sp.zeros(n,1),sp.zeros(n,1)
    N=sp.zeros(n,len(free))
    for k,j in enumerate(free):
        N[j,k]=1
    for row,pivot in enumerate(pivots):
        p0[pivot,0],pb[pivot,0]=red[row,n],red[row,n+1]
        for k,j in enumerate(free):
            N[pivot,k]=-red[row,j]
    return LinearFibre(r,lower,top,free,p0,pb,N,M,rhs,rows)


def complete_jacobian_rows(F: dict[Triple,sp.Expr], G: dict[Triple,sp.Expr],
                           d: int, kappa) -> dict[Triple,sp.Expr]:
    """Generate EVERY normal-basis source row; full families can be large."""
    rows=defaultdict(lambda:sp.S.Zero)
    for v,f in F.items():
        if f==0: continue
        for w,g in G.items():
            if g==0: continue
            for index,c in bracket_structure(v,w,d).items():
                rows[index] += c*f*g
    rows[0,0,0] -= kappa
    return {i:sp.expand(c) for i,c in rows.items() if sp.expand(c)!=0}


if __name__=='__main__':
    import json
    reports=[]
    for r in (3,4):
        f=literal_control_fibre(r)
        if not f.verify():
            raise AssertionError('Exact fibre verification failed')
        reports.append(dict(r=r,lower_before_marks=len(f.lower),
                            marking_rows=len(f.source_rows),
                            rank=len(f.lower)-len(f.free_columns),
                            free_after_linear_marks=len(f.free_columns)))
    print(json.dumps(reports,indent=2))
