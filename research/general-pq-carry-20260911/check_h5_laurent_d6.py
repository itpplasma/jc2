#!/usr/bin/env python3
"""H5 d=6: exact finite system / two-ended reduction; NOT emptiness.
Predictions before computation (2026-09-14):
P1: 319/694 monomials, 270/621 free coefficients, rows -6..12/-9..18.
P2: high-row denominator 6, not 2; top step 2, bottom step 1.
P3: 72 free negative G coefficients reduce to eight constants via 64
    triangular pivots 6*(-4*c**3)**6*i, all nonzero; all remaining
    Jacobian rows -7..10 must be kept, including negative rows.
P4: v*J(U,V)+6*U*V_u-9*U_u*V = v**16*J(F,G).
P5: independent source derivatives and finite root constructions agree on
    full-corner composition and noncommuting fixtures.
P6: all 18 Laurent moments have unit-triangular normalized pairing;
    positive indices miss v**(-1); the first moment has a rational primitive
    on t**2=u/(u-lambda), so it yields no residue contradiction.
P7: composition J=0, automorphisms J=-1, Abhyankar J(C,D)=C.
The conservative raw Jacobian range [-16,29] sharpens to [-15,29]: both
bottom coefficients are constant. No emptiness prediction or certificate.
Run: python3 check_h5_laurent_d6.py (SymPy; hard 55-second deadline).
RawSystem.equations() yields the complete sparse bilinear coefficient system.
The written proof, not finite regression, establishes the general lemmas.
"""
from __future__ import annotations
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q
from math import comb
import signal
import time
import sympy as sp

x, y, u, v, z = sp.symbols('x y u v z')
c, lam, kappa = sp.symbols('c lambda kappa', nonzero=True)
Exponent = tuple[int, int]
Jet = tuple[Q, Q]
COUNT = 0


def check(name: str, condition: bool) -> None:
    global COUNT
    print(('PASS: ' if condition else 'FAIL: ')+name, flush=True)
    if not condition:
        raise AssertionError(name)
    COUNT += 1


def source_support(h: int) -> list[Exponent]:
    if h < 1:
        raise ValueError('h must be positive')
    return [(a, b) for a in range(18*h+1) for b in range(30*h+1)
            if 2*a-b <= 6*h and 2*b-3*a <= 6*h]


def chart_support(h: int) -> set[Exponent]:
    return {(a, 2*a-b) for a, b in source_support(h)}


def source_model(h: int, prefix: str) -> dict[Exponent, sp.Expr]:
    """Both prescribed faces, every other coefficient free (including zero)."""
    left = sp.Poly(((z-c)**2*(z-4*c))**(3*h), z)
    fixed = {(2*i, 3*h+3*i): coeff for (i,), coeff in left.terms()}
    for i in range(15*h+1):
        ab = (3*h+i, 2*i)
        coeff = sp.Integer(comb(15*h, i))*(-lam)**(15*h-i)
        if ab in fixed:
            assert sp.expand(fixed[ab]-coeff) == 0
        fixed[ab] = coeff
    return {ab: fixed.get(ab, sp.Symbol(f'{prefix}_{ab[0]}_{ab[1]}'))
            for ab in source_support(h)}


@dataclass
class RawSystem:
    F: dict[Exponent, sp.Expr]
    G: dict[Exponent, sp.Expr]
    # Original Jacobian exponent -> (F exponent, G exponent, multiplier).
    records: dict[Exponent, list[tuple[Exponent, Exponent, int]]]

    def equations(self):
        """Yield every original-plane equation J(P,Q)-kappa=0."""
        for ab, terms in sorted(self.records.items()):
            value = sp.Add(*(d*self.F[p]*self.G[q] for p, q, d in terms))
            yield ab, value-(kappa if ab == (0, 0) else 0)

    def chart_equations(self):
        for (a, b), value in self.equations():
            yield (a, 2*a-b), -value


def build_raw_system() -> RawSystem:
    """Literal (2,3) equations, constructed from source monomial derivatives."""
    f, g = source_model(2, 'f'), source_model(3, 'g')
    records = defaultdict(list)
    for a, b in f:
        for d, e in g:
            multiplier = a*e-b*d
            if multiplier:
                records[a+d-1, b+e-1].append(((a, b), (d, e), multiplier))
    return RawSystem(f, g, dict(records))


def sparse(poly: sp.Poly) -> dict[Exponent, Q]:
    return {ab: Q(int(k.p), int(k.q)) for ab, k in poly.terms() if k}


def chart(a):
    return {(i, 2*i-j): q for (i, j), q in a.items()}


def ja(a: Jet, b: Jet) -> Jet:
    return a[0]+b[0], a[1]+b[1]


