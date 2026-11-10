"""Independent reviewer reconstruction of the rho-pencil on Orevkov's X19.

Graph, charts and weights are re-derived from the blow-up sequence (Fig. 17,
Fig. 20, Sect. 4.1 of Orevkov), not imported from check.py.  Run: python3 review_valuations.py
"""
import sympy as sp
from fractions import Fraction

x, y, t, u, z, p, w = sp.symbols('x y t u z p w')
A2, A3 = sp.symbols('alpha2 alpha3')

# --- boundary graph derived from the blow-up sequence -----------------------
# chain read from Fig. 20, self-intersections from Fig. 17
order = [11, 17, 19, 18, 16, 15, 14, 13, 12, 10, 7, 0, 1, 2, 3, 6, 5, 4]
selfint = dict(zip(order, [-7, -3, -1, -2, -3, -2, -2, -2, -2, -3, -4, -1, -2, -2, -4, -1, -2, -2]))
selfint.update({9: -2, 8: -2})
edges = set(zip(order, order[1:])) | {(10, 9), (9, 8)}
E = list(range(20))
M = sp.zeros(20, 20)
for i in E:
    M[i, i] = selfint[i]
for i, j in edges:
    M[i, j] = M[j, i] = 1

# --- divisorial valuations as monomial valuations in a chart ---------------
# each entry: (substitution x,y in chart variables (X,Y), weights (wX,wY), unit factor exponent)
# (x,y) toric:  E0 (-1,-1), E1 (-1,0), E2 (-1,1), E7 (0,-1), E8 (1,-1), E9 (1,-2), E10 (1,-3)
# E3: chart (p,w) with x=1/p, y=(w+alpha2)p, weight (1,1)
# E4,E5,E6: chart (t,u), x=1/t, y=alpha2 t+alpha3 t^2+u t^2, weights (1,1),(2,1),(3,1)
# E11..E19: chart (x,z), y = x^-3/(1+z), weights below (continued fractions of the chain)
W = {0: (-1, -1), 1: (-1, 0), 2: (-1, 1), 7: (0, -1), 8: (1, -1), 9: (1, -2), 10: (1, -3)}
Wtu = {4: (1, 1), 5: (2, 1), 6: (3, 1)}
Wxz = {11: (1, 1), 12: (2, 1), 13: (3, 2), 14: (4, 3), 15: (5, 4), 16: (6, 5), 17: (7, 6),
       18: (13, 11), 19: (20, 17)}


def wmin(expr, X, Y, wt):
    expr = sp.expand(expr)
    num, den = sp.fraction(sp.together(expr))
    def m(e):
        P = sp.Poly(sp.expand(e), X, Y)
        return min(wt[0] * a + wt[1] * b for (a, b), c in P.terms())
    return m(num) - m(den)


def v(f, j, a2, a3):
    f = sp.expand(f.subs({A2: a2, A3: a3}))
    if j in W:
        return wmin(f, x, y, W[j])
    if j == 3:
        return wmin(f.subs({x: 1 / p, y: (w + a2) * p}, simultaneous=True), p, w, (1, 1))
    if j in Wtu:
        return wmin(f.subs({x: 1 / t, y: a2 * t + a3 * t**2 + u * t**2}, simultaneous=True), t, u, Wtu[j])
    d = sp.Poly(f, x, y).degree(y)
    g = sp.expand(f.subs(y, x**-3 / (1 + z)) * (1 + z)**d)   # (1+z) is a unit at the chart origin
    return wmin(g, x, z, Wxz[j])


# consistency of the chart weights with the graph: (x) and (y) are principal,
# so their boundary parts must satisfy  (div x).E_j = 0 off the affine axes
def check_graph(a2, a3):
    vx = [v(x, j, a2, a3) for j in E]
    vy = [v(y, j, a2, a3) for j in E]
    ax = [-sum(vx[k] * M[k, j] for k in E) for j in E]   # affine zero curve x=0 . E_j
    ay = [-sum(vy[k] * M[k, j] for k in E) for j in E]
    return vx, vy, ax, ay


