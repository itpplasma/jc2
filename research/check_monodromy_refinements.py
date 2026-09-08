#!/usr/bin/env python3
"""Exact finite regressions; not proofs of the universal geometric theorems."""
from __future__ import annotations
import hashlib
import itertools as it
import json
from pathlib import Path
import sympy as sp

ASSERTIONS = 0

def check(value: bool) -> None:
    global ASSERTIONS
    assert value
    ASSERTIONS += 1

class Field:
    """Prime fields and F4=F2[a]/(a^2+a+1), represented exactly by integers."""
    def __init__(self, q: int):
        assert q in (2, 3, 4, 5)
        self.q = q
    def add(self, a: int, b: int) -> int:
        return a ^ b if self.q == 4 else (a + b) % self.q
    def neg(self, a: int) -> int:
        return a if self.q == 4 else -a % self.q
    def mul(self, a: int, b: int) -> int:
        if self.q != 4:
            return a * b % self.q
        result = 0
        while b:
            if b & 1:
                result ^= a
            b >>= 1
            a <<= 1
            if a & 4:
                a ^= 7
        return result
    def power(self, a: int, n: int) -> int:
        result = 1
        for _ in range(n):
            result = self.mul(result, a)
        return result
    def inv(self, a: int) -> int:
        assert a
        return self.power(a, self.q - 2)
    def dot(self, a: tuple[int, ...], b: tuple[int, ...]) -> int:
        value = 0
        for x, y in zip(a, b):
            value = self.add(value, self.mul(x, y))
        return value
    def rank(self, matrix: tuple[tuple[int, ...], ...]) -> int:
        m = [list(row) for row in matrix]
        row = 0
        for col in range(len(m[0])):
            piv = next((i for i in range(row, len(m)) if m[i][col]), None)
            if piv is None:
                continue
            m[row], m[piv] = m[piv], m[row]
            inv = self.inv(m[row][col])
            m[row] = [self.mul(x, inv) for x in m[row]]
            for i in range(len(m)):
                if i != row and m[i][col]:
                    c = self.neg(m[i][col])
                    m[i] = [self.add(x, self.mul(c, y)) for x, y in zip(m[i], m[row])]
            row += 1
            if row == len(m):
                break
        return row

def gl(q: int, d: int):
    f = Field(q)
    for data in it.product(range(q), repeat=d*d):
        matrix = tuple(tuple(data[i*d:(i+1)*d]) for i in range(d))
        if f.rank(matrix) == d:
            yield matrix

def normalized(f: Field, v: tuple[int, ...]) -> tuple[int, ...]:
    a = next(x for x in v if x)
    ai = f.inv(a)
    return tuple(f.mul(ai, x) for x in v)