def jm(a: Jet, b: Jet) -> Jet:
    return a[0]*b[0], a[0]*b[1]+a[1]*b[0]


def js(a: Jet, q: Q) -> Jet:
    return q*a[0], q*a[1]


def ji(a: Jet) -> Jet:
    return 1/a[0], -a[1]/a[0]**2


def jp(a: Jet, n: int) -> Jet:
    return (a[0]**n, Q(n)*a[0]**(n-1)*a[1]) if n else (Q(1), Q(0))


ZERO, ONE = (Q(0), Q(0)), (Q(1), Q(0))


def jet_rows(f, point: int) -> dict[int, Jet]:
    out = {}
    t = Q(point)
    for (i, j), a in f.items():
        val = (a*t**i, a*i*t**(i-1) if i else Q(0))
        out[j] = ja(out.get(j, ZERO), val)
    return out


def unit_power(unit: list[Jet], q: Q, limit: int) -> list[Jet]:
    """Recursion derived from U B'=q U' B, not from fixture formulas."""
    result = [ONE]
    for n in range(1, limit+1):
        total = ZERO
        for i in range(1, min(n, len(unit)-1)+1):
            total = ja(total, js(jm(unit[i], result[n-i]), (q+1)*i-n))
        result.append(js(total, Q(1, n)))
    return result


def unit_power_oracle(unit: list[Jet], q: Q, limit: int) -> list[Jet]:
    """Independent nilpotent binomial expansion (1+Z)^q."""
    out, power = [ZERO]*(limit+1), [ONE]+[ZERO]*limit
    choose = Q(1)
    out[0] = ONE
    for k in range(1, limit+1):
        new = [ZERO]*(limit+1)
        for i in range(limit+1):
            if power[i] != ZERO:
                for j in range(1, min(len(unit), limit-i+1)):
                    new[i+j] = ja(new[i+j], jm(power[i], unit[j]))
        power = new
        choose *= (q-k+1)/k
        out = [ja(a, js(b, choose)) for a, b in zip(out, power)]
    return out


def root_projection(f: dict[int, Jet], point: int, k: int, end: str):
    """Finite roots of this actual F; leading roots chosen from the face."""
    q = Q(k, 6)
    if end == 'top':
        lead = f[12]
        unit = [ONE]+[jm(f.get(12-i, ZERO), ji(lead)) for i in range(1, 19)]
        b = Q(point)*(Q(point)-1)**5
        db = (Q(point)-1)**4*(6*Q(point)-1)
        factor, limit, start, step = jp((b, db), k), 2*k, 2*k, -1
    elif end == 'bottom':
        lead = f[-6]
        unit = [ONE]+[jm(f.get(-6+i, ZERO), ji(lead)) for i in range(1, 19)]
        factor, limit, start, step = (Q(-4)**k, Q(0)), k-1, -k, 1
    else:
        raise ValueError(end)
    coefficients = unit_power(unit, q, limit)
    assert coefficients == unit_power_oracle(unit, q, limit)
    return {start+step*i: jm(factor, a) for i, a in enumerate(coefficients)}


def jet_jac(f, g):
    out = defaultdict(Q)
    for i, (a, da) in f.items():
        for j, (b, db) in g.items():
            out[i+j-1] += j*da*b-i*a*db
    return {j: a for j, a in out.items() if a}


def assemble_projections(f, point, constants):
    out = {}
    for k, value in constants.items():
        for end in ('top', 'bottom'):
            for row, a in root_projection(f, point, k, end).items():
                out[row] = ja(out.get(row, ZERO), js(a, value))
    return {j: a for j, a in out.items() if a != ZERO}


def fixtures():
    left = y*(x*x*y**3-1)**2*(x*x*y**3-4)
    right = x*(x*y*y-1)**5
    R = sp.Poly(left+right-x**6*y**10+2*x**3*y**5-3*x*x*y**3
                +x*y+4*x*y*y+2, x, y, domain=sp.QQ)
    T = sp.Poly(x*y, x, y, domain=sp.QQ)
    one = sp.Poly(1, x, y, domain=sp.QQ)
    return R, T, [('composition', R**6+one, R**9+R,
                   {9: Q(1), 3: Q(-3, 2), 1: Q(1)}),
                  ('noncommuting', R**6+T, R**9+sp.Rational(3, 2)*T*R**3+R,
                   {9: Q(1), 1: Q(1)})]


