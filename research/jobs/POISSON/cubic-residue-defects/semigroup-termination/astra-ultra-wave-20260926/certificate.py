#!/usr/bin/env python3
"""Finite exact sign/control oracle; the universal proof is in result.md."""
import json
import sympy as S

q, w = S.symbols('q w')
T = w * (w - 1)
H = w**3 * (w - 1)


def bracket(f, g):
    return S.expand(q**2 * (S.diff(f, q)*S.diff(g, w)
                           - S.diff(f, w)*S.diff(g, q)))


def rows(f):
    result = {}
    for term in S.Add.make_args(S.expand(f)):
        exponent = int(term.as_powers_dict().get(q, 0))
        result[exponent] = result.get(exponent, 0) + term / q**exponent
    return {i: S.expand(c) for i, c in result.items() if S.expand(c) != 0}


def descend(f, g):
    residual, removed, steps = S.expand(g), S.Integer(0), []
    while residual != 0:
        rs = rows(residual)
        k = min(rs)
        if k >= 1:
            break
        assert k % 2 == 0
        power = -k // 2
        scalar = S.cancel(rs[k] / H**power)
        assert not scalar.free_symbols
        removed += scalar * f**power
        residual = S.expand(residual - scalar * f**power)
        steps.append(k)
    return S.expand(removed), residual, steps


F = H/q**2 + q**3*(w-2)**3 + q**2*(w-2)**2*(w+1)
F += q*(w-2)*(w**2+1) + w**3
expected_remainder = q*(w+2) + q**2*(w**2-1)
P = F**2 + 2*F + 3
G = P + expected_remainder
removed, remainder, steps = descend(F, G)
assert S.expand(removed-P) == 0
assert S.expand(remainder-expected_remainder) == 0
assert steps == [-4, -2, 0]
assert min(rows(bracket(F, G))) >= 0
assert max(rows(remainder)) <= max(max(rows(G)), 6)

truncated = sum(q**i*c for i, c in rows(F**2).items() if i <= 0)
_, raised_remainder, raised_steps = descend(F, truncated)
assert max(rows(truncated)) <= 0
assert max(rows(raised_remainder)) == 6
assert min(rows(bracket(F, truncated))) >= 0

assert bracket(T**2/q**2, T/q) == 0
assert bracket(w/q**2, -q) == 1
assert S.cancel(bracket(H/q**2, -q/w**2)) == 1
for e in range(7):
    g = w**e + 2
    lhs = S.Poly(-2*H*S.diff(g,w)-S.diff(H,w)*g, w)
    assert lhs.degree() == S.degree(H,w) + S.degree(g,w) - 1
    assert S.rem(lhs.as_expr(), w**2, w) == 0

print(json.dumps({
    'status': 'pass',
    'oracle': 'direct symbolic differentiation in C(q,w)',
    'sympy_version': S.__version__,
    'canonical_minima': steps,
    'raised_top_control': {
        'initial_max': max(rows(truncated)),
        'remainder_max': max(rows(raised_remainder)),
        'cancellation_minima': raised_steps,
    },
    'controls': ['native square-H centralizer', 'linear-H Laurent mate',
                 'original-H rational-coefficient mate'],
    'range': 'one exact cubic specialization; degree-row cases e=0..6',
    'nonclaim': 'These finite checks do not prove the universal theorem.'
}, indent=2))
