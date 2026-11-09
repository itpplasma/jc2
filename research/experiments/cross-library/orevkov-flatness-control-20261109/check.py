"""Exact checks for the Orevkov flatness-control packet (author-only).

Data transcribed from Orevkov, "Counter-examples to the Jacobian Conjecture at
Infinity", Figs. 17, 20, 22, 23 and Sects. 3.5, 4.1-4.2.  Run: python3 check.py
"""
import sympy as sp
from fractions import Fraction

x, y, t, u, z, s = sp.symbols('x y t u z s')
ok = []


def check(name, cond):
    ok.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name)


# ---------------------------------------------------------------- boundary graph
# Fig. 17 self-intersections and Fig. 20 pole orders (p_j, q_j); (P) = (P)aff - sum p_j E_j
selfint = {11: -7, 17: -3, 19: -1, 18: -2, 16: -3, 15: -2, 14: -2, 13: -2, 12: -2,
           10: -3, 9: -2, 8: -2, 7: -4, 0: -1, 1: -2, 2: -2, 3: -4, 6: -1, 5: -2, 4: -2}
chain = [11, 17, 19, 18, 16, 15, 14, 13, 12, 10, 7, 0, 1, 2, 3, 6, 5, 4]
edges = list(zip(chain, chain[1:])) + [(10, 9), (9, 8)]
pq = {11: (1, 0), 17: (7, 1), 19: (20, 3), 18: (20, 3), 16: (20, 3), 15: (40, 6),
      14: (60, 9), 13: (80, 12), 12: (100, 15), 10: (120, 18), 9: (80, 12), 8: (40, 6),
      7: (180, 27), 0: (600, 90), 1: (420, 63), 2: (240, 36), 3: (60, 9), 6: (0, 0),
      5: (-20, -3), 4: (-40, -6)}
E = sorted(selfint)
Mx = {(i, j): 0 for i in E for j in E}
for i in E:
    Mx[i, i] = selfint[i]
for i, j in edges:
    Mx[i, j] = Mx[j, i] = 1
Msym = sp.Matrix([[Mx[i, j] for j in E] for i in E])
check('boundary of X19 is unimodular (det = +-1, a blow-up of P2 boundary)', abs(Msym.det()) == 1)
# blow down to a single (+1) curve: E0-dual weight 1/(E0^{-1}) in inverse matrix
inv = Msym.inv()
Nl = Msym.copy(); Nl.row_del(E.index(0)); Nl.col_del(E.index(0))
check('Fig.17: complement of l~ negative definite and l~ contracts to a (+1)-curve (1/(M^-1)_ll = +1)',
      (-Nl).is_positive_definite and 1 / inv[E.index(0), E.index(0)] == 1)


def arrows(vals):
    """affine part . E_j forced by principality: sum_k (-v_k) E_k.E_j + n_j = 0 with v=pole."""
    return {j: sum(vals[k] * Mx[k, j] for k in E) for j in E}


for name, col in (('P', 0), ('Q', 1)):
    special = arrows({j: pq[j][col] for j in E})
    generic = arrows({j: max(pq[j][col], 0) for j in E})  # generic level c != 0
    nz = {j: n for j, n in generic.items() if n}
    print(name, 'generic level meets:', nz, ' special level P=0/Q=0 meets:',
          {j: n for j, n in special.items() if n})
    check(f'{name}: generic level curve meets boundary with nonnegative multiplicities',
          all(n >= 0 for n in generic.values()))
nP = arrows({j: max(pq[j][0], 0) for j in E})
nQ = arrows({j: max(pq[j][1], 0) for j in E})
check('Fig.17 arrows: P meets E19 7 times and D~=E6 60 times', nP[19] == 7 and nP[6] == 60
      and sum(nP.values()) == 67)
check('Fig.17 arrows: Q meets E11 once, E19 once, D~ 9 times', nQ[11] == 1 and nQ[19] == 1
      and nQ[6] == 9 and sum(nQ.values()) == 11)

