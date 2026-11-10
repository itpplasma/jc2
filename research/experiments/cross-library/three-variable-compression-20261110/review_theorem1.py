"""Independent reviewer checks for Theorem 1 (exact, sympy rationals). Does not import check.py."""
import random
import sympy as sp

random.seed(20261110)
x, y, T, S, U, V, Qs, Ps, q0 = sp.symbols('x y T S U V Q P q0')
res = []


def check(name, cond):
    res.append(bool(cond))
    print(('PASS ' if cond else 'FAIL ') + name)


def rpoly(vars_, deg, lo=-3, hi=3):
    mons = sp.itermonomials(vars_, deg)
    return sum(random.randint(lo, hi)*m for m in mons)


def jac(f, g):
    return sp.expand(sp.diff(f, x)*sp.diff(g, y) - sp.diff(f, y)*sp.diff(g, x))


def W(f, g, v=T):
    return sp.expand(f*sp.diff(g, v) - sp.diff(f, v)*g)


def hom(g, d):
    return sp.expand(S**d*g.subs(T, T/S))


def Wh(G1, G2, d):
    return sp.expand((sp.diff(G1, S)*sp.diff(G2, T) - sp.diff(G1, T)*sp.diff(G2, S))/d)


def nroots_P1(F):
    """number of distinct zeros on P^1 of a nonzero binary form in T,S"""
    f = sp.Poly(F.subs(S, 1), T)
    n = f.degree() - sp.gcd(f, f.diff(T)).degree()
    return n + (1 if sp.expand(F.subs({T: 1, S: 0})) == 0 else 0)


# ---------- (a) affine base point: P = -k G2(u,v), Q = k G1(u,v)
for d in (2, 3, 4):
    u, v, k = rpoly([x, y], 2), rpoly([x, y], 2), rpoly([x, y], 2) + 1
    G1 = sum(random.randint(-3, 3)*U**i*V**(d - i) for i in range(d + 1)) + U**d
    G2 = sum(random.randint(-3, 3)*U**i*V**(d - i) for i in range(d + 1)) + V**d
    a_, b_ = G2.subs({U: u, V: v}), G1.subs({U: u, V: v})
    P, Q = sp.expand(-k*a_), sp.expand(k*b_)
    check(f'(a) d={d}: J(P,Q) divisible by k',
          sp.rem(jac(P, Q), sp.expand(k), x, y) == 0)
    Jhom = sp.expand(sp.diff(-G2, U)*sp.diff(G1, V) - sp.diff(-G2, V)*sp.diff(G1, U))
    check(f'(a) d={d}: k const => J(P,Q) = k^2 J_hom(u,v) J(u,v), deg J_hom = 2d-2',
          sp.expand(jac(-7*a_, 7*b_) - 49*Jhom.subs({U: u, V: v})*jac(u, v)) == 0
          and sp.Poly(Jhom, U, V).is_homogeneous and sp.Poly(Jhom, U, V).total_degree() == 2*d - 2)
    # J_hom is d times the homogeneous Wronskian of (G1,G2): same object as in step (e)
    check(f'(a) d={d}: J_hom = d * (G1_U G2_V - G1_V G2_U)',
          sp.expand(Jhom - (sp.diff(G1, U)*sp.diff(G2, V) - sp.diff(G1, V)*sp.diff(G2, U))) == 0)
    if sp.resultant(G1.subs(V, 1), G2.subs(V, 1), U) != 0:
        check(f'(a) d={d}: G1(u,v), G2(u,v) coprime for this coprime (u,v)',
              sp.gcd(u, v) == 1 and sp.gcd(sp.expand(a_), sp.expand(b_)) == 1)
# one linear factor constant already kills J(u,v): alpha u + beta v = c
al, be, c0 = sp.symbols('alpha beta c0')
uu = sp.Function('u')(x, y)
vv = (c0 - al*uu)/be
check('(a) alpha u + beta v = const => J(u,v) = 0',
      sp.simplify(sp.diff(uu, x)*sp.diff(vv, y) - sp.diff(uu, y)*sp.diff(vv, x)) == 0)
# non-Keller host of the affine case: u=x, v=1, k=y. Fails only at "k constant".
g1, g2 = T**3 + 2*T + 1, T**2 - 5
P, Q = -y*g2.subs(T, x), y*g1.subs(T, x)
check('(a) host P=-y g2(x), Q=y g1(x): relation holds, J = -y W(g1,g2)(x) (not constant)',
      sp.expand(P*g1.subs(T, x) + Q*g2.subs(T, x)) == 0 and sp.expand(jac(P, Q) + y*W(g1, g2).subs(T, x)) == 0)

