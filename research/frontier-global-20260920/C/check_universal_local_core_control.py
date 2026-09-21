"""Exact polynomial/finite-group checks for the local-core control.

Does not certify tube geometry, arbitrary curves, or a Keller realization.
"""
import itertools
import sympy as s


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def group(generators, n):
    identity = tuple(range(n))
    seen, pending = {identity}, [identity]
    while pending:
        p = pending.pop()
        for g in generators:
            q = compose(p, g)
            if q not in seen:
                seen.add(q)
                pending.append(q)
    return seen


def transposition(i, j, n=5):
    p = list(range(n))
    p[i], p[j] = p[j], p[i]
    return tuple(p)


def conjugate(g, p):
    return compose(compose(g, p), inverse(g))


t, z, u, lam, delta = s.symbols("t z u lam delta")
f = z**5 + z**2
numerator = f - f.subs(z, t) - s.diff(f, z).subs(z, t) * (z - t)
q, rem = s.div(numerator, (z - t)**2, z)
assert rem == 0
expected_q = z**3 + 2*t*z**2 + 3*t**2*z + 4*t**3 + 1
assert s.expand(q - expected_q) == 0
J = s.discriminant(q, z)
assert s.expand(J + 200*t**6 + 140*t**3 + 27) == 0
H = s.diff(f, z, 2).subs(z, t) * J
assert s.Poly(s.gcd(H, s.diff(H, t)), t).degree() == 0
Q = z**3 + 2*z**2 + 3*z + 4
assert s.discriminant(Q, z) == -200
root_equation = s.Poly(s.expand(q.subs(z, lam*t + delta)), t)
assert root_equation.coeff_monomial(t**3) == Q.subs(z, lam)
assert s.expand(root_equation.coeff_monomial(t**2)
                - delta*s.diff(Q, z).subs(z, lam)) == 0
assert root_equation.coeff_monomial(1).subs(delta, 0) == 1
assert s.rem(f - s.Rational(3, 5)*z**2, 5*z**3 + 2, z) == 0
assert s.Poly(s.gcd(s.diff(f, z), s.diff(f, z, 2)), z).degree() == 0

a = transposition(0, 1)
cusp_standard = group([a, transposition(1, 2)], 5)
node_standard = group([a, transposition(2, 3)], 5)
peripheral = group([a, transposition(2, 3), transposition(3, 4)], 5)
assert len(peripheral) == 12
assert all(compose(a, g) == compose(g, a) for g in peripheral)
for j in [2, 3, 4]:
    cusp = group([a, transposition(1, j)], 5)
    assert any({conjugate(g, p) for p in cusp} == cusp_standard
               for g in peripheral)
for i, j in itertools.combinations([2, 3, 4], 2):
    node = group([a, transposition(i, j)], 5)
    assert any({conjugate(g, p) for p in node} == node_standard
               for g in peripheral)
aligned = group(list(cusp_standard | node_standard), 5)
assert len(aligned) == 24
assert all(g[4] == 4 for g in aligned)
full = group([transposition(i, i+1) for i in range(4)], 5)
assert len(full) == 120
assert len({g[0] for g in full}) == 5


def reduce_word(w):
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def invert_word(w):
    return tuple(-a for a in reversed(w))


def substitute(w, images):
    result = ()
    for a in w:
        term = images[abs(a)-1]
        result = reduce_word(result + (term if a > 0 else invert_word(term)))
    return result


sigma2 = ((1,), (2, 3, -2), (2,))
w = (2,)
for _ in range(3):
    w = substitute(w, sigma2)
assert w == (2, 3, 2, 3, -2, -3, -2)
p, q_perm = transposition(0, 1, 3), transposition(1, 2, 3)
assert compose(compose(p, q_perm), p) == compose(compose(q_perm, p), q_perm)
assert compose(p, q_perm) != compose(q_perm, p)
print("PASS: exact degree-(4,5) target and squarefree singularity polynomial")
print("PASS: every cusp/node type can be tube-conjugated into common S4 < S5")
print("PASS: transitive branch tree has noncyclic B3 coinvariant control")