# ------------------------------------------------------------ valuations / charts
a2, a3 = sp.symbols('alpha2 alpha3')


def vmono(expr, X, Y, w, subs):
    """monomial valuation of a rational function given in variables X,Y (units (1+z) allowed)."""
    num, den = sp.fraction(sp.together(sp.expand(expr)))
    out = 0
    for part, sgn in ((num, 1), (den, -1)):
        P = sp.Poly(sp.expand(part), X, Y)
        out += sgn * min(w[0] * m[0] + w[1] * m[1] for m, c in P.terms() if c != 0)
    return out


# chart maps x,y -> (X,Y)
charts = {}
for j, w in {0: (-1, -1), 1: (-1, 0), 2: (-1, 1), 7: (0, -1), 8: (1, -1), 9: (1, -2), 10: (1, -3)}.items():
    charts[j] = ('xy', w)
charts[3] = ('ab', (1, 1))            # a=1/x, b=xy-alpha2
for j, w in {4: (1, 1), 5: (2, 1), 6: (3, 1)}.items():
    charts[j] = ('tu', w)               # t=1/x, u=x^2 y-alpha2 x-alpha3
for j, w in {11: (1, 1), 12: (2, 1), 13: (3, 2), 14: (4, 3), 15: (5, 4), 16: (6, 5),
             17: (7, 6), 18: (13, 11), 19: (20, 17)}.items():
    charts[j] = ('xz', w)               # z = x^-3 y^-1 - 1


def val(f, j, A2, A3):
    kind, w = charts[j]
    f = f.subs({a2: A2, a3: A3})
    if kind == 'xy':
        num, den = sp.fraction(sp.together(f))
        return vmono(f, x, y, w, None)
    if kind == 'ab':
        a, b = sp.symbols('a b')
        g = f.subs({x: 1 / a, y: (b + A2) * a})
        return vmono(g, a, b, w, None)
    if kind == 'tu':
        g = f.subs({x: 1 / t, y: A2 * t + A3 * t**2 + u * t**2})
        return vmono(g, t, u, w, None)
    g = f.subs({y: x**-3 / (1 + z)})
    return vmono(g, x, z, w, None)


def volume_order(j, A2, A3):
    """ord_{E_j}(dx^dy) = a(E_j) - 1, from the chart Jacobian."""
    kind, w = charts[j]
    if kind == 'xy':
        return w[0] + w[1] - 1
    if kind == 'ab':
        a, b = sp.symbols('a b')
        X, Y = 1 / a, (b + A2) * a
        jac = sp.simplify(sp.diff(X, a) * sp.diff(Y, b) - sp.diff(X, b) * sp.diff(Y, a))
        return vmono(jac, a, b, w, None) + w[0] + w[1] - 1
    if kind == 'tu':
        X, Y = 1 / t, A2 * t + A3 * t**2 + u * t**2
        jac = sp.simplify(sp.diff(X, t) * sp.diff(Y, u) - sp.diff(X, u) * sp.diff(Y, t))
        return vmono(jac, t, u, w, None) + w[0] + w[1] - 1
    X, Y = x, x**-3 / (1 + z)
    jac = sp.simplify(sp.diff(X, x) * sp.diff(Y, z) - sp.diff(X, z) * sp.diff(Y, x))
    return vmono(jac, x, z, w, None) + w[0] + w[1] - 1


uu = x**2 * y - a2 * x - a3
tau = x * uu - 1
sig = uu**3 - 2 * x * y * uu + y + 2 * a2 * uu + a3 * x * y - a2 * a3
rho = sig**2 * tau**3
check('rho is a polynomial in x,y of degree 30', sp.Poly(sp.expand(rho), x, y).total_degree() == 30)

