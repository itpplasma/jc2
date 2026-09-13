#!/usr/bin/env python3
"""Exact replay for candidate.md; no repository writes or Keller existence claim.

Oracle: directly differentiate each independently tabulated algebraic a and H.
Enumerate the full finite domain separately from the table. Verify rejected
cases against scalar-root or squarefreeness constraints. Predictions are
recorded in candidate.md before this script is executed.
"""
from itertools import combinations_with_replacement
from math import lcm
import sys
import sympy as S

y, w = S.symbols('y w')
b = S.symbols('b', nonzero=True)
m, n = S.symbols('m n', integer=True, positive=True)
R = S.Rational

# id, h, numerator-four multiplicities, roots/b, K/b^2, U, V,
# independently factored a^h, and normalized discriminant.
ROWS = [
 ('H2a',2,(0,2,10),(-4,5,-1),27,-R(15,2),-20,(y-5*b)*(y+b)**5,-R(18225,2)),
 ('H2b',2,(2,2,8),(-1,1,0),1,-R(1,2),0,y**4*(y*y-b*b),R(1,2)),
 ('H2c',2,(0,6,6),(0,1,-1),-1,-R(3,2),0,(y*y-b*b)**3,R(27,2)),
 ('H4a',4,(0,1,11),(-10,11,-1),189,-R(33,2),-110,(y-11*b)*(y+b)**11,-R(617463,2)),
 ('H4b',4,(0,3,9),(-2,3,-1),5,-R(9,2),-6,(y-3*b)**3*(y+b)**9,-R(1215,2)),
 ('H4c',4,(0,5,7),(-2,7,-5),-27,-R(105,2),-70,(y-7*b)**5*(y+5*b)**7,R(893025,2)),
 ('H4d',4,(1,1,10),(-1,1,0),R(3,2),-R(1,4),0,y**10*(y*y-b*b),R(1,16)),
 ('H4e',4,(1,2,9),(-7,8,-1),R(135,2),-R(93,4),-56,(y+7*b)*(y-8*b)**2*(y+b)**9,-R(550395,16)),
 ('H4f',4,(1,3,8),(-5,7,-2),27,-R(51,2),-70,(y+5*b)*(y-7*b)**3*(y+2*b)**8,-R(131949,2)),
 ('H4g',4,(1,5,6),(-1,5,-4),-R(27,2),-R(111,4),-20,(y+b)*(y-5*b)**5*(y+4*b)**6,R(1194831,16)),
 ('H4h',4,(2,3,7),(-4,5,-1),R(27,2),-R(57,4),-20,(y+4*b)**2*(y-5*b)**3*(y+b)**7,R(12393,16)),
 ('H4i',4,(2,5,5),(0,1,-1),-R(1,2),-R(5,4),0,y**2*(y*y-b*b)**5,R(125,16)),
 ('H4j',4,(3,3,6),(-1,1,0),R(1,2),-R(3,4),0,y**6*(y*y-b*b)**3,R(27,16)),
]

def eq(left, right=0):
    residual = S.cancel(left-right)
    assert residual == 0, residual


