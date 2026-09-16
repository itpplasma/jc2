#!/usr/bin/env python3
"""Exact regression checks for R12-08; not a proof of unrestricted JC2.

The quantified results are proved in 01-all-degree-theorems.md. These checks
verify algebraic identities, quotient-passport arithmetic, and an explicitly
NON-KELLER sharpness control. No bounded search stands in for a theorem.
"""
from __future__ import annotations
import json
from fractions import Fraction
import sympy as sp

checks: list[str] = []

def identity(name: str, lhs: sp.Expr, rhs: sp.Expr = sp.Integer(0)) -> None:
    residual = sp.factor(sp.cancel(lhs - rhs))
    if residual != 0:
        raise AssertionError(f"{name}: residual {residual}")
    checks.append(name)



# A separate coefficient-level oracle: no SymPy operations below.
Poly = dict[tuple[int, int], Fraction]

def p_add(*polys: Poly) -> Poly:
    out: Poly = {}
    for poly in polys:
        for monomial, coeff in poly.items():
            out[monomial] = out.get(monomial, Fraction(0)) + coeff
    return {m: c for m, c in out.items() if c}

def p_scale(poly: Poly, scale: Fraction | int) -> Poly:
    return {m: c*scale for m, c in poly.items() if c*scale}

def p_mul(left: Poly, right: Poly) -> Poly:
    out: Poly = {}
    for (a,b), c in left.items():
        for (u,v), d in right.items():
            monomial = (a+u,b+v)
            out[monomial] = out.get(monomial, Fraction(0)) + c*d
    return {m: c for m,c in out.items() if c}

def p_pow(poly: Poly, exponent: int) -> Poly:
    if exponent < 0:
        raise ValueError("Polynomial exponent must be nonnegative")
    out: Poly = {(0,0):Fraction(1)}
    for _ in range(exponent):
        out = p_mul(out,poly)
    return out

def p_diff(poly: Poly, axis: int) -> Poly:
    if axis not in (0,1):
        raise ValueError("axis must be 0 or 1")
    out: Poly = {}
    for m,c in poly.items():
        if m[axis]:
            exponent = list(m)
            exponent[axis] -= 1
            out[tuple(exponent)] = c*m[axis]
    return out

def sparse_oracle() -> None:
    one: Poly = {(0,0):Fraction(1)}
    x: Poly = {(1,0):Fraction(1)}
    y: Poly = {(0,1):Fraction(1)}
    ss = p_mul(x,p_pow(y,3))
    tt = p_mul(ss,p_add(p_mul(ss,y),p_scale(one,-1)))
    pp = p_add(p_pow(tt,2),ss)
    qq = p_add(p_pow(tt,3),p_scale(p_mul(ss,tt),Fraction(3,2)))
    jac = p_add(p_mul(p_diff(pp,0),p_diff(qq,1)),
                p_scale(p_mul(p_diff(pp,1),p_diff(qq,0)),-1))
    if jac != {(3,12):Fraction(3,2)}:
        raise AssertionError("Independent sparse Jacobian oracle failed")
    checks.append("independent sparse Jacobian oracle")
    cubic = p_add(p_pow(tt,3),p_scale(p_mul(pp,tt),-3),p_scale(qq,2))
    if cubic:
        raise AssertionError("Independent sparse cubic oracle failed")
    checks.append("independent sparse cubic oracle")
    hh=p_add(p_pow(x,2),one)
    kk=p_add(p_pow(x,3),p_scale(x,Fraction(3,2)))
    bracket=p_add(p_scale(p_mul(p_diff(hh,0),kk),3),
                  p_scale(p_mul(hh,p_diff(kk,0)),-2))
    if bracket != {(0,0):Fraction(-3)}:
        raise AssertionError("Independent sparse Wronskian oracle failed")
    checks.append("independent sparse Wronskian oracle")


