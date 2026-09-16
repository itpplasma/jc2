#!/usr/bin/env python3
"""Universal quadratic-separator no-go: exact finite identity certificate.

Only Python's standard library is used. The certificate asserts a finite
exterior-algebra identity and verifies every kernel relation in B_2.
It does not assert that B_2 has, or has no, a single bracket-one pair.
"""
from fractions import Fraction
import json

BASIS = [[0, 0, 1], [0, 1, 0], [0, 1, 1], [0, 2, 0], [0, 2, 1], [0, 3, 0], [1, 0, 0], [1, 0, 1], [1, 1, 0],
 [1, 1, 1], [1, 2, 0], [2, 0, 0], [2, 0, 1], [2, 1, 0], [3, 0, 0]]

XI_DATA = [[[2, 6], -1], [[0, 8], -3]]

KERNEL_DATA = {'0': [[[0, 13], 1]],
 '1': [[[0, 3], 1], [[1, 2], 2]],
 '10': [[[0, 10], -1], [[1, 9], -1], [[2, 8], 1]],
 '11': [[[1, 12], -1], [[2, 11], 1]],
 '14': [[[1, 8], -2], [[3, 6], 1]],
 '15': [[[1, 9], -2], [[3, 7], 1]],
 '17': [[[0, 2], 1], [[3, 11], 1]],
 '18': [[[0, 1], -1], [[2, 13], -6], [[3, 12], 2]],
 '2': [[[1, 3], 1]],
 '20': [[[0, 9], 3], [[3, 14], 1]],
 '22': [[[1, 8], 1], [[2, 9], -3], [[4, 7], 1]],
 '24': [[[0, 1], -1], [[2, 13], -10], [[4, 11], 4]],
 '3': [[[0, 5], 1], [[1, 4], 3]],
 '32': [[[0, 11], 1], [[6, 7], 2]],
 '33': [[[1, 11], 1], [[6, 8], 2]],
 '39': [[[6, 14], 1]],
 '41': [[[2, 12], 1], [[7, 9], 2]],
 '42': [[[0, 1], 3], [[2, 13], 14], [[7, 10], 8]],
 '44': [[[0, 6], 3], [[2, 14], 4], [[7, 13], 18]],
 '45': [[[0, 1], -1], [[2, 13], -2], [[8, 9], 8]],
 '49': [[[0, 9], 1], [[8, 13], 2]],
 '5': [[[0, 2], 1], [[1, 13], 2]],
 '52': [[[2, 14], -2], [[9, 11], 3]],
 '56': [[[1, 8], 1], [[2, 9], -1], [[10, 13], 2]],
 '57': [[[1, 11], 3], [[2, 12], -3], [[10, 14], 8]],
 '58': [[[7, 14], 2], [[11, 12], 3]],
 '6': [[[0, 7], -3], [[1, 14], 2]],
 '61': [[[0, 11], 3], [[9, 14], 8], [[12, 13], 18]],
 '7': [[[0, 5], -2], [[2, 3], 3]],
 '8': [[[0, 8], -1], [[1, 7], -1], [[2, 6], 1]],
 '9': [[[0, 9], 5], [[1, 6], -1], [[2, 7], 1]]}

IDENTITY_DATA = [[['xi', 8], '-2'], [[0, 18], '-35/16'], [[0, 42], '25/6'], [[0, 45], '-25/2'], [[1, 32], '-25/12'],
 [[1, 61], '35/144'], [[2, 39], '10/3'], [[3, 58], '19/54'], [[5, 33], '-5'], [[5, 41], '3/4'],
 [[5, 57], '5/9'], [[6, 14], '-67/36'], [[6, 22], '-19/18'], [[6, 56], '20/9'], [[7, 58], '19/108'],
 [[8, 8], '-13/3'], [[9, 9], '5/6'], [[9, 20], '7/18'], [[9, 49], '-10'], [[10, 44], '-10/9'],
 [[11, 18], '-1/6'], [[11, 24], '19/24'], [[15, 44], '17/36'], [[15, 52], '23/18'],
 [[17, 41], '-23/12']]


def clean(v):
    return {k: c for k, c in v.items() if c}


def add(v, w, scalar=1):
    out = dict(v)
    for k, c in w.items():
        out[k] = out.get(k, 0) + scalar*c
    return clean(out)


def exterior(v, w):
    out = {}
    for a, ca in v.items():
        for b, cb in w.items():
            indices = a+b
            if len(set(indices)) < len(indices):
                continue
            inversions = sum(indices[i] > indices[j]
                             for i in range(len(indices))
                             for j in range(i+1, len(indices)))
            key = tuple(sorted(indices))
            out[key] = out.get(key, 0) + (-1)**inversions*ca*cb
    return clean(out)


def reduce_monomial(a, b, e, c):
    """Use z^2=1+4q^2r; input is c*q^a*r^b*z^e."""
    if not c:
        return {}
    assert min(a, b, e) >= 0
    if e < 2:
        return {(a, b, e): c}
    return add(reduce_monomial(a, b, e-2, c),
               reduce_monomial(a+2, b+1, e-2, 4*c))


def monomial_bracket(m, n):
    a, b, e = m
    c, d, f = n
    out = reduce_monomial(a+c-1, b+d-1, e+f+1, a*d-b*c)
    coefficient = 2*(a*f-e*c)+4*(e*d-b*f)
    return add(out, reduce_monomial(a+c+1, b+d, e+f-1, coefficient))


def beta(v):
    out = {}
    for (i, j), c in v.items():
        out = add(out, monomial_bracket(BASIS[i], BASIS[j]), c)
    return out


XI = {tuple(pair): Fraction(c) for pair, c in XI_DATA}
KERNELS = {int(i): {tuple(pair): Fraction(c) for pair, c in terms}
           for i, terms in KERNEL_DATA.items()}
assert beta(XI) == {(0, 0, 0): 1}
for i, k in KERNELS.items():
    assert beta(k) == {}, ('not in kernel', i, beta(k))
right_hand_side = {}
for (a, b), c in IDENTITY_DATA:
    left = XI if a == 'xi' else KERNELS[a]
    right_hand_side = add(right_hand_side, exterior(left, KERNELS[b]), Fraction(c))
assert exterior(XI, XI) == right_hand_side
print(json.dumps({'certificate': 'PASS',
                  'basis_size': len(BASIS),
                  'verified_kernel_elements': len(KERNELS),
                  'terms_in_exterior_identity': len(IDENTITY_DATA),
                  'arithmetic': 'exact rational; standard library only'}, indent=2))
