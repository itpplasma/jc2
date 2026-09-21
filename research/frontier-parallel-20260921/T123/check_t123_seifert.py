#!/usr/bin/env python3
"""Exact checks of T123 intrinsic Seifert obstructions (not a JC2 solver).

Permutation products act on the left: (a*b)(i)=a(b(i)).
The input must be a genuinely marked Seifert exterior representation before
any result can be applied to a source. Synthetic examples certify no such
source realization. An embeddable piece is NOT a positive T3 certificate.
Only the Python standard library is required.
"""
from __future__ import annotations
import json
import math
from dataclasses import asdict, dataclass
from typing import Sequence

Perm = tuple[int, ...]


def perm(values: Sequence[int]) -> Perm:
    a = tuple(values)
    if not a or any(type(x) is not int for x in a) or sorted(a) != list(range(len(a))):
        raise ValueError('Expected a nonempty permutation of 0,...,d-1')
    return a


def mul(a: Perm, b: Perm) -> Perm:
    if len(a) != len(b):
        raise ValueError('Permutation degrees differ')
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a: Perm) -> Perm:
    out = [0] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def power(a: Perm, n: int) -> Perm:
    if n < 0:
        return power(inverse(a), -n)
    out = tuple(range(len(a)))
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n //= 2
    return out


def cycles(a: Perm) -> list[tuple[int, ...]]:
    seen: set[int] = set()
    out = []
    for i in range(len(a)):
        if i in seen:
            continue
        c = []
        while i not in seen:
            seen.add(i)
            c.append(i)
            i = a[i]
        out.append(tuple(c))
    return out


def is_transitive(gs: Sequence[Perm]) -> bool:
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for a in gs:
            if a[x] not in seen:
                seen.add(a[x])
                stack.append(a[x])
    return len(seen) == len(gs[0])


def coarse_pass(genus: int, cones: Sequence[tuple[int, int]]) -> bool:
    return genus == 0 and (len(cones) < 2 or
        (len(cones) == 2 and math.gcd(cones[0][0], cones[1][0]) == 1))


def embeds_piece(genus: int, cones: Sequence[tuple[int, int]]) -> bool:
    """Theorem S. Does not determine the actual source's glued end."""
    if genus < 0 or any(a < 2 or math.gcd(a, b) != 1 for a, b in cones):
        raise ValueError('Invalid orientable Seifert invariants')
    if genus or len(cones) > 2:
        return False
    if len(cones) < 2:
        return True
    (a, b), (c, d) = cones
    return (c*b + a*d) % (a*c) in {1, a*c-1}


@dataclass(frozen=True)
class Analysis:
    degree: int
    fibre_degree: int
    base_degree: int
    base_genus: int
    boundary_tori: int
    cones: tuple[tuple[int, int], ...]
    boundary_meridian_fixed_sheets: int
    capped_base_passes: bool
    intrinsic_embedding_passes: bool
    actual_source_application_certified: bool = False


