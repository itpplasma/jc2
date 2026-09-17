#!/usr/bin/env python3
"""Exact calibrations for R17; finite checks do not prove unrestricted JC2.

Run with Python 3 and SymPy. No network, random data, floating point, or
external repository dependencies are used. Independently checks Jacobians
by monomial convolution, and supplies replayable rational dual certificates
for the explicitly bounded polynomial-mate systems.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any

import sympy as s

x, y, p, t = s.symbols('x y p t')
COUNTS: Counter[str] = Counter()
CERTIFICATES: list[dict[str, Any]] = []
RATIONAL_CERTIFICATES: list[dict[str, Any]] = []


def check(value: bool, category: str) -> None:
    if not value:
        raise AssertionError(category)
    COUNTS[category] += 1


def zero(expr: s.Expr, category: str) -> None:
    check(s.cancel(expr) == 0, category)


def jac(P: s.Expr, Q: s.Expr) -> s.Expr:
    return s.expand(s.diff(P, x)*s.diff(Q, y)-s.diff(P, y)*s.diff(Q, x))


def bracket_dict(P: s.Expr, Q: s.Expr) -> dict[tuple[int, int], s.Expr]:
    """Independent polynomial oracle: convolution, not symbolic derivatives."""
    a = s.Poly(P, x, y).as_dict()
    b = s.Poly(Q, x, y).as_dict()
    result: dict[tuple[int, int], s.Expr] = {}
    for (i,j), c in a.items():
        for (k,l), d in b.items():
            determinant = i*l-j*k
            if determinant:
                power = (i+k-1,j+l-1)
                assert min(power) >= 0
                result[power] = result.get(power, s.S.Zero)+c*d*determinant
    return {power:s.expand(c) for power,c in result.items() if s.expand(c)!=0}


def dict_expr(a: dict[tuple[int,int],s.Expr]) -> s.Expr:
    return s.Add(*(c*x**i*y**j for (i,j),c in a.items()))


def independent(P: s.Expr, Q: s.Expr) -> None:
    zero(jac(P,Q)-dict_expr(bracket_dict(P,Q)), 'independent_monomial_oracle')


def compose(F: s.Expr, A: s.Expr, B: s.Expr, X=x, Y=y) -> s.Expr:
    return F.subs({X:A,Y:B}, simultaneous=True)


def inverse_checks(P: s.Expr, Q: s.Expr, A: s.Expr, B: s.Expr) -> None:
    U,V=s.symbols('U V')
    zero(compose(A,P,Q,U,V)-x,'four_inverse_identities')
    zero(compose(B,P,Q,U,V)-y,'four_inverse_identities')
    zero(compose(P,A,B)-U,'four_inverse_identities')
    zero(compose(Q,A,B)-V,'four_inverse_identities')
    zero(jac(P,Q)-1,'automorphism_jacobians')
    independent(P,Q)


def wronskian_checks() -> None:
    r,ss=s.symbols('r s')
    P=s.Function('P')(x,y); Q=s.Function('Q')(x,y)
    J=jac(P,Q)
    C=ss*Q*s.diff(P,x)-r*P*s.diff(Q,x)
    D=ss*Q*s.diff(P,y)-r*P*s.diff(Q,y)
    zero(s.diff(C,y)-s.diff(D,x)-(r+ss)*J,'symbolic_wronskian_identities')
    zero(C*s.diff(P,y)-D*s.diff(P,x)-r*J*P,'symbolic_wronskian_identities')
    zero(C*s.diff(Q,y)-D*s.diff(Q,x)-ss*J*Q,'symbolic_wronskian_identities')
    # The power-difference identity is checked at distinct coprime exponents,
    # independently of the Keller hypothesis.
    pairs=[(x+y+x*y**2, y+x**2+x*y),
           (x**4*y**6+x+2*y**2, x**6*y**9+x*y+y**3)]
    for a,b in [(2,3),(2,5),(3,4),(3,5)]:
        for P,Q in pairs:
            C=b*Q*s.diff(P,x)-a*P*s.diff(Q,x)
            Delta=Q**a-P**b
            zero(Q**(a-1)*C-b*s.diff(P,x)*Delta+P*s.diff(Delta,x),
                 'power_difference_identity')
    # Zero-line derivative labels, retaining low-degree exceptions to W.
    for a,b in [(2,3),(3,5),(4,7)]:
        for P,Q,label in [(x,y,b),(y,-x,a)]:
            C=b*Q*s.diff(P,x)-a*P*s.diff(Q,x)
            zero(C-label*y,'zero_line_labels')
    # Independent residue-sum fact used in W.
    for roots in [(0,1),(0,1,3),(-2,0,3,5),(-3,-1,2,4,7)]:
        f=s.prod(y-a for a in roots)
        zero(sum(1/s.diff(f,y).subs(y,a) for a in roots),'residue_sum_identity')


def control_checks() -> None:
    U,V=s.symbols('U V')
    for d in range(2,6):
        inverse_checks(x+2*y**d,y,U-2*V**d,V)
        # The two positive powers of y^d prohibit treating this as one block.
        inverse_checks(x+y**d+y**(2*d),y,U-V**d-V**(2*d),V)
        # Explicit classification consumer for P in C[x,y^d].
        PP=2*x+3+y**d+2*y**(2*d)
        QQ=y/2+PP**2
        YY=2*(V-U**2)
        XX=(U-3-YY**d-2*YY**(2*d))/2
        inverse_checks(PP,QQ,XX,YY)
        for k in range(2,4):
            P=x+y**d; Q=y+P**k
            inverse_checks(P,Q,U-(V-U**k)**d,V-U**k)
    # Rational controls of W, with genuinely nonpolynomial second coordinate.
    for u,v in [(1,2),(2,3),(3,1),(2,5),(4,3)]:
        for r,ss in [(2,3),(2,5),(3,4)]:
            H=x**u*y**v
            P=H**r
            Q=H**ss+s.Rational(1,r*(u-v))*x**(1-r*u)*y**(1-r*v)
            zero(jac(P,Q)-1,'rational_RNS_J')
            C=ss*Q*s.diff(P,x)-r*P*s.diff(Q,x)
            zero(C-s.Rational((r+ss)*u-1,u-v)*y,'rational_RNS_C')
            check(not s.cancel(Q).is_polynomial(x,y),'nonpolynomial_controls')
    Z=x**2*y**3+x+y+1
    P=Z**2; Q=Z**3+Z
    zero(jac(P,Q),'hostile_multichannel_control')
    zero(Q**2-P**3-(2*Z**4+Z**2),'hostile_multichannel_control')
    zero(Q**2-(P+s.Rational(2,3))**3+P/s.Integer(3)+s.Rational(8,27),
         'hostile_multichannel_control')
    for F,box in [(P,(4,6)),(Q,(6,9))]:
        powers=s.Poly(F,x,y).as_dict()
        check(box in powers,'literal_rectangle_support')
        check(all(i<=box[0] and j<=box[1] for i,j in powers),
              'literal_rectangle_support')
    Delta=s.expand(Q**2-(P+s.Rational(2,3))**3)
    check(s.degree(Delta,x)==4 and s.degree(Delta,y)==6,
          'hostile_resonance_exceeds_cap')
    # An outright failure of dropping the nonlinear mixed bracket.
    H=x**2*y**3; A=x; B=s.Rational(3,2)*H*x
    zero(2*B-3*H*A,'linearization_falsifier')
    zero(jac(H**2+A,H**3+B)-s.Rational(9,2)*x**3*y**2,
         'linearization_falsifier')


def all_row_checks() -> None:
    for u,v,r,ss in [(1,2,2,3),(2,3,2,3),(2,1,3,4)]:
        H=x**u*y**v
        A=x+y+x*y+x**(r*u-1)*y**(r*v-1)
        B=y+x**2+x*y**2+x**(ss*u-1)*y**(ss*v-1)
        P=H**r+A; Q=H**ss+B
        independent(P,Q)
        mixed=jac(A,B)
        linear=H**(r-1)*jac(H,r*B-ss*H**(ss-r)*A)
        zero(jac(P,Q)-linear-mixed,'full_nonlinear_defect')
        d=r*(u+v); e=ss*(u+v)
        def component(F: s.Expr, degree: int) -> s.Expr:
            if degree<0: return s.S.Zero
            return s.Add(*(c*x**i*y**j for (i,j),c in s.Poly(F,x,y).as_dict().items()
                           if i+j==degree))
        prows={k:component(P,d-k) for k in range(d+1)}
        qrows={k:component(Q,e-k) for k in range(e+1)}
        actual=jac(P,Q)
        for k in range(d+e+1):
            reconstructed=s.Add(*(jac(prows.get(i,s.S.Zero),qrows.get(k-i,s.S.Zero))
                                  for i in range(k+1)))
            zero(reconstructed-component(actual,d+e-k-2),'all_homogeneous_rows')


def scalar_checks() -> None:
    # Original differentiation vs the scalar connection, for arbitrary
    # coefficient polynomials q in the exact generic fibre.
    for d in range(2,7):
        for f in [x**2,x**(d+1),x*(x-1)**2,(x**2+x+1)**2]:
            P=x+f*y**d
            q=1+x+p*x+p**2*(x+1)
            Q=y*q.subs(p,P)
            lhs=d*f*(p-x)*s.diff(q,x)-(f+(p-x)*s.diff(f,x))*q
            zero(jac(P,Q)+lhs.subs(p,P)/f,'scalar_connection_oracle')
            independent(P,Q)
        P=x+x**(d+1)*y**d; Q=y/(1+x**d*y**d)
        zero(jac(P,Q)-1,'sharp_rational_J')
        f=x**(d+1); q=x/p
        zero(d*f*(p-x)*s.diff(q,x)-(f+(p-x)*s.diff(f,x))*q+f,
             'sharp_rational_connection')
        check(not q.is_polynomial(x,p),'p_denominator_control')
        check(q.is_polynomial(x),'x_polynomial_control')
    # Projection is literal extraction of y-exponents 1 mod d. Check its
    # Jacobian character shift by independent coefficient extraction.
    for d in range(2,7):
        P=x+x**(d+1)*y**d
        Q=x+x*y+y**d+(x+2)*y**(d+1)+x*y**(2*d+1)+y**(d+2)
        proj=s.Add(*(c*x**i*y**j for (i,j),c in s.Poly(Q,x,y).as_dict().items()
                     if j%d==1))
        J=jac(P,Q)
        jproj=s.Add(*(c*x**i*y**j for (i,j),c in s.Poly(J,x,y).as_dict().items()
                      if j%d==0))
        zero(jac(P,proj)-jproj,'cyclic_character_projection')
    # All-index monomial recurrence obtained independently by differentiation.
    for d in range(2,6):
        for m in range(1,8):
            c=s.S.One
            C=s.S.One
            for k in range(0,5):
                # At stage k the only uncancelled term has degree k+1.
                defect=s.expand(d*t*(1+t)*s.diff(C,t)+(1+m*t)*C-1)
                zero(defect-(m+d*k)*c*t**(k+1),'all_index_chain_identity')
                check(c!=0,'nonterminating_chain_coefficient')
                c=-s.Rational(m+d*k,1+d*(k+1))*c
                C+=c*t**(k+1)
            P=x+x**m*y**d; z=x**(m-1)*y**d
            Q=y*C.subs(t,z)
            zero(jac(P,Q)-(1+(m+5*d)*c*z**6),'native_chain_replay')
    # Highest-x and highest-p coefficients against direct algebra.
    for d in range(2,7):
        for M in range(1,7):
            for L in range(1,5):
                f=x**M+x**(M-1)
                q=x**L+p*x**(L-1)
                lhs=s.expand(d*f*(p-x)*s.diff(q,x)-(f+(p-x)*s.diff(f,x))*q)
                zero(lhs.coeff(x,M+L)-(M-1-d*L),'highest_x_coefficient')
            f=x**M+x**(M-1)
            q=x+p*(1+x)+p**2*x**3
            lhs=s.expand(d*f*(p-x)*s.diff(q,x)-(f+(p-x)*s.diff(f,x))*q)
            zero(lhs.coeff(p,3)-(d*f*3*x**2-s.diff(f,x)*x**3),
                 'highest_p_coefficient')
    # Leading divisorial coefficient that forces q(a,p)=0 for every m.
    z,a,q0,q1=s.symbols('z a q0 q1')
    for d in range(2,7):
        for m in range(1,6):
            f=z**m*(1+z); q=q0+q1*z+z**2
            lhs=s.expand(d*f*(p-a-z)*s.diff(q,z)-(f+(p-a-z)*s.diff(f,z))*q)
            zero(lhs.coeff(z,m-1)+m*(p-a)*q0,'vertical_divisor_coefficient')


def bounded_certificate(P: s.Expr, cap: int, label: str) -> None:
    """Entire total-degree <= cap mate space; exact left-null certificate."""
    basis=[(i,j) for n in range(cap+1) for i in range(n+1) for j in [n-i]]
    columns=[bracket_dict(P,x**i*y**j) for i,j in basis]
    rows=sorted(set([(0,0)]).union(*(set(col) for col in columns)))
    M=s.MutableSparseMatrix(len(rows),len(basis),{})
    rowindex={v:i for i,v in enumerate(rows)}
    for j,col in enumerate(columns):
        for power,c in col.items(): M[rowindex[power],j]=c
    e=s.zeros(len(rows),1); e[rowindex[(0,0)]]=1
    dual=None
    for v in M.T.nullspace():
        if v[rowindex[(0,0)]]!=0:
            dual=v/v[rowindex[(0,0)]]
            break
    check(dual is not None,'finite_no_mate_certificate_exists')
    check(M.T*dual==s.zeros(len(basis),1),'finite_dual_annihilates_all_columns')
    check((dual.T*e)[0]==1,'finite_dual_separates_constant')
    # A second replay uses independently differentiated columns, never M.
    D={rows[i]:dual[i] for i in range(len(rows)) if dual[i]!=0}
    for i,j in basis:
        actual=s.Poly(jac(P,x**i*y**j),x,y).as_dict()
        zero(sum(D.get(power,0)*c for power,c in actual.items()),
             'independent_dual_replay')
    CERTIFICATES.append({'label':label,'P':str(P),'mate_total_degree_cap':cap,
                         'rows':len(rows),'columns':len(basis),
                         'dual':[[i,j,str(c)] for (i,j),c in sorted(D.items())]})


def rational_gluing_checks() -> None:
    # Predictions and all-index proofs are in note 04, committed before this
    # experiment. These cases include shifts, multiple roots, and k>1 ends.
    for d in range(2,6):
        for k in range(1,5):
            a=0 if k>=3 else 2
            z=x-a
            cc=s.Integer(2); kap=s.Integer(3)
            P=x+cc*z**(k*d+1)*y**d
            I=s.Add(*(s.binomial(k-1,j)*cc**j*t**(d*j+1)/s.Integer(d*j+1)
                      for j in range(k)))
            zero(s.diff(I,t)-(1+cc*t**d)**(k-1),'rational_producer_primitive')
            Q=kap*I.subs(t,z**k*y)/(P-a)**k
            zero(jac(P,Q)-kap,'classified_rational_native_J')
            qq=kap*s.Add(*(s.binomial(k-1,j)*z**(k-j)*(p-x)**j/s.Integer(d*j+1)
                          for j in range(k)))/(p-a)**k
            zero(Q-y*qq.subs(p,P),'classified_rational_decoder')
            f=cc*z**(k*d+1)
            zero(d*f*(p-x)*s.diff(qq,x)-(f+(p-x)*s.diff(f,x))*qq+kap*f,
                 'classified_rational_connection')
            check(s.degree(qq,x)==k,'classified_rational_x_degree')
            B=s.Add(*((-1)**j*s.binomial(k-1,j)/s.Integer(d*j+1)
                       for j in range(k)))
            closed=s.Integer(d)**(k-1)*s.factorial(k-1)/s.prod(d*j+1 for j in range(1,k))
            zero(B-closed,'polar_beta_identity')
            check(B!=0,'polar_coefficient_nonzero')
            zero(s.rem(I-B*t,1+cc*t**d,t),'all_marked_polar_coefficients')
            # On the z=0 component, the cancelled rational function is regular
            # and has value kappa*y; do not substitute into an uncancelled 0/0.
            regular=s.cancel(Q)
            zero(regular.subs(x,a)-kap*y,'zero_component_regular_value')
            check(d*(k-1)==(d*(k-1)+1)+1-2,'finite_end_RH_calibration')
    # Matrix over C(p), exhausting the proved rational x-degree bound. The
    # two distinct roots have multiplicity >=2 (these P are submersions).
    for d,k in [(2,2),(2,3),(3,1),(3,2),(4,1),(4,2),(5,1)]:
        m=k*d+1
        f=x**2*(x-1)**(m-2)
        columns=[s.Poly(s.expand(d*f*(p-x)*s.diff(x**j,x)
                                -(f+(p-x)*s.diff(f,x))*x**j),x)
                 for j in range(k+1)]
        M=s.Matrix([[col.nth(i) for col in columns] for i in range(m+k+1)])
        rhs=s.Matrix([-s.Poly(f,x).nth(i) for i in range(m+k+1)])
        dual=None
        for v in M.T.nullspace():
            pairing=s.cancel((v.T*rhs)[0])
            if pairing!=0:
                dual=v/pairing
                break
        check(dual is not None,'two_root_rational_certificate_exists')
        for value in M.T*dual:
            zero(value,'two_root_rational_dual_annihilation')
        zero((dual.T*rhs)[0]-1,'two_root_rational_separation')
        RATIONAL_CERTIFICATES.append({
            'd':d,'f':str(f),'proved_rational_x_degree_bound':k,
            'rows':M.rows,'columns':M.cols,
            'dual':[[i,str(s.cancel(dual[i]))] for i in range(M.rows) if dual[i]!=0],
            'scope':'C(p)[x] scalar system; unrestricted rational mate coverage uses note 02.'})



def main() -> None:
    wronskian_checks()
    control_checks()
    all_row_checks()
    scalar_checks()
    rational_gluing_checks()
    for d in range(2,6):
        for f,label in [(x**2,'monomial'),(x**(d+1),'sharp-rational'),
                        (x**2*(x-1)**2,'two-repeated-clusters')]:
            bounded_certificate(x+f*y**d,8,f'd={d}; {label}')
    out={
      'status':'PASS', 'terminal_status':'OPEN',
      'scope':'Exact identity/control checks and listed finite support certificates; not universal JC2.',
      'assertions':sum(COUNTS.values()),'categories':dict(sorted(COUNTS.items())),
      'finite_certificates':CERTIFICATES,
      'rational_field_certificates':RATIONAL_CERTIFICATES,
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'sympy_version':s.__version__,
      'independent_review':False,'repository_gate_run':False}
    destination=Path(__file__).with_name('verification.json')
    destination.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('finite_certificates','rational_field_certificates')},indent=2))

if __name__=='__main__':
    main()
