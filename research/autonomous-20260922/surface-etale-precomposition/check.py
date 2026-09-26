"""Exact calibration, not a bounded-search proof of the guard theorem."""
import sympy as s
x,z=s.symbols('x z')
y=(z*z-1)/x**2
for d in (2,3,5):
    U=s.chebyshevu(d-1,z); T=s.chebyshevt(d,z)
    X=x*U
    assert s.expand(X**2*y-(T*T-1)) == 0
    jac=s.det(s.Matrix([[s.diff(X,x),s.diff(X,z)],[s.diff(T,x),s.diff(T,z)]]))
    assert s.cancel(jac/X**2-d/x**2)==0
    # Deliberately mutated map fails the actual defining equation.
    assert s.expand(X**2*y-((T+1)**2-1)) != 0
# Mixed AS-entry control checked by direct substitution in the actual field.
F=lambda a,b,c:b**2*((c+1)**2+a*a*(c+1))
assert s.cancel(F(2*x*z,y,2*z*z-1)-4*y*y*z**4*(1+2*x*x))==0
# High root-multiplicity input: d=2 creates degree R+2s and a positive
# cleared leading x-valuation; independent direct Laurent expansion.
R,k=7,2
f=s.Poly(s.expand((2*x*z-1)**R*y**k+x),z)
N=f.degree(); L=s.expand(x**(2*(N//2))*f.LC())
assert N==11 and s.Poly(L,x).eval(0)==0
print('PASS: relation, differential multiplier, mutated control, mixed AS entry, high-multiplicity guard')