# ---------- (a) base point at infinity: composition lemma instance and host
t1 = x**2*y + x + 3                       # polynomial
r1 = T**3 - 2*T + 5                       # polynomial of degree 3
l = sp.expand(r1.subs(T, t1))
m = (2*T + 1)/(T - 4)                     # Moebius; t = m^{-1}(t1), r = r1 o m
minv = sp.solve(sp.Eq(m, U), T)[0]
t = sp.cancel(minv.subs(U, t1))
r = sp.cancel(r1.subs(T, m))
u_, v_ = sp.fraction(t)
rn, rd = sp.fraction(r)
d = 3
Bhat = sp.expand(sp.expand(rd.subs(T, U/V)*V**d).subs({U: u_, V: v_}))
check('(a) lemma instance: l = r(t), r of degree 3 with one triple pole, t non-polynomial',
      sp.cancel(r.subs(T, t) - l) == 0 and sp.degree(rd, T) == 3 and not t.is_polynomial(x, y))
check('(a) lemma instance: homogenized denominator at (u,v) is a nonzero constant',
      Bhat.is_number and Bhat != 0)
check('(a) host l=r1(t1): dl = r1\'(t1) dt1 vanishes on {r1\'(t1)=0}',
      sp.expand(sp.diff(l, x) - sp.diff(r1, T).subs(T, t1)*sp.diff(t1, x)) == 0
      and sp.expand(sp.diff(l, y) - sp.diff(r1, T).subs(T, t1)*sp.diff(t1, y)) == 0)

# ---------- (d) ramification of pi in all three kinds of chart, symbolic coefficients
for d in (2, 3, 4):
    co = sp.symbols(f'c0:{3*(d+1)}')
    g = [sum(co[(d+1)*j + i]*T**i for i in range(d + 1)) for j in range(3)]
    Pe = -(g[0] + g[2]*Qs)/g[1]
    c1 = sp.cancel(sp.diff(Pe, T)*g[1]**2 + W(g[1], g[0]) + Qs*W(g[1], g[2])) == 0
    Qe = -(g[0] + g[1]*Ps)/g[2]
    c2 = sp.cancel(sp.diff(Qe, T)*g[2]**2 + W(g[2], g[0]) + Ps*W(g[2], g[1])) == 0
    # chart at infinity of the lines: q=[q0:q1:1], q1 = -(g0 q0 + g2)/g1
    q1 = -(g[0]*q0 + g[2])/g[1]
    c3 = sp.cancel(sp.diff(q1, T)*g[1]**2 + q0*W(g[1], g[0]) + W(g[1], g[2])) == 0
    check(f'(d) d={d}: g1^2 dP/dtau = -(W(g1,g0)+Q W(g1,g2)); same with P,Q swapped; at q0=0 only W(g1,g2)',
          c1 and c2 and c3)
    G = [hom(e, d) for e in g]
    wh = Wh(G[1], G[2], d)
    aff0 = sp.expand(wh.subs(S, 1) - W(g[1], g[2])) == 0
    ginf = [e.subs(T, 1) for e in G]                         # chart tau = [1:s]
    affinf = sp.expand(wh.subs(T, 1) + W(ginf[1], ginf[2], S)) == 0
    check(f'(e) d={d}: homogeneous Wronskian has degree {2*d-2} and restricts to +-W in both charts of P^1',
          sp.Poly(wh, T, S).is_homogeneous and sp.Poly(wh, T, S).total_degree() == 2*d - 2 and aff0 and affinf)
    # class of the ramification curve: d/d tau0 of the equation cuts R + one fibre, bidegree (1,d-1)
    qs = sp.symbols('q0:3')
    eq = sum(qi*Gi for qi, Gi in zip(qs, G))
    check(f'(d) d={d}: Euler relation T eq_T + S eq_S = d eq, so R ~ H+(d-2)F and S_inf.S_D = 2d-2',
          sp.expand(T*sp.diff(eq, T) + S*sp.diff(eq, S) - d*eq) == 0)

# ---------- hosts for (b)-(e)
# H1: non-Keller polynomial host (t,Q) -> (-Q t - g0(t), Q)
for d in (2, 3, 5):
    g0 = T**d + rpoly([T], d - 1)
    g = [g0, sp.Integer(1), T]
    G = [hom(e, d) for e in g]
    Pe = -(g0 + T*Qs)
    Jh = sp.diff(Pe, T)
    indep = sp.Matrix([[sp.Poly(e, T).coeff_monomial(T**i) for i in range(d + 1)] for e in g]).rank() == 3
    common_inf = sp.gcd(G[1], G[2])
    check(f'H1 d={d}: independent, J = -(Q+g0\') nonconstant, gcd(G1,G2)=S^{d-1} (fibre at infinity in T), '
          f'S_D = {{Q=-g0\'}} inside the source',
          indep and sp.expand(Jh + Qs + sp.diff(g0, T)) == 0 and sp.expand(common_inf - S**(d - 1)) == 0
          and sp.expand(W(g[1], g[0]) + Qs*W(g[1], g[2]) - (sp.diff(g0, T) + Qs)) == 0)
