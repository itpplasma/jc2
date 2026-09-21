#!/usr/bin/env python3
"""Graph-computable a_E ledger versus direct time-form valuations (02-result.md,
Theorem B(iv)).  For two hand-derived resolutions at infinity (derivation in
02-result.md, section 6) we
  (1) solve K.E_i = -2 - E_i^2 for K = sum (a_E - 1) E on the boundary tree,
      check the intersection matrix is unimodular (det = +-1),
  (2) check P_inf . E = d_E for dicriticals and 0 otherwise,
  (3) compute the Gelfand-Leray form eta (dP ^ eta = dx ^ dy) on a fibre
      parametrisation and its orders at the places at infinity, and check
      a_E = -c_gamma = ord_gamma(eta) + 1  (R30 valuation <-> tree ledger).
Exit 0 iff all checks pass.
"""
import sys
import sympy as sp

fails = 0


def check(name, cond):
    global fails
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails += 1


def solve_a(names, selfint, edges):
    n = len(names)
    idx = {v: i for i, v in enumerate(names)}
    M = sp.zeros(n, n)
    for v in names:
        M[idx[v], idx[v]] = selfint[v]
    for u, v in edges:
        M[idx[u], idx[v]] = 1
        M[idx[v], idx[u]] = 1
    rhs = sp.Matrix([-2 - selfint[v] for v in names])
    kcoef = M.LUsolve(rhs)               # K = sum kcoef_i E_i, kcoef = a - 1
    return M, {v: kcoef[idx[v]] + 1 for v in names}


def ord_at(expr, var, point):
    """order of a rational function of var at a point (sp.oo allowed)."""
    if point == sp.oo:
        w = sp.symbols('w')
        e = sp.simplify(expr.subs(var, 1 / w))
        return ord_at(e, w, 0)
    e = sp.together(sp.simplify(expr.subs(var, var + point)))
    num, den = sp.fraction(e)
    pn = sp.Poly(sp.expand(num), var)
    pd = sp.Poly(sp.expand(den), var)
    return min(pn.monoms())[0] - min(pd.monoms())[0]


def eta_orders(param_x, param_y, u, a, places):
    """eta = J du with J = Jacobian of (u,a) -> (x,y) (dP ^ eta = dx ^ dy with P=a).
    Returns {place: (ord(eta), c = -ord-1)} for the 1-form J(u) du."""
    J = sp.simplify(sp.diff(param_x, u) * sp.diff(param_y, a)
                    - sp.diff(param_x, a) * sp.diff(param_y, u))
    out = {}
    for p in places:
        if p == sp.oo:
            w = sp.symbols('w')
            form = sp.simplify(J.subs(u, 1 / w) * (-1 / w**2))   # du = -dw/w^2
            o = ord_at(form, w, 0)
        else:
            o = ord_at(J, u, p)
        out[p] = (o, -o - 1)
    return J, out


# ---------------------------------------------------------------- Graph A
# P = x + y^2 (automorphism mate Q = y).  Tree: L - E2 - E1, E2 - E3 - E4.
names = ['L', 'E1', 'E2', 'E3', 'E4']
selfint = {'L': -1, 'E1': -2, 'E2': -2, 'E3': -2, 'E4': -1}
edges = [('L', 'E2'), ('E2', 'E1'), ('E2', 'E3'), ('E3', 'E4')]
M, a = solve_a(names, selfint, edges)
check('A: intersection matrix unimodular', abs(M.det()) == 1)
expA = {'L': -2, 'E1': -1, 'E2': -3, 'E3': -2, 'E4': -1}
check(f'A: a_E from tree = {expA}', all(a[v] == expA[v] for v in names))
Pinf = {'L': 2, 'E1': 1, 'E2': 2, 'E3': 1, 'E4': 0}
idx = {v: i for i, v in enumerate(names)}
vec = sp.Matrix([Pinf[v] for v in names])
dots = M * vec
check('A: P_inf.E = 0 on polar tree, = d_E4 = 1 on the dicritical',
      [dots[idx[v]] for v in names] == [0, 0, 0, 0, 1])
u, av = sp.symbols('u a')
J, orders = eta_orders(av - u**2, u, u, av, [sp.oo])
check('A: eta = du (no zeros/poles on the affine fibre)', sp.simplify(J - (-1)) == 0 or sp.simplify(J - 1) == 0)
o, c = orders[sp.oo]
check(f'A: place y=oo: ord(eta)={o}, c={c} = -a_E4 = 1 (pole type, mu = 1)', c == 1 and a['E4'] == -c)

# ---------------------------------------------------------------- Graph B
# P = x + x^2 y (Broughton, no critical points, not a coordinate).
# Tree: L - E1 - E2 - E3   and   L - E1' - E3' - E2'.
names = ['L', 'E1', 'E2', 'E3', 'E1p', 'E3p', 'E2p']
selfint = {'L': -1, 'E1': -2, 'E2': -2, 'E3': -1, 'E1p': -3, 'E3p': -1, 'E2p': -2}
edges = [('L', 'E1'), ('E1', 'E2'), ('E2', 'E3'), ('L', 'E1p'), ('E1p', 'E3p'), ('E3p', 'E2p')]
M, a = solve_a(names, selfint, edges)
check('B: intersection matrix unimodular', abs(M.det()) == 1)
expB = {'L': -2, 'E1': -1, 'E2': 0, 'E3': 1, 'E1p': -1, 'E3p': -1, 'E2p': 0}
check(f'B: a_E from tree = {expB}', all(a[v] == expB[v] for v in names))
# P-multiplicities: polar tree L(3), E1(2), E2(1), E1p(1); E2p vertical over P=0 (mult 1)
Pinf = {'L': 3, 'E1': 2, 'E2': 1, 'E3': 0, 'E1p': 1, 'E3p': 0, 'E2p': 0}
idx = {v: i for i, v in enumerate(names)}
dots = M * sp.Matrix([Pinf[v] for v in names])
check('B: P_inf.E = d_E (1 on E3, 1 on E3p) and 0 on polar components',
      [dots[idx[v]] for v in ['L', 'E1', 'E2', 'E3', 'E1p', 'E3p']] == [0, 0, 0, 1, 0, 1])
# fibre parametrisation x -> (x, (a - x)/x^2), x in C^*
J, orders = eta_orders(u, (av - u) / u**2, u, av, [0, sp.oo])
o0, c0 = orders[0]
oi, ci = orders[sp.oo]
check(f'B: place x=0 (E3p): c={c0} = -a_E3p = 1 (pole type, n=1)', c0 == 1 and a['E3p'] == -c0)
check(f'B: place x=oo (E3): c={ci} = -a_E3 = -1 (D type, e=1)', ci == -1 and a['E3'] == -ci)
nu = sum(c for (o, c) in orders.values() if c > 0)
check('B: nu = 1 and the D-place e=1 violates the strict budget e <= nu-1 (no mate)',
      nu == 1 and -ci > nu - 1)
check('B: a_E2p = 0 with P vanishing on E2p forces any mate to have a pole along the bamboo',
      a['E2p'] == 0)

print('FAILS =', fails)
sys.exit(1 if fails else 0)
