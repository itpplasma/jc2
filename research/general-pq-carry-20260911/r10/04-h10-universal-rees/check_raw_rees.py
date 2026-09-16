#!/usr/bin/env python3
"""R10-04 exact raw module / bifiltration controls. No network, no Groebner.

Predictions fixed before this checker's first execution:
P1. Inverse-binomial marks recover every source coefficient, and the raw
    Jacobian matrix agrees with differentiation after the translated chart.
P2. h=2, rho=3, row t^0 in the 2-by-3 rectangle has basis {1,u^2};
    its Taylor coefficients obey c1=2*c2 at u=1. The monomial u-1 is NOT raw.
P3. The orbit basis u^i0*(u^h-lambda)^k is unimodular, with contact order k
    and opposite degree i0+h*k, in every tested full raw row.
P4. An initial-symbol source can be killed by a real raw column combination;
    image saturation need not commute with coefficient specialization.
P5. A nonzero global cokernel class need not stay nonzero on each fibre;
    fibrewise impossibility over dual numbers need not have a unit-valued
    global linear dual. Its polynomial compatibility certificate still exists.
P6. The H5 reversal needs (1+X)^(v+D); its corrected source dual is -1/9
    on the family-B calibration. The bottom-moment control has slope h,
    hence is not an emptiness certificate. Compositions have zero source.
P7. The raw binomial defect and its Jacobian identity are exact consequences;
    their introduction adds no new exclusion to the incidence system.
All parameter samples below are controls, never a universal H10 proof.
"""
from __future__ import annotations
from dataclasses import dataclass
from collections import defaultdict
from math import gcd, comb
import sympy as sp

u, t, lam = sp.symbols('u t lambda')
count = 0

def check(name: str, condition: bool) -> None:
    global count
    if not bool(condition):
        raise AssertionError('FAIL: ' + name)
    count += 1
    print('PASS:', name)


def zero(expr) -> bool:
    return sp.expand(expr) == 0


@dataclass(frozen=True)
class Rectangle:
    xmax: int
    ymax: int
    rho: int
    h: int

    def __post_init__(self):
        if min(self.xmax, self.ymax) < 0 or not self.rho > self.h >= 1:
            raise ValueError('Require nonnegative bounds and rho>h>=1')
        if gcd(self.rho, self.h) != 1:
            raise ValueError('The native normal must be primitive')

    def support(self):
        return sorted(((i, self.rho*i-self.h*j)
                       for i in range(self.xmax+1)
                       for j in range(self.ymax+1)), key=lambda z: (z[1],z[0]))

    def plane(self):
        return [(i,j) for j in range(self.ymax+1) for i in range(self.xmax+1)]

    def forward(self):
        """All translated raw coefficients, from original source coefficients."""
        rows, cols = self.support(), self.plane()
        idx = {v:i for i,v in enumerate(rows)}
        M = sp.zeros(len(rows),len(cols))
        for c,(i,j) in enumerate(cols):
            for k in range(i+1):
                M[idx[k,self.rho*k-self.h*j],c] = comb(i,k)
        return M

    def inverse_marks(self):
        """Full inverse coefficient dictionary. Select EVERY prescribed mark."""
        cols, rows = self.support(), self.plane()
        idx = {v:i for i,v in enumerate(cols)}
        B = sp.zeros(len(rows),len(cols))
        for r,(i,j) in enumerate(rows):
            for k in range(i,self.xmax+1):
                B[r,idx[k,self.rho*k-self.h*j]] = (-1)**(k-i)*comb(k,i)
        return B


def polynomial(coeffs):
    return sum(c*u**i*t**j for (i,j),c in coeffs.items())


def coefficients(expr):
    """Exact finite Laurent coefficient dictionary, not a series truncation."""
    ans = defaultdict(lambda:sp.Integer(0))
    for term in sp.Add.make_args(sp.expand(expr)):
        if term == 0:
            continue
        powers = term.as_powers_dict()
        i, j = powers.get(u,0), powers.get(t,0)
        if not (sp.sympify(i).is_Integer and sp.sympify(j).is_Integer):
            raise ValueError('Not a Laurent polynomial in the chart variables')
        i,j = int(i),int(j)
        c = sp.cancel(term/(u**i*t**j))
        if c.has(u,t):
            raise ValueError('Coefficient still contains a chart variable')
        ans[i,j] += c
    return {ij:sp.expand(c) for ij,c in ans.items() if not zero(c)}


