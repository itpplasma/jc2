"""Exact checks for the unbounded balanced/adjacent trigonal FF packet.

The symbolic part is independent of the reviewed geometry packets: it builds
the two iterated-cubic normal forms, transports them to p=t^3+t^2, and checks
the derivative divisibility and endpoint odd orders.  The finite permutation
part exhausts the support inequality for all triples through degree four.
"""
import itertools
import json
from pathlib import Path

import sympy as S

t, z, w = S.symbols("t z w")
p = t**3 + t**2
pp = S.diff(p, t)
pc = z**3 / S.Integer(3) - z**2 / S.Integer(2)
z_of_t = -S.Rational(3, 2) * t
assert S.expand(pc.subs(z, z_of_t) + S.Rational(9, 8) * p) == 0

def transported(f):
    return S.expand(f.subs(z, z_of_t))

def recurrence(seed, count):
    out = []
    cur = S.expand(seed)
    for _ in range(count):
        out.append(cur)
        cur = S.integrate(S.diff(pc, z) * cur, z)
    return out

balanced = recurrence(z, 7)       # F_k, deg 3k+1
adjacent = recurrence((z - 1)**2, 7)  # Q_m, deg 3m+2

# The p-critical involution in the canonical coordinate.  Use a tiny formal
# power-series engine instead of repeated symbolic sqrt expansion.
ORDER = 24
def sqrt_series(a):
    b = [S.Integer(0)] * (ORDER + 1); b[0] = S.Integer(1)
    for n in range(1, ORDER + 1):
        an = a[n] if n < len(a) else S.Integer(0)
        b[n] = (an - sum(b[i] * b[n-i] for i in range(1, n))) / 2
    return b

def add(a, b):
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
            for i in range(ORDER + 1)]
def scale(a, c): return [c * x for x in a]
def mul(a, b):
    return [sum(a[j] * b[i-j] for j in range(i + 1)
                if j < len(a) and i-j < len(b)) for i in range(ORDER + 1)]
def power(a, n):
    out = [S.Integer(1)] + [S.Integer(0)] * ORDER
    for _ in range(n): out = mul(out, a)
    return out
def eval_series(poly, x):
    out = [S.Integer(0)] * (ORDER + 1)
    for (e,), coeff in S.Poly(poly, z).terms():
        out = add(out, scale(power(x, e), coeff))
    return out

ww = [S.Integer(0)] * (ORDER + 1); ww[1] = 1
rad0 = [S.Integer(0)] * (ORDER + 1); rad0[0] = 1
rad0[1], rad0[2] = S.Rational(4, 3), -S.Rational(4, 3)
rad1 = [S.Integer(0)] * (ORDER + 1); rad1[0] = 1
rad1[1], rad1[2] = -S.Rational(4, 3), -S.Rational(4, 3)
root0, root1 = sqrt_series(rad0), sqrt_series(rad1)
other0 = add(scale(ww, -S.Rational(1, 2)),
             add([S.Rational(3, 4)] + [0] * ORDER,
                 scale(root0, -S.Rational(3, 4))))
one_plus_w = [S.Integer(1), S.Integer(1)] + [0] * (ORDER - 1)
other1 = add(scale(one_plus_w, -S.Rational(1, 2)),
             add([S.Rational(3, 4)] + [0] * ORDER,
                 scale(root1, S.Rational(3, 4))))

def odd_order(f, c, other):
    local = add([c] + [1] + [0] * (ORDER - 1), [0] * (ORDER + 1))
    lhs = eval_series(f, local)
    rhs = eval_series(f, other)
    diff = [lhs[i] - rhs[i] for i in range(ORDER + 1)]
    for j in range(1, ORDER + 1):
        if S.simplify(diff[j]) != 0:
            return j
    raise AssertionError("no nonzero local difference through formal order")

rows = []
for k in range(1, 6):
    q = transported(balanced[k])
    assert S.degree(q, t) == 3 * k + 1
    assert S.rem(S.diff(q, t), pp, t) == 0
    # canonical endpoint order is A_(2k) at both critical parameters.
    o0 = odd_order(balanced[k], 0, other0)
    o1 = odd_order(balanced[k], 1, other1)
    assert (o0, o1) == (2 * k + 1, 2 * k + 1)
    rows.append({"family": "balanced", "index": k, "degree_q": 3*k+1,
                 "q_t": str(q), "odd_orders": [o0, o1]})
for m in range(1, 6):
    q = transported(adjacent[m])
    assert S.degree(q, t) == 3 * m + 2
    assert S.rem(S.diff(q, t), pp, t) == 0
    o0 = odd_order(adjacent[m], 0, other0)
    o1 = odd_order(adjacent[m], 1, other1)
    assert (o0, o1) == (2 * m + 1, 2 * m + 3)
    rows.append({"family": "adjacent", "index": m, "degree_q": 3*m+2,
                 "q_t": str(q), "odd_orders": [o0, o1]})

# Independent finite-set oracle for the exact marked presentation identity:
# K0=<D,B>, K1=<B,C>, <K0,K1> transitive.  The inequality is exhaustive for
# all triples through degree four and does not use the node rule.
def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))

def support(a):
    return {i for i, j in enumerate(a) if i != j}

def orbit(gens, n):
    seen = {0}
    todo = [0]
    while todo:
        i = todo.pop()
        for g in gens:
            j = g[i]
            if j not in seen:
                seen.add(j); todo.append(j)
    return seen

checked = 0
for n in range(2, 5):
    perms = list(itertools.permutations(range(n)))
    for D, B, C in itertools.product(perms, repeat=3):
        if len(orbit((D, B, C), n)) != n or not support(B):
            continue
        A0 = support(D) | support(B)
        A1 = support(B) | support(C)
        w0 = len(support(B))
        delta0 = len(A0) - w0
        delta1 = len(A1) - w0
        defect = n - w0 - delta0 - delta1
        assert defect <= 0
        checked += 1

result = {"result": "PASS", "families": rows,
          "permutation_triples_checked_mu_2_to_4": checked,
          "marked_identity": "G=<D,B,C>, K0=<D,B>, K1=<B,C>"}
Path(__file__).with_name("check-results.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
