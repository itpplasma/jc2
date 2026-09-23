import sympy as sp
import random
random.seed(3)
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

F = sp.Matrix([a1,a2,a3,a4,b1,b2,b3,b4,b5,b6])
all_params = sp.Matrix([g1,p1,p0,q2,q1,q0])
J_full = F.jacobian(all_params)

def rr():
    return sp.Rational(random.randint(-9,9), random.randint(1,5))

# (1) generic point of NB_2 (all 6 params free, generic values): rank -> dim NB_2 ambient
pt = {v: rr() for v in all_params}
rank_full = J_full.subs(pt).rank()

# (2) restrict to submanifold {g1=0} (5-dim domain), Jacobian wrt (p1,p0,q2,q1,q0) only,
#     at generic point with g1=0 -> gives dim(NB_2 ∩ {b1=0}) since b1=3g1 vanishes identically there
sub_params = sp.Matrix([p1,p0,q2,q1,q0])
J_sub = F.jacobian(sub_params)
pt2 = {g1: sp.Integer(0), p1: rr(), p0: rr(), q2: rr(), q1: rr(), q0: rr()}
rank_sub = J_sub.subs(pt2).rank()

print("dim ambient Poly4 x Poly6 =", 10)
print("dim NB_2 (ambient, generic) [rank J_full] =", rank_full)
print("codim NB_2 in ambient =", 10 - rank_full, " (note30 formula predicts 4)")
print("dim(NB_2 ∩ {a_5=0}) [rank J_sub at g1=0] =", rank_sub)
print("dim of level-1 stratum {a_5=0} in ambient =", 9)
print("codim(NB_2 ∩ stratum, within stratum) =", 9 - rank_sub)

# (3) negative control: fixed generic p (NOT decomposable) -> NB should be empty in q-slice
# check: is a generic monic quartic (with a1=0 gauge) decomposable as P(g), g deg2? 
# dim of {a1=0} slice of Poly4 = 3 (a2,a3,a4); dim of decomposable-with-g1=0 image = ?
Jp_sub = sp.Matrix([a2,a3,a4]).jacobian(sp.Matrix([p1,p0]))  # g1=0 forced; only p1,p0 vary (2 params)
ptp = {g1: sp.Integer(0), p1: rr(), p0: rr()}
rankp = Jp_sub.subs(ptp).rank()
print("dim{decomposable p, g1=0} inside {a1=0} Poly4-slice (dim3) =", rankp, "-> codim", 3-rankp)
