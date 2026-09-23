# print F(x,y)=Res_t(p-x,q-y) of the bb6 s.1 family at id-12 point (s,m) (sympy)
import sys, sympy as sp
s, m = [sp.Rational(v) for v in sys.argv[1:3]]
x, y, t = sp.symbols('x y t'); k = 6*s*(s**2+m)
p = t**4 + (2*m-2*s**2)*t**2 + 4*s*m*t
q = t**6 + (4*s*m-2*s**3+k/3)*t**3 + (3*s**2*m-3*m**2-s*k/2)*t**2 + m*k*t
print(sp.expand(sp.resultant(p-x, q-y, t)))