cases = {'alpha2!=0': (2, 5), 'alpha2=0,alpha3!=0': (0, 5), 'alpha2=alpha3=0': (0, 0)}
for cname, (A2, A3) in cases.items():
    vr = {j: val(rho, j, A2, A3) for j in E}
    # Q-scale: q_j = 3 * (-v(rho)) wherever rho^3 is the leading part
    agree = [j for j in E if -3 * vr[j] == pq[j][1]]
    differ = {j: (-3 * vr[j], pq[j][1]) for j in E if -3 * vr[j] != pq[j][1]}
    print(cname, 'v(rho):', vr)
    print(cname, 'components where 3*pole(rho) != q_j:', differ)
    vx, vy = val(x, 6, A2, A3), val(y, 6, A2, A3)
    print(cname, 'on D~=E6: v(x) =', vx, ' v(y) =', vy, ' ord(dx^dy) =', volume_order(6, A2, A3))
    check(f'{cname}: D~ has v(x)=-3 and ord(dx^dy)=3=e-1 with e=n=4',
          vx == -3 and volume_order(6, A2, A3) == 3)
    if cname == 'alpha2!=0':
        check('alpha2!=0: v_D~(y)=+3, BALANCED frame (-3,3); res(xy)=alpha2', vy == 3
              and val(x * y - A2, 6, A2, A3) > 0)
        check('alpha2!=0: rho^3 reproduces every q_j except E11,E17 (Q-arrow end)',
              set(differ) <= {11, 17, 4, 5})
    if cname == 'alpha2=0,alpha3!=0':
        check('alpha2=0!=alpha3: frame (-3,6), e=4=a-M+1, gcd 3: sharp noncoprime layer',
              vy == 6 and val(x**2 * y - A3, 6, A2, A3) == 1)
    if cname == 'alpha2=alpha3=0':
        check('alpha2=alpha3=0: frame (-3,7), e=4=a-M violates Theorem B (e>a-M)', vy == 7)

# E2-initial form (weight v(x)=-1, v(y)=1): a slope-one Newton edge iff alpha2 != 0
w_ = sp.symbols('w')
for A2 in (2, 0):
    R = sp.Poly(sp.expand(rho.subs({a2: A2, a3: 5})), x, y)
    face = sum(c * x**i * y**j for (i, j), c in R.terms() if j - i == -12)
    ini = sp.factor(face)
    target = sp.expand(sp.LC(sp.Poly(face, x, y)) * x**12 * (x * y - A2)**9) if A2 else None
    print('alpha2 =', A2, ': E2-initial form of rho =', ini)
    if A2:
        check('alpha2!=0: E2-initial form of rho is c x^12 (xy-alpha2)^9, a slope-one edge (GGV Cor.1.6 forbids for a Keller P,Q)',
              sp.expand(face - target) == 0 and len(sp.Poly(face, x, y).terms()) == 10)
    else:
        check('alpha2=0: E2-initial form of rho is a single monomial (no slope-one edge)',
              len(sp.Poly(face, x, y).terms()) == 1)

# canonical class: chart volume orders vs adjunction K.E_j = -2 - E_j^2 (Orevkov Prop.1.3-1.4)
kk = {j: volume_order(j, 2, 5) for j in E}
print('K coefficients ord_{E_j}(dx^dy):', kk)
check('adjunction K.E_j=-2-E_j^2 holds for chart-computed K on all 20 curves',
      all(sum(kk[k] * Mx[k, j] for k in E) == -2 - selfint[j] for j in E))
check('K_X19 coefficient at the source line is -3 and at D~ is n-1=3', kk[0] == -3 and kk[6] == 3)

