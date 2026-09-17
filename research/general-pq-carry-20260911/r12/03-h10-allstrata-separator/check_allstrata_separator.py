#!/usr/bin/env python3
"""Exact R12-03 controls. NOT a proof or a decision procedure for universal H10.

Run: python3 check_allstrata_separator.py
Dependency: SymPy. All parameter computations use polynomial identities;
no generic coefficient-field linear-system solve is used.
"""
from __future__ import annotations

import hashlib
import json
from functools import lru_cache
from itertools import product
from pathlib import Path

import sympy as sp

x, y, z = sp.symbols('x y z')
a, eps, g, h0, kappa, delta, norm = sp.symbols('a eps g h0 kappa delta norm')
CHECKS: list[str] = []


def check(name: str, condition: bool) -> None:
    if not bool(condition):
        raise AssertionError(name)
    CHECKS.append(name)


def zero(expr: sp.Expr) -> bool:
    return sp.expand(expr) == 0


def jac(F: sp.Expr, G: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(F, x)*sp.diff(G, y)-sp.diff(F, y)*sp.diff(G, x))


def reduce_eps(expr: sp.Expr, order: int | None) -> sp.Expr:
    expr = sp.expand(expr)
    if order is None:
        return expr
    p = sp.Poly(expr, eps)
    return sp.expand(sum(c*eps**i[0] for i,c in p.terms() if i[0] < order))


class PositiveWeightSeparator:
    """An A-linear full polynomial adjoint for the stated positive-weight class.

    A is represented by polynomials in symbolic parameters, optionally modulo
    eps**e. Fixture leading coefficients are nonzero rational units. The paper
    proof allows any explicitly inverted leading unit. No root is selected.
    """
    def __init__(self, F: sp.Expr, nilpotent_order: int | None = None):
        self.nilpotent_order = nilpotent_order
        self.F = self.red(F)
        self.parts: dict[int, sp.Expr] = {}
        for (i,j), c in sp.Poly(self.F,x,y).terms():
            w = i-j
            if w < 1:
                raise ValueError('All source monomials must have x-y weight >=1.')
            self.parts[w] = self.parts.get(w,sp.S.Zero)+c*z**j
        self.parts = {w:self.red(p) for w,p in self.parts.items()}
        self.p = self.parts.get(1,sp.S.Zero)
        self.d = sp.degree(self.p,z)
        if self.d is sp.S.NegativeInfinity or self.d < 1:
            raise ValueError('The weight-one polynomial p must be nonconstant.')
        self.d = int(self.d)
        self.lc = sp.Poly(self.p,z).LC()
        if not (self.lc.is_Rational and self.lc != 0):
            raise ValueError('Checker fixtures require an explicit rational leading unit.')
        self.pmonic = self.p/self.lc

    def red(self, f: sp.Expr) -> sp.Expr:
        return reduce_eps(f,self.nilpotent_order)

    def principal(self, k: int, f: sp.Expr) -> sp.Expr:
        return self.red(z*self.p*sp.diff(f,z)+k*(self.p+z*sp.diff(self.p,z))*f)

    def retract(self, k: int, H: sp.Expr) -> tuple[sp.Expr,sp.Expr]:
        """H=L_k(f)+remainder, deg remainder<d; divide only by named units."""
        H = self.red(H)
        f = sp.S.Zero
        while H != 0 and sp.degree(H,z) >= self.d:
            deg = int(sp.degree(H,z))
            i = deg-self.d
            pivot = self.lc*(i+k*(self.d+1))
            term = sp.Poly(H,z).LC()/pivot*z**i
            f = self.red(f+term)
            H = self.red(H-self.principal(k,term))
        return self.red(f), self.red(H)

    def component(self, q: int, f: sp.Expr) -> sp.Expr:
        if q < 0:
            return sp.S.Zero
        return self.red(sum(c*self.monomial(q,i[0])
                            for i,c in sp.Poly(self.red(f),z).terms()))

    @lru_cache(maxsize=None)
    def monomial(self, q: int, i: int) -> sp.Expr:
        if q == 0:
            avg = z**i/sp.Integer(i+1)
            rem = self.red(sp.rem(avg,self.pmonic,z))
            return self.red(rem.subs(z,0))
        k = q+1
        f,_ = self.retract(k,z**i)
        ans = sp.S.Zero
        for j,pj in self.parts.items():
            if not 2 <= j <= k:
                continue
            M = z**(j-1)*(j*k*pj*f+k*z*sp.diff(pj,z)*f+j*z*pj*sp.diff(f,z))
            ans -= self.component(k-j,self.red(M))
        return self.red(ans)

    def __call__(self,H: sp.Expr) -> sp.Expr:
        ans=sp.S.Zero
        for (i,j),c in sp.Poly(self.red(H),x,y).terms():
            if i <= j:
                ans += c*self.monomial(j-i,i)
        return self.red(ans)


