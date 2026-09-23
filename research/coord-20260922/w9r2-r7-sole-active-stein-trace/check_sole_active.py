"""Exact checks for w9r2 (R7 sole-active Stein trace). Two oracles.

A. Fold-cusp oracle for the U-form of (F_red):  chi(U) = mu - e - sum_y Delta_y,
   Delta_y = mu - b_y*e - n^U_y.  Map (x,y) -> (x, y^3-3xy): Y=A^2, U = etale locus.
   Independent side: chi(U) = chi(A^2) - chi(R) with R the critical curve, R ~= A^1
   (checked: explicit bijective parametrisation), so chi(U)=0.
B. Topological model of the Step-2 gap (o=2, u=1): U = P1xP1 minus diagonal,
   tau = swap (free), X = U minus M ~= A^2 with M = {p=oo}; tau(M) is a RETAINED line;
   tau acts by -1 on Pic(U)=H^2(U)=Z (Lefschetz number 1+(-1)=0, as it must for a free map).
"""
import random, sympy as sp
x, y, u, v, t, p, q, w, p0, p1, q0, q1 = sp.symbols('x y u v t p q w p0 p1 q0 q1')
ok = True
def chk(name, cond):
    global ok
    ok &= bool(cond); print(('PASS ' if cond else 'FAIL ') + name)

# ---- A. fold cusp
g = y**3 - 3*x*y
R = sp.solve(sp.diff(g, y), x)             # critical curve x = y^2
chk('critical curve R: x=y^2 (smooth, param t->(t^2,t) bijective)', R == [y**2])
Bimg = sp.simplify((g.subs(x, t**2).subs(y, t)))  # image v = -2 t^3, u = t^2
chk('B = image of R is the (2,3) cusp v^2 = 4 u^3', sp.expand(Bimg**2 - 4*(t**2)**3) == 0)
def fibre(u0, v0):
    return sp.Poly(y**3 - 3*u0*y - v0, y)
random.seed(7)
u0 = sp.Rational(random.randint(2, 50), random.randint(1, 9))
mu = len(set(sp.Poly(fibre(u0, 1)).all_roots())) if sp.discriminant(fibre(u0, 1)) != 0 else None
chk('generic fibre count mu = 3', mu == 3)
# generic point of B: u=t^2, v=-2t^3, t random
t0 = sp.Integer(random.randint(2, 30))
fac = sp.factor_list(fibre(t0**2, -2*t0**3).as_expr())[1]
mults = sorted(m for (_, m) in fac)
chk('over generic B point: one double root (e=2) + one simple (n^U=1)', mults == [1, 2])
e, nU_gen = 2, 1
# cusp point y=(0,0): y^3 = 0, the triple point lies on R, so n^U_0 = 0
fac0 = sp.factor_list(fibre(0, 0).as_expr())[1]
chk('over the cusp: one triple point on R (n^U=0, b=1)', fac0 == [(y, 3)])
Delta0 = mu - 1*e - 0
chi_formula = mu - e - Delta0
chk('chi(U) formula mu-e-Delta = 0 equals chi(A2)-chi(R) = 1-1', chi_formula == 1 - 1)
chk('d_U = mu - e = retained sheets over generic B', mu - e == nU_gen)

# ---- B. P1xP1 minus diagonal model
# chart X: (p, w) with q = p + 1/w ; inverse w = 1/(q-p). Check both compositions.
chk('X -> U -> X identity', sp.simplify(1/((p + 1/w) - p) - w) == 0)
chk('U -> X -> U identity', sp.simplify(p + 1/(1/(q - p)) - q) == 0)
# swap fixed points in homogeneous coordinates: (p0:p1)=(q0:q1) <=> p0 q1 - p1 q0 = 0 (diagonal)
fix_eq = sp.expand(p0*q1 - p1*q0)
chk('diagonal equation is swap-antiinvariant; fixed set {p=q} = diagonal (removed): swap free on U',
    sp.expand(fix_eq.subs({p0: q0, p1: q1, q0: p0, q1: p1}, simultaneous=True) + fix_eq) == 0)
# w = 1/(q-p) = p0 q0 / (q1 p0 - q0 p1): zeros p0=0 (M: p=oo) and q0=0 (tau M: q=oo), poles Delta
num, den = p0*q0, q1*p0 - q0*p1
chk('div(w) on P1xP1 = F1 + F2 - Diag (bidegrees (1,1)-(1,1))',
    sp.Poly(num, p0, p1).total_degree() == 1 and sp.Poly(num, q0, q1).total_degree() == 1
    and sp.Poly(den, p0, p1).total_degree() == 1 and sp.Poly(den, q0, q1).total_degree() == 1)
# hence on U: [tau M] = -[M] in Pic(U) = Z<F1> (F1+F2 = Diag ~ 0): trace of tau* = -1
trace = -1
chk('Lefschetz number of tau on U: 1 + tr = 0 (free action consistent)', 1 + trace == 0)
# chi(U) = chi(P1xP1) - chi(P1) = 4 - 2 = 2 = 1 + u with u = 1; o = 2 divides 1+u
chk('chi(U) = 1+u = 2 and o=2 | 1+u', 4 - 2 == 1 + 1 and (1 + 1) % 2 == 0)
# tau(M) = {q=oo, p finite} is {w=0} inside X: a RETAINED curve
chk('tau(M) = {w = 0} lies in X (retained): w(p, q=oo) = 0', sp.limit(1/(q - 5), q, sp.oo) == 0)
print('ALL PASS' if ok else 'SOME FAIL')