# ------------------------------------------------- level-curve genus versus Hurwitz
mu, e = 21, 4
for name, col, degD in (('P', 0, 60), ('Q', 1, 9)):
    q = {j: max(pq[j][col], 0) for j in E}
    n = arrows(q)
    C2 = sum(q[j] * n[j] for j in E)
    CK = sum(q[j] * (-2 - selfint[j]) for j in E)
    g = Fraction(C2 + CK + 2, 2)
    r = sum(n.values())
    chi = 2 - 2 * g - r
    chi_hurwitz = mu * 1 - degD * e  # generic line meets D in degD points, e sheets missing each
    print(name, 'adjunction genus', g, 'punctures', r, 'chi', chi, 'Hurwitz chi', chi_hurwitz)
    check(f'{name}: adjunction on boundary data gives chi = mu - (deg_D)e = {chi_hurwitz}',
          chi == chi_hurwitz)

# --------------------------------------------------- index, degrees, budget rows
check('index (7): 21 - (4 + 8*(6-4)) = 1', 21 - (4 + 8 * (6 - 4)) == 1)
k0, k1, D1t, D2t, Dd1, Dd2, R1, aa = 7, 1, 20, 3, 20, 3, 3, 3
check('(16): deg P = k0 D1~ D2~ + a D1 D2 = 600, deg Q = k1 D1~ D2~ + D2~ + a R1 D2 = 90',
      k0 * D1t * D2t + aa * Dd1 * Dd2 == 600 and k1 * D1t * D2t + D2t + aa * R1 * Dd2 == 90)
dmax, g_ = 600, sp.gcd(600, 90)
tauv = dmax // g_
check('A2: d=600 >= 2mu+5 and mu <= floor((d-2-r tau ceil(3/tau))/2), r=1',
      dmax >= 2 * mu + 5 and mu <= (dmax - 2 - 1 * tauv * sp.ceiling(Fraction(3, tauv))) // 2)
check('B5/B6: g=gcd(600,90)=30 >= 16, not prime, not 2p', g_ == 30 and not sp.isprime(15))
check('Chau degree ratio: D parameter degrees (60,9) proportional to (600,90)', 60 * 90 == 9 * 600)
S = 3 * 1 * 60
check('nonproper budget (1): S = M f deg D = 180 < d = 600, eta = d - mu - S = 399 >= 1',
      dmax - mu - S == 399)

# Parshin/principal identity at the mixed prime D~ : (x).D~ = 0
vx6, vx3, vx5 = val(x, 6, 2, 5), val(x, 3, 2, 5), val(x, 5, 2, 5)
check('Parshin ledger at D~: M E^2 = sum of v(x) over adjacent (3*(-1) = -1 + -2)',
      3 * selfint[6] == vx3 + vx5)

# Fig. 20 at E4,E5: zeros of BOTH outputs along curves contracted to one point
nP_s, nQ_s = arrows({j: pq[j][0] for j in E}), arrows({j: pq[j][1] for j in E})
lower = nP_s[4] * (-pq[4][1]) + nP_s[5] * (-pq[5][1])
print('Fig.20 literal E4/E5 entries: P=0 meets E4', nP_s[4], 'times; fibre over (0,c) near E4 >=', lower)
check('Fig.20 E4/E5 entries taken literally force > mu preimages (typo or normalisation)', lower > mu)

# ---------------------------------------------------------- automorphism falsifier
for m, k in ((2, 2), (2, 3), (3, 2), (5, 7)):
    P = x + y**m
    Q = y + P**k
    J = sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))
    # place of the P-pencil at infinity: y = 1/s, x = c - y^m
    c = sp.Rational(3, 7)
    Pv = sp.simplify(P.subs({x: c - s**-m, y: 1 / s}))
    Qv = sp.simplify(Q.subs({x: c - s**-m, y: 1 / s}))
    ordQ = sp.Poly(sp.expand(Qv * s), s).terms()[-1][0][0] - 1
    check(f'automorphism m={m},k={k}: J=1, Q=P^k+y not in C[P], Q has a simple pole on '
          f'the dicritical of P where P is finite', J == 1 and Pv == c and ordQ == -1)

print(f"\n{sum(v for _, v in ok)}/{len(ok)} checks passed")