def check_row(row):
    name,h,ks,ss,k,U,V,D,disc = row
    ls = tuple(R(i,4) for i in ks)
    roots = tuple(b*i for i in ss)
    assert len(set(ss)) == 3
    assert all(l >= 0 and l != 1 for l in ls)
    assert sum(ls) == 3 and lcm(*(int(l.q) for l in ls)) == h
    eq(sum(roots)); eq(sum(l*r for l,r in zip(ls,roots)))
    assert S.Poly(D,y).degree() == 3*h and S.Poly(D,y).LC() == 1
    eq(D,S.prod((y-r)**(h*l) for l,r in zip(ls,roots)))
    F = S.prod(y-r for r in roots)
    tau = 1/(k*b*b)
    H = tau*F
    C = y**3+U*b*b*y+V*b**3
    a = D**R(1,h)  # any local branch; logarithmic derivative is branch-independent
    L = S.cancel(S.diff(a,y)/a)
    eq(L,sum(l/(y-r) for l,r in zip(ls,roots)))
    eq(S.diff(H,y)-L*H,1)
    eq(H,tau*C-y/2)
    for l,r in zip(ls,roots):
        eq((1-l)*S.diff(H,y).subs(y,r),1)
    # A wrong scalar scale is an exact hostile control, not another solution.
    eq(S.diff(2*H,y)-L*(2*H)-1,1)
    # Independent binomial expansion of D, through its necessary third row.
    E = S.Poly(S.expand(w**(3*h)*D.subs(y,1/w)),w)
    eq(E.nth(0),1)
    tail = sum(E.nth(j)*w**j for j in range(1,4))
    expansion = S.Poly(S.expand(sum(S.binomial(R(1,h),j)*tail**j for j in range(4))),w)
    positive_part = sum(expansion.nth(j)*y**(3-j) for j in range(4))
    eq(positive_part,C)
    eq(S.discriminant(C,y),disc*b**6)
    assert disc != 0
    # Arbitrary p=4m,q=4n: differentiation of exact polynomial powers.
    # The task's gcd=4 further imposes gcd(m,n)=1, unused in these identities.
    Ap, Bq_over_gamma = D**(4*m/h), D**(4*n/h)
    eq(S.diff(Ap,y)/(4*m*Ap),L)
    eq(S.diff(Bq_over_gamma,y)/(4*n*Bq_over_gamma),L)
    # Centroid compatibility only: no full Keller realization is claimed.
    sigma = roots[ls.index(max(ls))]
    xi = 1/(y-sigma)**2  # c=1; homogeneity supplies arbitrary nonzero c
    eq(S.residue(xi,y,sigma))
    eq(S.limit(y*y*xi,y,S.oo),1)
    for l,r in zip(ls,roots):
        if 4*l < 2:
            assert S.denom(S.cancel(xi)).subs(y,r) != 0
    for l in ls:
        if 0 < l < 1 and 4*l <= 1:
            assert 4*(1-l) >= 2
    print('PASS',name,'lambda =',ls,'scalar, residues, roots, positive part, discriminant, h')


def check_exclusions():
    universe = {ks for ks in combinations_with_replacement(range(13),3) if sum(ks)==12}
    assert len(universe) == 19
    contains_one = {ks for ks in universe if 4 in ks}
    assert contains_one == {(0,4,8),(1,4,7),(2,4,6),(3,4,5),(4,4,4)}
    F = y*(y-1)*(y+1)
    fixed_roots = (-1,0,1)
    for ks in sorted(contains_one):
        ls = tuple(R(i,4) for i in ks)
        L = sum(l/(y-r) for l,r in zip(ls,fixed_roots))
        # At a root assigned multiplicity one, the scalar left side is zero,
        # for every derivative H'(rho); hence its defect from one is -1.
        residual = S.cancel(S.diff(F,y)-F*L-1)
        eq(residual.subs(y,fixed_roots[ks.index(4)]),-1)
        print('PASS excluded',ls,'lambda=1 violates scalar root equation')
    # h=1 cube: scalar can hold with tau nonzero; C is not squarefree.
    cube_a, cube_H, cube_C = y**3, y*(y*y-b*b)/(2*b*b), y**3
    eq(S.diff(cube_H,y)-S.diff(cube_a,y)/cube_a*cube_H,1)
    eq(cube_H,cube_C/(2*b*b)-y/2)
    eq(S.discriminant(cube_C,y))
    assert S.degree(S.gcd(cube_C,S.diff(cube_C,y)),y) == 2
    print('PASS excluded (0,0,3): scalar passes; C=y^3 violates squarefreeness')
    expected = universe-contains_one-{(0,0,12)}
    assert {row[2] for row in ROWS} == expected
    assert len(ROWS) == 13
    assert sum(row[1]==2 for row in ROWS)==3
    assert sum(row[1]==4 for row in ROWS)==10
    print('PASS exhaustive enumeration: 19 total, 6 excluded, 13 survivors')
    budgets = []
    for e in range(2,5):
        for ell0 in range(1,5):
            if 4==ell0+e:
                budgets.append((e,ell0))
                assert e>1 and R(1,e)<1
    assert budgets==[(2,2),(3,1)]
    print('PASS lambda=1/4 budgets:',budgets,'with h_E=ell_E=1')


def main():
    print('SymPy',S.__version__,'-- exact necessary-data replay, not a Keller-pair proof')
    check_exclusions()
    for row in ROWS:
        check_row(row)
    print('PASS ALL: 13 complete leading-data normal forms; cusp compatibility remains OPEN')

if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        print('FAIL:',type(exc).__name__,str(exc))
        sys.exit(1)
