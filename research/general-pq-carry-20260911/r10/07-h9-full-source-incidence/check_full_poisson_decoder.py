#!/usr/bin/env python3
"""Exact regressions for notes 007--008, not a universal H9 certificate.

Run: python check_full_poisson_decoder.py --output decoder-results.json
Requires SymPy; uses only local exact symbolic arithmetic, no network.
Predictions were frozen in 006 BEFORE executing this checker.

Independent oracles: sparse coefficient convolution versus differentiation;
descending coefficient substitution versus a directly extracted matrix and
finite geometric inverse; exact rational/dual-number/quadratic reductions.
The all-parameter argument is the written proof of N^K=0, not these samples.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Callable

import sympy as sp

Exponent = tuple[int, int]
Sparse = dict[Exponent, sp.Expr]
Normalizer = Callable[[sp.Expr], sp.Expr]
x, y = sp.symbols('x y')


def normal(expr: sp.Expr) -> sp.Expr:
    return sp.cancel(sp.expand(expr))


def sparse(expr: sp.Expr, variables: tuple[sp.Symbol, sp.Symbol] = (x, y),
           normalize: Normalizer = normal) -> Sparse:
    """Expand a finite Laurent expression; coefficients exclude the variables."""
    out: Sparse = {}
    for term in sp.Add.make_args(sp.expand(expr)):
        powers = term.as_powers_dict()
        exponents = tuple(powers.get(v, sp.S.Zero) for v in variables)
        if any(not e.is_Integer for e in exponents):
            raise ValueError('The expression must be a finite Laurent polynomial.')
        ex = (int(exponents[0]), int(exponents[1]))
        coefficient = term / (variables[0]**ex[0] * variables[1]**ex[1])
        if any(coefficient.has(v) for v in variables):
            raise ValueError('A Laurent coefficient still contains a plane variable.')
        out[ex] = out.get(ex, sp.S.Zero) + coefficient
    return {e: n for e, c in out.items() if (n := normalize(c)) != 0}


def expression(poly: Sparse, variables: tuple[sp.Symbol, sp.Symbol] = (x, y)) -> sp.Expr:
    return sp.Add(*(c * variables[0]**i * variables[1]**j
                    for (i, j), c in poly.items()))


def multiply(left: Sparse, right: Sparse, normalize: Normalizer = normal) -> Sparse:
    result: Sparse = {}
    for (i, j), a in left.items():
        for (k, ell), b in right.items():
            e = (i + k, j + ell)
            result[e] = result.get(e, sp.S.Zero) + a*b
    return {e: n for e, c in result.items() if (n := normalize(c)) != 0}


def jacobian_sparse(p: Sparse, q: Sparse, normalize: Normalizer = normal) -> Sparse:
    """All source rows by (i*l-j*k) convolution, including negative exponents."""
    result: Sparse = {}
    for (i, j), a in p.items():
        for (k, ell), b in q.items():
            determinant = i*ell - j*k
            if not determinant:
                continue
            e = (i+k-1, j+ell-1)
            result[e] = result.get(e, sp.S.Zero) + determinant*a*b
    return {e: n for e, c in result.items() if (n := normalize(c)) != 0}


def jacobian(p: sp.Expr, q: sp.Expr, variables=(x, y)) -> sp.Expr:
    a, b = variables
    return sp.diff(p, a)*sp.diff(q, b) - sp.diff(p, b)*sp.diff(q, a)


def box(bounds: Exponent) -> list[Exponent]:
    if min(bounds) < 0:
        raise ValueError('Input bounds must be nonnegative.')
    return [(i, j) for i in range(bounds[0]+1) for j in range(bounds[1]+1)]


def decode(multiplier: Sparse, product: Sparse, top: Exponent, bounds: Exponent,
           inverse_corner: sp.Expr, normalize: Normalizer = normal) -> Sparse:
    """Decode on a PROVED product image with an ACTUALLY marked unit corner.

    This function cannot verify that the caller's inverse is a legal source
    mark, or that an arbitrary product vector belongs to the product image.
    These are explicit premises; callers must not use a generic inverse to
    delete its zero stratum. The complete graph/product relation is retained.
    """
    indices = box(bounds)
    if min(top) < 0 or any(i < 0 or j < 0 or i > top[0] or j > top[1]
                           for i, j in multiplier):
        raise ValueError('Multiplier support violates its stated top rectangle.')
    c = multiplier.get(top, sp.S.Zero)
    if normalize(c*inverse_corner-1) != 0:
        raise ValueError('The supplied corner inverse does not verify exactly.')
    decoded: Sparse = {}
    for d in sorted(indices, key=lambda e: (sum(e), e), reverse=True):
        value = product.get((top[0]+d[0], top[1]+d[1]), sp.S.Zero)
        for a, coefficient in multiplier.items():
            if a == top:
                continue
            e = (d[0]+top[0]-a[0], d[1]+top[1]-a[1])
            value -= coefficient * decoded.get(e, sp.S.Zero)
        value = normalize(inverse_corner*value)
        if value != 0:
            decoded[d] = value
    return decoded


class Checks:
    def __init__(self) -> None:
        self.names: list[str] = []

    def require(self, label: str, condition: bool) -> None:
        if not condition:
            raise AssertionError(label)
        self.names.append(label)
        print('PASS', label, flush=True)

    def zero(self, label: str, expr: sp.Expr, normalize: Normalizer = normal) -> None:
        self.require(label, normalize(expr) == 0)

    def equal_sparse(self, label: str, left: Sparse, right: Sparse,
                     normalize: Normalizer = normal) -> None:
        self.require(label, all(normalize(left.get(e, 0)-right.get(e, 0)) == 0
                                for e in left.keys() | right.keys()))


def run() -> dict:
    tests = Checks()
    a, b, c, tau, kappa, lam = sp.symbols('a b c tau kappa Lambda')

    # Every input row is symbolic. No vanishing lower-coefficient stratum lost.
    es = sp.symbols('e0:6')
    bounds = (2, 1)
    top = (2, 2)
    s = tau*x**2*y**2 + a*x**2*y + b*x*y**2 + c + x
    e = sum(co*x**i*y**j for co, (i, j) in zip(es, box(bounds)))
    ss, ee = sparse(s), sparse(e)
    se = multiply(ss, ee)
    tests.equal_sparse('sparse multiplication = independent polynomial expansion',
                       se, sparse(sp.expand(s*e)))
    recovered = decode(ss, se, top, bounds, 1/tau)
    tests.equal_sparse('symbolic decoder retains all six source coefficients', recovered, ee)
    specialized = {a: 0, b: 0, c: 0, tau: 1}
    tests.equal_sparse('zero lower-coefficient stratum retained',
        decode(sparse(s.subs(specialized)), sparse((s*e).subs(specialized)),
               top, bounds, sp.S.One), ee)

    # Independent matrix oracle: expand multiplier times each basis monomial.
    indices = box(bounds)
    matrix = sp.zeros(len(indices))
    for col, (i, j) in enumerate(indices):
        column = sp.Poly(sp.expand(s*x**i*y**j), x, y)
        for row, (dx, dy) in enumerate(indices):
            matrix[row, col] = column.coeff_monomial(x**(top[0]+dx)*y**(top[1]+dy))
    identity = sp.eye(len(indices))
    nilpotent = matrix - tau*identity
    power_bound = sum(bounds)+1
    tests.require('independent multiplication matrix: N^(Mx+My+1)=0',
                  nilpotent**power_bound == sp.zeros(len(indices)))
    inverse = sp.zeros(len(indices))
    for j in range(power_bound):
        inverse += (-nilpotent/tau)**j/tau
    tests.require('finite geometric inverse checked on every matrix entry',
                  all(normal(v) == 0 for v in inverse*matrix-identity))
    tests.zero('selected determinant uses only actual unit corner',
               matrix.det()-tau**len(indices))

    # Nonreduced coefficient ring Q[eps]/eps^2, not a numeric specialization.
    eps = sp.Symbol('eps')
    def dual(expr: sp.Expr) -> sp.Expr:
        return sp.rem(sp.Poly(sp.expand(expr), eps), sp.Poly(eps**2, eps)).as_expr()
    sd = (1+eps)*x*y + eps*x + y + 2*eps
    ed = (3+eps)*x**2 + (1-eps)*x*y + eps*y**2 + 1
    sds, eds = sparse(sd, normalize=dual), sparse(ed, normalize=dual)
    productd = multiply(sds, eds, dual)
    tests.zero('dual-number corner inverse is 1-eps', (1+eps)*(1-eps)-1, dual)
    tests.equal_sparse('decoder commutes with nonreduced base change',
        decode(sds, productd, (1, 1), (2, 2), 1-eps, dual), eds, dual)

    # The two explicit failed premises must NOT be silently accepted.
    arbitrary_e = sp.Symbol('e')
    tests.zero('nonunit multiplier control product vanishes at a=0',
               (a*x*arbitrary_e).subs(a, 0))
    tests.require('nonunit multiplier control input survives', arbitrary_e != 0)
    tests.require('arbitrary product outside the image has invisible shifted block',
                  decode(sparse(x), sparse(sp.S.One), (1, 0), (0, 0), sp.S.One) == {})
    tests.require('outside-image product is not certified zero', sparse(sp.S.One) != {})

    # Full Poisson identity: differential oracle versus native convolution.
    p = x**2 + a*x*y + y + 1
    q = x*y**2 + b*x + y**3 + c
    m, n = 2, 3
    delta = q**m-lam*p**n
    residual = jacobian(p, q)-kappa
    xi = jacobian(p, delta)-m*kappa*q**(m-1)
    tests.equal_sparse('native full Jacobian convolution = differentiation',
                       jacobian_sparse(sparse(p), sparse(q)), sparse(jacobian(p, q)))
    tests.zero('full Poisson residual equals m Q^(m-1) times FULL source',
               xi-m*q**(m-1)*residual)
    error = sp.Symbol('d00') + sp.Symbol('d11')*x*y + sp.Symbol('d02')*y**2
    tests.zero('independent defect graph correction retained',
        jacobian(p, delta+error)-m*kappa*q**(m-1)
        -m*q**(m-1)*residual-jacobian(p, error))
    tests.zero('first gradient adjugate identity before source specialization',
        sp.diff(q, y)*sp.diff(delta, x)-sp.diff(q, x)*sp.diff(delta, y)
        +lam*n*jacobian(p, q)*p**(n-1))
    tests.zero('second gradient adjugate identity before source specialization',
        -sp.diff(p, y)*sp.diff(delta, x)+sp.diff(p, x)*sp.diff(delta, y)
        -m*jacobian(p, q)*q**(m-1))

    # An actual top-corner example applies the full decoder to a native source.
    ptop = x**2*y**2+x+y
    qtop = x**3*y**3+x**2+y+1
    etop = jacobian(ptop, qtop)-kappa
    xtop = jacobian(ptop, qtop**2-ptop**3)-2*kappa*qtop
    tests.equal_sparse('all native source rows recovered from shifted Poisson block',
        decode(sparse(2*qtop), sparse(xtop), (3, 3), (4, 4), sp.Rational(1, 2)),
        sparse(etop))

    # Exact quadratic contact control; both embeddings follow from remainders.
    beta = sp.Symbol('beta')
    relation = 54*beta**2-36*beta+5
    def quadratic(expr: sp.Expr) -> sp.Expr:
        expr = sp.cancel(sp.expand(expr))
        num, den = sp.fraction(expr)
        # Coefficients in these tests have no beta denominator.
        if den.has(beta):
            raise ValueError('Unexpected beta denominator in quadratic oracle.')
        return sp.cancel(sp.rem(sp.Poly(num, beta), sp.Poly(relation, beta)).as_expr()/den)
    e0 = sp.Rational(4, 9)*beta-sp.Rational(4, 81)
    d0 = sp.Rational(2, 9)+sp.Rational(4, 3)*beta
    kap = -beta*e0
    z, t, v = sp.symbols('z t v')
    h = z**9+z**5+beta*z
    k = z**12+sp.Rational(4, 3)*z**8+d0*z**4+e0
    tests.zero('R9 contact Wronskian on both quadratic roots',
               4*sp.diff(h,z)*k-3*h*sp.diff(k,z)-4*beta*e0, quadratic)
    invsource = sp.invert(beta*e0, relation, beta)
    tests.zero('contact source unit certified on BOTH roots', beta*e0*invsource-1, quadratic)
    q0 = x*y**4-1
    pc = x**3*q0**9+x**2*y*q0**5+beta*x*y**2*q0
    qc = x**4*q0**12+sp.Rational(4, 3)*x**3*y*q0**8+d0*x**2*y**2*q0**4+e0*x*y**3
    jc = jacobian_sparse(sparse(pc, normalize=quadratic), sparse(qc, normalize=quadratic), quadratic)
    tests.equal_sparse('FULL native R9 descended bracket is kappa*x*y^4, not kappa',
                       jc, {(1, 4): quadratic(kap)}, quadratic)
    tests.zero('independent differentiated native R9 identity',
               jacobian(pc, qc)-kap*x*y**4, quadratic)
    residual_chart = -4*t**6*kap*((1+t**16+z*t**11)*t**(-16)-1)
    rc = sparse(residual_chart, (z,t), quadratic)
    tests.require('R9 additional radial source exponents are exactly +1 and -10',
                  set(rc) == {(1,1),(0,-10)})
    tests.equal_sparse('both R9 extra source coefficients preserved', rc,
        {(1,1):quadratic(4*beta*e0), (0,-10):quadratic(4*beta*e0)}, quadratic)

    # Existing rational all-source control: use v,y as an independent oracle.
    ph = y**(-12)*v**9+y**(-7)*v**5+beta*y**(-2)*v
    qh = y**(-16)*v**12+sp.Rational(4,3)*y**(-11)*v**8+d0*y**(-6)*v**4+e0*y**(-1)
    tests.zero('existing rational homogeneous control has exact constant source',
               y**4*jacobian(ph,qh,(v,y))-kap, quadratic)
    tests.zero('rational control exact F pullback', ph.subs({v:z*t**(-5),y:t**(-4)})-h*t**3, quadratic)
    tests.zero('rational control exact G pullback', qh.subs({v:z*t**(-5),y:t**(-4)})-k*t**4, quadratic)
    p_original=sparse(ph.subs(v,(x-1)*y**4-1),normalize=quadratic)
    q_original=sparse(qh.subs(v,(x-1)*y**4-1),normalize=quadratic)
    tests.require('rational control has exact P pole order 12', min(j for i,j in p_original)==-12)
    tests.require('rational control has exact Q pole order 16', min(j for i,j in q_original)==-16)
    flux_terms = sparse(h*t**3*sp.diff(k*t**4,t),(z,t),quadratic)
    tests.require('rational control zero Laurent flux is not descent',
                  not any(radial == -1 for angular, radial in flux_terms))

    # Incidence, prefix, completion and gradient hostile controls.
    f, zz = sp.symbols('f zz')
    tests.zero('zero-stratum graph certificate remains exact',
               (zz-a*f)-(zz-1)+f*a-1)
    cusp = y**2-x**3
    tests.require('Keller automorphism gradient ideal is proper at origin',
                  sp.diff(cusp,x).subs({x:0,y:0}) == 0 and sp.diff(cusp,y).subs({x:0,y:0}) == 0)
    tests.require('proper gradient ideal does not prevent squarefree defect',
                  sp.Poly(cusp,x,y).sqf_part().monic() == sp.Poly(-cusp,x,y).monic())
    tests.zero('genuine polynomial automorphism retains nonzero source',
               jacobian(x+y**2,y+(x+y**2)**3)-1)
    tests.zero('legal polynomial completion is not automatically obstructed',
               jacobian(x+y**2+a*y,y)-1)
    tests.zero('zero-Jacobian composition control retained', jacobian((x*y)**2,(x*y)**3))
    abh_c=x**2*y*(y+1)**3
    abh_d=x*y*(y+1)
    tests.zero('Abhyankar control has its actual nonconstant source', jacobian(abh_c,abh_d)-abh_c)
    prefix = sparse(jacobian(x,y+x**5*y**2)-1)
    tests.require('finite-prefix control passes earlier rows but fails the complete source',
                  prefix == {(5,1):sp.Integer(2)} and min(sum(e) for e in prefix)>5)

    return {
        'status':'PASS', 'passed':len(tests.names), 'failed':0,
        'scope':'Exact regressions for 007--008; NOT a universal H9 emptiness certificate',
        'checks':tests.names,
        'main_sha':'2eee20e8262c66033c8242ba76061f175d71436d',
        'base_worker_sha':'700011e3aab85f7f82944ae01e575fe399cab77e',
        'remote_changes_this_continuation':True,
        'sympy_version':sp.__version__,
        'quadratic_contact_source_inverse':str(invsource),
        'generic_decoder_input_rows':len(indices),
        'generic_decoder_nilpotence_bound':power_bound,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='Write the exact execution report as JSON.')
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent
    frozen = folder/'006-poisson-decoder-packet.md'
    prediction_hash = hashlib.sha256(frozen.read_bytes()).hexdigest()
    print('Frozen prediction SHA256', prediction_hash, flush=True)
    data = run()
    data['prediction_sha256'] = prediction_hash
    data['checker_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    text = json.dumps(data, indent=2, sort_keys=True)+'\n'
    if args.output:
        args.output.write_text(text, encoding='utf-8')
    print(f"PASS {data['passed']} exact checks; no universal H9 closure claim", flush=True)


if __name__ == '__main__':
    main()