def analyze(x: Perm, y: Perm, h: Perm,
            p: int = 3, q: int = 4, bp: int = -1, bq: int = 1) -> Analysis:
    """Target relations x^p*h^bp=y^q*h^bq=1; boundary=(xy)^-1."""
    x, y, h = perm(x), perm(y), perm(h)
    if not (len(x) == len(y) == len(h)) or min(p, q) < 2:
        raise ValueError('Invalid common degree or cone orders')
    if math.gcd(p, bp) != 1 or math.gcd(q, bq) != 1:
        raise ValueError('Target is not a manifold Seifert presentation')
    if mul(x,h) != mul(h,x) or mul(y,h) != mul(h,y):
        raise ValueError('Regular fibre must be central')
    if power(x,p) != power(h,-bp) or power(y,q) != power(h,-bq):
        raise ValueError('Marked exceptional-fibre relation failed')
    if not is_transitive((x,y,h)):
        raise ValueError('Treat each connected exterior component separately')
    hc = cycles(h)
    sizes = {len(c) for c in hc}
    if len(sizes) != 1:
        raise ValueError('Transitive central action has unequal cycles')
    N = sizes.pop()
    orb = {a: i for i,c in enumerate(hc) for a in c}
    xb = tuple(orb[x[c[0]]] for c in hc)
    yb = tuple(orb[y[c[0]]] for c in hc)
    t = len(cycles(mul(xb,yb)))
    twice_genus = 2 - t - len(cycles(xb)) - len(cycles(yb)) + len(hc)
    if twice_genus < 0 or twice_genus % 2:
        raise ValueError('Invalid oriented base-cover Euler characteristic')
    exceptional = []
    for a, base, order, beta in ((x,xb,p,bp),(y,yb,q,bq)):
        for c in cycles(base):
            ell = len(c)
            if order % ell:
                raise ValueError('Base cycle length does not divide cone order')
            alpha = order // ell
            w = hc[c[0]][0]
            v = power(a,ell)[w]
            k = hc[c[0]].index(v)  # h^k(w)=a^ell(w)
            numerator = beta + k*alpha
            if numerator % N:
                raise ValueError('Nonintegral lifted Seifert twisting')
            beta_lift = numerator // N
            if math.gcd(alpha,beta_lift) != 1:
                raise ValueError('Lifted Seifert pair not primitive')
            if alpha > 1:
                exceptional.append((alpha,beta_lift))
    exceptional.sort()
    m = mul(x,y)
    g = twice_genus // 2
    return Analysis(len(x), N, len(hc), g, t, tuple(exceptional),
                    sum(i == m[i] for i in range(len(m))),
                    coarse_pass(g, exceptional), embeds_piece(g, exceptional))


def cyclic_control(N: int) -> tuple[Perm, Perm, Perm]:
    if N < 1 or math.gcd(N,12) != 1:
        raise ValueError('Cyclic control requires N positive and coprime to 12')
    h = tuple((i+1) % N for i in range(N))
    return power(h,pow(3,-1,N)), power(h,-pow(4,-1,N)), h


BASE_X = (1,2,0,4,5,3,7,8,6,10,11,9,12)
BASE_Y = (2,6,3,12,4,1,11,10,7,8,9,5,0)


def fixed_meridian_family(N: int) -> tuple[Perm, Perm, Perm]:
    """Connected degree-13N torus-knot-exterior covers, not Keller sources."""
    if N < 1 or math.gcd(N,12) != 1:
        raise ValueError('N must be positive and coprime to 12')
    rx = [0]*13
    ry = [0]*13
    for j in (0,3,6,9):
        rx[j] = 1
    rx[12] = pow(3,-1,N)
    for j in (2,1,7):
        ry[j] = -1
    ry[4] = -pow(4,-1,N)
    def lift(base: Perm, shifts: list[int]) -> Perm:
        return tuple(N*base[j] + (v+shifts[j]) % N
                     for j in range(13) for v in range(N))
    h = tuple(N*j+(v+1)%N for j in range(13) for v in range(N))
    return lift(BASE_X,rx), lift(BASE_Y,ry), h


def rank_mod(rows: Sequence[Sequence[int]], p: int) -> int:
    A = [[v%p for v in row] for row in rows]
    if not A:
        return 0
    rank = 0
    for col in range(len(A[0])):
        pivot = next((j for j in range(rank,len(A)) if A[j][col]), None)
        if pivot is None:
            continue
        A[rank],A[pivot] = A[pivot],A[rank]
        inv = pow(A[rank][col],-1,p)
        A[rank] = [(v*inv)%p for v in A[rank]]
        for j in range(len(A)):
            if j != rank:
                c = A[j][col]
                A[j] = [(u-c*v)%p for u,v in zip(A[j],A[rank])]
        rank += 1
    return rank


