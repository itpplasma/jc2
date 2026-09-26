"""Independent differentiation and elimination on the actual D(x) chart."""
import sympy as s
x,z,b=s.symbols('x z b')
w=(z*z-1)/(4*x*x)
f=w*w+x+x**3*w**3+b*z
def gradient_numerators(h):
    return [s.cancel(s.diff(h,t)).as_numer_denom()[0] for t in (x,z)]
U,V=gradient_numerators(f)
# No defining equations or intrinsic bracket code are imported.
assert s.cancel(s.diff(f,x)-U/(64*x**5))==0
assert s.cancel(s.diff(f,z)-V/(32*x**4))==0
assert s.Poly(U,z).LC()==-3*x
assert s.Poly(V,z).LC()==3*x
R=s.resultant(U,V,z)
P=s.cancel(R/(150994944*x**12))
assert s.denom(P)==1
assert s.Poly(P,x).degree()==19
assert s.Poly(P,x).LC()==5184
assert P.subs(x,0)==-1024
# Positive submersion control and deliberate deletion mutation.
assert gradient_numerators(x)==[1,0]
assert gradient_numerators(x+b*z)==[1,b]
# Critical-point control with known point x=z=1; adding x removes it.
assert all(h.subs({x:1,z:1})==0 for h in gradient_numerators((x-1)**2+(z-1)**2))
assert gradient_numerators((x-1)**2+(z-1)**2+x)[0].subs(x,1)==1
print('U =',U)
print('V =',V)
print('P =',s.expand(P))
print('PASS: direct-chart resultant, universal endpoints, finite-root guards, gradient controls')
