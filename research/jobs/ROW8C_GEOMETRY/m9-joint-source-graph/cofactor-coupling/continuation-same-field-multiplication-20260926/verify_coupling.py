#!/usr/bin/env python3
"""Exact sparse-polynomial check of the shared-field congruences at n=19."""
from collections import defaultdict

# Monomials are exponent tuples in (U,V,X,Y); coefficients are integers.
def add(a, b, scale=1):
    out = defaultdict(int, a)
    for m, c in b.items():
        out[m] += scale * c
    return {m: c for m, c in out.items() if c}

def mul(a, b):
    out = defaultdict(int)
    for m, c in a.items():
        for n, d in b.items():
            out[tuple(x + y for x, y in zip(m, n))] += c * d
    return {m: c for m, c in out.items() if c}

def power(a, n):
    out = {(0, 0, 0, 0): 1}
    for _ in range(n):
        out = mul(out, a)
    return out

def var(i):
    e = [0, 0, 0, 0]
    e[i] = 1
    return {tuple(e): 1}

U, V, X, Y = (var(i) for i in range(4))
n = 19
T = add(V, power(X, n), -1)          # V-X^n
S = U
Ex = add(X, U, -1)                   # X-U
Ey = add(add(Y, V, -1), power(U, n)) # Y-V+U^n

# E_y(T) is divisible by E_x, with exact quotient -sum U^(n-1-j)X^j.
quotient = {}
for j in range(n):
    m = [0, 0, 0, 0]
    m[0], m[2] = n - 1 - j, j
    quotient[tuple(m)] = -1
ey_of_t = add(add(T, V, -1), power(U, n))
assert add(ey_of_t, mul(Ex, quotient), -1) == {}

# S(T)-X is -E_x; E_x(S)=0; T(S)-Y is -E_y.
assert add(add(S, X, -1), Ex) == {}
assert add(add(S, U, -1), {}) == {}
# Directly verify the final identity without quotient conventions.
assert add(add(add(V, power(U, n), -1), Y, -1), Ey) == {}
print(f"PASS: exact shared-field congruences (M), n={n}")
