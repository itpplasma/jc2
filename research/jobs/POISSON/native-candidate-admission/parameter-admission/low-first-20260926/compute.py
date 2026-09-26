import sympy as s

q, w = s.symbols("q w")
lam, a, b, c, d, u, v = s.symbols("lambda a b c d u v")
H = lam * w**3 * (w - 1)
K = a * (w - u)**2 + b
L = c * (w - v)**2 + d
A = -2 * H + q**3 * K + 3 * q**5 * L
B = s.diff(H, w) + q**3 * s.diff(K, w) + q**5 * s.diff(L, w)
R = s.Poly(s.resultant(A, B, q), w)
assert R.degree() == 25
assert min(exp[0] for exp, _ in R.terms()) == 6
assert s.factor(R.nth(6)) == -108 * lam**3 * (a*u**2+b)**3 * (
    a*c*u**2*v - 3*a*c*u*v**2 - 3*a*d*u + b*c*v
)**2
assert s.factor(R.LC()) == 2**20 * c**5 * lam**5
print("degree(R)=25; ord_w(R)=6; degree(C)=19")
print("C(0)=", s.factor(R.nth(6)))
print("lc_w(R)=", s.factor(R.LC()))
