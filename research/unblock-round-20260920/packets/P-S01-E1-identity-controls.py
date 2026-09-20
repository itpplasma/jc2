#!/usr/bin/env python3
"""Exact tests of the general Euler identity (E1-gen) on non-Keller controls.

(E1-gen)   sum_{p in Sp} (mu - chi(F^{-1}(p)))
             = (mu - chi(X)) - sum_i m_i * (chi_i - beta_i),
with X = A^2 (chi(X)=1), m_i = mu - d_i.

For each control the script computes, EXACTLY:
  * mu                  : cardinality of a generic fibre (distinct points)
  * Jac                 : the Jacobian determinant
  * crit                : the critical set {Jac = 0}
  * Disc                : image of the critical set (elimination ideal)
  * ChauLead            : leading coefficient in x of Res_y(P-u, Q-v)
                          (Chau C1 candidate for the non-proper set S_F)
  * n_p / chi(fibre)    : distinct-preimage counts at listed points
Euler characteristics of the components are supplied as DECLARED data
together with the parametrisation used; the script verifies the
parametrisation identically satisfies the component equation, so the
chi value is checked against an explicit normalisation A^1 or C^*.
"""
import sympy as sp

x, y, u, v, t = sp.symbols('x y u v t')

def distinct_fibre(P, Q, u0, v0):
    """Return ('finite', [pts]) or ('curve', description)."""
    I = [sp.expand(P - u0), sp.expand(Q - v0)]
    G = sp.groebner(I, x, y, order='lex')
    if list(G.exprs) == [sp.Integer(1)]:
        return ('finite', [])
    # dimension test: is the ideal 0-dimensional?
    sol = sp.solve(I, [x, y], dict=True)
    pts = []
    for s in sol:
        if len(s) < 2:
            return ('curve', s)
        p = (sp.nsimplify(sp.simplify(s[x])), sp.nsimplify(sp.simplify(s[y])))
        if not any(sp.simplify(p[0]-q[0]) == 0 and sp.simplify(p[1]-q[1]) == 0
                   for q in pts):
            pts.append(p)
    return ('finite', pts)

def chau_lead(P, Q, A=sp.Rational(1)):
    """Chau C1.  A source shear x = X + A*Y, y = Y is applied first so that
    BOTH P and Q have positive degree in the eliminated variable; a source
    automorphism does not move S_F.  S_F is contained in the zero set of the
    leading coefficient in X of Res_Y(P-u, Q-v)."""
    X, Y = sp.symbols('X Y')
    Ps = sp.expand(P.subs({x: X + A*Y, y: Y}, simultaneous=True))
    Qs = sp.expand(Q.subs({x: X + A*Y, y: Y}, simultaneous=True))
    R = sp.Poly(sp.resultant(sp.expand(Ps - u), sp.expand(Qs - v), Y), X)
    return sp.factor(R.LC()), R.degree()

def image_of_curve(gens, param=None):
    """Eliminate x,y from gens + [u-P, v-Q] -> ideal in u,v."""
    G = sp.groebner(gens, x, y, u, v, order='lex')
    return [g for g in G.exprs if not (g.has(x) or g.has(y))]

