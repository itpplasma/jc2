#!/usr/bin/env python3
"""Exact finite checks for the all-m moment-coordinate theorem.

Standalone: SymPy only, no repository imports or file writes. The universal
quantifiers are proved in finite-moment-coordinates-all-m.md; the tests
check two independently assembled forms of every finite identity.
"""
from __future__ import annotations
import sympy as sp

COUNT = 0

def same(lhs: sp.Expr, rhs: sp.Expr, label: str) -> None:
    global COUNT
    diff = sp.expand(lhs - rhs)
    if diff != 0:
        diff = sp.cancel(diff)
    if diff != 0:
        raise AssertionError((label, diff))
    COUNT += 1


def convolution(a: list[sp.Expr], b: list[sp.Expr], cap: int) -> list[sp.Expr]:
    out = [sp.S.Zero] * (cap + 1)
    for i, x in enumerate(a[:cap + 1]):
        if x == 0:
            continue
        for j, y in enumerate(b[:cap + 1 - i]):
            if y != 0:
                out[i + j] += x * y
    return [sp.expand(x) for x in out]


def unit_power(unit: list[sp.Expr], exponent: sp.Expr, cap: int) -> list[sp.Expr]:
    assert unit[0] == 1
    eps = unit[:cap + 1] + [sp.S.Zero] * max(0, cap + 1 - len(unit))
    eps[0] = sp.S.Zero
    power = [sp.S.One] + [sp.S.Zero] * cap
    out = power.copy()
    # Deliberately use the conservative cap rather than assume depression.
    for k in range(1, cap + 1):
        power = convolution(power, eps, cap)
        if all(x == 0 for x in power):
            break
        out = [sp.expand(a + sp.binomial(exponent, k) * b)
               for a, b in zip(out, power)]
    return out


def derivative(expr: sp.Expr, symbols: tuple[sp.Symbol, ...],
               jets: tuple[sp.Symbol, ...]) -> sp.Expr:
    return sp.expand(sum(sp.diff(expr, x) * dx for x, dx in zip(symbols, jets)))


def check_moment_map(m: int) -> None:
    # Treat values and first derivatives as algebraically independent.
    d = sp.symbols(f'd0:{m-1}')
    dd = sp.symbols(f'dp0:{m-1}')
    t = sp.symbols(f't1:{m}')
    dt = sp.symbols(f'tp1:{m}')
    allvars, alljets = d + t, dd + dt
    f = list(d) + [sp.S.Zero, sp.S.One]
    fp = list(dd) + [sp.S.Zero, sp.S.Zero]
    unit = [f[m-k] for k in range(m + 1)]

    # First oracle: direct coefficient differentiation of -J(F,T).
    residual = []
    for row in range(m - 1):
        val = sp.S.Zero
        for i in range(row + 2, m + 1):
            ell = i - row - 1
            val -= i*f[i]*dt[ell-1] + ell*fp[i]*t[ell-1]
        residual.append(sp.expand(val))

    for j in range(1, m):
        powcoeff = unit_power(unit, -sp.Rational(j,m), m)
        # Second oracle: finite product coefficient for -Res(T F_s F^-j/m).
        moment = sp.S.Zero
        for ell in range(1, m):
            for i in range(1, m + 1):
                zindex = i - ell - j
                if zindex >= 0:
                    moment -= t[ell-1]*i*f[i]*powcoeff[zindex]
        moment = sp.expand(moment)
        same(sp.diff(moment, t[m-j-1]), -m, f'm={m},j={j}: triangular diagonal')
        for ell in range(m-j+1, m):
            same(sp.diff(moment,t[ell-1]),0,f'm={m},j={j}: no later tail')
        expected = sum(residual[row]*powcoeff[row-j+1]
                       for row in range(j-1, m-1))
        same(derivative(moment,allvars,alljets), expected,
             f'm={m},j={j}: differentiated moment vs direct residual')
        # The target a*s+b has moment b, a, 0,... in depressed coordinates.
        aa,bb=sp.symbols('aa bb')
        target = (bb*powcoeff[1-j] if j == 1 else 0)
        if j <= 2:
            target += aa*powcoeff[2-j]
        same(target, bb if j == 1 else aa if j == 2 else 0,
             f'm={m},j={j}: source moment')


def main() -> None:
    r,w,q=sp.symbols('r w q')
    f=sp.Function('F')(r,w); g=sp.Function('G')(r,w)
    jac=sp.diff(f,r)*sp.diff(g,w)-sp.diff(f,w)*sp.diff(g,r)
    div=sp.diff(g*sp.diff(f,r)*f**q,w)-sp.diff(g*sp.diff(f,w)*f**q,r)
    same(div, f**q*jac,'universal divergence identity')
    for m in range(2,11):
        check_moment_map(m)
    # Nonmonic first moments: expansion in z=1/r, independently by binomial.
    z,M,T,aa,bb=sp.symbols('z M T aa bb', nonzero=True)
    for m in range(2,10):
        unit=1+m*T/M*z
        p1=sp.series(unit**(-sp.Rational(1,m)),z,0,2).removeO()*z/M
        p2=sp.series(unit**(-sp.Rational(2,m)),z,0,2).removeO()*z*z/M**2
        same(sp.expand((aa/z+bb)*p1).coeff(z,1),bb/M-aa*T/M**2,
             f'm={m}: nonmonic first moment')
        same(sp.expand((aa/z+bb)*p2).coeff(z,1),aa/M**2,
             f'm={m}: nonmonic second moment')
    # Residue formula at a simple root, using the local Taylor jet of M.
    a,b,c=sp.symbols('a b c',nonzero=True)
    local=a*z+b*z*z+c*z**3
    same(sp.residue(1/local**2,z,0),-2*b/a**3,'simple-root residue')
    # Triple root is allowed by this test, not itself a contradiction.
    same(sp.diff(-sp.Rational(1,5)*z**-5,z),z**-6,'triple-root primitive')
    # Constant-Jacobian/Laurent control: never assert all primitives impossible.
    F=r*w*w; G=1/w
    same(sp.diff(F,r)*sp.diff(G,w)-sp.diff(F,w)*sp.diff(G,r),-1,
         'Laurent Keller control')
    print(f'PASS: {COUNT} exact identities, including every m=2..10 moment row.')
    print('Scope: universal theorem is in the note; no residual emptiness claimed.')

if __name__ == '__main__':
    main()
