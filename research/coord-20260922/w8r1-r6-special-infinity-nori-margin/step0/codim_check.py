import sympy as sp
import random

random.seed(1)
xi, g1, p1, p0, q2, q1, q0 = sp.symbols('xi g1 p1 p0 q2 q1 q0')

# k=2 non-birational parametrization: g monic deg2, g(0)=0; P,Q monic deg n1/2=2, n2/2=3
g = xi**2 + g1*xi
P = xi**2 + p1*xi + p0
Q = xi**3 + q2*xi**2 + q1*xi + q0

p_expr = sp.expand(P.subs(xi, g))
q_expr = sp.expand(Q.subs(xi, g))

pc = sp.Poly(p_expr, xi).all_coeffs()  # degree4..0, length5, leading=1
qc = sp.Poly(q_expr, xi).all_coeffs()  # degree6..0, length7, leading=1

a1,a2,a3,a4 = pc[1],pc[2],pc[3],pc[4]
b1,b2,b3,b4,b5,b6 = qc[1],qc[2],qc[3],qc[4],qc[5],qc[6]

F = sp.Matrix([a1,a2,a3,a4,b1,b2,b3,b4,b5,b6])
params = sp.Matrix([g1,p1,p0,q2,q1,q0])
J = F.jacobian(params)

def rand_rat():
    return sp.Rational(random.randint(-9,9), random.randint(1,5))

# (A) generic point: rank of J (immersion check for NB_2, ambient, no level constraint)
pt = {g1: rand_rat(), p1: rand_rat(), p0: rand_rat(), q2: rand_rat(), q1: rand_rat(), q0: rand_rat()}
Jval = J.subs(pt)
rankA = Jval.rank()

# gradient of b1 (=a_5 of q, level-1 condition) wrt params, generic point
b1val_expr = b1
grad_b1 = sp.Matrix([sp.diff(b1val_expr, v) for v in params])
grad_b1_pt = grad_b1.subs(pt)
nonzero_grad = any(c != 0 for c in grad_b1_pt)

# (B) find a random rational point ON b1=0 (solve linearly for q0, since b1 is linear in q0)
sol = sp.solve(sp.Eq(b1, 0), q0)
assert len(sol) == 1
q0expr = sol[0]
pt2 = {g1: rand_rat(), p1: rand_rat(), p0: rand_rat(), q2: rand_rat(), q1: rand_rat()}
pt2[q0] = q0expr.subs(pt2)
Jval2 = J.subs(pt2)
rankB = Jval2.rank()
b1_check = b1.subs(pt2)

print("dim ambient ((n1+n2)) =", 10)
print("dim param space of NB_2 (should be 6) =", params.shape[0])
print("rank J at generic point (NB_2 immersion, should be 6):", rankA)
print("b1 depends nontrivially on params (grad nonzero):", nonzero_grad)
print("b1 at point on {b1=0} (should be 0):", b1_check)
print("rank J at point WITH b1=0 imposed (should still be 6 if transverse):", rankB)
print("=> dim(NB_2) ambient =", rankA)
print("=> dim(NB_2 ∩ {b1=0}) =", rankB - 1 if rankB==6 else 'need further analysis')