def projective(q: int, d: int, semilinear: bool = False):
    f = Field(q)
    points = sorted({normalized(f, v) for v in it.product(range(q), repeat=d) if any(v)})
    index = {v: i for i, v in enumerate(points)}
    perms = set()
    for matrix in gl(q, d):
        for frobenius in ([False, True] if semilinear else [False]):
            image = []
            for v in points:
                w = tuple(f.power(x, 2) for x in v) if frobenius else v
                image.append(index[normalized(f, tuple(f.dot(row, w) for row in matrix))])
            perms.add(tuple(image))
    n = len(points)
    check(n == (q**d - 1)//(q-1))
    supports = [sum(i != v for i, v in enumerate(g)) for g in perms if g != tuple(range(n))]
    return n, len(perms), min(supports), perms

def compose(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a[b[i]] for i in range(len(a)))

def inverse(a: tuple[int, ...]) -> tuple[int, ...]:
    out = [0]*len(a)
    for i, x in enumerate(a):
        out[x] = i
    return tuple(out)

projective_results = []
for q, d, order, minimum in [(2,2,6,2),(2,3,168,4),(3,2,24,2),
                             (3,3,5616,8),(4,2,60,3),(5,2,120,4)]:
    n, size, moved, perms = projective(q, d)
    check(size == order)
    check(moved == minimum)
    if (d,q) != (2,3):
        check(2*moved > n)
    projective_results.append(dict(q=q,d=d,points=n,group_size=size,minimum_support=moved))
n, size, moved, _ = projective(4, 2, True)
check((n,size,moved) == (5,120,2))
# Nonexceptional semilinear illustration, not exhaustive PΓL_3(F4).
f = Field(4)
points = {normalized(f,v) for v in it.product(range(4),repeat=3) if any(v)}
fixed = sum(normalized(f,tuple(f.mul(x,x) for x in v)) == v for v in points)
check((len(points),fixed) == (21,7))

# Complete affine actions for the specified small fields; binary equality is checked.
affine_results = []
for q,d,expected in [(3,2,432),(5,2,12000),(2,3,1344)]:
    f = Field(q)
    vectors = list(it.product(range(q),repeat=d))
    index = {v:i for i,v in enumerate(vectors)}
    ident = tuple(range(len(vectors)))
    size = 0
    minimum = len(vectors)
    half_count = 0
    for matrix in gl(q,d):
        linear = [tuple(f.dot(row,v) for row in matrix) for v in vectors]
        for b in vectors:
            g = tuple(index[tuple(f.add(x,y) for x,y in zip(v,b))] for v in linear)
            size += 1
            if g == ident:
                continue
            s = sum(i != x for i,x in enumerate(g))
            minimum = min(minimum,s)
            if q % 2:
                check(2*s > len(vectors))
            else:
                check(2*s >= len(vectors))
                if 2*s == len(vectors):
                    half_count += 1
                    check(compose(g,g) == ident)
    check(size == expected)
    affine_results.append(dict(q=q,d=d,points=len(vectors),group_size=size,
                               minimum_support=minimum,half_support_elements=half_count))

# Hol(S3): every half-support element preserves parity; its normal closure is intransitive.
N = list(it.permutations(range(3)))
Ni = {x:i for i,x in enumerate(N)}
Holo = set()
for a in N:
    for h in N:
        hi = inverse(h)
        Holo.add(tuple(Ni[compose(a,compose(h,compose(x,hi)))] for x in N))
check(len(Holo) == 36)
parity = lambda a: sum(a[i] > a[j] for i in range(3) for j in range(i+1,3)) % 2
half = [g for g in Holo if sum(i != x for i,x in enumerate(g)) == 3]
check(bool(half))
for g in half:
    check(all(parity(N[i]) == parity(N[g[i]]) for i in range(6)))
g = half[0]
gens = {compose(h,compose(g,inverse(h))) for h in Holo}
closure = {tuple(range(6))}
queue = list(closure)
while queue:
    a = queue.pop()
    for h in gens:
        b = compose(h,a)
        if b not in closure:
            closure.add(b)
            queue.append(b)
check(len({h[0] for h in closure}) < 6)

# Exact three-variable finite-normalization local lengths from the actual cubic.
t = sp.symbols('t')
a,b,c = sp.symbols('a b c')
g = c*t**3 - 2*t**2 + b*t - 2*a
check(sp.expand(g.subs({a:sp.Rational(4,27),b:sp.Rational(4,3),c:1})-(t-sp.Rational(2,3))**3) == 0)
check(sp.factor(g.subs({a:0,b:0,c:1})) == t**2*(t-2))
# Characteristic-p no-branch countercontrol, not a complex Keller counterexample.
x = sp.symbols('x')
for p in (2,3,5,7):
    f = sp.Poly(x**p-x,x, modulus=p)
    check(f.diff() == sp.Poly(-1,x,modulus=p))
    check(f.eval(0) == f.eval(1) == 0)

result = {
    'assertions': ASSERTIONS,
    'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'projective_full_enumerations': projective_results,
    'semilinear_F4_degree_five': {'group_size':120,'minimum_support':2,'is_exception':True},
    'affine_full_enumerations': affine_results,
    'holomorph_S3': {'size':36,'half_support_normal_closure_size':len(closure),
                    'orbit_size_of_first_point':len({h[0] for h in closure})},
    'original_cubic_checks':'triple local length 3 and generic double-plus-simple factorization',
    'scope':'Exact finite regression only. The universal plane geometric proofs are not reduced to these enumerations.',
    'independent_review':False,
}
print(json.dumps(result, indent=2, sort_keys=True))
