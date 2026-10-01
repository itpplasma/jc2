"""Exact jet identities and scope controls; the universal proof is in the note."""
import sympy as s

x, y, u, c, w, U = s.symbols('x y u c w U')
source = x**2*y**4+x*y**3+y**2+2*y+1
for q, e in [(1, 1), (1, 2), (2, 4), (3, 2)]:
    n = q+e
    beta = w+w**e
    A = s.expand(source.subs({x: u**-q, y: u**n*(c-beta.subs(w, 1/u))}, simultaneous=True))
    degree = s.Poly(A, u, c).degree(u)
    for r in range(1, 5):
        left = s.diff(source, y, r).subs(x, w**q)
        right = w**(n*r)*s.diff(A, c, r).subs({u: 1/w, c: w**n*y+beta}, simultaneous=True)
        assert s.expand(left-right) == 0
    assert degree >= n*s.Poly(source.subs(x, 0), y).degree()
    print('PASS exact four jet identities q,e=', q, e)

# Equality is insufficient for the strict jet cutoff. This is one output,
# not a Keller pair whose two outputs lie in the chart.
n = 3
A = u**n*c-u**(n-1)
assert s.Poly(A, u, c).degree(u) == n
assert s.expand(A.subs({u: 1/w, c: w**n*y+w}, simultaneous=True)) == y
assert s.diff(y, y) == 1
print('PASS sharp strict-cutoff control D=n, source restriction=y')

# The simplest immersive noninjective line control explains why line-level
# information alone cannot force degree above three.
f, g = y**2, y**3-y
assert s.gcd(s.diff(f, y), s.diff(g, y)) == 1
assert f.subs(y, 1) == f.subs(y, -1)
assert g.subs(y, 1) == g.subs(y, -1)
print('PASS noninjective immersion control of line degrees 2,3')

# Lawful monomial descent of an individual source output; normal degree is
# genuinely divided by h, while q stays the original cover index.
q, e, h = 2, 4, 2
A = u**6*c-u**4
Abar = U**3*c-U**2
assert s.expand(Abar.subs(U, u**h)-A) == 0
assert h*s.Poly(Abar, U, c).degree(U) == q+e
assert s.expand(A.subs({u: 1/w, c: w**6*y+w**2}, simultaneous=True)) == y
print('PASS exact source-output descent and degree equality q=2,e=4,h=2')
