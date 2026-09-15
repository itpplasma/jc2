#!/usr/bin/env python3
"""Exact controls for R10-05 notes 10--12; no network or repository access.

Requires Python 3 and SymPy. Predictions were frozen in notes 10--12:
source-sign transport, normalized discriminant/connection equality, integral
frame invariance, rational-frame erasure, index-square correction, exact
orbit growth, rational-mate failures of descent, and automorphism controls.
Additional frozen predictions before this script's first execution: the
cubic q=z**3-3*z has finite trace residues 1/2 at +/-2; the smooth elliptic
order z**2=q**3-q has finite trace residues 1/2 at -1,0,1 despite exact dq.
None of these finite controls proves the universal stable-lattice producer.
"""
from __future__ import annotations

from collections import Counter
import json
import sympy as sp

z, q, x, y, u, t, v, tau, p = sp.symbols('z q x y u t v tau p')
checks: list[str] = []


def equal(label: str, actual: sp.Expr, expected: sp.Expr = sp.S.Zero) -> None:
    residual = sp.cancel(actual - expected)
    if residual != 0:
        raise AssertionError(f'{label}: residual {residual}')
    checks.append(label)


def matrix_equal(label: str, actual: sp.Matrix, expected: sp.Matrix) -> None:
    if actual.shape != expected.shape:
        raise AssertionError(f'{label}: incompatible matrix dimensions')
    residuals = [sp.cancel(a-b) for a, b in zip(actual, expected)]
    if any(value != 0 for value in residuals):
        raise AssertionError(f'{label}: residuals {residuals}')
    checks.append(label)


def valuation(expr: sp.Expr, var: sp.Symbol) -> int | sp.core.numbers.Infinity:
    expr = sp.cancel(expr)
    if expr == 0:
        return sp.oo
    num, den = sp.fraction(expr)
    n, d = sp.Poly(num, var), sp.Poly(den, var)
    return min(m[0] for m in n.monoms()) - min(m[0] for m in d.monoms())


def leading(expr: sp.Expr, var: sp.Symbol) -> sp.Expr:
    num, den = sp.fraction(sp.cancel(expr))
    n, d = sp.Poly(num, var), sp.Poly(den, var)
    nv, dv = min(m[0] for m in n.monoms()), min(m[0] for m in d.monoms())
    return sp.cancel(n.nth(nv)/d.nth(dv))


def jac(F: sp.Expr, G: sp.Expr, a: sp.Symbol, b: sp.Symbol) -> sp.Expr:
    return sp.diff(F, a)*sp.diff(G, b)-sp.diff(F, b)*sp.diff(G, a)


def connection(f: sp.Expr) -> tuple[sp.Matrix, sp.Matrix, sp.Expr]:
    """Power-basis trace Gram matrix and d/dq connection, computed separately."""
    field = sp.QQ.frac_field(q)
    poly = sp.Poly(f, z, domain=field)
    d = poly.degree()
    if poly.LC() != 1:
        raise ValueError('The presentation must be monic in z')

    def rem(expr: sp.Expr) -> sp.Expr:
        return sp.rem(sp.Poly(expr, z, domain=field), poly).as_expr()

    mul = sp.zeros(d)
    for j in range(d):
        column = sp.Poly(rem(z**(j+1)), z, domain=field)
        for i in range(d):
            mul[i, j] = column.nth(i)
    powers = [sp.eye(d)]
    for _ in range(2*d-2):
        powers.append(powers[-1]*mul)
    H = sp.Matrix(d, d, lambda i, j: sp.trace(powers[i+j]))
    dz = rem(-sp.diff(f, q)*sp.invert(sp.diff(f, z), f, z))
    A = sp.zeros(d)
    for j in range(1, d):
        column = sp.Poly(rem(j*z**(j-1)*dz), z, domain=field)
        for i in range(d):
            A[i, j] = column.nth(i)
    return H, A, sp.factor(H.det())


