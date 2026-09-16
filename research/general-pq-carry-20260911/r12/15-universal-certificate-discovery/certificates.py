"""Exact, coefficient-ring source-response certificates (R12-15).

Only rational scalar divisions and the stated unit leading coefficient of B
are used.  No fraction field of free coefficients is required mathematically.
These are canonical SOURCE-RESPONSE blocks, not the complete raw H10 matrix.
"""
from __future__ import annotations
import sympy as s
from typing import Sequence


def binomial_coefficients(c: Sequence[s.Expr], exponent: s.Expr,
                          cap: int) -> list[s.Expr]:
    """[X^r](1+c[1]X+...)**exponent, using a fixed rational recurrence."""
    if cap < 0 or not c or c[0] != 1:
        raise ValueError('cap >= 0 and c[0] = 1 are required')
    out = [s.S.One]
    for r in range(1, cap + 1):
        out.append(s.expand(sum((((exponent + 1)*i - r)*c[i]*out[r-i]
                                 for i in range(1, min(r, len(c)-1)+1)),
                                s.S.Zero)/r))
    return out


def upper_toeplitz(coefficients: Sequence[s.Expr], n: int) -> s.Matrix:
    if n < 1 or len(coefficients) < n:
        raise ValueError('not enough coefficients')
    return s.Matrix(n, n, lambda i, j: coefficients[j-i] if j >= i else 0)


def response_certificate(B: s.Expr, z: s.Symbol,
                         theta: s.Expr) -> dict[str, object]:
    """Build H=P diag(k-theta) W and the quotient-valued separator.

    B must have degree d >= 2 with a leading coefficient declared a unit.
    H maps U modulo constants to U'-(theta/d)*quo(B'*U,B).
    The output key eta represents an exact map coker(H) -> A/(p).
    """
    theta = s.sympify(theta)
    bp = s.Poly(B, z)
    d = bp.degree()
    if d < 2:
        raise ValueError('degree B must be at least two')
    lead = bp.LC()
    c = [s.S.One] + [s.cancel(bp.nth(d-i)/lead) for i in range(1, d+1)]
    n = d-1
    # Logarithmic-derivative coefficients.  An independent checker instead
    # differentiates and divides actual polynomials column by column.
    log = [s.Integer(d)]
    for r in range(1, n):
        log.append(s.expand(-r*c[r] - sum((c[i]*log[r-i]
                                          for i in range(1, r)), s.S.Zero)))
    H = s.Matrix(n, n, lambda i, j:
                 i+1-theta if i == j else
                 -theta*log[j-i]/d if i < j else 0).applyfunc(s.expand)
    plus = binomial_coefficients(c, theta/d, n-1)
    minus = binomial_coefficients(c, -theta/d, n-1)
    P = upper_toeplitz(plus, n)
    W = upper_toeplitz(minus, n)
    diagonal = s.diag(*[k-theta for k in range(1, n+1)])
    p = s.prod(theta-k for k in range(1, n+1))
    denom = [s.Integer(s.prod(k-l for l in range(1, n+1) if l != k))
             for k in range(1, n+1)]
    # No division by theta-k occurs here.
    E = s.Matrix(1, n, [s.prod(theta-l for l in range(1, n+1) if l != k)
                         /denom[k-1] for k in range(1, n+1)])
    eta = (E*W).applyfunc(s.expand)
    zeta = (-s.Matrix(1, n, [s.S.One/q for q in denom])*W).applyfunc(s.expand)
    section = (P*s.ones(n, 1)).applyfunc(s.expand)
    cofactor_weight = (P*s.diag(*[s.S.One/q for q in denom])*W).applyfunc(s.expand)
    return dict(d=d, n=n, H=H, P=P, W=W, diagonal=diagonal,
                p=p, E=E, eta=eta, zeta=zeta, section=section,
                cofactor_weight=cofactor_weight, c=c)


