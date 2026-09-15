#!/usr/bin/env python3
"""Exact controls for 05-universal-kernel-rank-and-marked-minor-cover.md.
Predictions were committed there before this execution. CMW is a quoted
published theorem, not established by these controls. No Groebner basis,
network, coefficient fraction-field elimination, or project-checker import.
"""
from __future__ import annotations
import sympy as sp

x,y,s,eps=sp.symbols('x y s eps')
COUNT=0


def check(name: str, condition: bool) -> None:
    global COUNT
    if not bool(condition):
        raise AssertionError('FAIL: '+name)
    COUNT+=1
    print('PASS:',name)


def nilreduce(expr):
    return sp.rem(sp.expand(expr),eps**2,eps)


def raw_map(F, nx: int, ny: int):
    """Differentiate every actual monomial, keeping every nonzero target slot."""
    support=[(i,j) for i in range(nx+1) for j in range(ny+1)]
    polys=[]
    rowset={(0,0)}
    for i,j in support:
        H=x**i*y**j
        poly=sp.Poly(sp.expand(sp.diff(F,x)*sp.diff(H,y)-sp.diff(F,y)*sp.diff(H,x)),x,y)
        coeffs={ij:c for ij,c in poly.terms() if c!=0}
        rowset.update(coeffs)
        polys.append(coeffs)
    rows=sorted(rowset)
    M=sp.Matrix([[column.get(ij,0) for column in polys] for ij in rows])
    b=sp.Matrix([int(ij==(0,0)) for ij in rows])
    return support,rows,M,b


def vector(P,support):
    poly=sp.Poly(sp.expand(P),x,y)
    allowed=set(support)
    if any(ij not in allowed and c!=0 for ij,c in poly.terms()):
        raise ValueError('The proposed global column is outside the raw support')
    return sp.Matrix([poly.coeff_monomial(x**i*y**j) for i,j in support])


def split_powers(F,support,d: int,pivots):
    if len(pivots)!=d+1 or len(set(pivots))!=len(pivots):
        raise ValueError('Need one distinct raw pivot for every power')
    remaining=[ij for ij in support if ij not in pivots]
    columns=[vector(F**k,support) for k in range(d+1)]
    columns += [vector(x**i*y**j,support) for i,j in remaining]
    return sp.Matrix.hstack(*columns),remaining


def adjugate_rhs(M,b):
    """Cramer determinants compute adj(M)*b without dividing by a determinant."""
    values=[]
    for j in range(M.cols):
        C=M.copy()
        C[:,j]=b
        values.append(sp.expand(C.det(method='berkowitz')))
    return sp.Matrix(values)


def main() -> None:
    F=x**2+s*y
    support,rows,L,b=raw_map(F,3,3)
    S,remaining=split_powers(F,support,1,[(0,0),(2,0)])
    C=L*S[:,2:]
    check('actual power frame has unit determinant', S.det(method='berkowitz') in (1,-1))
    check('full raw Jacobian kills both retained powers', L*S[:,:2]==sp.zeros(L.rows,2))
    check('exact mate source is s', L*vector(-x,support)==s*b)
    check('nonzero-source fibre has the predicted kernel dimension', L.subs(s,1).rank()==14)
    check('zero-source rank-drop fibre keeps extra commuting columns', L.subs(s,0).rank()==12)
    I=list(C.subs(s,1).T.rref()[1])
    CI=C[I,:]
    delta=sp.expand(CI.det(method='berkowitz'))
    dp=sp.Poly(delta,s)
    check('chosen calibration minor covers precisely s nonzero', len(dp.terms())==1 and dp.degree()>0)
    numerator=adjugate_rhs(CI,b[I,:])
    check('Cramer numerator solves EVERY Jacobian row', all(sp.expand(v)==0 for v in C*numerator-delta*b))
    quotient,remainder=sp.div(delta,s,s)
    predicted=sp.zeros(C.cols,1)
    predicted[remaining.index((1,0))]=-quotient
    check('source reconstruction uses exact polynomial divisibility', remainder==0 and numerator==predicted)
    # Two literal coefficient marks, not independent endpoint gauges.
    B=sp.zeros(2,len(support))
    B[0,support.index((0,0))]=1
    B[1,support.index((2,0))]=1
    Bpow=B*S[:,:2]
    Braw=B*S[:,2:]
    check('composition-mark matrix retains both free coefficients', Bpow==sp.eye(2))
    check('reconstructed source satisfies every coefficient mark', Braw*numerator==sp.zeros(2,1))
    check('marked rank identity with one retained mark', (B[:1,:].col_join(L)).subs(s,1).rank()==14+(Bpow[:1,:]).rank())
    check('marked rank identity with both retained marks', (B.col_join(L)).subs(s,1).rank()==14+Bpow.rank())
    check('maximal marked rank does not itself obstruct a source', (B.col_join(L)).subs(s,1).row_join(sp.Matrix.vstack(sp.zeros(2,1),b)).rank()==16)

    # The raw rectangle is genuinely homothetic in this zero-source control.
    F=(x*y)**2
    support,rows,L,b=raw_map(F,3,3)
    check('homothetic composition has zero complete source', L*vector((x*y)**3,support)==sp.zeros(L.rows,1))
    check('composition rank drop is larger than the bounded-F-power kernel', L.rank()==12 and len(support)-L.rank()==4)
    check('extra composition root is an actual global column', L*vector(x*y,support)==sp.zeros(L.rows,1))

    # Exact dual-number ring, never replace eps^2=0 by merely setting eps=0.
    F=x+eps*y**2
    support,rows,L,b=raw_map(F,3,6)
    S,remaining=split_powers(F,support,3,[(k,0) for k in range(4)])
    S=S.applyfunc(nilreduce)
    LS=(L*S).applyfunc(nilreduce)
    check('nonreduced power frame remains unimodular', nilreduce(S.det(method='berkowitz')) in (1,-1))
    check('nonreduced Jacobian kills the actual deformed powers', LS[:,:4]==sp.zeros(L.rows,4))
    C=LS[:,4:]
    I=[rows.index((i,j)) for i in range(4) for j in range(6)]
    delta=nilreduce(C[I,:].det(method='berkowitz'))
    check('nonreduced complement has the expected unit minor', delta==sp.factorial(6)**4)
    check('nonreduced exact source mate survives all rows', (L*vector(y,support)-b).applyfunc(nilreduce)==sp.zeros(L.rows,1))
    B=sp.zeros(4,len(support))
    for k in range(4):
        B[k,support.index((k,0))]=1
    check('nonreduced composition marks remain exact', (B*S[:,:4]).applyfunc(nilreduce)==sp.eye(4))
    check('nonreduced source mate satisfies the complete chosen marks', B*vector(y,support)==sp.zeros(4,1))
    print('Calibration pivot minor:',sp.factor(dp.as_expr()))
    print(f'{COUNT} PASS; 0 FAIL. Maximal-rank source compatibility for H10 is NOT certified.')


if __name__=='__main__':
    main()