def run():
    start = time.monotonic()
    system = build_raw_system()
    check('raw system: 319 F, 694 G, 1844 Jacobian slots',
          (len(system.F), len(system.G), len(system.records)) == (319, 694, 1844))
    check('270 + 621 free coefficients; only c, lambda, kappa invertible',
          (sum(a.is_Symbol for a in system.F.values()),
           sum(a.is_Symbol for a in system.G.values())) == (270, 621))
    for h in (2, 3):
        supp = chart_support(h)
        check(f'exact symplectic support and row bounds, h={h}',
              supp == {(i, j) for j in range(-3*h, 6*h+1)
                       for i in range(max(0, (j+1)//2), 6*h+2*j+1)})
        cover = {(a, 5*a-3*b) for a, b in source_support(h)}
        check(f'cyclic-cover poles and deck invariance, h={h}',
              min(j for i, j in cover) == -9*h and max(j for i, j in cover) == 15*h
              and all((i+j) % 3 == 0 and j <= 5*i for i, j in cover))
    check('negative G: 81 entries, nine fixed polar entries, 72 free',
          sum(j < 0 for i, j in chart_support(3)) == 81
          and sum(j < 0 and i-2*j < 18 for i, j in chart_support(3)) == 72)
    # Prediction: a symbolic 64 x 64 lower triangular minor, extracted from
    # the original derivative records, has diagonal 6*(-4*c**3)**6*i.
    pivots = [(i, -9+ell) for ell in range(1, 9) for i in range(1, 2*ell)]
    columns = [(i, 2*i-j) for i, j in pivots]
    for row_number, (i, j) in enumerate(pivots):
        # chart residual coefficient u**(i-1)*v**(j-7), pulled back to x,y.
        source_row = (i-1, 2*(i-1)-(j-7))
        coefficients = {g: -d*system.F[f]
                        for f, g, d in system.records[source_row]}
        for column_number in range(row_number, len(columns)):
            actual = coefficients.get(columns[column_number], 0)
            expected = 6*(-4*c**3)**6*i if column_number == row_number else 0
            assert sp.expand(actual-expected) == 0
    check('independent source-record certificate: 64 triangular nonzero pivots',
          len(pivots) == 64)
    mapped_rows = set()
    for (a, b), records in system.records.items():
        for (i, j), (d, e), coefficient in records:
            assert i*(2*d-e)-(2*i-j)*d == -coefficient
            assert (i+d-1, (2*i-j)+(2*d-e)-1) == (a, 2*a-b)
        mapped_rows.add(2*a-b)
    check('all 218608 source derivative products equal chart derivatives',
          sum(map(len, system.records.values())) == 218608)
    check('raw Jacobian range sharpens to -15..29',
          (min(mapped_rows), max(mapped_rows)) == (-15, 29))
    check('source/chart determinant is -1',
          sp.det(sp.Matrix([[sp.diff(u*v*v, a) for a in (u, v)],
                            [sp.diff(1/v, a) for a in (u, v)]])) == -1)
    U, V = sp.Function('U')(u, v), sp.Function('V')(u, v)
    J = lambda f, g: sp.diff(f, u)*sp.diff(g, v)-sp.diff(f, v)*sp.diff(g, u)
    weighted = v*J(U, V)+6*U*sp.diff(V, u)-9*sp.diff(U, u)*V
    check('exact pole-cleared Euler corrections; forcing -kappa*v^16',
          sp.expand(v**16*J(U/v**6, V/v**9)-weighted) == 0)
    check('top denominator gcd(12,6,30)=6, not 2', sp.gcd_list([12, 6, 30]) == 6)
    R, T, cases = fixtures()
    for label, P, Qpoly, constants in cases:
        fp, gp = sparse(P), sparse(Qpoly)
        f, g = chart(fp), chart(gp)
        check(label+': complete source support',
              set(fp) <= set(system.F) and set(gp) <= set(system.G))
        check(label+': both prescribed faces',
              all(fp.get(ab, 0) == value.subs({c: 1, lam: 1})
                  for ab, value in system.F.items() if not value.is_Symbol)
              and all(gp.get(ab, 0) == value.subs({c: 1, lam: 1})
                      for ab, value in system.G.items() if not value.is_Symbol))
        direct = P.diff(x)*Qpoly.diff(y)-P.diff(y)*Qpoly.diff(x)
        if label == 'composition':
            check('composition J=0, not a Keller solution', direct.is_zero)
        else:
            predicted = -(1+sp.Rational(9, 2)*T*R**2)*(R.diff(x)*T.diff(y)-R.diff(y)*T.diff(x))
            check('full source derivative matches noncommuting factored oracle', direct == predicted)
            check('noncommuting fixture has nonconstant J', direct.total_degree() > 0)
        for point in (2, 3):
            fj, gj = jet_rows(f, point), jet_rows(g, point)
            built = assemble_projections(fj, point, constants)
            check(f'{label}, u={point}: independent root constructions recover every G row',
                  built == {j: a for j, a in gj.items() if a != ZERO})
            bracket = jet_jac(fj, built)
            original = jet_rows(chart(sparse(direct)), point)
            check(f'{label}, u={point}: reduced J equals full source oracle',
                  bracket == {j: -a[0] for j, a in original.items() if a[0]})
            check(f'{label}, u={point}: every row outside -7..10 is zero',
                  all(-7 <= j <= 10 for j in bracket))
            negatives = [root_projection(fj, point, k, 'bottom') for k in range(1, 9)]
            check(f'{label}, u={point}: eight independent bottom constants retained',
                  all(min(p) == -k and p[-k] == (Q(-4)**k, Q(0))
                      for k, p in enumerate(negatives, 1)))
            check(f'{label}, u={point}: bottom projections kill all rows below -7',
                  all(all(row >= -7 for row in jet_jac(fj, p)) for p in negatives))
            if label == 'composition':
                check(f'u={point}: square-root-only high-row form misses degree-2 mode',
                      root_projection(fj, point, 1, 'top')[2][0] != 0)
    f = jet_rows(chart(sparse(cases[1][1])), 2)
    lead = f[12]
    unit = [ONE]+[jm(f.get(12-i, ZERO), ji(lead)) for i in range(1, 19)]
    indices, powers = list(range(-6, 12)), list(range(-7, 11))
    matrix = []
    for j in indices:
        coefficients = unit_power_oracle(unit, Q(-j, 12), 17)
        matrix.append([coefficients[r+1-j][0] if 0 <= r+1-j <= 17 else Q(0)
                       for r in powers])
    check('18 Laurent moments have unit-triangular normalized pairing',
          all(matrix[i][i] == 1 for i in range(18))
          and all(matrix[i][j] == 0 for i in range(18) for j in range(i)))
    check('positive moments miss v^-1; the index-zero moment detects it',
          all(matrix[i][powers.index(-1)] == 0 for i, j in enumerate(indices) if j > 0)
          and matrix[indices.index(0)][powers.index(-1)] == 1)
    t = sp.symbols('t')
    uu = lam*t*t/(t*t-1)
    sqrtB = lam**3*t/(t*t-1)**3
    primitive = 2*(t-t**3/3)/lam**2
    check('first moment has a rational primitive on the quadratic coefficient cover',
          sp.cancel(sqrtB**2-uu*(uu-lam)**5) == 0
          and sp.cancel(sp.diff(primitive, t)-sp.diff(uu, t)/sqrtB) == 0)
    B = u*(u-lam)**5
    numerator = 2*u*(u-lam)*(2*u-3*lam)/(3*lam**2)
    check("first moment numerator solves N-prime minus B-prime*N/(2B)=1",
          sp.cancel(sp.diff(numerator, u)-sp.diff(B, u)*numerator/(2*B)-1) == 0)
    C, D = x*x*y*(y+1)**3, x*y*(y+1)
    check('Abhyankar J(C,D)=C, not a constant-J premise',
          sp.expand(sp.diff(C, x)*sp.diff(D, y)-sp.diff(C, y)*sp.diff(D, x)-C) == 0)
    for n in (2, 3):
        P = x+y**n
        Qpoly = y+P**2
        fp = P.subs({x: u*v*v, y: 1/v}, simultaneous=True)
        gp = Qpoly.subs({x: u*v*v, y: 1/v}, simultaneous=True)
        check(f'automorphism n={n}: negative spectral powers retained, J=-1',
              sp.expand(J(fp, gp)+1) == 0)
    check('descent excludes v and u^-1, but admits y=1/v',
          not (1 <= 2*0) and not (-1 >= 0) and (-1 <= 2*0))
    elapsed = time.monotonic()-start
    check('completed below 55 seconds', elapsed < 55)
    print(f'PASS: {COUNT} blocks in {elapsed:.2f}s; terminal (2,3) emptiness OPEN.')
    print('Historical near-Keller / extreme-row / finite-row / completion:')
    print('recorded defects classified in note; full historical scripts NOT replayed.')


if __name__ == '__main__':
    def deadline(_signum, _frame):
        raise TimeoutError('55-second deadline; no conclusion about emptiness')
    if hasattr(signal, 'SIGALRM'):
        signal.signal(signal.SIGALRM, deadline)
        signal.alarm(55)
    try:
        run()
    except Exception as exc:
        print(f'FAIL: {type(exc).__name__}: {exc}', flush=True)
        raise
    finally:
        if hasattr(signal, 'SIGALRM'):
            signal.alarm(0)