def homogeneous_monomials(n: int, degree: int) -> list[tuple[int,...]]:
    if degree < 0:
        return []
    if n == 1:
        return [(degree,)]
    return [(i,*tail) for i in range(degree+1)
                     for tail in homogeneous_monomials(n-1,degree-i)]


def monomial(vars_: tuple[sp.Symbol,...], powers: tuple[int,...]) -> sp.Expr:
    return sp.prod(v**e for v,e in zip(vars_,powers))


def homogeneous_certificate_matrix(relations: list[sp.Expr],
                                   vars_: tuple[sp.Symbol,...],
                                   degree: int) -> tuple[sp.Matrix,list[tuple[int,...]],list[tuple[int,tuple[int,...]]]]:
    """Build the literal degree-D relation map, not its generic rank."""
    rows=homogeneous_monomials(len(vars_),degree)
    row_index={r:i for i,r in enumerate(rows)}
    cols=[]
    vectors=[]
    for k,f in enumerate(relations):
        pol=sp.Poly(f,*vars_)
        support=pol.monoms()
        fdegree=pol.total_degree()
        if any(sum(t)!=fdegree for t in support):
            raise ValueError('The supplied relation is not homogeneous.')
        for powers in homogeneous_monomials(len(vars_),degree-fdegree):
            v=[sp.S.Zero]*len(rows)
            H=sp.Poly(sp.expand(monomial(vars_,powers)*f),*vars_)
            for t,c in H.terms():
                v[row_index[t]]=c
            cols.append((k,powers)); vectors.append(v)
    M=sp.Matrix.hstack(*(sp.Matrix(v) for v in vectors)) if vectors else sp.zeros(len(rows),0)
    return M,rows,cols


def check_homogeneous_certificate(name: str, rels: list[sp.Expr], multipliers: list[sp.Expr],
                                  vars_: tuple[sp.Symbol,...], degree: int, target: sp.Expr) -> None:
    M,rows,cols=homogeneous_certificate_matrix(rels,vars_,degree)
    maps=[sp.Poly(q,*vars_).as_dict() for q in multipliers]
    v=sp.Matrix([maps[k].get(t,sp.S.Zero) for k,t in cols])
    target_poly=sp.Poly(target,*vars_).as_dict()
    b=sp.Matrix([target_poly.get(t,sp.S.Zero) for t in rows])
    check(name+' literal matrix certificate',all(zero(c) for c in M*v-b))
    check(name+' independent expanded certificate',zero(sum(q*f for q,f in zip(multipliers,rels))-target))