def discriminant_controls() -> None:
    for b in range(1, 9):
        f = z**b-b*q
        H, A, discr = connection(f)
        equal(f'different b={b}: trace/resultant discriminant',
              discr, sp.discriminant(f, z))
        equal(f'different b={b}: degree', sp.degree(discr, q), b-1)
        expected = sp.diag(*[sp.Rational(j, b)/q for j in range(b)])
        matrix_equal(f'different b={b}: connection', A, expected)
        matrix_equal(f'different b={b}: metric derivative',
                     H.diff(q), A.T*H+H*A)
        equal(f'different b={b}: logarithmic derivative',
              sp.trace(A), sp.diff(discr, q)/(2*discr))
        equal(f'different b={b}: residue', sp.residue(sp.trace(A), q, 0),
              sp.Rational(b-1, 2))
        if b >= 2:
            U = sp.eye(b)
            U[0, 1] = q**2+q+1
            Anew = U.inv()*A*U+U.inv()*U.diff(q)
            equal(f'different b={b}: integral frame determinant', U.det(), 1)
            equal(f'different b={b}: integral trace invariance',
                  sp.trace(Anew), sp.trace(A))
            equal(f'different b={b}: integral Gram determinant',
                  (U.T*H*U).det(), discr)

    H, A, discr = connection(z**3-q)
    U = sp.diag(1/q, 1, 1)
    rational_A = U.inv()*A*U+U.inv()*U.diff(q)
    equal('frame: original cubic residue', sp.residue(sp.trace(A), q, 0), 1)
    equal('frame: rational frame erases trace', sp.trace(rational_A), 0)
    equal('frame: forbidden pole in determinant', valuation(U.det(), q), -1)
    equal('frame: original ramification remains', sp.degree(discr, q), 2)

    H, _, discr = connection(z**2-q)
    index = sp.diag(1, q)
    equal('order: normal discriminant', discr, 4*q)
    equal('order: nonnormal discriminant', (index.T*H*index).det(), 4*q**3)
    equal('order: index-square correction', (index.T*H*index).det(),
          index.det()**2*discr)
    equal('order: independent nonnormal minimal polynomial',
          sp.discriminant(z**2-q**3, z), 4*q**3)

    for name, f, points, mass in (
        ('cubic', z**3-3*z-q, (-2, 2), 2),
        ('elliptic', z**2-(q**3-q), (-1, 0, 1), 3),
    ):
        H, A, discr = connection(f)
        equal(f'{name}: trace/resultant', discr, sp.discriminant(f, z))
        equal(f'{name}: discriminant degree', sp.degree(discr, q), mass)
        equal(f'{name}: logarithmic trace', sp.trace(A), sp.diff(discr, q)/(2*discr))
        matrix_equal(f'{name}: metric derivative', H.diff(q), A.T*H+H*A)
        for point in points:
            equal(f'{name}: residue at {point}', sp.residue(sp.trace(A), q, point),
                  sp.Rational(1, 2))
        equal(f'{name}: all finite residues',
              sum(sp.residue(sp.trace(A), q, point) for point in points),
              sp.Rational(mass, 2))
    equal('elliptic: smooth squarefree cover', sp.gcd(q**3-q, 3*q**2-1), 1)


def source_sign_controls() -> None:
    F = t**2*((u+2/t)**2+1)+3
    G = t**3*((u+2/t)**3+sp.Rational(3, 2)*(u+2/t))+7*F+11
    equal('contact: complete source with lower rows', jac(F, G, u, t), -3*t**4)
    for a, b0 in ((1, 1), (2, 1), (3, 2), (5, 3), (7, 1), (1, 4)):
        sub = {u: 2+v*tau**(-a), t: tau**b0}
        FF, GG = F.subs(sub, simultaneous=True), G.subs(sub, simultaneous=True)
        Tnew = 5*b0-a
        equal(f'adapter {(a,b0)}: whole source', jac(FF, GG, v, tau),
              -3*b0*tau**(Tnew-1))
        equal(f'adapter {(a,b0)}: angular derivative', sp.diff(FF, v),
              tau**(-a)*sp.diff(F, u).subs(sub, simultaneous=True))
        old_ord, c = sp.symbols('old_ord c', integer=True)
        equal(f'adapter {(a,b0)}: signed order',
              -(old_ord+a*c)-c*Tnew, -old_ord-c*b0*5)
    for alpha in (sp.I, -sp.I):
        branch = alpha*sum(sp.binomial(sp.Rational(1,2), j)*(-(p-3)*z*z)**j
                           for j in range(5))-2*z
        FF = F.subs({u: branch, t: 1/z}, simultaneous=True)
        GG = G.subs({u: branch, t: 1/z}, simultaneous=True)
        Fu = sp.diff(F, u).subs({u: branch, t: 1/z}, simultaneous=True)
        if valuation(FF-p, z) < 8:
            raise AssertionError('Insufficient contact branch accuracy')
        checks.append(f'contact {alpha}: generic-fibre branch accuracy')
        equal(f'contact {alpha}: pole order', valuation(GG, z), -3)
        equal(f'contact {alpha}: nonzero leading coefficient', leading(GG, z), alpha/2)
        equal(f'contact {alpha}: source signed order', -valuation(Fu,z)-5, -3)

    for b in range(1, 6):
        P = x+x**(b+1)*y
        mate = 1/(b*x**b)
        equal(f'rational b={b}: exact Jacobian', jac(P, mate, x, y), 1)
        equal(f'rational b={b}: forbidden x denominator', valuation(mate, x), -b)
        xx, yy = 1/z, p*z**(b+1)-z**b
        equal(f'rational b={b}: actual generic fibre', P.subs({x:xx,y:yy}), p)
        equal(f'rational b={b}: finite boundary index', mate.subs(x, xx), z**b/b)
        tt, uu = 1/yy, yy**3/z
        FC = P.subs({x:u*t**3,y:1/t}, simultaneous=True)
        GC = mate.subs(x,u*t**3)
        equal(f'rational b={b}: exact chart source', jac(FC,GC,u,t), -t)
        FU = sp.diff(FC,u).subs({u:uu,t:tt}, simultaneous=True)
        bb = -valuation(tt,z)
        equal(f'rational b={b}: positive signed order', -valuation(FU,z)-2*bb, b)
        equal(f'rational b={b}: exact differential', -tt*sp.diff(tt,z)/FU, z**(b-1))