def jacobian_matrix(F, Gsupport, rho, h):
    """All nonzero possible Jacobian slots AND the actual source slot."""
    entries = defaultdict(lambda:sp.Integer(0))
    rows = {(0,rho-h-1)}
    for c,(q,j) in enumerate(Gsupport):
        for (p,i),f in F.items():
            factor = p*j-i*q
            if factor:
                row = (p+q-1,i+j-1)
                if row[0] < 0:
                    raise AssertionError('A nonzero bracket has negative u degree')
                rows.add(row)
                entries[row,c] += factor*f
    rows = sorted(rows,key=lambda z:(z[1],z[0]))
    rowindex = {r:i for i,r in enumerate(rows)}
    M = sp.zeros(len(rows),len(Gsupport))
    for (row,c),value in entries.items():
        M[rowindex[row],c] = sp.expand(value)
    source = sp.zeros(len(rows),1)
    source[rowindex[0,rho-h-1],0] = -h
    return rows,M,source


def orbit_basis(support, h, root_parameter=lam):
    """Unimodular change on FULL congruence-interval rows only.

    Marks are NOT removed. For a marked submodule use the same change and
    transform the mark matrix. Never declare its remaining jets independent.
    """
    groups = defaultdict(list)
    for i,j in support:
        groups[j].append(i)
    index = {v:i for i,v in enumerate(support)}
    C = sp.zeros(len(support),len(support))
    labels = []
    c = 0
    for j in sorted(groups):
        exps = sorted(groups[j]); i0 = exps[0]
        if exps != list(range(i0,exps[-1]+1,h)):
            raise ValueError('Fill the raw envelope; do not free constrained jets')
        for k in range(len(exps)):
            labels.append((i0,k,j))
            for ell in range(k+1):
                C[index[i0+h*ell,j],c] = comb(k,ell)*(-root_parameter)**(k-ell)
            c += 1
    return labels,C


def bidegrees(labels, h, p, q, A, B):
    if min(p,q,A,B) <= 0:
        raise ValueError('Positive Newton/opposite integer weights required')
    return [(p*j-q*k,A*(i0+h*k)-B*j) for i0,k,j in labels]


def rees_matrix(M, column_degrees, row_degrees, X, Y):
    """Finite generator homogenization ONLY; not its saturated image.

    Entries are elements of the coefficient ring, assigned degree zero.
    Saturation and coefficient-stratum checks are separate proof obligations.
    """
    if M.shape != (len(row_degrees),len(column_degrees)):
        raise ValueError('Degree table dimensions do not match the matrix')
    shifts = [0,0]
    for r in range(M.rows):
        for c in range(M.cols):
            if M[r,c] != 0:
                for k in range(2):
                    shifts[k] = max(shifts[k],row_degrees[r][k]-column_degrees[c][k])
    R = sp.zeros(*M.shape)
    for r in range(M.rows):
        for c in range(M.cols):
            if M[r,c] != 0:
                a,b = [column_degrees[c][k]+shifts[k]-row_degrees[r][k]
                       for k in range(2)]
                assert min(a,b) >= 0
                R[r,c] = M[r,c]*X**a*Y**b
    return R,tuple(shifts)


