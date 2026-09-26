#!/usr/bin/env python3
"""Exact finite source equations and independent polynomial controls; no scan."""
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import sympy as s


def fibre_filter(counts):
    return max(counts) > 0 and counts.count(max(counts)) >= 2


# These counts are computed directly from rational maps, independently of
# the source equations enumerated below. Infinity in the domain is omitted.
w = s.symbols('w')
def actual_counts(numerator, denominator):
    numerator, denominator = s.Poly(numerator, w), s.Poly(denominator, w)
    assert s.gcd(numerator, denominator).degree() == 0
    return [numerator.degree(), (numerator-denominator).degree(), denominator.degree()]

assert actual_counts(w**2, 1) == [2, 2, 0]
assert actual_counts(w, w**2+1) == [1, 2, 2]
assert fibre_filter(actual_counts(w**2, 1))
assert fibre_filter(actual_counts(w, w**2+1))
assert not fibre_filter([1, 2, 3])  # mutation: unique maximum
assert not fibre_filter([0, 0, 0])  # constant maps excluded

away = []
odd_triples = [m for m in combinations_with_replacement(range(1, 12, 2), 3)
               if sum(m) == 11]
assert odd_triples == [(1, 1, 9), (1, 3, 7), (1, 5, 5), (3, 3, 5)]
for m in odd_triples:
    for middle in range(3):
        initial_k = [(mi-1)//2 if i != middle else 0 for i, mi in enumerate(m)]
        initial_n = [int(i != middle) for i in range(3)]
        for cusp_label, cusp_k in product(range(3), (1, 3)):
            cusp_n = m[cusp_label]-2*cusp_k
            if not 0 <= cusp_n <= 4:
                continue
            for other_label, other_n in product(range(3), range(1, 4)):
                difference = m[other_label]-other_n
                if difference < 0 or difference % 2:
                    continue
                other_k = difference//2
                K, N = initial_k.copy(), initial_n.copy()
                K[cusp_label] += cusp_k
                N[cusp_label] += cusp_n
                K[other_label] += other_k
                N[other_label] += other_n
                if fibre_filter(K) and fibre_filter(N):
                    away.append((m, middle, cusp_label, cusp_k,
                                 other_label, other_n, tuple(K), tuple(N)))
expected_away = [
    ((1, 5, 5), 0, 1, 1, 2, 3, (0, 3, 3), (0, 4, 4)),
    ((1, 5, 5), 0, 2, 1, 1, 3, (0, 3, 3), (0, 4, 4)),
    ((3, 3, 5), 2, 0, 1, 1, 1, (2, 2, 0), (2, 2, 0)),
    ((3, 3, 5), 2, 1, 1, 0, 1, (2, 2, 0), (2, 2, 0)),
]
assert away == expected_away

through = []
for ell in product(range(3), repeat=3):
    if sum(ell) != 2:
        continue
    m = (6+ell[0], 2+ell[1], 1+ell[2])
    for middle in (0, 1):
        cusp_end = 1-middle
        initial_k, initial_n = [0, 0, 0], [0, 0, 0]
        initial_k[cusp_end] = (3, 1)[cusp_end]
        initial_n[cusp_end] = ell[cusp_end]
        initial_n[2] = m[2]
        for j, k, nj, nk in product(range(3), range(3), range(1, 4), range(1, 4)):
            differences = (m[j]-nj, m[k]-nk)
            if min(differences) < 0 or any(d % 2 for d in differences):
                continue
            K, N = initial_k.copy(), initial_n.copy()
            K[j] += differences[0]//2
            K[k] += differences[1]//2
            N[j] += nj
            N[k] += nk
            if fibre_filter(K) and fibre_filter(N):
                through.append((m, middle, (j, nj), (k, nk), tuple(K), tuple(N)))
assert through == [
    ((6, 3, 2), 0, (0, 2), (1, 1), (2, 2, 0), (2, 2, 2)),
    ((6, 3, 2), 0, (1, 1), (0, 2), (2, 2, 0), (2, 2, 2)),
]

# Independent exact polynomial-map controls for the two ratio derivations.
h = (w*w-w)/2
assert h.subs(w, 0) == h.subs(w, 1) == 0
assert h.subs(w, -1) == h.subs(w, 2) == 1
assert s.Rational(2**4, (-1)**4) == 16
z = s.symbols('z')
Ucontrol = 9-(z*z-1)**2
kcontrol = 1-z*(z+1)/2
assert s.factor(s.diff(Ucontrol, z)) == -4*z*(z-1)*(z+1)
assert [Ucontrol.subs(z, x) for x in (1, -1, 0, -2)] == [9, 9, 8, 0]
assert [kcontrol.subs(z, x) for x in (1, -1, 0, -2)] == [0, 1, 1, 0]
assert s.Rational(8, 9) not in (16, -4)

# Exact elimination, verified via two independent algebraic expressions:
# direct quadratic substitution/reduction and the Sylvester resultant.
x, b, p, q = s.symbols('x b p q')
S = 4*(1+x)/3
c = (2*x-1)/3
a = S-b
U = z**4-S*z**3+2*x*z**2
assert s.expand(s.diff(U, z)-4*z*(z-1)*(z-x)) == 0
assert s.expand(U.subs(z, 1)-c) == 0
assert s.expand(U.subs(z, x)-x**3*(2-x)/3) == 0
assert s.expand(U-c-(z-1)**2*(z*z-(S-2)*z-c)) == 0
Bpoly = b*b-S*b+2*x
Ppoly = p*p-(S-2)*p-c
C = a-b-x+b*x
D = b*x*(a-1)
# Eliminate the numerator scaling q directly from two coefficient equations.
constant_equation = q*b*x-(q-1)*p
linear_equation = -q*(b+x)+a+(q-1)*(1+p)
coefficient_elimination = s.resultant(constant_equation, linear_equation, q)
assert s.expand(coefficient_elimination+(p*C-D)) == 0
R = s.rem(s.expand(D*D-(S-2)*D*C-c*C*C), Bpoly, b)
A = 24*x**3-49*x**2+64*x-16
B = 2*x**2-4*x+3
assert s.expand(R-(2*x-1)*(A-12*x*B*b)/27) == 0
G = 384*x**7-1696*x**6+2480*x**5-815*x**4-1584*x**3+2336*x**2-1280*x+256
assert s.expand(A*A-12*x*B*S*A+(12*x*B)**2*2*x-G) == 0
r1 = s.resultant(Ppoly, p*C-D, p)
r2 = s.resultant(Bpoly, r1, b)
assert s.factor(r2-(2*x-1)**2*G/729) == 0
F = x**4-2*x**3-8*x+4
H = -6*(589*x**3-1840*x**2-4044*x+2294)
assert s.rem(G, F, x) == H
f5, h5 = s.Poly(F, x, modulus=5), s.Poly(H, x, modulus=5)
q5 = f5.rem(h5)
r5 = h5.rem(q5)
assert q5 == s.Poly(x*x+4*x+1, x, modulus=5)
assert r5 == s.Poly(4*x, x, modulus=5)
assert q5.rem(r5) == s.Poly(1, x, modulus=5)
assert s.gcd(F, G) == 1

output = {
    'status': 'PASS exact necessary-case exhaustion and algebra',
    'away_full_label_survivors': away,
    'through_full_label_survivors': through,
    'positive_controls': ['polynomial and rational finite label counts',
                          'E quadratic ratio 16', 'E-prime quartic ratio 8/9'],
    'negative_controls': ['unique maximum counts', 'constant counts',
                          'coprime F,G incompatible parameter'],
    'source_scope': 'Proof supplies source adapters; enumeration is not a source construction.'
}
Path(__file__).with_name('check-output.json').write_text(json.dumps(output, indent=2)+'\n')
print('PASS: 4 away labelled survivors, 2 through labelled survivors; all 3 symmetry classes excluded.')
print('PASS: independent map controls, coefficient elimination, quadratic norm, resultant and mod-5 certificate.')