def exact_division(poly: s.Expr, divisor: s.Expr,
                   z: s.Symbol) -> tuple[s.Expr, s.Expr]:
    """Finite long division, used by canonical reconstruction.

    Only the declared unit LC(divisor) is inverted. Intermediate coefficient
    fractions are simplified, but no free polynomial coefficient is inverted.
    """
    f, b = s.Poly(s.expand(poly), z), s.Poly(s.expand(divisor), z)
    if b.is_zero:
        raise ZeroDivisionError('zero polynomial divisor')
    q = s.S.Zero
    while not f.is_zero and f.degree() >= b.degree():
        term = s.cancel(f.LC()/b.LC())*z**(f.degree()-b.degree())
        q += term
        f = s.Poly(s.expand(f.as_expr()-term*b.as_expr()), z)
    return s.expand(q), s.expand(f.as_expr())


def canonical_rows(h: s.Expr, k: s.Expr, m: int, n: int, D: int,
                   deltas: dict[int, s.Expr], depth: int,
                   z: s.Symbol) -> dict[str, object]:
    """R10 exact canonical recursion, for rational-contact calibrations.

    This helper computes every nonlinear earlier-row contribution. The
    symbolic all-degree proof does not rely on this finite calibration.
    B' inverse is computed only for rational contacts where it exists; in a
    general coefficient algebra use the R10 explicit prescribed-unit Bezout
    identity instead of s.invert.
    """
    if not (1 < m < n and D > 0 and depth >= 0):
        raise ValueError('invalid contact/depth')
    alpha, beta, M, S = m*D, n*D, m*n*D, (m+n)*D
    C = s.expand(beta*s.diff(h,z)*k-alpha*h*s.diff(k,z))
    if C == 0 or s.Poly(C,z).degree() != 0:
        raise ValueError('contact source must be a nonzero scalar')
    Lam = s.Poly(k,z).LC()**m/s.Poly(h,z).LC()**n
    B = s.expand(k**m-Lam*h**n)
    d, bp = s.Poly(B,z).degree(), s.diff(B,z)
    inv = s.invert(bp, B, z)
    f, g, rho = [h], [k], [C]
    t = s.Dummy('series')
    for j in range(1, depth+1):
        R = s.expand(sum(((beta-j+i)*s.diff(f[i],z)*g[j-i]
                          -(alpha-i)*f[i]*s.diff(g[j-i],z)
                          for i in range(1,j)), s.S.Zero))
        # Small calibration only; all finite nonlinear products are retained.
        F = sum(f[i]*t**i for i in range(j))
        G = sum(g[i]*t**i for i in range(j))
        T = s.expand(G**m-Lam*F**n).coeff(t,j)
        e = s.expand(deltas.get(j,0)-T)
        _, U0 = exact_division(e*inv, B, z)
        numerator = s.expand(e-bp*U0)
        quotient, rem = exact_division(numerator, B, z)
        if rem != 0:
            raise ArithmeticError('Bezout inverse did not give exact division')
        V0 = s.expand(quotient/M)
        gamma = s.Rational(S-j,M)
        r0 = s.expand(R/C+s.diff(U0,z)+(S-j)*V0)
        W, r = s.S.Zero, r0
        while r != 0 and s.Poly(r,z).degree() >= d-1:
            rp = s.Poly(r,z)
            ell = rp.degree()-d+1
            multiplier = s.Poly(B,z).LC()*(ell+(1-gamma)*d)
            term = s.cancel(rp.LC()/multiplier)*z**ell
            W += term
            r = s.expand(r-(B*s.diff(term,z)+(1-gamma)*bp*term))
        U = s.expand(U0-B*W)
        V = s.expand(V0+bp*W/M)
        f.append(s.expand(s.diff(h,z)*U+alpha*h*V))
        g.append(s.expand(s.diff(k,z)*U+beta*k*V))
        rho.append(s.expand(C*r))
    return dict(f=f,g=g,rho=rho,B=B,C=C)


def resonant_depths(M: int, S: int, d: int, cap: int | None = None
                    ) -> list[tuple[int,int]]:
    """Exact symbolic arithmetic classification, no degree-pair sampling."""
    from math import gcd
    if not (M > S >= 1 and d >= 2):
        raise ValueError('M > S >= 1, d >= 2 required')
    g = gcd(M,d)
    q = M//g
    pairs = [(S-r*q, (d//g)*r) for r in range(1, (S-1)//q+1)]
    return sorted((j,k) for j,k in pairs if cap is None or j <= cap)