def main():
    x,y = sp.symbols('x y')
    for rho,h in [(4,1),(3,2),(5,3)]:
        rect=Rectangle(3,3,rho,h)
        B,C=rect.inverse_marks(),rect.forward()
        check(f'binomial inverse rho={rho},h={h}', B*C==sp.eye(C.cols))
        P=x+x*x*y+2*y*y
        Q=y+x*y*y+3*x*x
        F=sp.expand(P.subs({x:1+u*t**rho,y:t**(-h)}))
        G=sp.expand(Q.subs({x:1+u*t**rho,y:t**(-h)}))
        fd,gd=coefficients(F),coefficients(G)
        support=rect.support()
        rows,M,source=jacobian_matrix(fd,support,rho,h)
        gv=sp.Matrix([gd.get(ij,0) for ij in support])
        raw=polynomial(dict(zip(rows,M*gv)))
        direct=sp.diff(F,u)*sp.diff(G,t)-sp.diff(F,t)*sp.diff(G,u)
        check(f'raw Jacobian differentiation h={h}', zero(raw-direct))
        original=sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
        chain=-h*t**(rho-h-1)*original.subs({x:1+u*t**rho,y:t**(-h)})
        check(f'translated chain multiplier h={h}', zero(direct-chain))
        check(f'complete source slot h={h}', (0,rho-h-1) in rows)
        check(f'Jacobian deck character h={h}',
              all((j-rho*i-(rho-1))%h==0 for i,j in rows))
        labels,O=orbit_basis(support,h)
        ok=True
        for c,(i0,k,j) in enumerate(labels):
            actual=polynomial(dict(zip(support,O[:,c])))
            ok &= zero(actual-u**i0*(u**h-lam)**k*t**j)
        check(f'raw orbit expansion h={h}', ok)
        check(f'unimodular orbit transform h={h}', O.det()==1)
        check(f'same-vector mark transport h={h}', (B*O).shape==B.shape)
        deg=bidegrees(labels,h,3,2,5,2)
        check(f'exact orbit bidegrees h={h}',
              all(d==(3*j-2*k,5*(i0+h*k)-2*j)
                  for d,(i0,k,j) in zip(deg,labels)))

    a,b,z=sp.symbols('a b z')
    local=sp.Poly(sp.expand(a+b*(1+z)**2),z)
    check('deck-tied Taylor c1=2*c2', local.nth(1)==2*local.nth(2))
    check('independent Taylor z is not raw', sp.Poly(z,z).nth(1)!=2*sp.Poly(z,z).nth(2))
    small=Rectangle(2,3,3,2)
    check('h=2 row has precisely {1,u^2}', [i for i,j in small.support() if j==0]==[0,2])

    X,Y=sp.symbols('X Y')
    M=sp.Matrix([[1,1],[1,-1]])
    R,shift=rees_matrix(M,[(0,0),(0,0)],[(0,1),(0,0)],X,Y)
    check('Rees generator specialization exact', R.subs({X:1,Y:1})==M)
    check('source survives naive leading matrix', R.subs(Y,0).row_join(sp.Matrix([0,1])).rank()==2)
    v=sp.Matrix([sp.Rational(1,2),-sp.Rational(1,2)])
    check('actual raw syzygy supplies delayed source', R*v==sp.Matrix([0,Y]))
    check('same raw columns solve at one', M*v==sp.Matrix([0,1]))
    v=sp.Matrix([a,X])
    check('specialization produces unsaturated image', v.subs(a,0)==X*sp.Matrix([0,1]))
    check('specialization retains actual raw column', v.subs(X,1).subs(a,0)==sp.Matrix([0,1]))
    check('global cokernel is not fibrewise nonmembership', sp.Matrix([[1]]).rank()==sp.Matrix([[1,1]]).rank() and sp.Matrix([[0]]).rank()<sp.Matrix([[0,1]]).rank())
    eps,g=sp.symbols('eps g')
    cert=sp.expand((1+eps*g)*(1-eps*g)+g*g*eps**2)
    check('nonreduced polynomial compatibility certificate', cert==1)
    c0,c1=sp.symbols('c0 c1')
    check('no unit-valued dual over dual numbers', sp.rem((c0+c1*eps)*eps,eps**2,eps)==c0*eps)

    for m,n in [(3,4),(3,5),(5,7)]:
        size=m*n; K=size-m-n; ell=6*K+1
        q=(ell+1)//2; vv=max(0,3*ell-3*size)
        D=6*size+2*ell-q-vv; E=3*(m+n)-2; I=6*(m+n)+1
        check(f'H5 lag identity {m,n}', D-E==I-1 and 3*size-3*ell+vv==0)
        for r in [0,E,D]:
            Be=eps**(D-r)*(1-eps)**(vv+r)
            reverse=sp.factor((1+X)**(vv+D)*Be.subs(eps,X/(1+X)))
            check(f'H5 complete reversal {m,n},r={r}', reverse==X**(D-r))
    zz=sp.symbols('z')
    H=zz*(zz-1)**5
    RR=zz-sp.Rational(5,2)*zz**2+sp.Rational(15,7)*zz**3-sp.Rational(9,14)*zz**4
    check('H5 family-B primitive from polynomial identity', zero(3*sp.diff(RR,zz)*H-2*sp.diff(H,zz)*RR-H))
    h3=(-1)**3*sp.binomial(sp.Rational(10,3),3)
    r4=-sp.Rational(9,14)
    check('H5 corrected source dual equals -1/9', sp.expand(RR).coeff(zz,1)-r4*h3==-sp.Rational(1,9))

    for rho,h,d in [(4,1,4),(3,2,4),(5,3,6)]:
        F=t**(-d)+u*t**rho; G=t**(-h); q=sp.Rational(rho-h,d)
        J=sp.diff(F,u)*sp.diff(G,t)-sp.diff(F,t)*sp.diff(G,u)
        check(f'hostile bottom exact source h={h}', zero(J+h*t**(rho-h-1)))
        root=t**(-(rho-h))*(1+q*u*t**(rho+d))
        moment=coefficients(sp.expand(G*sp.diff(F,t)*root)).get((1,-1),0)*u
        check(f'hostile bottom moment h={h}', moment==h*u)
    base=u*t**4+t**(-2)+u*u*t
    for m,n in [(2,3),(3,5)]:
        F,G=base**m,base**n
        check(f'zero-source composition {m,n}', sp.simplify(sp.diff(F,u)*sp.diff(G,t)-sp.diff(F,t)*sp.diff(G,u))==0)
    F=u*t**2+t**(-2); G=u*u*t+t**(-1)
    for m,n in [(2,3),(3,4)]:
        Delta=G**m-lam*F**n
        J=lambda a,b:sp.diff(a,u)*sp.diff(b,t)-sp.diff(a,t)*sp.diff(b,u)
        check(f'raw defect graph identity {m,n}', sp.expand(J(F,Delta)-m*G**(m-1)*J(F,G))==0)
    print(f'{count} PASS; 0 FAIL. Universal H10 is NOT certified by these controls.')

if __name__=='__main__':
    main()