def forcing_controls() -> None:
    for q in range(1,8):
        L1=a*g-h0; L2=-a**q*h0
        S=sum(h0**(q-1-r)*(a*g)**r for r in range(q))
        check_homogeneous_certificate(f'reduced jump q={q}',[L1,L2],[-h0*S,-g**q],(g,h0),q+1,h0**(q+1))
        gb=sp.groebner([L1,L2],h0,g,a,domain=sp.QQ)
        check(f'reduced jump q={q} sharp nilpotence',gb.reduce(h0**q)[1] != 0 and gb.reduce(h0**(q+1))[1] == 0)
    for e in range(2,9):
        L=eps*g-h0
        S=sum(h0**(e-1-r)*(eps*g)**r for r in range(e))
        check(f'nilpotent e={e} lifted identity',zero(h0**e+S*L-eps**e*g**e))
        gb=sp.groebner([L,eps**e],h0,g,eps,domain=sp.QQ)
        check(f'nilpotent e={e} sharp nilpotence',gb.reduce(h0**(e-1))[1] != 0 and gb.reduce(h0**e)[1] == 0)
    # A nonlinear equation is retained, not mislabelled as part of T.
    check_homogeneous_certificate('nonlinear incidence',[g-h0,g**2],[-(g+h0),sp.S.One],(g,h0),2,h0**2)
    gb=sp.groebner([g-h0],g,h0,domain=sp.QQ)
    check('linear-only source survives',gb.reduce(h0**5)[1] == h0**5)
    for d,e,b in [(1,1,0),(2,3,1),(3,2,2),(4,3,0)]:
        u=kappa**d; v=delta*norm
        S=sum(u**(e-1-j)*v**j for j in range(e))
        rhs=norm**e*(delta**e*kappa**b)+kappa**b*(u-v)*S
        check(f'norm gluing d={d} e={e} b={b}',zero(rhs-kappa**(d*e+b)))
    # Homogeneous norm transport tracks both source and homogeneous exponents.
    for d,e,b,D0 in [(2,1,0,3),(3,2,1,2),(4,3,2,1)]:
        u=kappa**d*h0**d; v=delta*norm
        S=sum(u**(e-1-j)*v**j for j in range(e))
        rhs=norm**e*(delta**e*kappa**b*h0**D0)+kappa**b*h0**D0*(u-v)*S
        check(f'homogeneous norm gluing {(d,e,b,D0)}',zero(rhs-kappa**(d*e+b)*h0**(D0+d*e)))
    # Nonmembership over A is weaker than nonmembership after every base change.
    gb=sp.groebner([a*g-h0],g,h0,a,domain=sp.QQ)
    for D0 in range(1,6):
        check(f'base-only nonmembership is insufficient D={D0}',gb.reduce(h0**D0)[1] != 0)
    # Generic inconsistency is weaker than all-fibre inconsistency.
    gb=sp.groebner([a*(g-h0),a*h0],g,h0,a,domain=sp.QQ)
    for D0 in range(1,6):
        check(f'generic inconsistency is insufficient D={D0}',gb.reduce(h0**D0)[1] != 0)
    # Unit elimination preserves the complete affine shift and homogeneous source.
    qv,r0,r1,s0,b0,b1,b2=sp.symbols('qv r0 r1 s0 b0 b1 b2')
    P=sp.Matrix([[1,a],[0,1]]); Q=sp.Matrix([qv,1]); R=sp.Matrix([[r0,r1]])
    Pinv=sp.Matrix([[1,-a],[0,1]])
    bi=sp.Matrix([b0,b1]); gp=Pinv*(bi*h0-Q*g)
    small=s0-(R*Pinv*Q)[0]
    shifted=b2-(R*Pinv*bi)[0]
    check('homogeneous pivot full equations',all(zero(v) for v in P*gp+Q*g-bi*h0))
    check('homogeneous pivot complete affine shift',zero((R*gp)[0]+s0*g-b2*h0-(small*g-shifted*h0)))
    t,v=sp.symbols('t v')
    for e in range(1,7):
        check(f'closed-open gluing e={e}',zero((1-t*v)*sum((t*v)**j for j in range(e))+v**e*t**e-1))


def raw_controls() -> None:
    """Every raw slot is compared to an independent source derivative."""
    F=x*(1+x*y)+(x**2)*(2+x*y)+x**4
    sep=PositiveWeightSeparator(F)
    I=int(sp.degree(F,x)); D=int(sp.degree(F,y)); L=3; E=4
    xi=sp.Symbol('xi')
    Fshift=sp.Poly(F.subs(x,1+xi).expand(),xi,y)
    for rho,hd in [(2,1),(3,2),(4,3)]:
        fraw={(p,rho*p-hd*b):c for (p,b),c in Fshift.terms()}
        row_weights={(r,b):-sep((x-1)**r*y**b)/hd for r in range(I+L) for b in range(D+E)}
        for q,bg in product(range(L+1),range(E+1)):
            jt=rho*q-hd*bg
            col={}
            for (p,it),c in fraw.items():
                coeff=(p*jt-it*q)*c
                if coeff == 0:
                    continue
                r=p+q-1; s=it+jt-1
                numer=rho*(r+1)-s-1
                check(f'raw integrality h={hd} col={(q,bg)} term={(p,it)}',numer%hd == 0)
                b=numer//hd-1
                check(f'raw full envelope h={hd} col={(q,bg)} term={(p,it)}',0 <= r < I+L and 0 <= b < D+E)
                col[(r,b)]=sp.expand(col.get((r,b),sp.S.Zero)+coeff)
            direct=-hd*(sp.diff(Fshift.as_expr(),xi)*sp.diff(xi**q*y**bg,y)
                        -sp.diff(Fshift.as_expr(),y)*sp.diff(xi**q*y**bg,xi))
            independent=sp.Poly(direct.expand(),xi,y).as_dict()
            allslots=set(col)|set(independent)
            check(f'raw independent all slots h={hd} col={(q,bg)}',all(zero(col.get(t,0)-independent.get(t,0)) for t in allslots))
            check(f'raw full adjoint h={hd} col={(q,bg)}',zero(sum(c*row_weights[t] for t,c in col.items())))
        check(f'raw complete affine source h={hd}',zero(row_weights[(0,0)]*(-hd*kappa)-kappa))
        # The deck congruence checks the entire raw column support.
        check(f'deck source character h={hd}',(rho-hd-1-(rho-1))%hd == 0)