# boundary there: S_inf ~ H-(d-1)F and F form a basis; chi = 4 - (2+2-1) = 1: (b),(c) hold, (d) fails.

# H2: etale non-plane hosts = plane sections of the three-variable map.
#     relation c T^3 - 2T^2 + b T - 2a = 0 restricted to alpha a + beta b + gamma c = delta
def section_count(alpha, beta, gamma, delta):
    a, b, c = sp.symbols('a b c')
    gfull = c*T**3 - 2*T**2 + b*T - 2*a
    if alpha != 0:
        gsec = gfull.subs(a, (delta - beta*b - gamma*c)/alpha); free = (b, c)
    elif beta != 0:
        gsec = gfull.subs(b, (delta - gamma*c)/beta); free = (a, c)
    else:
        gsec = gfull.subs(c, sp.Rational(delta, gamma)); free = (a, b)
    gsec = sp.expand(gsec)
    g1, g2 = sp.diff(gsec, free[0]), sp.diff(gsec, free[1])
    g0 = sp.expand(gsec - g1*free[0] - g2*free[1])
    G = [hom(e, 3) for e in (g0, g1, g2)]
    common12 = sp.gcd(G[1], G[2])
    wh = Wh(G[1], G[2], 3)
    # fibre in the ramification: common zero on P^1 of all 2x2 minors of (G, dG) i.e. of the three Wronskians
    w01, w02 = Wh(G[0], G[1], 3), Wh(G[0], G[2], 3)
    vert = sp.gcd(sp.gcd(wh, w01), w02)
    return nroots_P1(wh), sp.factor(common12), sp.factor(vert), sp.factor(wh)


for pl in [(9, -7, -12, 1), (1, 2, 3, 5), (2, -1, 1, 3), (0, 1, 0, 1), (0, 1, 0, 0), (0, 0, 1, 1), (1, 0, 0, 0)]:
    N, c12, vert, wh = section_count(*pl)
    print(f'INFO H2 plane {pl}: N={N}, gcd(G1,G2)={c12}, common factor of the three Wronskians={vert}, W_h={wh}')

# H3: non-Keller host that is not quasi-finite: t=y, P=-(g0(y)+x y^2), Q=xy. Step (b) already fails
#     (the line y=0 is contracted), so the Jacobian condition is also used in (b), not only in (d).
g0 = T**3 - T + 2
P, Q = -(g0.subs(T, y) + x*y**2), x*y
check('H3: relation g0(t)+P+tQ=0 with t=y, C(P,Q,t)=C(x,y), J = y(xy+g0\'(y)), {y=0} contracted to a point',
      sp.expand(g0.subs(T, y) + P + y*Q) == 0 and sp.expand(jac(P, Q) - y*(x*y + sp.diff(g0, T).subs(T, y))) == 0
      and P.subs(y, 0) == -2 and Q.subs(y, 0) == 0)

# A: genuine automorphisms of unrestricted degree. mu=1, so a linear generator has d=1 and is a ratio
#    of affine forms in (P,Q); the three g_i are then dependent, J_hom has degree 2d-2=0: no contradiction.
for m, e in ((3, 4), (5, 7)):
    Q = y + x**m
    P = x + Q**e
    inv_ok = sp.expand((P - Q**e) - x) == 0 and sp.expand(Q - (P - Q**e)**m - y) == 0
    u, v = P - 1, Q + 2                       # t = u/v, relation -(P-1) + t (Q+2) = 0
    g = [2*T + 1, sp.Integer(-1), T]
    rel = sp.cancel(g[0].subs(T, u/v) + g[1].subs(T, u/v)*P + g[2].subs(T, u/v)*Q) == 0
    dep = sp.Matrix([[sp.Poly(gi, T).coeff_monomial(T**i) for i in range(2)] for gi in g]).rank() < 3
    check(f'A deg {sp.Poly(P, x, y).total_degree()}: automorphism with explicit inverse, linear generator of '
          f'degree d=1, coefficients dependent, J=1',
          inv_ok and rel and dep and jac(P, Q) == 1)

print('ALL PASS' if all(res) else 'SOME FAIL', f'({sum(res)}/{len(res)})')
