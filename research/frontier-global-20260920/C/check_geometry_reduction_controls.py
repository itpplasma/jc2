"""Exact identity checks for structural controls, not a stratum scan."""
import sympy as s

t, x, y, u, v, eps, z = s.symbols("t x y u v eps z")
p = t**3-3*t
q = t**4-2*t*t
F = x**4+(6*y-2)*x*x-y*(y-3)**2
assert s.expand(F.subs({x:p, y:q})) == 0
for k in range(2, 7):
    qk = q+p**k
    assert s.expand(s.diff(qk,t)-s.diff(p,t)*(s.Rational(4,3)*t+k*p**(k-1))) == 0
    assert s.degree(qk,t) == 3*k
    transformed = F.subs(y, y-x**k)
    assert s.expand(transformed.subs({x:p, y:qk})) == 0
assert s.expand(q+p*p) == t**6-5*t**4+7*t*t
print("quartic shear identities and implicit equations: verified k=2,...,6")

U = p+q
t0 = -s.Rational(3,4)
assert s.expand(s.diff(U,t)-(t*t-1)*(4*t+3)) == 0
assert s.diff(U,t,2).subs(t,t0) == -s.Rational(7,4)
assert s.diff(q,t).subs(t,t0) == s.Rational(21,16)
assert [U.subs(t,a) for a in (1,-1,t0)] == [-3,1,s.Rational(261,256)]
assert s.Poly(F.subs({x:u-v,y:v}),v).LC() == 1
print("monic degree-4 projection, smooth tangency, distinct branch values: verified")

linking = s.Matrix([[1,0,0,0,0,0], [0,0,0,0,0,1], [1,1,1,1,1,1]])
assert linking.rank() == 3
print("three commuting pure-braid linking vectors: independent")

b0,b1,b2,b3,b4,b5 = s.symbols("b0:6")
B = b0+b1*z+b2*z*z/2+b3*z**3/6+b4*z**4/24+b5*z**5/120
difference = s.integrate(2*z*B,(z,-eps,eps))
assert s.expand(difference-(s.Rational(4,3)*b1*eps**3+s.Rational(2,15)*b3*eps**5+s.Rational(1,210)*b5*eps**7)) == 0
print("root-value collision series through epsilon^7: verified")
