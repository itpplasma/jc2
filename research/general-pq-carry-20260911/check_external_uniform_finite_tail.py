#!/usr/bin/env python3
"""Exact finite-jet residual engine and controls; not a JC2 proof.

All root computations use the finite recurrence U C' = q U' C.
No analytic convergence or assertion about an infinite tail is used.
Requires SymPy; all arithmetic is in QQ(r).
"""
from __future__ import annotations
from dataclasses import dataclass
import sympy as sp
from sympy.polys.fields import field

RF, rr = field('r', sp.QQ)
r, w, t, z = sp.symbols('r w t z')


def add(a: dict, b: dict) -> dict:
    out = dict(a)
    for i, c in b.items():
        out[i] = out.get(i, RF.zero) + c
        if not out[i]:
            out.pop(i, None)
    return out


def scale(a: dict, c) -> dict:
    c = RF(c)
    return {i: c*v for i, v in a.items() if c*v}


def multiply(a: dict, b: dict) -> dict:
    out = {}
    for i, u in a.items():
        for j, v in b.items():
            out[i+j] = out.get(i+j, RF.zero) + u*v
    return {i: c for i, c in out.items() if c}


def jac(a: dict, b: dict) -> dict:
    out = {}
    for i, u in a.items():
        for j, v in b.items():
            co = j*u.diff(rr)*v - i*u*v.diff(rr)
            if co:
                out[i+j-1] = out.get(i+j-1, RF.zero) + co
    return {i: c for i, c in out.items() if c}


def from_expr(expr) -> dict:
    return {mon[0]: RF.from_expr(c) for mon, c in sp.Poly(expr, w).terms() if c}


def to_expr(poly: dict):
    return sum((c.as_expr()*w**j for j, c in poly.items()), sp.S.Zero)


@dataclass
class FiniteRoot:
    positive: dict
    tail: dict  # h -> coefficient of w**(-h), 1 <= h <= 3m-1


def finite_power(F: dict, denominator: int, k: int, leading_base, step: int) -> FiniteRoot:
    """Finite coefficients of F**(k/denominator) in a specified leading branch.

    deg_w(F)=step*denominator, leading coefficient=leading_base**denominator.
    No polynomiality in r is asserted. Parameters are positive integers, k>=0.
    """
    if denominator < 1 or step < 1 or k < 0 or not F:
        raise ValueError('Require denominator, step >= 1, k >= 0, F nonzero.')
    s = step*denominator
    base = RF(leading_base)
    if max(F) != s or F[s] != base**denominator or min(F) < 0:
        raise ValueError('F must have the prescribed leading coefficient and degree.')
    order = step*k+s-1
    q = RF(sp.Rational(k, denominator))
    unit = [RF.one] + [F.get(s-i, RF.zero)/F[s] for i in range(1, s+1)]
    coeff = [RF.one]
    for j in range(1, order+1):
        acc = RF.zero
        for i in range(1, min(s, j)+1):
            acc += ((q+1)*i-j)*unit[i]*coeff[j-i]
        coeff.append(acc/j)
    amplitude = base**k
    pos = {step*k-j: amplitude*coeff[j] for j in range(step*k+1) if coeff[j]}
    tail = {h: amplitude*coeff[step*k+h] for h in range(1, s) if coeff[step*k+h]}
    return FiniteRoot(pos, tail)


def finite_root(F: dict, m: int, k: int, leading_root=1) -> FiniteRoot:
    """d=4 specialization with leading coefficient (leading_root*r)**m."""
    return finite_power(F, m, k, RF(leading_root)*rr, 3)


def residual_from_tail(F: dict, tail: dict, m: int) -> dict:
    """Compute all nonnegative rows of -J(F,tail), with no unknown later rows."""
    out = {}
    s = 3*m
    for j in range(s-1):
        val = RF.zero
        for i in range(j+2, s+1):
            h = i-j-1
            fi = F.get(i, RF.zero)
            th = tail.get(h, RF.zero)
            val += h*fi.diff(rr)*th + i*fi*th.diff(rr)
        if val:
            out[j] = val
    return out