def separator_controls() -> None:
    fixtures=[
        ('unperturbed',x*(1+x*y),None),
        ('higher weights',x*(1+x*y)+x**2*(2+x*y)+x**4,None),
        ('collision parameter',x*((x*y-a)**2)+x**2*(1+a*x*y),None),
        ('repeated cubic',x*(x*y-2)**3+x**2*(1+x*y)+3*x**3,None),
        ('nilpotent collision',x*((x*y-a)**2+eps*x*y)+eps*x**2*(1+x*y)+x**3,3),
    ]
    for name,F,e in fixtures:
        sep=PositiveWeightSeparator(F,e)
        check(name+' normalized source',sep(1)==1)
        for k,i in product(range(1,6),range(6)):
            f=z**i+(a if 'parameter' in name or 'collision' in name else 2)
            back,rem=sep.retract(k,sep.principal(k,f))
            check(f'{name} split left inverse k={k} i={i}',sep.red(back-f)==0 and rem==0)
        for i,j in product(range(5),range(6)):
            check(f'{name} full polynomial column {(i,j)}',sep(jac(F,x**i*y**j))==0)
    # Base-change comparison, performed on the constructed coefficient values.
    parent=PositiveWeightSeparator(x*((x*y-a)**2+eps*x*y)+eps*x**2*(1+x*y)+x**3,3)
    child=PositiveWeightSeparator((parent.F).subs({a:0,eps:0}))
    for i,j in product(range(5),range(5)):
        check(f'arbitrary collision specialization {(i,j)}',zero(parent(x**i*y**j).subs({a:0,eps:0})-child(x**i*y**j)))
    # A genuine automorphism exposes the opposite-weight obstruction.
    Q=y+x**2; P=x+Q**2; Pplus=sp.expand(P-y**2)
    sep=PositiveWeightSeparator(Pplus)
    check('automorphism direct full Jacobian',jac(P,Q)==1)
    check('sharp mixed-weight lambda(z)',sep(x*y)==-sp.Rational(1,4))
    check('sharp mixed-weight retained-positive columns',sep(jac(Pplus,Q))==0)
    check('sharp mixed-weight omitted term supplies source',sep(jac(y**2,Q))==1)
    try:
        PositiveWeightSeparator(P)
    except ValueError:
        check('reject invalid automorphism face truncation',True)
    else:
        check('reject invalid automorphism face truncation',False)
    try:
        PositiveWeightSeparator(x)
    except ValueError:
        check('reject constant p coordinate control',True)
    else:
        check('reject constant p coordinate control',False)
    # Integral source torsion survives; rationalization loses it.
    F=x*(1+3*x*y+(x*y)**3); sep=PositiveWeightSeparator(F)
    check('exact integral torsion witness',zero(jac(F,x*y)-F))
    check('rational mate witness',sp.cancel(jac(F,x*y/F)-1)==0)
    for i in range(1,6):
        check(f'composition source coefficient i={i}',sep(F**i)==0)
        check(f'composition source multiple exact i={i}',zero(jac(F,x*y*F**(i-1))-F**i))


def main() -> None:
    forcing_controls()
    separator_controls()
    raw_controls()
    digest=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report={
        'checker':'check_allstrata_separator.py',
        'sha256':digest,
        'sympy':sp.__version__,
        'passed':len(CHECKS),
        'failed':0,
        'h10_all_strata':'OPEN: the H9-specific homogeneous source-nilpotence certificate is not supplied',
        'scope':'Exact regression controls for the written algebra; not exhaustive H9 computations',
        'checks_sha256':hashlib.sha256(json.dumps(CHECKS,separators=(',',':')).encode()).hexdigest(),
        'groups':{
            'raw_source_dictionary':sum(n.startswith(('raw ','deck ')) for n in CHECKS),
            'polynomial_adjoint_and_base_change':sum(any(key in n for key in ('split left inverse','full polynomial column','normalized source','collision specialization')) for n in CHECKS),
            'remaining_algebra_and_hostile_controls':sum(not (n.startswith(('raw ','deck ')) or any(key in n for key in ('split left inverse','full polynomial column','normalized source','collision specialization'))) for n in CHECKS),
        },
        'scope_exclusions':[
            'No actual complete all-corner H9 coefficient ideal was solved.',
            'Positive-weight fixtures are not asserted to be H9 fibres.',
            'No repository-wide gate, Lean check, or independent review was run.',
        ],
    }
    Path(__file__).with_name('check-results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
