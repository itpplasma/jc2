"""Exact resonance certificate and independent hypersurface-gradient oracle."""
import sympy as s

w, x, z = s.symbols('w x z')
t = w - 1
A = 2 + t - s.Rational(5, 4)*t**2 + t**3
p = w**2/2
B = s.expand(A - 2*w*s.diff(A, w))
N = s.expand(A**2*B**2 + 16*w**3*A**2*s.diff(p, w)**2
             - 64*w**4*s.diff(p, w)**2)
assert s.gcd(A, s.diff(p, w)) == 1
assert B.subs(w, 1) == 0 and s.diff(B, w).subs(w, 1) == 4
assert all(s.diff(N, w, i).subs(w, 1) == 0 for i in range(3))
assert s.diff(N, w, 3).subs(w, 1)/6 == -304
assert s.degree(N, w) == 12

# Independent oracle: actual defining-surface minors, no polar equations.
H = z**2 - 1 - 4*x**2*w
F = p + x*A + z
coords = (x, w, z)
def critical_ideal_at_one(f):
    dh = [s.diff(H, q) for q in coords]
    df = [s.diff(f, q) for q in coords]
    minors = [dh[i]*df[j] - dh[j]*df[i]
              for i in range(3) for j in range(i+1, 3)]
    return s.groebner([H, w-1] + minors, z, x, w)

# The triple eliminant root w=1 has no actual critical point at any x.
assert list(critical_ideal_at_one(F)) == [1]
# Positive behavioral control: F=x^2 has critical points on retained lines.
assert list(critical_ideal_at_one(x**2)) != [1]
# Negative behavioral control and deliberate mutation of the eliminant.
assert list(critical_ideal_at_one(x)) == [1]
assert (N + 1).subs(w, 1) != 0
print('PASS: degree-12 eliminant; simple B-root has triple spurious N-root;')
print('actual hypersurface critical ideal over w=1 is unit; three controls pass.')
print('N/(w-1)^3 =', s.cancel(N/(w-1)**3))