def orbit_controls() -> None:
    for e in range(1, 6):
        for a in range(1, 6):
            actual = z**(-a)
            for n in range(7):
                expected = (-1)**n*sp.prod(a+j*e for j in range(n))*z**(-a-n*e)
                equal(f'orbit e={e},a={a},n={n}: exact finite pole', actual, expected)
                actual = sp.cancel(z**(1-e)*sp.diff(actual,z))
            actual = z**(-a)
            for n in range(7):
                if actual != 0 and valuation(actual,z) < -a+n*e:
                    raise AssertionError('Pole-of-q improvement fails')
                checks.append(f'pole-q e={e},a={a},n={n}: improvement')
                actual = sp.cancel(-z**(e+1)*sp.diff(actual,z))
    for b in range(1,6):
        P = x+x**(b+1)*y
        actual = x
        for n in range(7):
            predicted = (-1)**n*sp.prod(1+j*b for j in range(n))*x**(1+n*b)
            equal(f'plane-orbit b={b},n={n}: all-polynomial orbit', actual, predicted)
            equal(f'plane-orbit b={b},n={n}: degree bound attained',
                  sp.Poly(actual,x,y).total_degree(), 1+n*b)
            actual = sp.expand(jac(P,actual,x,y))



def divisor_growth_controls() -> None:
    """Prediction: pair pole divisors have the exact stabilized slopes in (5)."""
    for b in range(1, 6):
        fx, fy = 1/z, p*z**(b+1)-z**b
        for n in range(7):
            pole0 = max(0, -valuation(fx,z), -valuation(fy,z))
            poleinf = max(0, -valuation(fx.subs(z,1/z),z),
                          -valuation(fy.subs(z,1/z),z))
            equal(f'divisor b={b},n={n}: finite pair pole', pole0, 1+n*b)
            if n >= 2:
                equal(f'divisor b={b},n={n}: no pole over q infinity', poleinf, 0)
                equal(f'divisor b={b},n={n}: exact total mass', pole0+poleinf, 1+n*b)
            fx = sp.cancel(z**(1-b)*sp.diff(fx,z))
            fy = sp.cancel(z**(1-b)*sp.diff(fy,z))
    fx, fy = z, 1/(z*z-1)
    for n in range(1, 6):
        fx = sp.cancel(sp.diff(fx,z)/(3*z*z-3))
        fy = sp.cancel(sp.diff(fy,z)/(3*z*z-3))
        finite_mass = 0
        for point in (-1, 1):
            pole = max(0, -valuation(fx.subs(z,z+point),z),
                        -valuation(fy.subs(z,z+point),z))
            equal(f'divisor cubic n={n},point={point}: finite pair pole', pole, 1+2*n)
            finite_mass += pole
        poleinf = max(0, -valuation(fx.subs(z,1/z),z),
                      -valuation(fy.subs(z,1/z),z))
        equal(f'divisor cubic n={n}: no pole over q infinity', poleinf, 0)
        equal(f'divisor cubic n={n}: two-point mass', finite_mass, 2+4*n)


def automorphism_controls() -> None:
    r, s = sp.symbols('r s')
    for N, k in ((2,1), (3,2), (5,3)):
        P = x+y**N
        Q = y+P**k
        g2 = s-r**k
        g1 = r-g2**N
        equal(f'auto {(N,k)}: Jacobian', jac(P,Q,x,y), 1)
        equal(f'auto {(N,k)}: left x', g1.subs({r:P,s:Q},simultaneous=True), x)
        equal(f'auto {(N,k)}: left y', g2.subs({r:P,s:Q},simultaneous=True), y)
        equal(f'auto {(N,k)}: right P', P.subs({x:g1,y:g2},simultaneous=True), r)
        equal(f'auto {(N,k)}: right Q', Q.subs({x:g1,y:g2},simultaneous=True), s)
        ax, ay = x, y
        for _ in range(N+1):
            ax, ay = sp.expand(jac(P,ax,x,y)), sp.expand(jac(P,ay,x,y))
        equal(f'auto {(N,k)}: x orbit terminates', ax, 0)
        equal(f'auto {(N,k)}: y orbit terminates', ay, 0)


def main() -> None:
    discriminant_controls()
    source_sign_controls()
    orbit_controls()
    divisor_growth_controls()
    automorphism_controls()
    for label in checks:
        print('PASS', label)
    groups = Counter(label.split(':')[0].split()[0] for label in checks)
    print(json.dumps({'checks':len(checks),'groups':dict(sorted(groups.items())),
                      'sympy':sp.__version__,'status':'PASS'},sort_keys=True))
    print('Scope: exact identities and controls; universal JC2 producer not proved.')


if __name__ == '__main__':
    main()
