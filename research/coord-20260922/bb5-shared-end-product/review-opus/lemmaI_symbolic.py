import sympy as sp
x, y, al, a, b, c, e4, c3, e2, c1, e0 = sp.symbols('x y alpha a b c e4 c3 e2 c1 e0')
f1 = y**2 - x*(x + al)**2                      # C1 = (t^2, t^3 + alpha t)
u = (x - b)/a                                  # s^2
E = e4*u**2 + e2*u + e0; O = c*u**2 + c3*u + c1 # y = E(s^2) + s*O(s^2)
f2 = sp.expand(a**5*((y - E)**2 - u*O**2))     # C2 = (a s^2 + b, c s^5 + e4 s^4 + c3 s^3 + e2 s^2 + c1 s + e0)
R = sp.Poly(sp.resultant(f1, f2, y), x)
lc = sp.factor(R.LC())
print('deg_x Res =', R.degree(), ' leading coeff =', lc)
