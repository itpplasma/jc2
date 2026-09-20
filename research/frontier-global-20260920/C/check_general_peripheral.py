"""Exact, bounded controls for the polynomial puncture dictionary."""
import sympy as s

z, t, w = s.symbols("z t w")

def data(f):
    ft = f.subs(z, t)
    numerator = f - ft - s.diff(ft, t) * (z - t)
    q, remainder = s.div(numerator, (z - t) ** 2, z)
    assert remainder == 0
    J = s.discriminant(q, z)
    H = s.expand(s.diff(ft, t, 2) * J)
    return q, s.expand(J), H

q4, J4, H4 = data(z**4 - 6*z**2)
assert s.expand(q4 - (z*z + 2*t*z + 3*t*t - 6)) == 0
assert J4 == 24 - 8*t*t
assert s.expand(H4 - 96*(t*t-1)*(3-t*t)) == 0
print("quartic control:", s.factor(H4))

for n in range(4, 10):
    m = n - 2
    f = z**n + sum((j*j + 1)*z**j for j in range(2, n))
    q, J, H = data(f)
    Q, rem = s.div(w**n - n*w + n - 1, (w-1)**2, w)
    assert rem == 0
    dq = s.discriminant(Q, w)
    assert dq != 0 and Q.subs(w, 1) == n*(n-1)//2
    assert s.degree(J, t) == m*(m-1)
    assert s.Poly(J, t).LC() == dq
    assert s.degree(H, t) == m*m
    assert s.Poly(H, t).LC() == n*(n-1)*dq
    assert s.expand(q.subs(z, t) - s.diff(f.subs(z, t), t, 2)/2) == 0
    identity = (z-t)*s.diff(q, t) + s.diff(f.subs(z, t), t, 2) - 2*q
    assert s.expand(identity) == 0
    squarefree = s.degree(s.gcd(H, s.diff(H, t)), t) == 0
    _, _, degenerate = data(z**n)
    assert s.Poly(degenerate, t).monoms() == [(m*m,)]
    assert s.degree(s.gcd(degenerate, s.diff(degenerate, t)), t) == m*m-1
    print(f"n={n}: deg(H)={m*m}; exact leading term/derivative OK; "
          f"sample squarefree={squarefree}; monomial negative control OK")
