"""Exact named controls; no search and no universal inference from finite checks."""
import sympy as S
s,t,h,U,V=S.symbols('s t h U V')
f=V**2-U*(U-1)**2
p=t**2
q=t**3-t
r=1-t**2
assert S.expand(f.subs({U:p,V:q})) == 0
assert S.gcd(S.diff(p,t),S.diff(q,t)) == 1
assert S.expand(S.diff(f,U).subs({U:p,V:q})-S.diff(q,t)*r) == 0
assert S.expand(S.diff(f,V).subs({U:p,V:q})+S.diff(p,t)*r) == 0
assert (p.subs(t,1),q.subs(t,1)) == (p.subs(t,-1),q.subs(t,-1))
P=p-h
Q=q-S.Rational(3,2)*h*t
jac=S.expand(S.diff(P,h)*S.diff(Q,t)-S.diff(P,t)*S.diff(Q,h))
s_of_h=h+S.Rational(3,4)*h**2
assert S.expand(jac-S.diff(s_of_h,h)) == 0
residual=S.cancel(f.subs({U:P,V:Q})/h)
assert S.expand(residual.subs(h,0)-r) == 0
# An uncancelled transverse perturbation fails the independent determinant oracle.
Q_bad=q-S.Rational(3,2)*h*t+h*t**2
jac_bad=S.expand(S.diff(P,h)*S.diff(Q_bad,t)-S.diff(P,t)*S.diff(Q_bad,h))
assert S.expand(jac_bad-S.diff(s_of_h,h)) != 0
# Positive smooth image control: conductor unit, exact polynomial Keller extension.
P0=t
Q0=t**3+s
f0=V-U**3
assert S.expand(f0.subs({U:P0,V:Q0})) == s
assert S.diff(P0,s)*S.diff(Q0,t)-S.diff(P0,t)*S.diff(Q0,s) == -1
# Negative immersion control: its derivative has a common zero at the cusp.
assert S.gcd(S.diff(t**2,t),S.diff(t**3,t)) == t
# Monic derivative zeros need not be ramification: split etale algebra theta=(t,-t).
T=S.symbols('T')
monic=T**2-t**2
assert S.discriminant(monic,T) == 4*t**2
for theta in (t,-t):
    denominator=S.diff(monic,T).subs(T,theta)
    numerator=-S.diff(monic,t).subs(T,theta)
    assert S.expand(denominator*S.diff(theta,t)-numerator) == 0
# Discriminant index correction under ramified base change u=t^2:
# C[t,z]/(z^2-t^2) has normalization C[t] x C[t], index length one at t=0.
assert S.det(S.Matrix([[1,t],[1,-t]])) == -2*t
print('PASS: nodal conductor gradients and pullback; exact algebraic all-order J;')
print('PASS: mutated J rejected; polynomial smooth control; cusp rejected;')
print('PASS: etale monic cancellation and residual-order discriminant index.')
print('Formal nodal control is NOT a polynomial Keller source or an actual normalizer.')
