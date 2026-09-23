import sympy as sp, pickle, time
t0=time.time()
u = sp.symbols('u')
with open('level1_sol.pkl','rb') as f:
    d = pickle.load(f)
p, a1, b1, a0, b0 = d['p'], d['a1'], d['b1'], d['a0'], d['b0']

def term(aP, mA, bP, nB):
    return sp.expand(nB*sp.diff(aP,u)*bP - mA*aP*sp.diff(bP,u))

RHS_expr = sp.expand(-term(a1,21,b1,32))   # t_A=1,t_B=1 term, negated
print("RHS built", time.time()-t0)

a2c = sp.symbols('a2_0:21')  # deg<=20 -> 21 coeffs
b2c = sp.symbols('b2_0:32')  # deg<=31 -> 32 coeffs
a2 = sum(a2c[i]*u**i for i in range(21))
b2 = sum(b2c[i]*u**i for i in range(32))

LHS_expr = sp.expand(term(a2,20,b0,33) + term(a0,22,b2,31))
print("LHS built", time.time()-t0)

full_eq = sp.expand(LHS_expr - RHS_expr)
poly = sp.Poly(full_eq, u)
coeffs = poly.all_coeffs()
print("num eqs:", len(coeffs), "deg:", poly.degree(), time.time()-t0)

unknowns2 = list(a2c)+list(b2c)
M2, R2 = sp.linear_eq_to_matrix(coeffs, unknowns2)
print("M2 shape", M2.shape, time.time()-t0)
# R2 is -constant part i.e. linear_eq_to_matrix gives M2*x = R2 where original eq = M2*x - R2 =0? check convention
print("sample R2 entry nonzero count:", sum(1 for e in R2 if e!=0))

with open('level2_setup.pkl','wb') as f:
    pickle.dump({'M2':M2,'R2':R2,'p':p,'unknowns2':unknowns2}, f)
print("done", time.time()-t0)
