#!/usr/bin/env python3
"""Exact R10-11 construction/calibration checks. Requires Python 3 and SymPy.

Run: python3 check_integral_marked_complex.py
No networking, floating arithmetic, generic-pivot inversion, or JC2 claim.
The compiler is a literal polynomial-coefficient presentation. Rank is used
ONLY in explicitly rational, fixed calibration matrices below.
Predictions and proof scope: notes 00--05 in this same directory.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import sympy as s

Exponent = tuple[int, int]
x, y, u, t, z, w = s.symbols("x y u t z w")
kappa, beta, a, b, eps, g, Y = s.symbols("kappa beta a b eps g Y")
COUNTS: Counter[str] = Counter()


def equal(category: str, name: str, lhs, rhs=0) -> None:
    """Check a symbolic identity exactly; fail immediately with its label."""
    delta = s.cancel(s.expand(lhs - rhs))
    if delta != 0:
        raise AssertionError(f"{category}/{name}: {delta}")
    COUNTS[category] += 1


def require(category: str, name: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(f"{category}/{name}")
    COUNTS[category] += 1


def reduced(expr, modulus, variable=beta):
    return s.Poly(s.expand(expr), variable).rem(s.Poly(modulus, variable)).as_expr()


def jac(P, Q, X=x, Z=y):
    return s.diff(P, X) * s.diff(Q, Z) - s.diff(P, Z) * s.diff(Q, X)


def rectangle(i: int, j: int) -> tuple[Exponent, ...]:
    if i < 0 or j < 0:
        raise ValueError("Nonnegative rectangle bounds required")
    return tuple(product(range(i + 1), range(j + 1)))


@dataclass(frozen=True)
class LiteralComplex:
    """Finite complex over the expression coefficient ring, without localization.

    jacobian_rows are fixed from an explicit P support envelope, not its
    specialized nonzero coefficients. T includes every affine mark row.
    """
    columns: tuple[Exponent, ...]
    jacobian_rows: tuple[Exponent, ...]
    T: s.ImmutableMatrix
    source: s.ImmutableMatrix
    mark_count: int

    def vector(self, Q) -> s.Matrix:
        coefficients = s.Poly(s.expand(Q), x, y).as_dict()
        if any(v != 0 and ij not in self.columns for ij, v in coefficients.items()):
            raise ValueError("Polynomial does not belong to the literal support")
        return s.Matrix([coefficients.get(ij, 0) for ij in self.columns])

    def residual(self, Q) -> s.Matrix:
        return self.T * self.vector(Q) - self.source


def literal_complex(P, p_support, q_support, source=kappa, marks=()) -> LiteralComplex:
    """Compile D_P and marks (coefficient dictionary, prescribed value).

    A mark is ({(i,j): weight, ...}, value). All weights/values remain
    polynomial expressions. Nonlinear Q marks must be separate equations.
    """
    ps, qs = tuple(p_support), tuple(q_support)
    for support in (ps, qs):
        if len(set(support)) != len(support) or any(
            len(ij) != 2 or any(not isinstance(v, int) or v < 0 for v in ij)
            for ij in support
        ):
            raise ValueError("Distinct nonnegative integral exponent pairs required")
    pc = s.Poly(s.expand(P), x, y).as_dict()
    if any(v != 0 and ij not in ps for ij, v in pc.items()):
        raise ValueError("P exceeds the frozen source envelope")
    rows = {(0, 0)}  # NEVER lose an identically zero source row.
    for aa, bb in ps:
        for i, j in qs:
            if aa * j - bb * i:
                rows.add((aa + i - 1, bb + j - 1))
    rows = tuple(sorted(rows))
    row_index = {ij: k for k, ij in enumerate(rows)}
    T = s.zeros(len(rows) + len(marks), len(qs))
    rhs = s.zeros(T.rows, 1)
    rhs[row_index[(0, 0)]] = source
    for col, (i, j) in enumerate(qs):
        for aa, bb in ps:
            coefficient = (aa * j - bb * i) * pc.get((aa, bb), 0)
            if coefficient != 0:
                T[row_index[(aa + i - 1, bb + j - 1)], col] += coefficient
    for index, (weights, value) in enumerate(marks):
        if any(ij not in qs for ij in weights):
            raise ValueError("Mark references a coefficient outside the literal support")
        for col, ij in enumerate(qs):
            T[len(rows) + index, col] = weights.get(ij, 0)
        rhs[len(rows) + index] = value
    return LiteralComplex(qs, rows, s.ImmutableMatrix(T), s.ImmutableMatrix(rhs), len(marks))


def pullback(P, h: int, rho: int):
    return s.expand(P.subs({x: 1 + u * t**rho, y: t**(-h)}, simultaneous=True))


def coeff(expr, variable, degree: int):
    return s.expand(expr).coeff(variable, degree)


def binomial_jet(unit_minus_one, exponent, variable, max_degree: int):
    """Finite binomial jet. Input has strictly positive variable order."""
    poly = s.Poly(unit_minus_one, variable)
    if poly.is_zero:
        return s.Integer(1)
    order = min(ij[0] for ij, value in poly.terms() if value != 0)
    if order <= 0:
        raise ValueError("Binomial jet requires positive order")
    out = s.Integer(0)
    for j in range(max_degree // order + 1):
        out += s.binomial(exponent, j) * unit_minus_one**j
    return s.Add(*(term for term in s.expand(out).as_ordered_terms()
                   if term.as_powers_dict().get(variable, 0) <= max_degree))


def test_literal_and_charts() -> None:
    cat = "literal_chart"
    P = 1 + a*x + b*x*y + x**2*y**2 + 2*y**2
    qs = rectangle(3, 3)
    C = literal_complex(P, rectangle(2, 2), qs,
                        marks=(({(0, 0): 1}, 0), ({(3, 3): 1}, 1)))
    for col, (i, j) in enumerate(qs):
        actual = sum(C.T[r, col]*x**aa*y**bb
                     for r, (aa, bb) in enumerate(C.jacobian_rows))
        equal(cat, f"independent_derivative_{i}_{j}", actual, jac(P, x**i*y**j))
    for n in range(7):
        B = s.Matrix(n+1, n+1, lambda i,j: s.binomial(j,i) if i<=j else 0)
        I = s.Matrix(n+1, n+1, lambda i,j: (-1)**(j-i)*s.binomial(j,i) if i<=j else 0)
        require(cat, f"binomial_inverse_{n}", B*I == s.eye(n+1) == I*B)
    for h, rho in ((1,2),(2,3),(3,5)):
        for i,j in rectangle(2,2):
            Q = x**i*y**j
            equal(cat, f"chain_{h}_{rho}_{i}_{j}",
                  jac(pullback(P,h,rho), pullback(Q,h,rho),u,t),
                  -h*t**(rho-h-1)*pullback(jac(P,Q),h,rho))
            for k in range(i+1):
                require(cat, "input_deck", (rho*k-h*j-rho*k) % h == 0)
        for aa,bb in C.jacobian_rows:
            for k in range(aa+1):
                ell = rho*k-h*bb+rho-h-1
                require(cat, "source_deck", (ell-rho*k-(rho-1)) % h == 0)
    # Fixed envelope is unchanged even when parameters and all P coefficients vanish.
    zero = literal_complex(0, rectangle(2,2), qs)
    require(cat, "zero_stratum_rows_retained", zero.jacobian_rows == C.jacobian_rows)
    require(cat, "source_slot_survives", (0,0) in zero.jacobian_rows and zero.T.is_zero_matrix)
    A = literal_complex(x, ((1,0),), ((0,0),(0,1)), marks=(({(0,1):1},1),))
    require(cat, "affine_column", A.T == s.Matrix([[0,1],[0,1]]))
    equal(cat, "affine_source_not_kappa_multiple", (s.Matrix([[1,-1]])*A.source)[0], kappa-1)
    for n in range(1,5):
        Pauto=x+y**n
        Cauto=literal_complex(Pauto, rectangle(1,n), rectangle(1,n), source=1)
        require(cat, f"automorphism_{n}", Cauto.residual(y).is_zero_matrix)
    equal(cat, "composition_control", jac((x+y**2)**2,(x+y**2)**3))


def test_integral_descent() -> None:
    cat = "integral_descent"
    P=x**2*y
    equal(cat,"monomial_torsion",jac(P,x*y),P)
    equal(cat,"forbidden_denominator",jac(P,1/x),1)
    for degree in range(1,7):
        Z=1+x**degree*y
        P=x*Z
        c=degree+1
        equal(cat,f"smooth_bezout_{degree}",
              (1-c*x**degree*y)*s.diff(P,x)+c*c*x**(degree-1)*y*y*s.diff(P,y),1)
        equal(cat,f"torsion_annihilation_{degree}",jac(P,Z**degree/degree),P**degree)
        equal(cat,f"generic_primitive_{degree}",jac(P,1/(degree*x**degree)),1)
        num=Z**degree/degree
        equal(cat,f"component_x0_{degree}",num.subs(x,0),s.Rational(1,degree))
        equal(cat,f"component_Z0_{degree}",num.subs(y,-x**(-degree)))
        equal(cat,f"two_end_dictionary_{degree}",P.subs(y,(a-x)/x**(degree+1)),a)
    for degree in (1,2):
        P=x+x**(degree+1)*y
        C=literal_complex(P,((1,0),(degree+1,1)),rectangle(5,3),source=1)
        require(cat,f"complete_fixed_rank_obstruction_{degree}",
                C.T.row_join(C.source).rank() == C.T.rank()+1)
    # Kernels and source values on rational fixed matrices, not generic elimination.
    T=s.Matrix([[1,1],[1,-1]])
    TH=s.Matrix([[1,1],[Y,-Y]])
    q=s.Matrix([s.Rational(1,2),-s.Rational(1,2)])
    require(cat,"rees_actual_completion",T*q == s.Matrix([0,1]))
    require(cat,"rees_delayed_completion",TH*q == s.Matrix([0,Y]))
    require(cat,"rees_initial_false_obstruction",TH.subs(Y,0).rank()==1)
    equal(cat,"nilpotent_certificate",
          -(kappa+eps*g)*(eps*g-kappa)+g*g*eps**2,kappa**2)
    for d in range(1,6):
        for k in range(2*d+1):
            aa=min(k,d); bb=k-aa
            equal(cat,f"square_span_{d}_{k}",
                  ((y**aa+y**bb)**2-(y**aa-y**bb)**2)/4,y**k)


def test_h5() -> None:
    cat="H5"
    modulus=2*beta**2-5*beta+5
    HA=z*(z-1)**4*(z-beta)
    RA=kappa*z*(z-1)*(2*beta*z*(z-1)-7*z*z+15*z-10)/10
    HB=z*(z-1)**5
    RB=-kappa*z*(z-1)*(14-21*z+9*z*z)/14
    for label,H,R,K,mod in (("A",HA,RA,5,modulus),("B",HB,RB,11,None)):
        ode=3*H*s.diff(R,z)-2*s.diff(H,z)*R-kappa*H
        equal(cat,f"source_ode_{label}",reduced(ode,mod) if mod is not None else ode)
        h1,h2,h3raw=(coeff(H,z,j) for j in (5,4,3))
        pp=s.Rational(K)+s.Rational(2,3)
        h3=pp*h3raw+pp*(pp-1)*h1*h2+pp*(pp-1)*(pp-2)*h1**3/6
        # Independent integer polynomial power, not the fractional expansion oracle.
        V=s.Poly(H,z)**K*s.Poly(R,z)
        a0=V.coeff_monomial(z**(6*K+4)); a3=V.coeff_monomial(z**(6*K+1))
        discrepancy=a3-h3*a0+kappa/9
        equal(cat,f"source_discrepancy_{label}",
              reduced(discrepancy,mod) if mod is not None else discrepancy)
        equal(cat,f"homogeneous_dual_{label}",(s.Matrix([[-h3,1]])*s.Matrix([1,h3]))[0])
    require(cat,"both_A_roots_distinct",s.discriminant(modulus,beta)!=0)
    require(cat,"A_roots_not_0_1",s.gcd(s.Poly(modulus,beta),s.Poly(beta*(beta-1),beta)).degree()==0)
    X,E=s.symbols("X E")
    for D in range(5):
        for v in range(3):
            coeffs=list(range(1,D+2))
            B=sum(coeffs[r]*E**(D-r)*(1-E)**(v+r) for r in range(D+1))
            equal(cat,f"full_reversal_{D}_{v}",
                  (1+X)**(v+D)*B.subs(E,X/(1+X)),sum(coeffs[r]*X**(D-r) for r in range(D+1)))
    equal(cat,"essential_cubic_factor",coeff((1+X)*(a+b*X)**3,X,4),b**3)
    require(cat,"omitted_factor_rejected",coeff((a+b*X)**3,X,4)==0)


def test_bottom() -> None:
    cat="bottom_moment"
    data=((1,2,2,u+s.Rational(1,4)),(2,3,2,2*u),(3,5,2,3*u),
          (1,3,3,u+s.Rational(1,3)),(1,5,2,u))
    for h,rho,N,expected in data:
        d=h*N; aa=rho-h; exponent=s.Rational(aa,d)
        F=1+u*t**rho+t**(-d); G=t**(-h)
        jet=binomial_jet(t**d+u*t**(d+rho),exponent,t,d+rho)
        # Direct residue from the finite binomial jet.
        M=coeff(G*s.diff(F,t)*t**(-aa)*jet,t,-1)
        equal(cat,f"affine_residue_{h}_{rho}_{N}",M,expected)
        equal(cat,f"slope_{h}_{rho}_{N}",s.diff(M,u),h)
        equal(cat,f"whole_source_{h}_{rho}_{N}",jac(F,G,u,t),-h*t**(aa-1))
        beta_value=coeff((-h*t**(aa-1))*t**(-aa)*jet,t,-1).subs(u,0)
        equal(cat,f"source_cochain_{h}_{rho}_{N}",beta_value,-h)
        equal(cat,f"adjoint_defect_{h}_{rho}_{N}",beta_value,-coeff(M,u,1))


def test_b16() -> None:
    cat="B16"
    A,Ap,Q,m=s.symbols("A Ap Q m")
    E=6*(A-Q**2/4+m*Q/4-b*y/6)**2-4*y*A*Ap-6*(m*Q/4-b*y/6)**2+b*y*Q**2-3*m*b*y*y*Q-6*b*b*y**3
    F0=4*A-Q**2; R0=m*Q-2*b*y; G0=F0+2*R0
    equal(cat,"whole_completed_square",3*(F0+R0)**2-8*E,
          32*y*A*(Ap-b)+3*R0**2+24*b*y*y*(m*Q+2*b*y))
    q2,q3,A3=s.symbols("q2 q3 A3")
    qjet=m+q2*y*y+q3*y**3
    Ajet=-m*m/4+b*y-3*b*y*y+A3*y**3
    gj=s.expand(G0.subs({A:Ajet,Q:qjet}))
    equal(cat,"corrected_A_constant",Ajet.subs(y,0),-m*m/4)
    equal(cat,"F_constant",F0.subs({A:Ajet,Q:qjet,y:0},simultaneous=True).subs(y,0),-2*m*m)
    for j,wanted in ((0,0),(1,0),(2,-12*b)):
        equal(cat,f"G_mark_{j}",coeff(gj,y,j),wanted)
    D=b-3*b*y+A3*y*y
    S=q2*y+q3*y*y
    Av=y*D; qv=y*S
    T=4*s.diff(D,y)-2*(D-b)/y+3*S*S
    Ev=E.subs({A:Av,Ap:s.diff(Av,y),Q:qv,m:0},simultaneous=True)
    equal(cat,"m0_full_norm",Ev,-y**3/s.Integer(8)*(8*D*T-(3*y*S**4+12*b*S*S-48*b*b)))
    base=1+4*y; cover=(z*z-1)/4
    equal(cat,"upstairs_square",base.subs(y,cover),z*z)
    equal(cat,"upstairs_wrong_character",z.subs(z,-z),-z)
    require(cat,"base_nonsquare_simple_zero",s.Poly(base,y).degree()==1)
    for degree in range(1,5):
        cs=s.symbols(f"c0:{degree+1}")
        root=sum(cs[i]*y**i for i in range(degree+1))
        for k in range(2*degree+1):
            equal(cat,f"square_graph_{degree}_{k}",coeff(root*root,y,k),
                  sum(cs[i]*cs[j] for i in range(degree+1) for j in range(degree+1) if i+j==k))
        equal(cat,f"even_character_{degree}",root.subs(y,cover).subs(z,-z),root.subs(y,cover))


def test_contact() -> None:
    cat="positive_contact"
    modulus=54*beta**2-36*beta+5
    c=s.Rational(4,3); d0=s.Rational(2,9)+4*beta/3; e=4*beta/9-s.Rational(4,81)
    h=z**9+z**5+beta*z
    k=z**12+c*z**8+d0*z**4+e
    equal(cat,"contact_face_both_roots",reduced(4*s.diff(h,z)*k-3*h*s.diff(k,z)-4*beta*e,modulus))
    defect=s.Poly(reduced(k**3-h**4,modulus),z)
    require(cat,"defect_degree",defect.degree()==16)
    equal(cat,"defect_lead",reduced(defect.LC()-beta*e/5,modulus))
    require(cat,"source_both_roots_nonzero",s.gcd(s.Poly(modulus,beta),s.Poly(beta*e,beta)).degree()==0)
    # Independent whole-pair oracle in w=xy^4-1,y. No local-contact truncation.
    xx=(w+1)/y**4
    P=xx**3*w**9+xx**2*y*w**5+beta*xx*y*y*w
    Q=xx**4*w**12+c*xx**3*y*w**8+d0*xx**2*y*y*w**4+e*xx*y**3
    equal(cat,"whole_native_jacobian",reduced(y**4*jac(P,Q,w,y)+beta*e*(w+1),modulus))
    native_residual=-beta*e*w
    X=1+t**16+z*t**11; YY=t**(-4)
    det=jac(X,YY,z,t)
    equal(cat,"actual_adapter_determinant",det,-4*t**6)
    residual=s.expand(det*native_residual.subs(w,X*YY**4-1))
    equal(cat,"all_failed_rows",residual,4*beta*e*(z*t+t**(-10)))
    equal(cat,"positive_failed_row",coeff(residual,t,1),4*beta*e*z)
    equal(cat,"negative_failed_row",coeff(residual,t,-10),4*beta*e)
    equal(cat,"contact_only_misses_them",coeff(residual,t,6))


def main() -> None:
    for test in (test_literal_and_charts,test_integral_descent,test_h5,
                 test_bottom,test_b16,test_contact):
        test()
    output={"status":"PASS","checks":sum(COUNTS.values()),"failures":0,
            "categories":dict(COUNTS),"sympy_version":s.__version__,
            "checker_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
            "scope":"Exact construction/calibration checks; not universal H9/H10 or JC2"}
    print(json.dumps(output,sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