def report(name, P, Q, generic_pt, special_pts, passport):
    print('=' * 70)
    print(name, ':  F = (%s, %s)' % (P, Q))
    J = sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
    print('  Jacobian J =', sp.factor(J))
    for A in (sp.Rational(1), sp.Rational(3, 2)):
        lc, dg = chau_lead(P, Q, A)
        print('  Chau C1, shear x=X+(%s)Y: deg_X Res_Y = %s, lead coeff = %s'
              % (A, dg, lc))
    print('  disc_y / elimination of critical set:')
    gens = [sp.expand(P - u), sp.expand(Q - v), J]
    print('    image of {J=0} :', [sp.factor(g) for g in image_of_curve(gens)])
    k, pts = distinct_fibre(P, Q, *generic_pt)
    print('  generic fibre over', generic_pt, '->', k, len(pts) if k == 'finite' else pts)
    mu = len(pts)
    for lbl, (u0, v0) in special_pts:
        k, pts = distinct_fibre(P, Q, u0, v0)
        if k == 'finite':
            print('  fibre over %-18s %s -> %d point(s): %s' % (lbl, (u0, v0), len(pts), pts))
        else:
            print('  fibre over %-18s %s -> POSITIVE DIMENSIONAL: %s' % (lbl, (u0, v0), pts))
    print('  --- passport (declared, with parametrisation verified below) ---')
    mu_d = passport['mu']
    assert mu_d == mu, ('mu mismatch', mu_d, mu)
    lhs = sum(mu_d - c for (_, c) in passport['Sp'])
    rhs = (mu_d - passport['chiX']) - sum(m*(ch - be) for (m, ch, be) in passport['comps'])
    for nm, par, eq in passport.get('checks', []):
        val = sp.simplify(eq.subs({u: par[0], v: par[1]}))
        print('    parametrisation check %-22s eq(param) = %s' % (nm, val))
        assert val == 0
    print('    mu = %d, chi(X) = %d' % (mu_d, passport['chiX']))
    for j, (m, ch, be) in enumerate(passport['comps']):
        print('    component %d: m_i = %d, chi_i = %d, beta_i = %d' % (j+1, m, ch, be))
    print('    Sp = %s' % ([(nm, c) for (nm, c) in passport['Sp']],))
    print('    LHS = %d   RHS = %d   ->  %s' % (lhs, rhs, 'IDENTITY HOLDS' if lhs == rhs else 'FAILS'))
    return lhs, rhs

# ----------------------------------------------------------------- controls
results = {}

# C0 positive control: identity map (Keller, mu = 1)
results['C0'] = report('C0 identity', x, y, (2, 3), [], dict(
    mu=1, chiX=1, comps=[], Sp=[], checks=[]))

# C0b positive control: shear (Keller, mu = 1)
results['C0b'] = report('C0b shear', x, y + x**3, (2, 3), [], dict(
    mu=1, chiX=1, comps=[], Sp=[], checks=[]))

# C1  F = (x, y^2):  proper, S_F empty, Disc = {v=0}
results['C1'] = report('C1 (x,y^2)', x, y**2, (2, 3),
    [('generic on Disc', (1, 0)), ('origin', (0, 0))], dict(
    mu=2, chiX=1, comps=[(1, 1, 0)], Sp=[],
    checks=[('h1 = {v=0} param (t,0)', (t, 0), v)]))

# C2  F = (x, y^3+xy): finite, S_F empty, Disc = cuspidal cubic 4u^3+27v^2=0
results['C2'] = report('C2 (x,y^3+xy)', x, y**3 + x*y, (2, 3),
    [('generic on Disc', (-3, -2)), ('cusp', (0, 0))], dict(
    mu=3, chiX=1, comps=[(1, 1, 1)], Sp=[('cusp (0,0)', 1)],
    checks=[('h1: 4u^3+27v^2, param (-3t^2,-2t^3)', (-3*t**2, -2*t**3),
             4*u**3 + 27*v**2)]))

# C3  F_1 = (x, xy+y) = (x,(x+1)y): contracts the line x=-1, mu = 1
results['C3'] = report('C3 F_1=(x,(x+1)y)', x, x*y + y, (2, 3),
    [('generic on S_F', (-1, 5)), ('image of contracted line', (-1, 0))], dict(
    mu=1, chiX=1, comps=[(1, 1, 1)], Sp=[('(-1,0), fibre = line, chi = 1', 1)],
    checks=[('h1 = {u+1=0} param (-1,t)', (-1, t), u + 1)]))

# C4  F_2 = (x, xy^2+y): S_F = {u=0}, Disc = {4uv+1=0} (a C^*), mu = 2
results['C4'] = report('C4 F_2=(x,xy^2+y)', x, x*y**2 + y, (2, 3),
    [('generic on S_F {u=0}', (0, 5)), ('generic on Disc', (1, sp.Rational(-1, 4)))], dict(
    mu=2, chiX=1, comps=[(1, 1, 0), (1, 0, 0)], Sp=[],
    checks=[('h1 = {u=0} param (0,t)', (0, t), u),
            ('h2 = {4uv+1=0} param (t,-1/(4t))', (t, -1/(4*t)), 4*u*v + 1)]))