def main() -> None:
    m, n, E, H, D, inertia, delta, q = sp.symbols(
        "m n E H D inertia delta q", positive=True, integer=True
    )
    N = m*n*E
    J = (m+n)*E-1
    I = N-J
    identity("terminal passport degree over 1", J+I, N)
    identity("terminal Riemann-Hurwitz",
             n*E*(m-1)+m*E*(n-1)+J-1, 2*N-2)
    identity("quotient passport, q divides m",
             m/q-1 + (n*E-1)/q*(m-1) + m*E/q*(n-1) + J/q-1,
             2*N/q-2)
    identity("quotient passport, q divides n",
             n*E/q*(m-1) + n/q-1 + (m*E-1)/q*(n-1) + J/q-1,
             2*N/q-2)
    identity("quotient degree over 0, q divides m",
             m/q + m*(n*E-1)/q, N/q)
    identity("quotient degree over infinity, q divides n",
             n/q + n*(m*E-1)/q, N/q)
    identity("contact contribution, two normalizations",
             delta*N/q, (inertia*delta)*N/(inertia*q))
    identity("contact canonical divisor under tame pullback",
             inertia*(-(m+n)*delta-1)+(inertia-1),
             -(m+n)*inertia*delta-1)
    e = sp.symbols("e", positive=True, integer=True)
    identity("escape different under tame pullback",
             inertia*(e-1)+inertia-1, inertia*e-1)
    g, mu, poles, B = sp.symbols("g mu poles B", integer=True)
    identity("generic-fibre Riemann-Hurwitz rearrangement",
             (-2*mu + mu-poles + (2*g-2+mu+poles)), 2*g-2)

    # Exact global polynomial control, deliberately not Keller.
    x, y, z, t = sp.symbols("x y z t")
    S = x*y**3
    T = S*(S*y-1)
    P = sp.expand(T**2+S)
    Q = sp.expand(T**3+sp.Rational(3, 2)*S*T)
    jac = sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
    identity("control nonconstant Jacobian", jac, sp.Rational(3,2)*x**3*y**12)
    identity("birational inverse y", (T+S)/S**2, y)
    identity("birational inverse x", S**7/(T+S)**3, x)
    identity("degree-three equation", T**3-3*P*T+2*Q)
    A, Bvar, W = sp.symbols("A Bvar W")
    identity("cubic discriminant", sp.discriminant(W**3-3*A*W+2*Bvar,W),
             108*(A**3-Bvar**2))
    ss, tt = sp.symbols("ss tt")
    identity("different-support factorization",
             (tt**2+ss)**3-(tt**3+sp.Rational(3,2)*ss*tt)**2,
             ss**2*(ss+sp.Rational(3,4)*tt**2))
    chart = {x:t**8+z*t**7, y:t**-2}
    FF = sp.expand(P.subs(chart, simultaneous=True))
    GG = sp.expand(Q.subs(chart, simultaneous=True))
    h = z**2+1
    k = z**3+sp.Rational(3,2)*z
    identity("terminal h", sp.Poly(FF,t).coeff_monomial(t**2), h)
    identity("terminal k", sp.Poly(GG,t).coeff_monomial(t**3), k)
    if sp.degree(FF,t) != 2 or sp.degree(GG,t) != 3:
        raise AssertionError("Control radial degrees are incorrect")
    checks.append("control exact radial degrees")
    identity("terminal constant Wronskian", 3*sp.diff(h,z)*k-2*h*sp.diff(k,z), -3)
    identity("contact sourced leading row", -3, -2*sp.Rational(3,2))
    identity("source highest-x coefficient P", sp.Poly(P,x).LC(), y**14)
    identity("source highest-x coefficient Q", sp.Poly(Q,x).LC(), y**21)
    identity("deck action on h", h.subs(z,-z), h)
    identity("deck action on k", k.subs(z,-z), -k)
    psi = k**2/h**3
    identity("deck invariance of psi", psi.subs(z,-z), psi)
    v = sp.symbols("v")
    psi0 = v*(v+sp.Rational(3,2))**2/(v+1)**3
    identity("original residue degree-three map", psi0.subs(v,z**2), psi)
    num, den = sp.fraction(sp.cancel(psi0))
    if max(sp.degree(num,v), sp.degree(den,v)) != 3:
        raise AssertionError("Quotient residue degree is not three")
    checks.append("quotient residue degree")
    # Every a >= 1: H=2a, R=7a, A=t^(8a), D=a;
    # stabilizer=2a, inertia=a, residue degree of the auxiliary cover=2.
    a = sp.symbols("a", positive=True, integer=True)
    identity("all-cover-degree sharpness", a*6/(2*a), 3)
    identity("all-cover-degree contact relation", 7*a-2*a, 5*a)
    identity("all-cover-degree canonical correction", a*(-6)+(a-1), -5*a-1)
    sparse_oracle()
    print(json.dumps({
        "status":"PASS", "checks":len(checks), "names":checks,
        "scope":"Exact regressions only; quantified proofs are in the note.",
        "control_is_keller":False,
        "unrestricted_jc2_proved":False
    }, indent=2))

if __name__ == "__main__":
    main()
