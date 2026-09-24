"""Exact checks of the scope witness and falsifier, not of the theorem."""
import sympy as s

t = s.symbols('t')
f = 8*(t**5+1)**2-(t**2+1)**5
h = 7*t**8+14*t**7+16*t**6+18*t**5+10*t**4+18*t**3+16*t**2+14*t+7
assert s.expand(f-(t-1)**2*h) == 0
assert s.Poly(s.gcd(f,s.diff(f,t)),t).monic().as_expr() == t-1
assert f.subs(t,0) != 0
assert s.gcd(t**2+1,t**5+1) == 1
# Exact permutation oracle for the rejected full-product conclusion.
a = (1,0,3,2)
b = (2,1,0,3)
def mul(x,y):
    return tuple(x[y[i]] for i in range(4))
ab, ba = mul(a,b), mul(b,a)
assert ab != ba
assert mul(ab,ab) == mul(ba,ba)
print('PASS: (2,5) scope witness has one order-two smooth contact; tacnode quotient is nonabelian.')