def euclid(a: int, b: int) -> tuple[int, int, int]:
    """Return g,u,v with a*u+b*v=g>=0."""
    if b == 0:
        return abs(a), (1 if a > 0 else -1), 0
    g, u, v = euclid(b, a % b)
    return g, v, u-(a//b)*v


def toric_complement(rho: int, sigma: int) -> tuple[int, int]:
    """Return a,b with rho*b-sigma*a=1."""
    g, u, v = euclid(rho, sigma)
    if g != 1:
        raise ValueError('Direction must be primitive.')
    return -v, u


def run_checks() -> None:
    checks = 0
    def check(ok: bool, name: str) -> None:
        nonlocal checks
        if not ok:
            raise AssertionError(name)
        checks += 1

    # Named prediction: exact positive-part residual has only 3m-1 rows.
    sample = {
        1: r*w**3+w+1,
        2: (r*w**3+(r+1)*w**2+1)**2+r*w**2+w+2,
        3: (r*w**3+w+1)**3+r*w**2+1,
    }
    for m, expr in sample.items():
        F = from_expr(sp.expand(expr))
        for k in range(0, 6 if m == 2 else 4):
            root = finite_root(F, m, k)
            direct = jac(F, root.positive)
            finite = residual_from_tail(F, root.tail, m)
            check(direct == finite, f'finite residual m={m},k={k}')
            check(not direct or max(direct) <= 3*m-2, 'degree cutoff')
            if k % m == 0:
                check(not root.tail and not direct, 'true composition kernel')

    # Nonmonomial leading coefficients: the general constant-field argument
    # uses the gcd of all divisor multiplicities, not only a single root.
    base = (rr-1)*(rr+1)**2
    Fmulti = from_expr((r-1)**2*(r+1)**4*w**6+(r+2)*w+1)
    for k in (1, 2, 3):
        root = finite_power(Fmulti, 2, k, base, 3)
        check(jac(Fmulti, root.positive) == residual_from_tail(Fmulti, root.tail, 2),
              'nonmonomial leading coefficient')

    # Mixed noncomposition modes change residual rows; do not erase them.
    F = from_expr(r**2*w**6+w+1)
    root3 = finite_root(F, 2, 3)
    root5 = finite_root(F, 2, 5)
    check(bool(jac(F, root3.positive)), 'lower fractional column is not kernel')
    mixpos = add(root5.positive, scale(root3.positive, 7))
    mixtail = add(root5.tail, scale(root3.tail, 7))
    check(jac(F, mixpos) == residual_from_tail(F, mixtail, 2), 'all lower modes retained')
    check(any(c.denom != 1 for c in root5.positive.values()), 'positive part may have r poles')

    # Euler kernels are rational/Laurent kernels, not polynomial kernels.
    for h in range(1, 13):
        if h % 3 == 0:
            v = rr**(-h//3)
            check(3*rr*v.diff(rr)+h*v == 0, 'resonant Laurent kernel')
        for j in range(-9, 8):
            v = rr**j
            check(3*rr*v.diff(rr)+h*v == (3*j+h)*v, 'Euler eigenvalue')

    # Arbitrary later coefficients cannot enter ANY nonnegative residual row.
    extra = {h: rr+RF.one for h in range(6, 10)}
    negative = jac(F, {-h: c for h, c in extra.items()})
    check(all(j < 0 for j in negative), 'tail cutoff does not discard a scalar equation')

    # The completion-only cusp control passes its full determinant but fails descent.
    f = r**3
    g = sp.Rational(3, 4)*r**4
    Fc = f+w
    Gc = g+r*w
    check(sp.expand(sp.diff(Fc,r)*sp.diff(Gc,w)-sp.diff(Fc,w)*sp.diff(Gc,r)) == -w,
          'completion control not falsely excluded')
    x, y = sp.symbols('x y')
    pullback = sp.expand(Fc.subs({r:x*y**3-y, w:1/y}, simultaneous=True))
    check(sp.expand(pullback).coeff(y, -1) == 1, 'completion control fails original descent')

    # Primitive directions have inverse integer exponent maps, including alpha>1 examples.
    directions = [(4,-1), (-2,1), (-5,2), (3,-2), (2,3), (1,0), (0,1), (-1,-2)]
    for rho, sigma in directions:
        a, b = toric_complement(rho, sigma)
        check(rho*b-sigma*a == 1, 'unimodularity')
        for i in range(5):
            for j in range(5):
                k, ell = rho*i+sigma*j, a*i+b*j
                check((b*k-sigma*ell, -a*k+rho*ell) == (i,j), 'exact support descent')
        xx, yy = t**rho*z**a, t**sigma*z**b
        det = sp.diff(xx,t)*sp.diff(yy,z)-sp.diff(xx,z)*sp.diff(yy,t)
        check(sp.cancel(det-t**(rho+sigma-1)*z**(a+b-1)) == 0, 'toric Jacobian')

    # Clearing poles preserves the two Euler correction terms, not the plain Jacobian.
    fp = 1+t**2*z-3*t*z**2
    gp = z+t*z**2
    A,B = 4,3
    jj = lambda u,v: sp.diff(u,t)*sp.diff(v,z)-sp.diff(u,z)*sp.diff(v,t)
    left = t*jj(fp,gp)-A*fp*sp.diff(gp,z)+B*sp.diff(fp,z)*gp
    right = t**(A+B+1)*jj(t**(-A)*fp,t**(-B)*gp)
    check(sp.cancel(left-right) == 0, 'weighted equation after clearing t poles')

    A,B,C,D = 2,3,4,1
    full = (t*z*jj(fp,gp)-D*t*sp.diff(fp,t)*gp-A*z*fp*sp.diff(gp,z)
            +C*z*sp.diff(fp,z)*gp+B*t*fp*sp.diff(gp,t)+(A*D-B*C)*fp*gp)
    expected = t**(A+C+1)*z**(B+D+1)*jj(t**(-A)*z**(-B)*fp,t**(-C)*z**(-D)*gp)
    check(sp.cancel(full-expected) == 0, 'both pole divisors and all correction terms')

    # m=2: the first four residual rows force these rational tail coefficients.
    aa, lam, kap = sp.symbols('a lambda kappa')
    f6 = r**2
    f5 = -6*r**3-2*aa*r**2+2*r
    t3 = lam/r
    t4 = 3*lam+(aa*lam-kap/2)/r-lam/r**2
    j1 = 3*sp.diff(f5,r)*t3+5*f5*sp.diff(t3,r)+4*sp.diff(f6,r)*t4+6*f6*sp.diff(t4,r)
    check(sp.cancel(j1+kap) == 0, 'm=2 universal scalar-row solution')

    print(f'PASS: {checks} exact finite-tail, mode, resonance, descent and toric controls')
    print('SCOPE: universal proofs are in the companion note; no residual emptiness or JC2 claim.')


if __name__ == '__main__':
    run_checks()
