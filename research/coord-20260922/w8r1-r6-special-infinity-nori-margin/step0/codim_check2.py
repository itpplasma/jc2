import sympy as sp
import random
random.seed(2)
xi, g1, p1, p0, q2, q1, q0 = sp.symbols('xi g1 p1 p0 q2 q1 q0')

g = xi**2 + g1*xi
P = xi**2 + p1*xi + p0
Q = xi**3 + q2*xi**2 + q1*xi + q0
p_expr = sp.expand(P.subs(xi, g))
q_expr = sp.expand(Q.subs(xi, g))
pc = sp.Poly(p_expr, xi).all_coeffs()
qc = sp.Poly(q_expr, xi).all_coeffs()
a1,a2,a3,a4 = pc[1],pc[2],pc[3],pc[4]
b1,b2,b3,b4,b5,b6 = qc[1],qc[2],qc[3],qc[4],qc[5],qc[6]
print("a1(p, xi^3 coeff)=",a1, " b1(q, xi^5 coeff, the a_5)=",b1)

F = sp.Matrix([a1,a2,a3,a4,b1,b2,b3,b4,b5,b6])
params = sp.Matrix([g1,p1,p0,q2,q1,q0])
J = F.jacobian(params)

def rand_rat():
    return sp.Rational(random.randint(-9,9), random.randint(1,5))

pt = {g1: rand_rat(), p1: rand_rat(), p0: rand_rat(), q2: rand_rat(), q1: rand_rat(), q0: rand_rat()}
rankA = J.subs(pt).rank()

pt2 = {g1: sp.Integer(0), p1: rand_rat(), p0: rand_rat(), q2: rand_rat(), q1: rand_rat(), q0: rand_rat()}
rankB = J.subs(pt2).rank()
print("rank(J) generic (dim NB_2 ambient) =", rankA)
print("rank(J) at g1=0 (=b1=0 slice) =", rankB)
print("a1 at pt2 (should be 0, confirms b1=0 forces gauge a1=0 too):", a1.subs(pt2))

# fixed-p negative control: fix p to a decomposable value (g1=0,p1,p0 fixed numeric),
# vary only q over the level-1 slice (b1=0 i.e. g1'=0 not applicable since p fixed;
# instead directly ask: within {p=p0fixed, b1(q)=0} i.e. q monic deg6 with a1..a4 fixed to p0fixed's
# and coeff of xi^5 =0, what is codim of {q: q=Q(g) for the g,P realizing p0fixed} in that q-space (dim5)?
p1v, p0v = rand_rat(), rand_rat()
# with g1=0 fixed (so p is even function xi^2 -> P), p is determined by p1v,p0v via a2,a3,a4
a2v = p_expr.subs({g1:0,p1:p1v,p0:p0v})
print("fixed p (g1=0) =", sp.expand(a2v))
qparams = sp.Matrix([q2,q1,q0])
qF = sp.Matrix([b2,b3,b4,b5,b6]).subs({g1:0})  # q coeffs with g1=0 (b1 already 0 automatically)
Jq = qF.jacobian(qparams)
ptq = {q2: rand_rat(), q1: rand_rat(), q0: rand_rat()}
rankQ = Jq.subs(ptq).rank()
print("rank Jq (q-only param, fixed decomposable p, within b1=0 slice) =", rankQ)
print("ambient q-slice dim (b1=0 fixed) = 5 (b2..b6 free); codim of fixed-p-slice NB-locus =", 5-rankQ)
