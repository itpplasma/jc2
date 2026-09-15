#!/usr/bin/env python3
"""R8-8: exact all-profile b=8,P=5,Q=1 completion exclusion.

Predictions, fixed before the validation run:
* Independent binomial expansion and all face-Jacobian coefficients agree.
* The complete sourced lift through deficit 43 has seven free kernel
  parameters and exactly one compatibility at each of 39,40,41,42,43.
* Direct differentiation verifies each rational lift BEFORE forbidden
  coefficients are discarded; every discarded coefficient is in the retained
  compatibility ideal. Every allowed coefficient and every profile root is kept.
* Four normalized necessary equations imply sigma**8 belongs to their ideal.

The coefficient algebra is Q[theta]/E(theta), retaining ALL roots; no rational
Groebner basis, floating point, root selection, or modular-to-char-0 inference.
Requires Python 3.10+ and SymPy. The accompanying exact arithmetic helper uses
Python integers with a shared denominator and SymPy Euclidean inversion only.
The Q=1 theorem is fixed-degree; this is NOT a proof for every Q or every K.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from math import factorial
from time import perf_counter
from pathlib import Path
import argparse
import json
import sympy as sp
from r8_alpha1_exact_arithmetic import ANP

START = perf_counter()
CHECKS = 0
MOD: list[int] = []
SCALARS: dict[object, ANP] = {}
# Parameter polynomials use sorted tuples of variable indices, with repetitions.
Param = dict[tuple[int, ...], ANP]
Plane = dict[tuple[int, int], Param]


def check(ok: bool, label: str) -> None:
    global CHECKS
    CHECKS += 1
    if not ok:
        raise AssertionError('FAIL: ' + label)
    if perf_counter() - START >= 59:
        raise TimeoutError('59-second internal checker cap')


def scalar(x: object) -> ANP:
    if isinstance(x, ANP):
        return x
    if x not in SCALARS:
        SCALARS[x] = ANP([x], MOD)
    return SCALARS[x]


def constant(x: object) -> Param:
    return {(): scalar(x)} if x else {}


def add(a: Param, b: Param, factor: object = 1) -> Param:
    out = a.copy()
    for mon, coefficient in b.items():
        value = out.get(mon, 0) + factor * coefficient
        if value:
            out[mon] = value
        else:
            out.pop(mon, None)
    return out


def scale(a: Param, factor: object) -> Param:
    out = {}
    for mon, coefficient in a.items():
        value = coefficient * factor
        if value:
            out[mon] = value
    return out


def multiply(a: Param, b: Param) -> Param:
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            mon = tuple(sorted(ma + mb))
            out[mon] = out.get(mon, 0) + ca * cb
    return {mon: coefficient for mon, coefficient in out.items() if coefficient}


def ppow(a: Param, exponent: int) -> Param:
    result = constant(1)
    for _ in range(exponent):
        result = multiply(result, a)
    return result


def plane_add(dst: Plane, src: Plane, factor: object = 1) -> None:
    for mon, poly in src.items():
        value = add(dst.get(mon, {}), poly, factor)
        if value:
            dst[mon] = value
        else:
            dst.pop(mon, None)


def bracket_constant(f: dict, g: Plane) -> Plane:
    """Producer: monomial determinant formula."""
    out = {}
    for (i, h), coefficient in f.items():
        for (j, k), poly in g.items():
            det = i*k-h*j
            if det:
                key = i+j-1, h+k-1
                plane_add(out, {key: scale(poly, det*coefficient)})
    return out


def product_r_derivative(f: dict, g: Plane) -> Plane:
    out = {}
    for (i, h), coefficient in f.items():
        if i:
            for (j, k), poly in g.items():
                plane_add(out, {(i+j-1, h+k): scale(poly, i*coefficient)})
    return out


def differentiate(poly: Plane, axis: int) -> Plane:
    """Independent oracle; Laurent exponents, including negative ones, allowed."""
    out = {}
    for mon, coefficient in poly.items():
        power = mon[axis]
        if power:
            exponent = list(mon)
            exponent[axis] -= 1
            out[tuple(exponent)] = scale(coefficient, power)
    return out


def plane_product(a: Plane, b: Plane) -> Plane:
    out = {}
    for (i, h), ca in a.items():
        for (j, k), cb in b.items():
            plane_add(out, {(i+j, h+k): multiply(ca, cb)})
    return out


def direct_jacobian(a: Plane, b: Plane) -> Plane:
    out = plane_product(differentiate(a, 0), differentiate(b, 1))
    plane_add(out, plane_product(differentiate(a, 1), differentiate(b, 0)), -1)
    return out


@dataclass(frozen=True)
class Label:
    b: int = 8
    P: int = 5
    Q: int = 1
    m: int = 5
    n: int = 13
    K: int = 3
    L: int = 8

    @property
    def R(self) -> int:
        return self.b*self.Q+self.P

    @property
    def N(self) -> int:
        return self.K+self.L

    @property
    def C(self) -> int:
        return self.b*(self.b-1)-1


def build_profile_algebra() -> tuple[dict, list[ANP], list[ANP]]:
    """Independent finite binomial sum; exact resultant/subresultant identities."""
    global MOD
    u, x, z = sp.symbols('u x z')
    A = 1+u+x*u**2+z*u**3
    nu = sp.Rational(13, 5)
    # Truncation at 11 is exact for those coefficients because A-1 has order 1.
    power, binomial = sp.Poly(1, u), sp.Poly(0, u)
    V = sp.Poly(A-1, u)
    for k in range(12):
        binomial += power*sp.binomial(nu, k)
        power *= V
        power = sp.Poly.from_dict({mon: c for mon, c in power.terms() if mon[0] <= 11}, u)
    f9, f10 = [sp.Poly(binomial.nth(j), z, x).clear_denoms()[1].as_expr() for j in (9, 10)]
    sub = sp.subresultants(f9, f10, z)
    E = sp.Poly(sub[-1], x).primitive()[1]
    linear = sp.Poly(sub[-2], z)
    check(linear.degree() == 1, 'linear last nonconstant subresultant')
    a, b = [sp.Poly(c, x) for c in linear.all_coeffs()]
    check(E.degree() == 15 and sp.gcd(E, E.diff()).degree() == 0, 'all 15 profile roots, reduced')
    check(sp.gcd(a, E).degree() == 0, 'linear subresultant leading coefficient is a unit at every root')
    Z = sp.rem(-b*sp.invert(a, E), E)
    # Integral generator theta=983150*x accelerates exact arithmetic only.
    dilation = 983150
    integral_E = sp.Poly(E.as_expr().subs(x, x/dilation), x).monic()
    check(all(c.q == 1 for c in integral_E.all_coeffs()), 'integer monic quotient, exact change of generator')
    MOD = [int(c) for c in integral_E.all_coeffs()]
    XX = ANP([Fraction(1, dilation), 0], MOD)
    ZZ = ANP([str(c) for c in sp.Poly(Z.as_expr().subs(x, x/dilation), x).all_coeffs()], MOD)
    def evaluate(expr: sp.Expr) -> ANP:
        out = scalar(0)
        for (i, j), c in sp.Poly(expr, x, z).terms():
            out += scalar(str(c))*XX**i*ZZ**j
        return out
    check(not evaluate(f9) and not evaluate(f10), 'subresultant converse checked in complete quotient')
    beta_independent = [evaluate(binomial.nth(j)) for j in range(12)]
    # Exact x1=0 exclusion, no division by a middle coefficient without proof.
    nu_symbol = sp.Symbol('nu')
    b4 = sp.prod(nu_symbol-j for j in range(4))/24
    expression = b4*(nu_symbol-4)/5 - 6*b4*(nu_symbol-3)
    check(sp.factor(expression) == -sp.prod(nu_symbol-j for j in range(4))*(29*nu_symbol-86)/120,
          'x1=0 binomial coefficient contradiction identity')
    check(sp.Rational(86, 29) > sp.Rational(8, 3), 'x1=0 exceptional exponent outside both K=3 families')
    zero_middle = sp.Poly(sum(sp.binomial(nu, k)*(x*u**2+z*u**3)**k for k in range(6)), u)
    check(sp.expand(zero_middle.nth(9)-sp.binomial(nu,3)*z**3-4*sp.binomial(nu,4)*x**3*z) == 0,
          'x1=0 ninth coefficient computed independently from definition')
    check(sp.expand(zero_middle.nth(10)-sp.binomial(nu,5)*x**5-6*sp.binomial(nu,4)*x**2*z**2) == 0,
          'x1=0 tenth coefficient computed independently from definition')
    check(E.eval(0) != 0, 'x2=0 stratum checked rather than removed by normalization')
    # Independent scalar arithmetic check against rational polynomial reduction.
    for i in (1, 2, 3, 7):
        expr = (x+2)**i*(x*x-3*x+1)
        expected = sp.rem(sp.Poly(expr, x), integral_E)
        actual = (ANP([1, 0], MOD)+2)**i*(ANP([1, 0], MOD)**2-3*ANP([1, 0], MOD)+1)
        check(actual == ANP([str(c) for c in expected.all_coeffs()], MOD), 'independent quotient multiplication')
    metadata = {'generator_scale': dilation, 'E': [str(c) for c in E.all_coeffs()],
                'integral_E': [str(c) for c in integral_E.all_coeffs()],
                'Z': [str(c) for c in Z.all_coeffs()],
                'linear_a': [str(c) for c in a.all_coeffs()],
                'linear_b': [str(c) for c in b.all_coeffs()]}
    print('PASS: all-profile resultant algebra and zero-stratum normalization', flush=True)
    return metadata, [scalar(1), scalar(1), XX, ZZ], beta_independent


def build_faces(l: Label, A: list[ANP], beta_oracle: list[ANP]) -> tuple[dict, dict, ANP]:
    B = [scalar(1)]
    for j in range(1, l.N+1):
        B.append(sum(((l.m+l.n)*h-l.m*j)*A[h]*B[j-h]
                     for h in range(1, min(l.K, j)+1))/scalar(l.m*j))
    check(B == beta_oracle, 'triangular profile recurrence vs independent binomial expansion')
    check(not any(B[l.L+1:l.N]), 'every gap equation, including all roots')
    chi = l.m*l.C*B[-1]
    check(chi*(1/chi) == scalar(1), 'source invertible on the entire profile algebra')
    f = {(l.m-h*l.Q, l.b*l.m-h*l.R): c for h, c in enumerate(A) if c}
    g = {(l.n-h*l.Q, l.b*l.n-h*l.R): c for h, c in enumerate(B[:l.L+1]) if c}
    FP, GP = [{mon: constant(c) for mon, c in face.items()} for face in (f, g)]
    check(direct_jacobian(FP, GP) == {(l.b-2, 0): constant(chi)}, 'FULL face Jacobian from partial derivatives')
    return f, g, chi


def sourced_lift(l: Label, A: list[ANP], oracle_beta: list[ANP]) -> tuple:
    f0, g0, chi = build_faces(l, A, oracle_beta)
    inverse_chi = 1/chi
    s, q = l.b-2, (l.n-1)//l.m
    Fs = {0: {mon: constant(c) for mon, c in f0.items()}}
    Gs = {0: {mon: constant(c) for mon, c in g0.items()}}
    names, weights = ['sigma', 'tau'], [l.R+l.Q, l.R]
    rows = []
    gauge_g = {(j*l.m, l.b*j*l.m) for j in range(q+1)}
    def forbidden(side: int, i: int, h: int) -> bool:
        d = (l.m, l.n)[side]
        return (i < 0 or i >= d or h < 0 or h >= l.b*d
                or (side == 0 and (i, h) == (0, 0))
                or (side == 1 and (i, h) in gauge_g))
    for w in range(1, 44):
        rhs: Plane = {}
        # Independent derivative oracle supplies the nonlinear forcing itself.
        for a, F in Fs.items():
            if 0 < a < w and w-a in Gs:
                plane_add(rhs, direct_jacobian(F, Gs[w-a]), -1)
        for i in range(s+1):
            for h in range(s+1-i):
                k = s-i-h
                if (l.R+l.Q)*h+l.R*k == w:
                    coefficient = chi*(factorial(s)//(factorial(i)*factorial(h)*factorial(k)))
                    plane_add(rhs, {(i, h): {(0,)*h+(1,)*k: coefficient}})
        primitive = {(i+1, h): scale(poly, 1/scalar(i+1)) for (i, h), poly in rhs.items()}
        NF, NG = product_r_derivative(f0, primitive), product_r_derivative(g0, primitive)
        omega = l.P*(l.m+l.n)-w
        monomials = []
        for j in range(l.m+l.n):
            if (l.R*j-omega) % l.Q == 0:
                h = (l.R*j-omega)//l.Q
                if 0 <= h <= l.b*(l.m+l.n)-1 and (j, h) != (0, 0):
                    monomials.append((j, h))
        temporary = []
        for j, h in reversed(monomials):
            lead = l.m*(h-l.b*j)
            if h > 0 and lead:
                value = scale(NF.get((l.m+j-1, l.b*l.m+h-1), {}), -1/scalar(lead))
            else:
                index = -len(temporary)-1
                temporary.append((j, h))
                value = {(index,): scalar(1)}
            if value:
                plane_add(NF, bracket_constant(f0, {(j, h): value}))
                plane_add(NG, bracket_constant(g0, {(j, h): value}))
        check(len(temporary) <= 2, 'at most two uneliminated Hamiltonian coefficients')
        bad = [poly for side, NN in enumerate((NF, NG)) for (I, h), poly in NN.items()
               if forbidden(side, I-s, h)]
        M, B = [], []
        for poly in bad:
            M.append([poly.get((-j-1,), scalar(0)) for j in range(len(temporary))])
            rest = {mon: c for mon, c in poly.items() if not (len(mon) == 1 and mon[0] < 0)}
            check(not any(any(i < 0 for i in mon) for mon in rest), 'temporary coefficients remain affine')
            B.append(scale(rest, -1))
        pivots = []
        for j in range(len(temporary)):
            found = next((i for i in range(len(pivots), len(M)) if M[i][j]), None)
            if found is None:
                continue
            k = len(pivots)
            M[k], M[found], B[k], B[found] = M[found], M[k], B[found], B[k]
            inv = 1/M[k][j]  # Raises on a nonunit: NO zero stratum is discarded.
            check(M[k][j]*inv == scalar(1), 'two-column pivot is a unit on every profile root')
            M[k], B[k] = [c*inv for c in M[k]], scale(B[k], inv)
            for i in range(len(M)):
                if i != k and M[i][j]:
                    a = M[i][j]
                    M[i] = [x-a*y for x, y in zip(M[i], M[k])]
                    B[i] = add(B[i], B[k], -a)
            pivots.append(j)
        solved = {}
        for j in range(len(temporary)):
            if j not in pivots:
                index = len(names)
                names.append(f'H{w}_{temporary[j][0]}_{temporary[j][1]}')
                weights.append(w)
                solved[j] = {(index,): scalar(1)}
        for k, j in enumerate(pivots):
            value = B[k]
            for jj, poly in solved.items():
                value = add(value, poly, -M[k][jj])
            solved[j] = value
        current_rows = []
        for i in range(len(pivots), len(M)):
            check(not any(M[i]), 'all remaining two-column equations are compatibility rows')
            if B[i]:
                current_rows.append(B[i])
                rows.append((w, B[i]))
        rational_pair, illegal = [], []
        for side, NN in enumerate((NF, NG)):
            before, after = {}, {}
            for (I, h), poly in NN.items():
                value = {mon: c for mon, c in poly.items() if not (len(mon) == 1 and mon[0] < 0)}
                for j, substitution in solved.items():
                    if (-j-1,) in poly:
                        value = add(value, substitution, poly[(-j-1,)])
                value = scale(value, inverse_chi)
                if not value:
                    continue
                i = I-s
                before[i, h] = value
                if forbidden(side, i, h):
                    illegal.append(value)
                else:
                    d = (l.m, l.n)[side]
                    check(l.R*i-l.Q*h < l.P*d, 'strictly untied support of every reconstructed coefficient')
                    check(all(sum(weights[j] for j in mon) == w for mon in value), 'every coefficient has the correct deficit')
                    after[i, h] = value
            rational_pair.append(before)
            if after:
                (Fs if side == 0 else Gs)[w] = after
        # Definitions-based identity, not the homological formula used to produce H.
        replay = direct_jacobian(rational_pair[0], Gs[0])
        plane_add(replay, direct_jacobian(Fs[0], rational_pair[1]))
        check(replay == rhs, f'weight {w}: full original linearized Jacobian replay')
        check(len(current_rows) <= 1, 'fixed-case prefix has at most one compatibility per weight')
        if not current_rows:
            check(not illegal, 'no forbidden coefficient removed without an equation')
        else:
            row = current_rows[0]
            mon, anchor = next(iter(row.items()))
            anchor_inverse = 1/anchor
            check(anchor*anchor_inverse == scalar(1), 'compatibility normalization preserves every profile root')
            for poly in illegal:
                check(poly == scale(row, poly.get(mon, 0)*anchor_inverse), 'every discarded coefficient belongs to retained row ideal')
        check(True, 'runtime guard')
    check(weights == [14, 13, 5, 10, 12, 20, 25, 30, 35], 'all seven kernel directions retained')
    check([w for w, _ in rows] == [39, 40, 41, 42, 43], 'exact complete compatibility pattern through weight 43')
    print('PASS: sourced two-column lifting, all original Jacobian rows and discarded-coefficient ideals', flush=True)
    return names, weights, rows, Fs, Gs


def canonical_rows(output: tuple) -> dict:
    names, weights, rows, Fs, Gs = output
    substitutions = {0: {(0,): scalar(1)}, 1: {(1,): scalar(1)}}
    def evaluate(poly: Param) -> Param:
        out = {}
        for mon, coefficient in poly.items():
            term = constant(coefficient)
            for index in mon:
                term = multiply(term, substitutions[index])
            out = add(out, term)
        return out
    coordinates = {2: (12, 96), 3: (12, 101), 4: (12, 103), 5: (11, 98),
                   6: (11, 103), 7: (10, 95), 8: (10, 100)}
    for i, mon in coordinates.items():
        poly = Gs[weights[i]][mon]
        coefficient = poly[(i,)]
        check(all(mon == (i,) or not any(j >= i for j in mon) for mon in poly), 'triangular raw-coefficient coordinate change')
        rest = {m: v for m, v in poly.items() if m != (i,)}
        substitutions[i] = scale(add({(i,): scalar(1)}, evaluate(rest), -1), 1/coefficient)
        check(evaluate(poly) == {(i,): scalar(1)}, 'exact coordinate reconstruction')
    normalized = {}
    anchor_monomials = {39: (0, 1, 4), 40: (0, 0, 4), 41: (2, 4, 4, 4), 42: (4, 7), 43: (1, 7)}
    for w, row in rows:
        poly = evaluate(row)
        coefficient = poly[anchor_monomials[w]]
        normalized[w] = scale(poly, 1/coefficient)
    return normalized


def certify(rows: dict) -> dict:
    S, T, p, H = [{(i,): scalar(1)} for i in (0, 1, 2, 4)]
    h0 = -rows[40][(0, 1, 1)]
    c = rows[41][(0, 0, 1)]
    d = rows[42][(0, 0, 0)]
    identity = add(multiply(H, rows[43]), multiply(T, rows[42]), -1)
    check(set(identity) == {(0, 2, 4, 4, 4), (1, 1, 2, 4, 4), (0, 0, 0, 1)}, 'all nuisance kernel parameters cancel identically')
    a, b = identity[(0, 2, 4, 4, 4)], identity[(1, 1, 2, 4, 4)]
    check(identity[(0, 0, 0, 1)] == -d, 'source-cubic coefficient of compatibility syzygy')
    alpha, beta = a*c/d, b*c/d
    check(h0 == scalar(Fraction(19426628, 461681)), 'exact rational h0')
    check(alpha == scalar(Fraction(-230463618, 20622277)), 'exact rational alpha')
    check(beta == scalar(Fraction(353727426360, 3504200761)), 'exact rational beta')
    delta = 1+alpha+beta/h0
    check(delta == scalar(Fraction(-200375112761, 25766741947)), 'nonzero rational final obstruction')
    for name, unit in [('c', c), ('d', d), ('delta', delta)]:
        check(unit*(1/unit) == scalar(1), 'unit at every algebraic profile root: '+name)
    # Wbar is defined from the ACTUAL coefficient row, without dropping variables.
    Wbar = {}
    for mon, coefficient in rows[42].items():
        if mon == (0, 0, 0):
            continue
        exponents = list(mon)
        check(4 in exponents, 'every non-source term of row42 divisible by H')
        exponents.remove(4)
        Wbar[tuple(exponents)] = coefficient
    check(rows[40] == add(multiply(ppow(S,2),H), scale(multiply(S,ppow(T,2)),h0), -1),
          'complete row40 has exactly the advertised two terms')
    check(rows[41] == add(multiply(p,ppow(H,3)),scale(multiply(ppow(S,2),T),c)),
          'complete row41 has exactly the advertised two terms')
    check(rows[42] == add(multiply(H,Wbar),scale(ppow(S,3),d)), 'complete row42 factorization')
    shape43 = add(multiply(T,Wbar),scale(multiply(multiply(S,p),ppow(H,2)),a))
    shape43 = add(shape43,scale(multiply(multiply(ppow(T,2),p),H),b))
    check(rows[43] == shape43, 'complete row43 nuisance-free form after W definition')
    Delta = d+c*(a+b/h0)
    L = add(multiply(multiply(S, H), rows[43]), multiply(multiply(S, T), rows[42]), -1)
    L = add(L, scale(multiply(ppow(S, 2), rows[41]), a+b/h0), -1)
    L = add(L, scale(multiply(multiply(p, ppow(H, 2)), rows[40]), b/h0))
    check(L == scale(multiply(ppow(S, 4), T), -Delta), 'exact sigma^4*tau syzygy')
    certificate = add(scale(multiply(ppow(S, 5), rows[42]), Delta),
                      scale(multiply(multiply(ppow(S, 3), Wbar), rows[40]), Delta), -1)
    certificate = add(certificate, scale(multiply(multiply(T, Wbar), L), h0))
    check(certificate == scale(ppow(S, 8), d*Delta), 'EXACT sigma^8 ideal-membership certificate, including tau=0')
    # A separate, small SymPy oracle verifies the abstract four-equation lemma.
    ss, tt, hh, pp, ww = sp.symbols('S T H P W')
    hh0, aa, bb = [sp.Rational(x) for x in (str(Fraction(19426628,461681)), str(Fraction(-230463618,20622277)), str(Fraction(353727426360,3504200761)))]
    ff = [ss**2*hh-hh0*ss*tt**2, pp*hh**3+ss**2*tt, hh*ww+ss**3,
          tt*ww+aa*ss*pp*hh**2+bb*tt**2*pp*hh]
    dd = 1+aa+bb/hh0
    ell = ss*hh*ff[3]-ss*tt*ff[2]-(aa+bb/hh0)*ss**2*ff[1]+bb/hh0*pp*hh**2*ff[0]
    check(sp.expand(ell+dd*ss**4*tt) == 0, 'independent SymPy sigma^4*tau identity')
    check(sp.expand(dd*ss**5*ff[2]-dd*ss**3*ww*ff[0]+hh0*tt*ww*ell-dd*ss**8) == 0,
          'independent SymPy sigma^8 identity')
    print('PASS: four-equation obstruction and exact sigma^8 certificate at ALL profile roots and ALL translations', flush=True)
    return {'h0': h0.to_list(), 'c': c.to_list(), 'c_inverse': (1/c).to_list(),
            'd': d.to_list(), 'd_inverse': (1/d).to_list(), 'alpha': alpha.to_list(),
            'beta': beta.to_list(), 'delta': delta.to_list()}


def controls() -> None:
    r, v = sp.symbols('r v')
    J = lambda f, g: sp.expand(sp.diff(f,r)*sp.diff(g,v)-sp.diff(f,v)*sp.diff(g,r))
    F = r+v**3
    check(J(F, v+F**2) == 1, 'automorphism control is not falsely excluded')
    check(J(F**2, F**3) == 0, 'Jacobian-zero composition control')
    C, D = r*r*v*(v+1)**3, r*v*(v+1)
    check(J(C,D) == sp.expand(C), 'Abhyankar control has a different full source')
    # All translations of a monomial core solve the source but not the fixed top rows.
    f, g = (r+v+1)**2*v, (r+v+1)**5
    check(J(f,g) == sp.expand(-5*(r+v+1)**6), 'local core control: full source alone is insufficient')
    check(sp.Poly(f,r,v).coeff_monomial(r**5*v**40) == 0, 'core control fails actual degree/profile hypothesis')
    print('PASS: direct hostile controls; archived long fixtures remain hypothesis audits, not replays', flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-certificate', type=Path, help='Write complete exact profile and row evidence as UTF-8 JSON.')
    args = parser.parse_args()
    metadata, A, B = build_profile_algebra()
    output = sourced_lift(Label(), A, B)
    rows = canonical_rows(output)
    certificate = certify(rows)
    controls()
    if args.write_certificate:
        args.write_certificate.parent.mkdir(parents=True, exist_ok=True)
        document = {'scope': 'AUTHOR PROOF: unmarked b=8,P=5,Q=1, sigma!=0, tau arbitrary; all profile roots',
                    'profile': metadata, 'parameter_names': ['S','T','p','q','H','u','v','w','z'],
                    'weights': output[1],
                    'rows': [(w, [[list(mon), coefficient.to_list()] for mon, coefficient in row.items()]) for w,row in rows.items()],
                    'certificate': certificate}
        args.write_certificate.write_text(json.dumps(document, indent=2)+'\n', encoding='utf-8')
    elapsed = perf_counter()-START
    check(elapsed < 59, 'complete checker under 60 seconds')
    print(f'PASS: {CHECKS} exact checks in {elapsed:.3f} s; no Groebner bases; fixed Q=1 only')


if __name__ == '__main__':
    main()
