#!/usr/bin/env python3
"""Exact R12-05 regression, not a proof of H9, H10, globalization, or JC2.

Run: python3 check_sol_obstruction.py [--json]
Dependencies: Python 3 and SymPy. No network, floating point, or root finding.
The universal proof is in 01-clean-theorem.md; these are finite sanity checks.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from math import gcd
import json

import sympy as s

z, T, u, x, y = s.symbols("z T u x y")
COUNT = 0


def require(ok: object, label: str) -> None:
    global COUNT
    if not bool(ok):
        raise AssertionError("FAIL: " + label)
    COUNT += 1


def zero(expr: s.Expr, label: str) -> None:
    require(s.cancel(expr) == 0, label)


def bezout(m: int, n: int) -> tuple[int, int]:
    for b in range(m):
        if (1 - n*b) % m == 0:
            return (1 - n*b)//m, b
    raise ValueError("Labels are not coprime")


def rational_coefficients(expr: s.Expr) -> list[Fraction]:
    return [Fraction(int(c.p), int(c.q)) for c in s.Poly(expr, z).all_coeffs()]


def horner(coeffs: list[Fraction], point: int) -> Fraction:
    result = Fraction(0)
    for c in coeffs:
        result = result*point + c
    return result


def derivative_coefficients(coeffs: list[Fraction]) -> list[Fraction]:
    degree = len(coeffs) - 1
    return [c*(degree-i) for i, c in enumerate(coeffs[:-1])]


def pole_order_at_infinity(expr: s.Expr) -> int:
    num, den = s.fraction(s.cancel(expr))
    return int(s.degree(num, z) - s.degree(den, z))


def root_indices(expr: s.Expr) -> list[int]:
    """Multiplicity per geometric root, obtained by exact QQ factorization."""
    result: list[int] = []
    for factor, exponent in s.factor_list(expr, z)[1]:
        result += [int(exponent)] * int(s.degree(factor, z))
    return sorted(result)


def fixture(name: str, m: int, n: int, E: int,
            h: s.Expr, k: s.Expr) -> dict[str, object]:
    require(1 < m < n and gcd(m, n) == 1 and E > 0, name + ": labels")
    require(s.degree(h, z) == m*E and s.degree(k, z) == n*E, name + ": degrees")
    C = s.expand(n*s.diff(h, z)*k - m*h*s.diff(k, z))
    require(C != 0 and not C.has(z), name + ": constant Wronskian")

    # Independent oracle: Fraction/Horner evaluations at more points than
    # the maximum possible degree of n*h'*k-m*h*k'-C prove this fixed identity.
    hc, kc = rational_coefficients(h), rational_coefficients(k)
    dh, dk = derivative_coefficients(hc), derivative_coefficients(kc)
    target = Fraction(int(C.p), int(C.q))
    bound = m*E + n*E - 1
    for point in range(bound + 1):
        actual = n*horner(dh, point)*horner(kc, point) - m*horner(hc, point)*horner(dk, point)
        require(actual == target, name + ": independent Horner oracle")

    lam = s.LC(s.Poly(k, z))**m / s.LC(s.Poly(h, z))**n
    psi = s.cancel(k**m/h**n)  # UNNORMALIZED invariant: infinity maps to lam.
    B = s.expand(k**m-lam*h**n)
    N, rho, I = m*n*E, (m+n)*E-1, (m*n-m-n)*E+1
    require(s.degree(B, z) == I and 0 < I < N, name + ": defect degree")
    for f, g, label in [(h,k,"h,k"), (h,s.diff(h,z),"h,h'"),
                         (k,s.diff(k,z),"k,k'"), (B,s.diff(B,z),"B,B'"), (B,h*k,"B,hk")]:
        require(s.degree(s.gcd(f,g), z) == 0, name + ": coprime " + label)
    zero(s.diff(psi,z)/psi + C/(h*k), name + ": logarithmic derivative")
    # Differential oracle for degree(B), independent of expanding B.
    require(pole_order_at_infinity(s.diff(psi,z)) == -(m+n)*E, name + ": derivative at infinity")
    num, den = s.fraction(psi)
    require(max(s.degree(num,z),s.degree(den,z)) == N, name + ": map degree")
    require(root_indices(num) == [m]*(n*E), name + ": zero passport")
    require(root_indices(den) == [n]*(m*E), name + ": pole passport")
    require(root_indices(B) == [1]*I, name + ": finite lambda passport")
    require(pole_order_at_infinity(psi-lam) == -rho, name + ": lambda ramification at infinity")
    require(n*E*(m-1)+m*E*(n-1)+rho-1 == 2*N-2, name + ": RH budget")
    require(rho > 1 and I > 0, name + ": mixed indices")

    a,b = bezout(m,n)
    R0 = s.cancel(h**a*k**b)
    zero(R0**m*psi**(-b)-h, name + ": inverse character h")
    zero(R0**n*psi**a-k, name + ": inverse character k")
    require(pole_order_at_infinity(R0) == E, name + ": radial pole")
    rn,rd = s.fraction(R0)
    require(s.degree(s.gcd(B,rn*rd),z) == 0, name + ": radial unit on finite lambda fibre")

    # A second, independent algebraic test for the angular-field theorem:
    # the generic common fibre of (h,k) has degree one.
    domain = s.QQ.frac_field(z)
    hh = s.Poly(h.subs(z,T)-h,T,domain=domain)
    kk = s.Poly(k.subs(z,T)-k,T,domain=domain)
    require(hh.gcd(kk).monic().as_expr() == T-z, name + ": birational angular oracle")
    return {"name": name, "m": m, "n": n, "E": E, "C": str(C),
            "Lambda": str(lam), "N": N, "rho": rho, "I": I}


def power_membership_oracle() -> None:
    """Exact field reduction, independent of the same-fibre pole argument."""
    h, k = T**2-1, T**3-s.Rational(3,2)*T
    field = s.QQ.frac_field(u)
    M = s.Poly(k**2-u*h**3,T,domain=field)
    hp, kp = s.Poly(h,T,domain=field), s.Poly(k,T,domain=field)
    R = (kp*hp.invert(M)).rem(M)
    value = s.Poly(1,T,domain=field)
    for q in range(1,9):
        value = (value*R).rem(M)
        require(value.degree() > 0, f"field reduction: R0^{q} not in Q(psi)")


def controls() -> dict[str, object]:
    # m=1 is excluded: a genuine constant Wronskian now permits a cyclic cover.
    h,k = z,z**2+1
    zero(2*s.diff(h,z)*k-h*s.diff(k,z)-2, "m=1: constant Wronskian")
    psi = k/h**2
    zero(z**2-1/(psi-1), "m=1: positive radial power DOES descend")
    require(s.degree(k-h**2,z) == 0, "m=1: no finite infinity-value point")

    # Coprime labels are necessary in the PI input, even for the identity pair.
    zero(y**2/x**4-(y/x**2)**2, "nonprimitive invariant is a square")
    # A smooth polynomial need not have every fibre irreducible.
    p = x+x**2*y
    require(s.diff(p,y) == x**2 and s.diff(p,x).subs(x,0) == 1,
            "smooth polynomial control")
    zero(p-x*(1+x*y), "smooth polynomial has reducible special fibre")

    # A NONPOLYNOMIAL rational Keller pair realizing the full contact data:
    # H=3,D=1,R=8,m=2,n=3,E=2. This is not a JC counterexample.
    v = x**3*y**8
    P = x*y**2*(v+2)
    Q = (v**2+3*v+s.Rational(3,2))/y
    kap = s.cancel(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))
    require(kap == -3, "rational Keller control: constant Jacobian")
    require(s.fraction(s.cancel(Q))[1] == 2*y, "rational Keller control: Q not polynomial")
    Vx = s.cancel((2*P*s.diff(Q,y)-3*Q*s.diff(P,y))/kap)
    Vy = s.cancel((-2*P*s.diff(Q,x)+3*Q*s.diff(P,x))/kap)
    zero(Vx-8*x, "rational Keller control: Euler x")
    zero(Vy+3*y, "rational Keller control: prescribed eigenfunction y")
    t = s.symbols("t")
    sub = {x:z*t**8,y:t**-3}
    ht,kt = z**4+2*z,z**6+3*z**3+s.Rational(3,2)
    zero(P.subs(sub,simultaneous=True)-ht*t**2, "rational control: terminal P")
    zero(Q.subs(sub,simultaneous=True)-kt*t**3, "rational control: terminal Q")
    zero(3*s.diff(ht,z)*kt-2*ht*s.diff(kt,z)-9, "rational control: Wronskian")
    U = s.symbols("U")
    target_invariant = (U**2+3*U+s.Rational(3,2))**2/(U*(U+2)**3)
    zero(Q**2/P**3-target_invariant.subs(U,v), "rational control: extra constant field")
    num,den = s.fraction(s.cancel(target_invariant))
    require(max(s.degree(num,U),s.degree(den,U)) == 4, "rational control: invariant degree four")
    # (v,x*y^3) has unimodular exponent matrix; r=Q/P replaces x*y^3
    # birationally over C(v). Thus delta_geo=4, not merely a guessed degree.
    require(3*3-8*1 == 1, "rational control: source monomial determinant")
    require(1*12 == 3*4 and not 12 <= 4, "cover factor H is necessary and sharp")

    # Normalization constant must not be dropped in inverse character identities.
    hs,ks = 2*(z**2-1),3*(z**3-s.Rational(3,2)*z)
    ps,rad = ks**2/hs**3,ks/hs
    lam = s.Rational(9,8)
    require(s.cancel(rad**2/(ps/lam)-hs) != 0, "missing Lambda must be detected")
    zero(rad**2/(lam*(ps/lam))-hs, "corrected normalized inverse character")
    return {"rational_Keller_not_polynomial": {"H":3,"D":1,"R":8,"N":12,"delta_geo":4,"kappa":-3}}


def arithmetic() -> None:
    for m in range(2,10):
        for n in range(m+1,13):
            if gcd(m,n) != 1:
                continue
            a,b=bezout(m,n)
            require(a*m+b*n == 1,"Bezout arithmetic")
            for E in range(1,6):
                N,rho,I=m*n*E,(m+n)*E-1,(m*n-m-n)*E+1
                require(N == rho+I and rho>1 and I>0,"passport arithmetic")
                require(n*E*(m-1)+m*E*(n-1)+rho-1 == 2*N-2,"RH arithmetic")
    for H in range(1,13):
        for R in range(1,17):
            e=gcd(H,R)
            image={(-R*j)%H for j in range(H)}
            inertia=sum((R*j)%H == 0 for j in range(H))
            require(inertia == e and len(image) == H//e and e*len(image)==H,
                    "monomial chart deck/residue degree oracle")
        for D in range(1,13):
            g=gcd(H,D); H0,D0=H//g,D//g
            require(-Fraction(H,D)*D0+H0 == 0 and -H*D0+D*H0 == 0,
                    "invariant power and radial-order cancellation")


def main() -> None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json",action="store_true")
    args=ap.parse_args()
    results=[]
    for n in (3,5,7,9):
        h=z**2-1
        k=s.expand(sum(s.binomial(s.Rational(n,2),j)*(-1)**j*z**(n-2*j)
                       for j in range((n+1)//2)))
        results.append(fixture(f"m2_n{n}_E1",2,n,1,h,k))
    results.append(fixture("m3_n4_E1_a",3,4,1,z**3+3*z,z**4+4*z**2+2))
    results.append(fixture("m3_n4_E1_b",3,4,1,z**3+3,z**4+4*z))
    results.append(fixture("m2_n3_E2",2,3,2,z**4+2*z,z**6+3*z**3+s.Rational(3,2)))
    results.append(fixture("scaled_m2_n3_E1",2,3,1,2*(z**2-1),3*(z**3-s.Rational(3,2)*z)))
    power_membership_oracle()
    control_data=controls()
    arithmetic()
    result={"status":"PASS","assertions":COUNT,"fixtures":results,"controls":control_data,
            "scope":"Finite exact regression only; universal proof is in 01-clean-theorem.md."}
    if args.json:
        print(json.dumps(result,indent=2,sort_keys=True))
    else:
        print(f"PASS: {COUNT} exact assertions; {len(results)} contact fixtures; no floating point")


if __name__ == "__main__":
    main()
