import sympy as sp, pickle

u = sp.symbols('u')
a0 = sp.expand((1-u)**16)
b0 = sp.expand((1-u)**24)

a1c = sp.symbols('a1_0:22')
b1c = sp.symbols('b1_0:33')
a1 = sum(a1c[i]*u**i for i in range(22))
b1 = sum(b1c[i]*u**i for i in range(33))

def term(aP, mA, bP, nB):
    return sp.expand(nB*sp.diff(aP,u)*bP - mA*aP*sp.diff(bP,u))

eq1 = sp.expand(term(a1,21,b0,33) + term(a0,22,b1,32))
poly1 = sp.Poly(eq1, u)
coeffs1 = poly1.all_coeffs()
unknowns1 = list(a1c)+list(b1c)
M1, rhs1 = sp.linear_eq_to_matrix(coeffs1, unknowns1)
ns1 = M1.nullspace()
print("level1 nullity:", len(ns1))

# build parametrized a1,b1 with new symbols p (22 params)
p = sp.symbols('p0:%d'%len(ns1))
vec1 = sp.zeros(len(unknowns1),1)
for i in range(len(ns1)):
    vec1 += p[i]*ns1[i]
a1_sol = sum(vec1[i]*u**i for i in range(22))
b1_sol = sum(vec1[22+i]*u**i for i in range(33))
a1_sol = sp.expand(a1_sol); b1_sol = sp.expand(b1_sol)

with open('level1_sol.pkl','wb') as f:
    pickle.dump({'p':p,'a1':a1_sol,'b1':b1_sol,'a0':a0,'b0':b0}, f)
print("saved level1 solution, params:", len(p))
