import sympy as sp
u = sp.symbols('u')
a0 = sp.expand((1-u)**16)
b0 = sp.expand((1-u)**24)
a1c = sp.symbols('a1_0:22')
b1c = sp.symbols('b1_0:33')
a1 = sum(a1c[i]*u**i for i in range(22))
b1 = sum(b1c[i]*u**i for i in range(33))
def term(aP, mA, bP, nB):
    return sp.expand(nB*sp.diff(aP,u)*bP - mA*aP*sp.diff(bP,u))
eq = sp.expand(term(a1,21,b0,33) + term(a0,22,b1,32))
poly = sp.Poly(eq, u)
coeffs = poly.all_coeffs()
unknowns = list(a1c)+list(b1c)
M1, rhs1 = sp.linear_eq_to_matrix(coeffs, unknowns)
rows, cols = M1.shape
with open('M1.txt','w') as f:
    f.write(f"{rows} {cols}\n")
    for i in range(rows):
        f.write(" ".join(str(M1[i,j]) for j in range(cols))+"\n")
print("exported", rows, cols)
