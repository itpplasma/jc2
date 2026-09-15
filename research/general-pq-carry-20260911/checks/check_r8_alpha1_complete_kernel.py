#!/usr/bin/env python3
"""R8-8 complete bounded kernel: independent exact regression checker.

Predictions frozen before execution:
1. Every full bounded linearized kernel is obtained from the paper's H_i
   and M_p candidates by retaining exactly their polynomial bracket images.
2. Each weight has at most two candidate Hamiltonians; no kernel occurs at
   w >= P*(m+n), including the Euler-resonant weight.
3. The full target-gauge slice removes exactly floor((n-1)/m)+2 dimensions.
4. No discarded nonlinear residual is inferred from any rank assertion.

The direct matrices use ALL permitted coefficient columns and direct
monomial differentiation, not the candidate formulas. The finite-field
fixtures are checked from binomial powers and the FULL face Jacobian.
Finite regressions do not prove the characteristic-zero uniform theorem.
No Groebner basis. Python 3 + SymPy; intended runtime below 60 seconds.
"""
from __future__ import annotations
from collections import defaultdict
from math import gcd
from time import perf_counter
import sympy as sp

PRIME = 1009
CHECKS = 0
Poly = dict[tuple[int, int], int]


def require(ok: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not ok:
        raise AssertionError(message)


def inv(a: int) -> int:
    return pow(int(a) % PRIME, -1, PRIME)


def add(*polys: Poly) -> Poly:
    out: dict[tuple[int, int], int] = defaultdict(int)
    for f in polys:
        for mon, c in f.items():
            out[mon] = (out[mon] + c) % PRIME
    return {mon: c for mon, c in out.items() if c}


def scale(f: Poly, c: int) -> Poly:
    return {mon: a*c % PRIME for mon, a in f.items() if a*c % PRIME}


def mul(f: Poly, g: Poly) -> Poly:
    out: dict[tuple[int, int], int] = defaultdict(int)
    for (i, h), a in f.items():
        for (j, k), b in g.items():
            out[i+j, h+k] = (out[i+j, h+k] + a*b) % PRIME
    return {mon: c for mon, c in out.items() if c}


def deriv(f: Poly, side: int) -> Poly:
    return {(i-(side == 0), h-(side == 1)): a*(i if side == 0 else h) % PRIME
            for (i, h), a in f.items() if a*(i if side == 0 else h) % PRIME}


def jac(f: Poly, g: Poly) -> Poly:
    return add(mul(deriv(f, 0), deriv(g, 1)), scale(mul(deriv(f, 1), deriv(g, 0)), -1))


def power_series(A: list[int], exponent: int, order: int) -> list[int]:
    """Independent binomial sum, not the triangular differential recurrence."""
    ans = [0]*(order+1)
    power = [1]+[0]*order
    choose = 1
    for k in range(order+1):
        ans = [(x+choose*y) % PRIME for x, y in zip(ans, power)]
        power = [sum(power[h-j]*A[j] for j in range(1, min(h, len(A)-1)+1)) % PRIME
                 for h in range(order+1)]
        choose = choose*(exponent-k)*inv(k+1) % PRIME
    return ans


def recurrence_series(A: list[int], exponent: int, order: int) -> list[int]:
    out = [1]
    for h in range(1, order+1):
        out.append(sum(((exponent+1)*j-h)*A[j]*out[h-j]
                       for j in range(1, min(h, len(A)-1)+1))*inv(h) % PRIME)
    return out


def nullspace(columns: list[dict]) -> list[list[int]]:
    """Exact row reduction over the calibration field; columns may be sparse."""
    count = len(columns)
    if not count:
        return []
    rows = sorted(set().union(*(set(col) for col in columns)))
    mat = [[col.get(row, 0) % PRIME for col in columns] for row in rows]
    pivots: list[int] = []
    for j in range(count):
        k = next((k for k in range(len(pivots), len(mat)) if mat[k][j]), None)
        if k is None:
            continue
        pos = len(pivots)
        mat[pos], mat[k] = mat[k], mat[pos]
        a = inv(mat[pos][j])
        mat[pos] = [v*a % PRIME for v in mat[pos]]
        for k in range(len(mat)):
            if k != pos and mat[k][j]:
                a = mat[k][j]
                mat[k] = [(x-a*y) % PRIME for x, y in zip(mat[k], mat[pos])]
        pivots.append(j)
    out = []
    for free in range(count):
        if free in pivots:
            continue
        v = [0]*count
        v[free] = 1
        for k, pivot in enumerate(pivots):
            v[pivot] = -mat[k][free] % PRIME
        out.append(v)
    return out


def rank(columns: list[dict]) -> int:
    return len(columns)-len(nullspace(columns))


def profile(b: int, P: int, Q: int, m: int, n: int,
            A: list[int], L: int) -> tuple[Poly, Poly, int]:
    K = len(A)-1
    N, R = K+L, b*Q+P
    require(P*N == b*(b-1)-1, 'exact label/profile length')
    require(P*(m+n) == R*(b-1)-Q, 'source weight identity')
    beta = power_series(A, n*inv(m) % PRIME, N)
    require(beta == recurrence_series(A, n*inv(m) % PRIME, N), 'independent profile series')
    require(all(beta[h] == 0 for h in range(L+1, N)), 'every tied profile equation')
    require(A[-1]*beta[L]*beta[N] % PRIME != 0, 'all nonzero profile endpoints')
    f = {(m-h*Q, b*m-h*R): c for h, c in enumerate(A) if c}
    g = {(n-h*Q, b*n-h*R): c for h, c in enumerate(beta[:L+1]) if c}
    require(all(i >= 0 and h >= 0 for i, h in f | g), 'polynomial face')
    source = jac(f, g)
    require(set(source) == {(b-2, 0)}, 'FULL face Jacobian computed by differentiation')
    return f, g, source[b-2, 0]


def candidates(b: int, P: int, Q: int, m: int, n: int,
               A: list[int]) -> dict[int, list[Poly]]:
    """All candidate Hamiltonians, BEFORE polynomiality and gauge tests."""
    out: dict[int, list[Poly]] = defaultdict(list)
    R = b*Q+P
    for i in range(1, m+n):
        # Strict cutoff h < b*i/R; the equality coefficient is a free M_p.
        cutoff = (b*i-1)//R
        coeff = recurrence_series(A, i*inv(m) % PRIME, cutoff)
        H = {(i-h*Q, b*i-h*R): c for h, c in enumerate(coeff) if c}
        require(all(I >= 0 and h > 0 for I, h in H), 'H_i polynomial with positive v powers')
        out[P*(m+n-i)].append(H)
    for p in range(1, b-1):
        out[P*(m+n)-R*p].append({(p, 0): 1})
    require(all(w > 0 and len(hs) <= 2 for w, hs in out.items()), 'two-candidate weight bound')
    return dict(out)


def image(H: Poly, f: Poly, g: Poly, chi: int, s: int) -> tuple[Poly, Poly]:
    return tuple({(i-s, h): c*inv(chi) % PRIME for (i, h), c in jac(face, H).items()}
                 for face in (f, g))  # type: ignore[return-value]


def flatten(pair: tuple[Poly, Poly]) -> dict:
    return {(side, i, h): c for side, poly in enumerate(pair) for (i, h), c in poly.items()}


def full_blocks(b: int, P: int, Q: int, m: int, n: int,
                f: Poly, g: Poly) -> tuple[dict, dict]:
    R = b*Q+P
    columns, monomials = defaultdict(list), defaultdict(list)
    for side, d in enumerate((m, n)):
        for i in range(d):
            for h in range(max(0, (R*i-P*d+Q-1)//Q), b*d):
                w = P*d-R*i+Q*h
                if w == 0:
                    continue
                mon = {(i, h): 1}
                columns[w].append(jac(mon, g) if side == 0 else jac(f, mon))
                monomials[w].append((side, i, h))
    return columns, monomials


def check_all_weights(b: int, P: int, Q: int, m: int, n: int,
                      A: list[int], L: int, name: str) -> dict[int, int]:
    f, g, chi = profile(b, P, Q, m, n, A, L)
    require(PRIME > b*(m+n), 'prime exceeds face-product degree; no Frobenius fixture')
    raw, mons = full_blocks(b, P, Q, m, n, f, g)
    cand = candidates(b, P, Q, m, n, A)
    dims = {}
    qg = (n-1)//m
    gauge_pivots = {(0, 0, 0)} | {(1, j*m, b*j*m) for j in range(qg+1)}
    total, sliced = 0, 0
    for w in range(1, max(raw)+1):
        images = [image(H, f, g, chi, b-2) for H in cand.get(w, [])]
        bad = [{mon: c for mon, c in flatten(pair).items() if mon[1] < 0}
               for pair in images]
        basis = []
        for coeff in nullspace(bad):
            pair = tuple(add(*(scale(im[side], c) for c, im in zip(coeff, images))) for side in (0, 1))
            vector = flatten(pair)
            require(set(vector) <= set(mons[w]), f'{name} w={w}: every actual coefficient bound')
            require(add(jac(pair[0], g), jac(f, pair[1])) == {}, f'{name} w={w}: direct tangent identity')
            basis.append(vector)
        direct_dim = len(raw[w])-rank(raw[w])
        require(rank(basis) == len(basis) == direct_dim, f'{name} w={w}: full matrix kernel vs producer')
        require(direct_dim <= 2 and (w < P*(m+n) or direct_dim == 0), f'{name} w={w}: resonance and cutoff')
        if direct_dim:
            dims[w] = direct_dim
        total += direct_dim
        killed = rank([{key: c for key, c in vec.items() if key in gauge_pivots} for vec in basis])
        sliced += direct_dim-killed
    require(total-sliced == qg+2, name+': exact number of gauge directions')
    require(total <= m+n+b-3, name+': linear candidate count bound')
    print(f'PASS {name}: {max(raw)} complete weights, {sum(map(len, raw.values()))} coefficient columns; '
          f'kernel {total}, gauge-slice {sliced}; nonzero weights {dims}', flush=True)
    return dims


def rational_checks() -> None:
    r, v, u = sp.symbols('r v u')
    J = lambda f, g: sp.expand(sp.diff(f, r)*sp.diff(g, v)-sp.diff(f, v)*sp.diff(g, r))
    # Both exact b=3 roots are controls only, not new B16 claims.
    for root in (sp.Rational(1, 5), sp.Rational(2, 5)):
        A = 1+u+root*u**2
        nu = sp.Rational(7, 5)
        Bfull = sum(sp.binomial(nu, k)*(A-1)**k for k in range(6))
        B = sp.Poly(sp.expand(Bfull), u)
        beta = [B.nth(k) for k in range(6)]
        require(beta[4] == 0 and beta[5] != 0, 'both exact b=3 profile roots')
        F = sum(c*r**(5-2*h)*v**(15-7*h) for h, c in enumerate([1, 1, root]))
        G = sum(beta[h]*r**(7-2*h)*v**(21-7*h) for h in range(4))
        source = J(F, G)
        chi = sp.Poly(source, r, v).coeff_monomial(r)
        require(source == chi*r and chi != 0, 'rational full-profile derivative oracle')
        H = r
        dF, dG = [sp.cancel(J(face, H)/(chi*r)) for face in (F, G)]
        require(J(dF, G)+J(F, dG) == 0, 'rational nongauge Hamiltonian tangent')
        require(sp.Poly(dF, r, v).total_degree() > 0, 'nongauge shape control retained')
    C, D = r**2*v*(v+1)**3, r*v*(v+1)
    require(J(C, D) == sp.expand(C), 'Abhyankar exact control')
    H = r+v**2
    require(J(H**2, H**3) == 0, 'Jacobian-zero composition control')
    F = r+v**3
    require(J(F, v+F**2) == 1, 'triangular automorphism control')
    # Independent exact nonlinear triangular-elimination toy system.
    x, y, z, a, sigma = sp.symbols('x y z a sigma')
    rows = [2*x+a**2-sigma, 3*y+x*a, z-y*x, x*z+a*y+1]
    replacement = {x: (sigma-a**2)/2}
    replacement[y] = sp.expand(-replacement[x]*a/3)
    replacement[z] = sp.expand(replacement[y]*replacement[x])
    require(all(sp.expand(row.subs(replacement)) == 0 for row in rows[:3]), 'triangular first-row ideal')
    require(sp.expand(rows[3].subs(replacement)) != 0, 'compatibility residual is NOT discarded')


def main() -> None:
    start = perf_counter()
    # Fixed calibration values found by a finite search, not claimed to be a
    # list of characteristic-zero profiles or an existence theorem in Q.
    fixtures = [
        (4, 1, 2, 7, 18, [1, 1, 313, 115], 8, 'b4 Q2'),
        (8, 5, 1, 5, 13, [1, 1, 224, 856], 8, 'b8 Q1'),
        (8, 5, 3, 11, 29, [1, 1, 838, 323], 8, 'b8 Q3'),
    ]
    for row in fixtures:
        check_all_weights(*row)
    # Swapping a valid face tests the e=0 orientation of the kernel theorem;
    # it is not asserted to be an m<n label of the normalized target.
    b, P, Q, m, n, A, L, _ = fixtures[1]
    B = power_series(A, n*inv(m) % PRIME, 11)[:L+1]
    check_all_weights(b, P, Q, n, m, B, 3, 'mirrored e0 control')
    rational_checks()
    elapsed = perf_counter()-start
    require(elapsed < 60, '60 second cap')
    print(f'PASS: {CHECKS} exact checks in {elapsed:.3f}s; no Groebner bases')


if __name__ == '__main__':
    main()
