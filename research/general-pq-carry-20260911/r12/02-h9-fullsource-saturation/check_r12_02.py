#!/usr/bin/env python3
"""Exact regressions for R12-02; finite tests are NOT universal H9 evidence.

Run: python3 check_r12_02.py [--json report.json]
Requires SymPy. No network access, floating point or external CAS is used.
The proof of the universal statements is in 001/002, not in this test list.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
import sympy as sp

z, t, x, y = sp.symbols('z t x y')
checks: list[str] = []

def exact_zero(expr: sp.Expr, label: str) -> None:
    if sp.cancel(sp.expand(expr)) != 0:
        raise AssertionError(f'{label}: nonzero residual {sp.factor(expr)}')
    checks.append(label)

def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)
    checks.append(label)

def contact_inverse(h: sp.Poly, k: sp.Poly, m: int, n: int,
                    D: int, rhs: sp.Poly) -> tuple[sp.Poly, sp.Poly]:
    """The triangular inverse of 001 over an exact calibration domain.

    This implementation verifies the contact hypothesis. In the general
    theorem C is a declared unit of the literal coefficient ring; tests
    use exact fields only as an independent finite arithmetic oracle.
    """
    if m < 1 or n < 1 or D < 1 or h.LC() != 1 or k.LC() != 1:
        raise ValueError('positive indices and monic h,k are required')
    p, q = h.degree(), k.degree()
    if p < 2 or q < 1 or n*p != m*q:
        raise ValueError('degree ratio or normalization is invalid')
    L = p+q
    if rhs.degree() > L-2:
        raise ValueError('rhs exceeds the complete contact output window')
    alpha, beta = m*D, n*D
    S = alpha+beta
    Cpoly = beta*h.diff()*k-alpha*h*k.diff()
    if Cpoly.is_zero or Cpoly.degree() != 0:
        raise ValueError('the COMPLETE contact Wronskian must be a nonzero constant')
    C = Cpoly.nth(0)
    ratio = sp.Rational(alpha, S)
    U = sp.Poly(0, z, domain=h.domain)
    numerator = (h*rhs).mul_ground(ratio)
    for j in range(L-1, -1, -1):
        pivot = sp.Rational(p)-ratio*j
        assert pivot != 0
        uj = -numerator.nth(p+j-1)/pivot
        monomial = sp.Poly(uj*z**j, z, domain=h.domain)
        U += monomial
        numerator += h.diff()*monomial-(h*monomial.diff()).mul_ground(ratio)
    f = numerator.quo_ground(C)
    g = (k.diff()*U+(k*(rhs-U.diff())).mul_ground(sp.Rational(beta,S))).quo_ground(C)
    if f.degree() > p-2 or g.degree() > q-1:
        raise AssertionError('the exact degree bounds failed')
    return f, g

def test_contact(h_expr: sp.Expr, k_expr: sp.Expr, m: int, n: int,
                 D: int, domain, name: str, matrix_check: bool = False) -> None:
    h = sp.Poly(h_expr,z,domain=domain)
    k = sp.Poly(k_expr,z,domain=domain)
    p,q = h.degree(),k.degree()
    N = p+q-1
    inverse_cols = []
    for j in range(N):
        rhs = sp.Poly(z**j,z,domain=domain)
        f,g = contact_inverse(h,k,m,n,D,rhs)
        # Independent oracle: differentiate the original Wronskian,
        # not the U,V reconstruction identities.
        residual = n*D*(f.diff()*k+h.diff()*g)-m*D*(f*k.diff()+h*g.diff())-rhs
        require(residual.is_zero, f'{name}: inverse column {j}')
        require(f.degree() <= p-2 and g.degree() <= q-1, f'{name}: degree column {j}')
        inverse_cols.append([f.nth(i) for i in range(p-1)]+[g.nth(i) for i in range(q)])
    if matrix_check:
        variables = sp.symbols('c:'+str(N))
        df = sum(variables[i]*z**i for i in range(p-1))
        dg = sum(variables[p-1+i]*z**i for i in range(q))
        e = sp.expand(n*D*(sp.diff(df,z)*k_expr+sp.diff(h_expr,z)*dg)
                     -m*D*(df*sp.diff(k_expr,z)+h_expr*sp.diff(dg,z)))
        M = sp.Matrix([[sp.expand(e).coeff(z,i).coeff(c) for c in variables] for i in range(N)])
        B = sp.Matrix.hstack(*(sp.Matrix(col) for col in inverse_cols))
        for i, residual in enumerate(M*B-sp.eye(N)):
            exact_zero(residual, f'{name}: direct matrix entry {i}')
        # A unit-ideal witness for the CONTACT Jacobian determinant only.
        C = sp.expand(n*D*sp.diff(h_expr,z)*k_expr-m*D*h_expr*sp.diff(k_expr,z))
        exact_zero(M.det()*(C*B).det()-C**N, f'{name}: determinant certificate')


def laurent_coeff(expr: sp.Expr, a: int) -> sp.Expr:
    return sp.expand(expr).coeff(t,a)

def chart(poly: sp.Expr, A: sp.Expr, R: int, H: int, scale=sp.Integer(1)) -> dict[tuple[int,int],sp.Expr]:
    expanded = sp.expand(poly.subs({x:A+scale*z*t**R,y:t**(-H)}, simultaneous=True))
    result: dict[tuple[int,int],sp.Expr] = {}
    for term in sp.Add.make_args(expanded):
        powers = term.as_powers_dict()
        a,k = int(powers.get(z,0)),int(powers.get(t,0))
        coefficient = sp.cancel(term/(z**a*t**k))
        result[a,k] = result.get((a,k),0)+coefficient
    return {index:sp.expand(value) for index,value in result.items() if sp.expand(value)!=0}

def decoder_coeff(a: int,k: int,A: sp.Expr,R: int,scale=sp.Integer(1)) -> sp.Expr:
    if a < 1:
        return sp.Integer(0)
    return a*scale**(-a)*laurent_coeff((-A)**(a-1),R*a-k)

def decode_x1(rows: dict[tuple[int,int],sp.Expr],A: sp.Expr,R: int,scale=sp.Integer(1)) -> sp.Expr:
    return sp.expand(sum(decoder_coeff(a,k,A,R,scale)*f for (a,k),f in rows.items()))

def lower_cofactor(a: int,k: int,ell: int,A: sp.Expr,Alo: sp.Expr,R: int,scale=sp.Integer(1)) -> sp.Expr:
    if a < 2:
        return sp.Integer(0)
    geom = sum((-A)**(a-2-i)*(-Alo)**i for i in range(a-1))
    return -a*scale**(-a)*laurent_coeff(geom,R*a-k-ell)


def source_tests() -> None:
    # Entire source columns, not selected radial prefixes.
    for tag,A,R,H,scale in [
        ('constant',sp.Integer(2),7,2,sp.Integer(1)),
        ('positive subcritical',1+t**3+2*t**7,7,2,sp.Integer(1)),
        ('Laurent subcritical',t**(-2)+3+t**5,5,3,sp.Integer(2)),
        ('boundary degree R',t**7,7,2,sp.Rational(3,2)),
    ]:
        for i in range(5):
            for j in range(5):
                rows=chart(x**i*y**j,A,R,H,scale)
                expected=sp.Integer(i==1 and j==0)
                exact_zero(decode_x1(rows,A,R,scale)-expected,f'{tag}: decoder source ({i},{j})')
                for (a,k) in rows:
                    if k<R:
                        exact_zero(decoder_coeff(a,k,A,R,scale),f'{tag}: low-row multiplier ({i},{j},{a},{k})')
    # A complete-column falsifier for truncating the decoder on pole centres.
    pole_rows=chart(x**2*y**6,t**12,7,2)
    high_part=sum(decoder_coeff(a,k,t**12,7)*v for (a,k),v in pole_rows.items() if k>=7)
    low_part=sum(decoder_coeff(a,k,t**12,7)*v for (a,k),v in pole_rows.items() if k<7)
    exact_zero(high_part-2,'pole-centre decoder: high prefix contributes 2')
    exact_zero(low_part+2,'pole-centre decoder: missing low row contributes -2')
    exact_zero(high_part+low_part,'pole-centre decoder: complete source coefficient is zero')
    # Explicit polynomial lift to the ideal of TWO high-centre coefficients.
    aa,bb=sp.symbols('aa bb')
    R,H=7,2
    Alo=1+t**3
    A=Alo+aa*t**12+bb*t**14
    Pvars=sp.symbols('p00 p10 p01 p26 p13')
    Qvars=sp.symbols('q00 q10 q01 q26 q13')
    source_basis=[1,x,y,x**2*y**6,x*y**3]
    P=sum(c*b for c,b in zip(Pvars,source_basis))
    Q=sum(c*b for c,b in zip(Qvars,source_basis))
    F,G=chart(P,A,R,H),chart(Q,A,R,H)
    kappa=sp.Symbol('kappa')
    pieces=[]
    psi=[]
    for tag,rows in [('P',F),('Q',G)]:
        hi=sum(decoder_coeff(a,k,A,R)*v for (a,k),v in rows.items() if k>=R)
        phis=[]
        for ell in (12,14):
            phis.append(sp.expand(sum(lower_cofactor(a,k,ell,A,Alo,R)*v
                                     for (a,k),v in rows.items() if k<R)))
        whole=decode_x1(rows,A,R)
        exact_zero(whole-hi-aa*phis[0]-bb*phis[1],f'{tag}: exact high-centre decomposition')
        pieces.append(hi)
        psi.append(phis)
    p10,p01=Pvars[1:3]
    q10,q01=Qvars[1:3]
    # Independent source determinant, evaluated only AFTER the complete polynomial is built.
    jac=sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
    E00=sp.expand(jac-kappa).coeff(x,0).coeff(y,0)
    certificate=q01*pieces[0]-p01*pieces[1]-E00
    certificate+=aa*(q01*psi[0][0]-p01*psi[1][0])+bb*(q01*psi[0][1]-p01*psi[1][1])
    exact_zero(certificate-kappa,'full native/source-centre kappa certificate')
    require(any(v!=0 for row in psi for v in row),'high-centre cofactors are not vacuous')
    # Nilpotent gluing identities, checked independently in abstract variables.
    u,A1,B1=sp.symbols('u A1 B1')
    for n in range(1,8):
        exact_zero(kappa**n-(u*sum(kappa**(n-1-j)*(kappa-u)**j for j in range(n))+(kappa-u)**n),
                   f'nilpotent lift identity exponent {n}')
    nilpoly=sp.Poly((aa*A1+bb*B1)**4,aa,bb)
    require(all(i>=2 or j>=3 for (i,j),co in nilpoly.terms()),'nilpotent (aa^2,bb^3) exponent 4')


def hostile_tests() -> None:
    beta=sp.Symbol('beta')
    rel=(36*beta-5)/54
    def red_b(expr):
        poly=sp.Poly(sp.expand(expr),beta)
        rem=poly.rem(sp.Poly(54*beta**2-36*beta+5,beta))
        return sp.expand(rem.as_expr())
    c=sp.Rational(4,3)
    d=sp.Rational(2,9)+sp.Rational(4,3)*beta
    ee=sp.Rational(4,9)*beta-sp.Rational(4,81)
    h=z**9+z**5+beta*z
    k=z**12+c*z**8+d*z**4+ee
    exact_zero(red_b(4*sp.diff(h,z)*k-3*h*sp.diff(k,z)-4*beta*ee),'R9 contact: both beta branches')
    v=x*y**4-1
    P=x**3*v**9+x**2*y*v**5+beta*x*y**2*v
    Q=x**4*v**12+c*x**3*y*v**8+d*x**2*y**2*v**4+ee*x*y**3
    jac=sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
    exact_zero(red_b(jac+beta*ee*x*y**4),'R9 COMPLETE native non-Keller source')
    require(sp.gcd(sp.Poly(beta*ee,beta),sp.Poly(54*beta**2-36*beta+5,beta)).degree()==0,
            'R9 source scalar nonzero on BOTH branches')
    residual=sp.expand((x*y**4-1).subs({x:1+t**16+z*t**11,y:t**(-4)},simultaneous=True))
    exact_zero(residual-z*t**(-5)-t**(-16),'R9 complete pulled-back residual')
    require(16>11,'R9 pole centre is NOT in the proved subcritical sector')
    # Genuine local Laurent full-source fixture: it must not be called descended.
    F=t**2*(z**2+1)
    G=t**3*(z**3+sp.Rational(3,2)*z)
    J=sp.diff(F,z)*sp.diff(G,t)-sp.diff(F,t)*sp.diff(G,z)
    exact_zero(J+3*t**4,'local full-source fixture')
    # The complete contact tangent image contains the affine constant source.
    hh=z**2+1
    kk=z**3+sp.Rational(3,2)*z
    ff=-sp.Rational(1,6)
    gg=-z/4
    exact_zero(3*(sp.diff(ff,z)*kk+sp.diff(hh,z)*gg)
               -2*(ff*sp.diff(kk,z)+hh*sp.diff(gg,z))-1,
               'contact determinant unit does not exclude constant tangent source')
    # A rational, not polynomial, original-source control retains EVERY source row.
    # x=t^8+z*t^6, y=t^-1 has determinant -t^4, hence kappa=3.
    zz=x*y**6-y**(-2)
    Pr=sp.expand(y**(-2)*(zz**2+1))
    Qr=sp.expand(y**(-3)*(zz**3+sp.Rational(3,2)*zz))
    Jr=sp.diff(Pr,x)*sp.diff(Qr,y)-sp.diff(Pr,y)*sp.diff(Qr,x)
    exact_zero(Jr-3,'rational pole-centre control: COMPLETE native Jacobian is 3')
    require(any(term.as_powers_dict().get(y,0)<0 for term in sp.Add.make_args(Pr)),
            'rational pole-centre control: P fails polynomial descent')
    require(any(term.as_powers_dict().get(y,0)<0 for term in sp.Add.make_args(Qr)),
            'rational pole-centre control: Q fails polynomial descent')
    exact_zero(Pr.subs({x:t**8+z*t**6,y:t**(-1)},simultaneous=True)-F,
               'rational pole-centre control: exact F pullback')
    exact_zero(Qr.subs({x:t**8+z*t**6,y:t**(-1)},simultaneous=True)-G,
               'rational pole-centre control: exact G pullback')
    ll=sp.Symbol('ll',nonzero=True)
    hs=sp.expand(ll**2*hh.subs(z,z/ll))
    ks=sp.expand(ll**3*kk.subs(z,z/ll))
    exact_zero(3*sp.diff(hs,z)*ks-2*hs*sp.diff(ks,z)+3*ll**4,
               'contact Kummer scaling: exponent p+q-1')
    # The R10-01 nonreduced deformation survives contact normalization.
    lam=sp.Symbol('lam')
    Fd=F+lam*(2*z**2-1)/3
    Gd=G+lam*t*z**3
    Jd=sp.expand(sp.diff(Fd,z)*sp.diff(Gd,t)-sp.diff(Fd,t)*sp.diff(Gd,z))
    exact_zero(Jd+3*t**4-sp.Rational(4,3)*lam**2*z**4,'nonreduced COMPLETE source residual')
    defect=sp.expand(Gd**2-Fd**3)
    expected=t**6*(-sp.Rational(3,4)*z**2-1)+lam*t**4
    exact_zero(sp.rem(defect-expected,lam**2,lam),'nonreduced COMPLETE defect modulo lam^2')
    require(sp.expand(Jd+3*t**4).coeff(lam,2)!=0,'contact etaleness does not remove quadratic source obstruction')
    # C=0 is a deliberately unlocalized negative control.
    try:
        contact_inverse(sp.Poly(z**2,z),sp.Poly(z**3,z),2,3,1,sp.Poly(1,z))
    except ValueError:
        checks.append('zero-source composition rejected before C inversion')
    else:
        raise AssertionError('zero source was incorrectly inverted')


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json',type=Path)
    args=parser.parse_args()
    a,c=sp.symbols('a c')
    domain=sp.QQ.frac_field(a,c)
    test_contact((z+c)**2+a,(z+c)**3+sp.Rational(3,2)*a*(z+c),2,3,1,domain,
                 'symbolic (2,3) translated contact',True)
    # Exact rational independent degree ratios, not only the H9 control.
    test_contact(z**2+1,z**5+sp.Rational(5,2)*z**3+sp.Rational(15,8)*z,2,5,3,sp.QQ,'(2,5),D=3',True)
    test_contact(z**3+1,z**4+sp.Rational(4,3)*z,3,4,1,sp.QQ,'(3,4)',True)
    # E=3 and both coefficient roots; not an all-(m,n,E) inference.
    field=sp.QQ.algebraic_field(sp.sqrt(6))
    for sign in (-1,1):
        b=(6+sign*sp.sqrt(6))/18
        test_contact(z**9+z**5+b*z,
                     z**12+sp.Rational(4,3)*z**8+(sp.Rational(2,9)+sp.Rational(4,3)*b)*z**4
                     +sp.Rational(4,9)*b-sp.Rational(4,81),3,4,1,field,
                     f'R9 (3,4),E=3,root {sign}')
    # Dual-number specialization of the symbolic translated family.
    eps=sp.Symbol('eps')
    hh=sp.Poly((z+c)**2+a,z,domain=domain)
    kk=sp.Poly((z+c)**3+sp.Rational(3,2)*a*(z+c),z,domain=domain)
    for j in range(4):
        f,g=contact_inverse(hh,kk,2,3,1,sp.Poly(z**j,z,domain=domain))
        residual=3*(sp.diff(f.as_expr(),z)*kk.as_expr()+sp.diff(hh.as_expr(),z)*g.as_expr()) \
                 -2*(f.as_expr()*sp.diff(kk.as_expr(),z)+hh.as_expr()*sp.diff(g.as_expr(),z))-z**j
        exact_zero(sp.series(residual.subs({a:1+eps,c:eps}),eps,0,2).removeO(),
                   f'dual-number contact inverse column {j}')
    source_tests()
    hostile_tests()
    report={'status':'PASS','checks':len(checks),'sympy_version':sp.__version__,
            'scope':'Exact finite regressions for the separately written universal algebra; NOT universal H9.',
            'universal_H9':'OPEN','independent_review':'NOT_RUN','repository_gate':'NOT_RUN',
            'checks_passed':checks}
    if args.json:
        args.json.write_text(json.dumps(report,indent=2)+'\n')
    print(f'PASS: {len(checks)} exact assertions. Universal H9 remains OPEN.')

if __name__=='__main__':
    main()