uu = x**2 * y - A2 * x - A3
tau = x * uu - 1
sig = uu**3 - 2 * x * y * uu + y + 2 * A2 * uu + A3 * x * y - A2 * A3
rho = sp.expand(sig**2 * tau**3)

q_fig20 = {11: 0, 17: 1, 19: 3, 18: 3, 16: 3, 15: 6, 14: 9, 13: 12, 12: 15, 10: 18, 9: 12, 8: 6,
           7: 27, 0: 90, 1: 63, 2: 36, 3: 9, 6: 0, 5: -3, 4: -6}

print('det M =', M.det())
# Q arrows from Fig. 17: E11 once, E19 (v1~) once, D~=E6 nine times -> solve for q
n = sp.zeros(20, 1); n[11] = 1; n[19] = 1; n[6] = 9
qsol = M.inv() * n
print('q solved from Fig.17 arrows only:', {j: qsol[j] for j in E})
print('differs from Fig.20 at:', {j: (qsol[j], q_fig20[j]) for j in E if qsol[j] != q_fig20[j]})

cases = [('alpha2!=0', 2, 5), ('alpha2!=0 b', -3, sp.Rational(1, 2)), ('alpha2=0!=alpha3', 0, 5),
         ('alpha2=alpha3=0', 0, 0), ('alpha2!=0, alpha3=0', 2, 0),
         ('alpha2=-alpha3^2!=0', -1, 1), ('alpha2=-alpha3^2!=0 b', -4, 2)]
K = None
for name, a2, a3 in cases:
    vx, vy, ax, ay = check_graph(a2, a3)
    print(f'\n== {name}: alpha=({a2},{a3})')
    print(' x=0 meets', {j: ax[j] for j in E if ax[j]}, '; y=0 meets', {j: ay[j] for j in E if ay[j]})
    vr = {j: v(rho, j, a2, a3) for j in E}
    vs = {j: v(sig, j, a2, a3) for j in E}
    vt = {j: v(tau, j, a2, a3) for j in E}
    print(' v(rho):', vr)
    print(' v(sigma):', vs)
    print(' v(tau):', vt)
    poles = [j for j in E if vr[j] < 0]
    zeros = [j for j in E if vr[j] > 0]
    neutral = [j for j in E if vr[j] == 0]
    F = {j: (-vr[j] if vr[j] < 0 else 0) for j in E}
    FE = {j: sum(F[k] * M[k, j] for k in E) for j in E}
    F2 = sum(F[j] * FE[j] for j in E)
    KF = sum(F[j] * (-2 - selfint[j]) for j in E)       # K.E_j = -2 - E_j^2
    print(' poles', poles, 'zeros', zeros, 'order 0', neutral)
    print(' generic level F meets:', {j: FE[j] for j in E if FE[j]}, ' F^2 =', F2, ' K.F =', KF,
          ' p_a =', Fraction(F2 + KF, 2) + 1)
    # affine zero curves sigma=0, tau=0 : intersection with each boundary curve
    for nm, vv in (('sigma=0', vs), ('tau=0', vt)):
        A = {j: -sum(vv[k] * M[k, j] for k in E) for j in E}
        print(f' closure of {nm} meets', {j: A[j] for j in E if A[j]},
              ' -> touches a pole curve of rho:', any(A[j] for j in poles))
    # adjacency of zero/neutral curves to pole curves (corner base points)
    bad = [(i, j) for i, j in edges if (vr[i] < 0) != (vr[j] < 0) and (vr[i] > 0 or vr[j] > 0)]
    print(' zero curve adjacent to pole curve:', bad)
    print(' 3*pole(rho) vs Fig.20 q:', {j: (-3 * vr[j], q_fig20[j]) for j in E if -3 * vr[j] != q_fig20[j]})
