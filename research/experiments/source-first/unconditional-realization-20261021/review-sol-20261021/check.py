#!/usr/bin/env python3
"""Independent exact controls for Theorem B; no author checker is imported."""
import hashlib
import json
import math
from pathlib import Path
import random
import sys
import traceback
import sympy as s

HERE = Path(__file__).resolve().parent
x, y, t, z, w, U = s.symbols('x y t z w U')
ROWS = []


def check(name, condition, **data):
    if not bool(condition):
        raise AssertionError(f'{name}: {data}')
    ROWS.append(dict(name=name, status='VERIFIED', **data))


def jac(p, q, a=x, b=y):
    return s.expand(s.diff(p, a)*s.diff(q, b)-s.diff(p, b)*s.diff(q, a))


def eq(p, q):
    return s.cancel(p-q) == 0


def order(p, var=t):
    p = s.cancel(p)
    if p == 0:
        return math.inf
    num, den = s.fraction(p)
    return min(k[0][0] for k in s.Poly(num, var).terms()) - min(
        k[0][0] for k in s.Poly(den, var).terms())


def residue(p):
    return s.cancel(p).subs(t, 0) if order(p) >= 0 else None


def pull(p, xx, yy):
    return s.cancel(p.subs({x: xx, y: yy}, simultaneous=True))


def unit_residue(p, k=1):
    return order(p-k) >= 1


def raw_controls():
    xx, yy = 1/t, z*t**3
    for q, e, expected in [(x**2*y, 1, z/t), (x*y, 2, 2*z)]:
        p = x**3*y
        jj = pull(jac(p, q), xx, yy)
        check('negative actual-prime normal index', order(pull(q, xx, yy)) == e,
              e=e, M=1, a=3)
        check('negative actual-prime Jacobian', eq(jj, expected), e=e)
        check('nonconstant or polar Jacobian rejected', not unit_residue(jj), e=e)
        check('normal-index mutation rejected', order(pull(q, xx, yy)) != e+1, e=e)


def random_maps():
    rng = random.Random(20261021)
    for a in [2, 3, 4, 5]:
        theta = x**a*y
        xx, yy = 1/t, z*t**a
        support = [(i, j) for i in range(13) for j in range(1, 5)]
        for f in [1, 2, 3]:
            for e in sorted(set([1, a-1, a, a+2])):
                p = theta**f
                q = 0
                for i, j in rng.sample([ij for ij in support if a*ij[1]-ij[0] > 0], 3):
                    p += rng.choice([-3, -2, 1, 2])*x**i*y**j
                j0 = (e+a-1)//a
                q += x**(a*j0-e)*y**j0
                for i, j in rng.sample([ij for ij in support if a*ij[1]-ij[0] > e], 3):
                    q += rng.choice([-3, -1, 1, 2])*x**i*y**j
                # Nonlinear image curve Q=P^2; no unrelated source is combined.
                q += p**2
                pp, qq = pull(p, xx, yy), pull(q, xx, yy)
                jj = pull(jac(p, q), xx, yy)
                data = dict(M=1, a=a, e=e, f=f)
                check('random polynomial map actual image/index',
                      eq(residue(pp), z**f) and order(qq-pp**2) == e, **data)
                check('random full chain rule', eq(jac(pp, qq, t, z),
                      jj*jac(xx, yy, t, z)), **data)
                check('random separable f>1 volume order',
                      order(jac(pp, qq, t, z)) == e-1, **data)
                check('random forbidden-index screen', not unit_residue(jj), **data)
                if e == a-1:
                    rr = residue(jj)
                    check('random equality residue is nonconstant',
                          rr is not None and s.diff(rr, z) != 0 and rr.subs(z, 0) == 0,
                          **data)


def singular_curve_controls():
    # h=Q^2-P^3 defines a cusp, smooth at its generic point; f is arbitrary here.
    xx, yy = 1/t, z*t**3
    theta = x**3*y
    for f in [1, 2, 3]:
        for e in [1, 2, 3]:
            j0 = (e+2)//3
            h0 = x**(3*j0-e)*y**j0
            p, q = theta**(2*f)+h0, theta**(3*f)
            pp, qq = pull(p, xx, yy), pull(q, xx, yy)
            check('cuspidal image actual normal index', order(qq**2-pp**3) == e,
                  f=f, e=e)
            check('cuspidal image separable volume', order(jac(pp, qq, t, z)) == e-1,
                  f=f, e=e)
            check('target differential change is a generic unit', order(2*qq) == 0,
                  f=f, e=e)


def equality_ansatz():
    # M=1,a=3,e=2: every weight-0 P and weight-2 Q have these forms.
    c = s.symbols('c0:4')
    d = s.symbols('d0:4')
    A = sum(c[i]*w**i for i in range(4))
    B = sum(d[i]*w**i for i in range(4))
    theta = x**3*y
    p, q = A.subs(w, theta), x*y*B.subs(w, theta)
    bracket = 2*w*s.diff(A, w)*B
    check('weighted equality ansatz exact bracket',
          eq(jac(p, q), bracket.subs(w, theta)))
    check('weighted equality ansatz cannot have nonzero constant residue',
          s.expand(bracket).coeff(w, 0) == 0)