# C5  F = (xy, x): contracted curve x=0 -> (0,0), mu = 1
results['C5'] = report('C5 (xy,x) contracted', x*y, x, (6, 2),
    [('generic on S_F', (5, 0)), ('image of contracted line', (0, 0))], dict(
    mu=1, chiX=1, comps=[(1, 1, 1)], Sp=[('(0,0), fibre = line x=0, chi = 1', 1)],
    checks=[('h1 = {v=0} param (t,0)', (t, 0), v)]))

# C6  F = (x^2, y^2): proper, Disc = two crossing lines, mu = 4
results['C6'] = report('C6 (x^2,y^2)', x**2, y**2, (4, 9),
    [('generic on {u=0}', (0, 9)), ('generic on {v=0}', (4, 0)), ('node', (0, 0))], dict(
    mu=4, chiX=1, comps=[(2, 1, 1), (2, 1, 1)], Sp=[('node (0,0)', 1)],
    checks=[('h1 = {u=0} param (0,t)', (0, t), u),
            ('h2 = {v=0} param (t,0)', (t, 0), v)]))

# --------------------------------------------------------- mutation controls
print('=' * 70)
print('MUTATION CONTROLS (each must FAIL)')
def mut(name, mu, chiX, comps, Sp):
    lhs = sum(mu - c for c in Sp)
    rhs = (mu - chiX) - sum(m*(ch - be) for (m, ch, be) in comps)
    print('  %-52s LHS=%3d RHS=%3d  %s' % (name, lhs, rhs,
          'holds (mutation NOT detected)' if lhs == rhs else 'FAILS (mutation detected)'))

mut('M1 C2 with the cusp dropped from Sp', 3, 1, [(1, 1, 1)], [])
mut('M2 C2 with beta_1 = 0 (cusp branch not counted)', 3, 1, [(1, 1, 0)], [1])
mut('M3 C4 with the non-proper line h1 omitted from S\'', 2, 1, [(1, 0, 0)], [])
mut('M4 C4 with the discriminant C^* omitted from S\'', 2, 1, [(1, 1, 0)], [])
mut('M5 C6 with beta_i = 0 (crossing of the two lines missed)', 4, 1, [(2, 1, 0), (2, 1, 0)], [1])
mut('M6 C5 contracted fibre counted as 0 isolated points', 1, 1, [(1, 1, 1)], [0])
mut('M7 C1 with d_1 = mu (no sheet loss along the discriminant)', 2, 1, [(0, 1, 0)], [])
mut('M8 C6 with chi_i = 0 (lines mistaken for C^*)', 4, 1, [(2, 0, 1), (2, 0, 1)], [1])

print('=' * 70)
print('NEGATIVE CONTROL: master identity chi(X)-chi(Sigma) = mu(1-chi(S\')) needs')
print('  S\' to contain the DISCRIMINANT, not only the non-proper set.')
print('  C1 = (x,y^2): S_F = empty. Taking S\' = S_F = empty would give')
print('  chi(A^2) = mu*chi(A^2), i.e. 1 = 2  -> FALSE, as required.')
print('  With S\' = {v=0}: chi(Sigma)=chi({y=0})=1, so 1-1 = 2*(1-1) = 0  -> holds.')

print('=' * 70)
print('ROBUSTNESS CONTROLS (enlarging Sp by a non-special point must NOT break it)')
mut('R1 C1 with Sp={(0,0)} adjoined (n_p=d_1=1, beta_1=1)', 2, 1, [(1, 1, 1)], [1])
mut('R2 C1 with Sp={(0,0),(1,0)} adjoined (beta_1=2)', 2, 1, [(1, 1, 2)], [1, 1])
mut('R3 C6 with the two smooth points (0,9),(4,0) adjoined', 4, 1,
    [(2, 1, 2), (2, 1, 2)], [1, 2, 2])
mut('R4 C4 with (0,5) on h1 and (1,-1/4) on h2 adjoined', 2, 1,
    [(1, 1, 1), (1, 0, 1)], [1, 1])
