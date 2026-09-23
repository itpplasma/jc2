import sympy as sp

u = sp.symbols('u')
a0 = sp.expand((1-u)**16)   # deg 16, "m=22" slot
b0 = sp.expand((1-u)**24)   # deg 24, "n=33" slot

# level 1 unknowns
a1c = sp.symbols('a1_0:22')  # coeffs of a1, degree <=21
b1c = sp.symbols('b1_0:33')  # coeffs of b1, degree <=32
a1 = sum(a1c[i]*u**i for i in range(22))
b1 = sum(b1c[i]*u**i for i in range(33))

def term(aP, mA, bP, nB):
    return sp.expand(nB*sp.diff(aP,u)*bP - mA*aP*sp.diff(bP,u))

eq = term(a1,21,b0,33) + term(a0,22,b1,32)
eq = sp.expand(eq)
poly = sp.Poly(eq, u)
coeffs = poly.all_coeffs()
print("num equations (deg+1):", len(coeffs), "poly degree:", poly.degree())

unknowns = list(a1c)+list(b1c)
M, rhs = sp.linear_eq_to_matrix(coeffs, unknowns)
print("matrix shape:", M.shape)
rank = M.rank()
print("rank:", rank, "unknowns:", len(unknowns), "nullity:", len(unknowns)-rank)