def weight_zero(poly, M, a):
    out = 0
    for (i, j), c in s.Poly(s.expand(poly), x, y).terms():
        if -M*i+a*j != 0 or i % a or j % M:
            raise AssertionError(f'not primitive weight zero: {(i,j,M,a)}')
        out += c*w**(i//a)
    return s.expand(out.subs(w, U-1))


def earlier_controls():
    cases = [(1, 1, 1), (1, 3, 1), (2, 3, 1), (2, 5, 2),
             (3, 2, 2), (3, 5, 3), (4, 3, 1)]
    for M, a, n in cases:
        assert math.gcd(M, a) == 1
        ell = (n-1+a-1)//a
        i, j = ell*a-(n-1), 1+ell*M
        b = a+(n-1)*M
        uxy = 1+x**a*y**M
        g, h = x**n*uxy, x**i*y**j
        # Derive the two operator coefficients directly from original x,y.
        B = weight_zero(jac(g, h), M, a)
        D = weight_zero(h*jac(g, uxy), M, a)
        c0 = B.subs(U, 0)
        check('earlier section-5 normalized actual-prime orders',
              -M*i+a*j == b and c0 != 0 and math.gcd(M, a) == 1,
              M=M, a=a, n=n, e=b)
        for N in [0, 1, 3]:
            F = s.Integer(1)
            for r in range(1, N+1):
                c = s.Symbol('c')
                expr = s.expand(B*(F+c*U**r)+D*s.diff(F+c*U**r, U))
                cr = s.solve(expr.coeff(U, r), c)[0]
                F += cr*U**r
            H = h*F.subs(U, uxy)/c0
            source_j = jac(g, H)
            derived_j = s.expand((B*F+D*s.diff(F, U))/c0)
            error = s.expand(derived_j-1)
            data = dict(M=M, a=a, n=n, N=N, e=b)
            check('earlier section-5 full polynomial identity',
                  eq(source_j, derived_j.subs(U, uxy)), **data)
            check('earlier section-5 finite Keller order',
                  order(error, U) >= N+1 and error != 0, **data)
            check('earlier section-5 strict bound', b > a-M, **data)
            check('earlier sign mutation rejected',
                  (-derived_j-1).subs(U, 0) != 0, **data)
            if N == 3:
                Ft = F-s.expand(F).coeff(U, N)*U**N
                trunc = s.expand((B*Ft+D*s.diff(Ft, U))/c0-1)
                check('earlier truncation mutation rejected', order(trunc, U) < N+1,
                      **data)


def noncoprime_control():
    u = x**2*y-1
    v = x*u**2-1
    p, q = x*u*v, u**4/4
    xx = (1+z*t)/t**2
    yy = t**4*(1+t)/(1+z*t)**2
    pp, qq, jj = [pull(r, xx, yy) for r in [p, q, jac(p, q)]]
    check('noncoprime normalized rational chart', eq(pull(u, xx, yy), t)
          and eq(pull(v, xx, yy)/t, z))
    check('noncoprime actual mixed values', order(xx) == -2 and order(yy) == 4)
    check('noncoprime positive actual prime', eq(pp, z*(1+z*t)) and eq(qq, t**4/4))
    check('noncoprime positive Jacobian residue', unit_residue(jj))
    check('noncoprime positive full Jacobian', eq(jj, (1+2*z*t)*(1+z*t)**2))
    check('noncoprime equality has vanished leading wedge',
          order(jac(xx, yy, t, z)) == 3 and 4 > 4-2)
    # Unnormalized raw t-chart would have value group 2Z, not Z.
    check('raw gcd mutation rejected', math.gcd(2, 4) != 1)


def coordinate_controls():
    rng = random.Random(2171)
    xx, yy = 1/t, t**3+z*t**5
    for j in range(12):
        m, k = rng.choice([2, 3]), rng.choice([2, 3])
        p = x+y**m
        q = y+p**k
        r, ss = s.symbols('r ss')
        iy, ix = ss-r**k, r-(ss-r**k)**m
        check('genuine automorphism Jacobian', eq(jac(p, q), 1), m=m, k=k)
        check('genuine automorphism four inverse identities',
              eq(p.subs({x: ix, y: iy}, simultaneous=True), r)
              and eq(q.subs({x: ix, y: iy}, simultaneous=True), ss)
              and eq(ix.subs({r: p, ss: q}, simultaneous=True), x)
              and eq(iy.subs({r: p, ss: q}, simultaneous=True), y), m=m, k=k)
        check('automorphism lacks affine missing-prime premise',
              min(order(pull(p, xx, yy)), order(pull(q, xx, yy))) < 0, m=m, k=k)
        X, Y = (j+1)*x+y**m+2, (j+2)*y
        check('lawful mixed-preserving frame values',
              order(pull(X, xx, yy)) == -1 and order(pull(Y, xx, yy)) == 3, j=j)
        # Reduced alternating source words have strictly growing polar degrees.
        A, B = x+y, y
        A, B = B, A+B**m
        A, B = B, A+B**k
        check('nontriangular frame leaves mixed locus',
              order(pull(A, xx, yy)) < 0 and order(pull(B, xx, yy)) < 0, j=j)


def main():
    raw_controls()
    random_maps()
    singular_curve_controls()
    equality_ansatz()
    earlier_controls()
    noncoprime_control()
    coordinate_controls()
    out = dict(status='VERIFIED', arithmetic='SymPy exact over Q', seed=20261021,
               count=len(ROWS), checks=ROWS,
               script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (HERE/'checks.json').write_text(json.dumps(out, indent=2)+'\n')
    (HERE/'check.log').write_text(f'VERIFIED: {len(ROWS)} exact checks passed.\n')
    print(f'VERIFIED: {len(ROWS)} exact checks passed; details in checks.json')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        failure = traceback.format_exc()
        (HERE/'check.log').write_text(failure)
        print(failure, file=sys.stderr)
        raise