def run_checks() -> dict:
    assert embeds_piece(0,[(3,-1),(4,1)])
    assert coarse_pass(0,[(3,1),(4,1)])
    assert not embeds_piece(0,[(3,1),(4,1)])
    assert not embeds_piece(1,[])
    assert not embeds_piece(0,[(2,1),(4,1)])
    assert not embeds_piece(0,[(2,1),(3,1),(5,1)])
    cases = 0
    # Section/orientation mutations must not change the intrinsic criterion.
    for a in range(2,10):
        for c in range(2,10):
            for b in range(1,a):
                for d in range(1,c):
                    if math.gcd(a,b) != 1 or math.gcd(c,d) != 1:
                        continue
                    expected = embeds_piece(0,[(a,b),(c,d)])
                    assert expected == embeds_piece(0,[(a,b+2*a),(c,d-3*c)])
                    assert expected == embeds_piece(0,[(a,-b),(c,-d)])
                    # Independent determinant equation, exhaustive e for normalized pairs.
                    det_pass = any(abs(a*c*e+c*b+a*d)==1 for e in range(-3,2))
                    assert expected == det_pass
                    cases += 1
    rows_checked = 0
    for orders in ((),(2,),(2,4),(2,3,5),(2,3,6),(4,6,10)):
        for p in (2,3,5,7):
            r = len(orders)
            rows = [[orders[i] if i==j else 0 for j in range(r)] for i in range(r)]
            rows.append([1]*r)
            actual = r-rank_mod(rows,p)
            predicted = max(sum(a%p==0 for a in orders)-1,0)
            assert actual == predicted
            rows_checked += 1
    tested = []
    for N in range(1,62):
        if math.gcd(N,12) != 1:
            continue
        a = analyze(*fixed_meridian_family(N))
        assert (a.degree,a.fibre_degree,a.base_degree,a.base_genus,a.boundary_tori)==(13*N,N,13,0,6)
        assert a.capped_base_passes
        assert a.intrinsic_embedding_passes == (N%12 in (1,11))
        assert a.boundary_meridian_fixed_sheets == (3 if N==1 else 2*N)
        # Independent local congruence: N*beta_lift equals target beta mod alpha.
        cs = dict(a.cones)
        assert (N*cs[3]+1)%3 == 0 and (N*cs[4]-1)%4 == 0
        tested.append(N)
    # Fibre-degree-one control: survives both the capped-base and fibre-order filters.
    x10 = (1,2,0,4,5,3,7,8,6,9)
    y10 = (9,2,3,5,1,7,8,6,4,0)
    degree10 = analyze(x10,y10,tuple(range(10)),3,8,-1,3)
    assert (degree10.fibre_degree,degree10.base_genus,degree10.boundary_tori)==(1,0,6)
    assert degree10.capped_base_passes and not degree10.intrinsic_embedding_passes
    assert degree10.boundary_meridian_fixed_sheets == 3
    degree65 = analyze(*fixed_meridian_family(5))
    assert not degree65.intrinsic_embedding_passes
    degree13 = analyze(*fixed_meridian_family(1))
    assert degree13.intrinsic_embedding_passes
    # Wrong target orientation/framing cannot be silently substituted.
    bad = cyclic_control(5)
    try:
        analyze(*bad,bq=-1)
    except ValueError:
        pass
    else:
        raise AssertionError('Wrong target cone relation was accepted')
    try:
        perm((0,0))
    except ValueError:
        pass
    else:
        raise AssertionError('Malformed permutation was accepted')
    return {'section_and_determinant_cases': cases, 'abelianization_rank_cases': rows_checked,
            'fibre_degrees_checked': tested, 'strict_degree_10_control': asdict(degree10),
            'strict_degree_65_control': asdict(degree65),
            'unexcluded_degree_13_control': asdict(degree13),
            'status': 'EXACT_SYNTHETIC_CONTROLS_ONLY',
            'source_realization': 'NOT_SUPPLIED', 'independent_proof_review': 'PENDING'}


if __name__ == '__main__':
    print(json.dumps(run_checks(),indent=2,sort_keys=True))
