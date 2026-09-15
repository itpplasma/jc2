#!/usr/bin/env python3
"""T9 helper library for t9-mixed-three-location-20260915.md.

Sector c = 0, b != 0 of the corrected normalized GGV system (E as in
t9_route_b_sector_cas_lib.py).  A THREE-location profile has t contacts
(ord_alpha A = 2e) and u = 3 - t nonzero noncontact roots (simple-A: A = 0,
A' = -b/2, residue 1 of T; regular: A(beta) != 0), t in {1, 2}.

Normalized local stage L (the T9 cascade of 14 Sep omitted the two
normalization equations marked NEW):
  T = sum_contacts PP_alpha(-2b/(3q^2) + m/(yq) - 2q'/q)
      + sum_{simple-A} 1/(y - beta)              (proper, no polynomial part)
  m := q(0)  (NEW: m is not a free parameter),  q'(0) = 0  (NEW),
  origin: m != 0: T(0) = T'(0) = 0;
          m = 0, ord_0 q = k: [y^n]T = 0 (n < 2k-2),
          [y^(2k-2)]T = -k eta^2/(2b(4k-3)), eta = (q/y^k)(0);
  infinity: [y^(2h+s-1)]N_T = theta, theta^2 = d/3 (both leading roots).
Stage P: A = C/(4R) polynomial, R = 1 - 2yT, C = q^2 - 2mq + 4by.
Stage F: the full system E = 0 (profile_system of the T9 library).
Two normalizations are used: b = 1 (msolve systems, roots as variables)
and alpha_1 = 1 with b free (SymPy one-parameter family in s).
"""
import os
from itertools import combinations

import sympy as S
from sympy import Rational as Rat

import t9_route_b_sector_cas_lib as L9

y = L9.y
b_, th_, s_ = S.symbols('b th s')
HERE = os.path.dirname(os.path.abspath(__file__))
TRANSCRIPTS = os.path.join(HERE, 'controller-uniform', 'cas-pipeline',
                           't9-mixed-three')


# ------------------------------------------------------------- profiles

def profiles3(d, stratum):
    """Three-location profiles (t + u = 3, 1 <= t <= 2) of the T9
    enumeration, with the extra m = 0 budget (2.2) 2k-1 <= 2t+u+s of r5."""
    out = []
    for pr in L9.profiles(d, stratum):
        if pr['t'] + pr['u'] != 3 or pr['t'] not in (1, 2):
            continue
        pr = dict(pr)
        if stratum == 'm0':
            pr['B22'] = 2 * pr['k'] - 1 <= 2 * pr['t'] + pr['u'] + pr['s']
            pr['feasible'] = pr['feasible'] and pr['B22']
        out.append(pr)
    return out


def tag(pr):
    return L9.profile_tag(pr)


def profile_roots_q(pr):
    """q in the T9 root coordinates al1.., be1.. (b = 1)."""
    return L9.profile_roots(pr)[2]


# ---------------------------------------------- local T from the profile

def series_inverse(coeffs, order):
    """Coefficients c_0..c_{order-1} of 1/(sum coeffs[i] z^i), coeffs[0] != 0."""
    inv = [S.cancel(1 / coeffs[0])]
    for n in range(1, order):
        acc = sum(coeffs[i] * inv[n - i]
                  for i in range(1, min(n, len(coeffs) - 1) + 1))
        inv.append(S.cancel(-acc / coeffs[0]))
    return inv


def local_T(pr, roots, b=b_):
    """T = N_T/(H_D J_s) from the principal parts, m := q(0), for given root
    expressions (alphas then betas, in profile order).  The principal part
    at a contact alpha of multiplicity e is computed by series arithmetic:
    PP_alpha(-2b/(3q^2) + m/(yq) - 2q'/q) with q = z^e g(alpha + z).
    Returns (N_T, H_D*J_s, q, m, eta); N_T is a polynomial in y with
    coefficients rational in the roots and b."""
    d, k = pr['d'], pr['k']
    z = S.Symbol('z')
    alphas = roots[:pr['t']]
    betas = roots[pr['t']:]
    q = y**k
    H_D = S.Integer(1)
    J_s = S.Integer(1)
    for al, e in zip(alphas, pr['H']):
        q *= (y - al)**e
        H_D *= (y - al)**(2 * e)
    for be, (f, ty) in zip(betas, pr['J']):
        q *= (y - be)**f
        if ty == 's':
            J_s *= (y - be)
    q = S.expand(q)
    m = q.subs(y, 0)
    eta = S.expand(S.cancel(q / y**k)).subs(y, 0)
    Den = S.expand(H_D * J_s)
    N_T = S.Integer(0)
    for al, e in zip(alphas, pr['H']):
        g = S.cancel(q / (y - al)**e)
        gz = S.Poly(S.expand(g.subs(y, al + z)), z)
        g2 = S.Poly(S.expand(gz.as_expr()**2), z)
        g2co = [g2.coeff_monomial(z**i) for i in range(g2.degree() + 1)]
        inv2 = series_inverse(g2co, 2 * e)
        yg = S.Poly(S.expand((al + z) * gz.as_expr()), z)
        ygco = [yg.coeff_monomial(z**i) for i in range(yg.degree() + 1)]
        inv1 = series_inverse(ygco, e)
        pp = {}
        for n in range(2 * e):
            pp[2 * e - n] = pp.get(2 * e - n, 0) - Rat(2, 3) * b * inv2[n]
        for n in range(e):
            pp[e - n] = pp.get(e - n, 0) + m * inv1[n]
        pp[1] = pp.get(1, 0) - 2 * e
        for n, co in pp.items():
            N_T += co * S.cancel(Den / (y - al)**n)
    for be, (f, ty) in zip(betas, pr['J']):
        if ty == 's':
            N_T += S.cancel(Den / (y - be))
    N_T = S.expand(N_T)
    return N_T, Den, q, m, eta


def taylor_coeffs(N, Den, order):
    """First `order` Taylor coefficients at y = 0 of N/Den (Den(0) != 0),
    by the inversion recurrence with rational-function coefficients."""
    PN = S.Poly(N, y)
    PD = S.Poly(Den, y)
    d0 = PD.coeff_monomial(1)
    inv = [S.cancel(1 / d0)]
    for n in range(1, order):
        acc = sum(PD.coeff_monomial(y**i) * inv[n - i] for i in range(1, n + 1))
        inv.append(S.cancel(-acc / d0))
    out = []
    for n in range(order):
        out.append(S.cancel(sum(PN.coeff_monomial(y**i) * inv[n - i]
                                for i in range(n + 1))))
    return out


def origin_conditions(pr, N_T, Den, eta, b=b_):
    """Numerators of the origin conditions and (theta, its condition).
    Returns (conds, theta) with conds a list of expressions (rational in the
    roots and b) that must vanish; theta = [y^(2h+s-1)] N_T."""
    k = pr['k']
    order = 2 * k - 1 if k else 2
    tc = taylor_coeffs(N_T, Den, order)
    conds = []
    if pr['m'] == 'm0':
        for n in range(2 * k - 2):
            conds.append(tc[n])
        conds.append(tc[2 * k - 2] * 2 * b * (4 * k - 3) + k * eta**2)
    else:
        conds.append(tc[0])
        conds.append(tc[1])
    top = 2 * pr['h'] + pr['s'] - 1
    theta = S.Poly(N_T, y).coeff_monomial(y**top)
    return conds, theta


# --------------------------------------------- msolve systems (b = 1)

def system(pr, stage='L', normalized=True, with_theta=True):
    """Polynomial system of stage L or P for one profile, b = 1, roots as
    variables, N_T coefficients as unknowns (linear equations), theta as a
    variable with theta^2 = d/3.  normalized=True adds m := q(0) and
    q'(0) = 0 (the T9 cascade of 14 Sep had m free and no q'(0) = 0);
    normalized=False reproduces that relaxed system for comparison.
    with_theta=False drops theta^2 = d/3 (theta stays the free leading
    coefficient of N_T): stages L0 / P0 isolate the infinity condition.
    Saturation: roots distinct and nonzero (m != 0 follows at k = 0)."""
    d, k = pr['d'], pr['k']
    b = S.Integer(1)
    alphas = list(S.symbols('al1:%d' % (pr['t'] + 1)))
    betas = list(S.symbols('be1:%d' % (pr['u'] + 1)))
    roots = alphas + betas
    q = y**k
    H_D = S.Integer(1)
    J_s = S.Integer(1)
    Jsq = S.Integer(1)
    for al, e in zip(alphas, pr['H']):
        q *= (y - al)**e
        H_D *= (y - al)**(2 * e)
    for be, (f, ty) in zip(betas, pr['J']):
        q *= (y - be)**f
        Jsq *= (y - be)**(2 * f)
        if ty == 's':
            J_s *= (y - be)
    q = S.expand(q)
    if normalized:
        m = q.subs(y, 0)
    else:
        m = S.Integer(0) if k else S.Symbol('m')
    h, s = pr['h'], pr['s']
    nT = list(S.symbols('n0:%d' % (2 * h + s)))
    N_T = sum(n * y**i for i, n in enumerate(nT))
    qp = S.diff(q, y)
    N_Phi = S.expand(-2 * b * y + 3 * m * q - 6 * y * q * qp)
    Num = S.expand(3 * y**(2 * k + 1) * Jsq * N_T - J_s * N_Phi)
    polys = []
    for al, e in zip(alphas, pr['H']):
        for l in range(2 * e):
            polys.append(S.expand(S.diff(Num, y, l).subs(y, al)))
    Jsp = S.diff(J_s, y)
    for be, (f, ty) in zip(betas, pr['J']):
        if ty == 's':
            polys.append(S.expand((N_T - H_D * Jsp).subs(y, be)))
    if normalized and k == 0:
        polys.append(S.expand(qp.subs(y, 0)))
    PN = S.Poly(N_T, y)
    Den = S.expand(H_D * J_s)
    if k:
        # T = N_T/Den = O(y^(2k-2)); Den(0) != 0 so N_T = O(y^(2k-2))
        for i in range(2 * k - 2):
            polys.append(PN.coeff_monomial(y**i))
        eta = S.expand(S.cancel(q / y**k)).subs(y, 0)
        polys.append(S.expand(PN.coeff_monomial(y**(2 * k - 2)) * 2 * b
                              * (4 * k - 3) + k * eta**2 * Den.subs(y, 0)))
    else:
        polys.append(PN.coeff_monomial(1))
        polys.append(PN.coeff_monomial(y))
    polys.append(S.expand(nT[-1] - th_))
    if with_theta:
        polys.append(S.expand(3 * th_**2 - d))
    abar = []
    if stage == 'P':
        C = S.expand(q**2 - 2 * m * q + 4 * b * y)
        D_A = S.expand(Den - 2 * y * N_T)
        nbar = 2 * d - 2 * h - s
        abar = list(S.symbols('ab0:%d' % (nbar + 1)))
        Abar = sum(co * y**i for i, co in enumerate(abar))
        Pd = S.Poly(S.expand(4 * Abar * D_A - C), y)
        polys += [S.expand(Pd.coeff_monomial(y**i)) for i in range(2 * d + 1)]
    sats = [r1 - r2 for r1, r2 in combinations(roots, 2)] + list(roots)
    if not normalized and k == 0:
        sats.append(m)
    ws = list(S.symbols('w1:%d' % (len(sats) + 1)))
    for wi, s_ in zip(ws, sats):
        polys.append(S.expand(wi * s_ - 1))
    syms = roots + nT + abar + [th_] + ws
    if not normalized and k == 0:
        syms.append(m)
    return syms, [p for p in polys if p != 0]


def full_system(pr):
    """Stage F: the complete system E = 0 on the profile (T9 library)."""
    return L9.profile_system(pr)


# ------------------------------------ one-parameter family, alpha_1 = 1

def family(pr):
    """alpha_1 = 1, b free; q'(0) = 0 solved for the last root; the
    remaining location is the parameter s.  Returns a dict with the roots,
    q, m, eta, N_T, Den, Phat, What (T = -b Phat + What), the moment rows
    (phat_n, what_n) of the origin conditions, the residue row
    (phat_inf, what_inf), D2 (numerator of the first 2x2 minor), the
    solved b, the remaining condition numerators, and the exclusions."""
    t = pr['t']
    mults = list(pr['H']) + [f for f, ty in pr['J']]
    if t == 2:
        roots = [S.Integer(1), s_, None]
    else:
        roots = [S.Integer(1), s_, None]
    # q'(0)/q(0) = sum mult_i/(0 - root_i) = 0  <=>  sum mult_i/root_i = 0
    if pr['k'] == 0:
        acc = mults[0] / roots[0] + mults[1] / roots[1]
        roots[2] = S.cancel(-mults[2] / acc)
    else:
        roots[2] = S.Symbol('r3')
    N_T, Den, q, m, eta = local_T(pr, roots)
    conds, theta = origin_conditions(pr, N_T, Den, eta)
    Phat = S.expand(-S.diff(N_T, b_))
    What = S.expand(N_T.subs(b_, 0))
    assert S.expand(N_T + b_ * Phat - What) == 0, 'T not linear in b'
    rows = []
    for cnd in conds[:-1] if pr['k'] else conds:
        rows.append((S.cancel(-S.diff(cnd, b_)), S.cancel(cnd.subs(b_, 0))))
    top = 2 * pr['h'] + pr['s'] - 1
    rinf = (S.cancel(-S.Poly(Phat, y).coeff_monomial(y**top)),
            S.cancel(S.Poly(What, y).coeff_monomial(y**top)))
    minors = []
    for (p1, w1), (p2, w2) in combinations(rows, 2):
        minors.append(S.factor(S.cancel(p1 * w2 - p2 * w1)))
    bsol = S.cancel(rows[0][1] / rows[0][0])
    rest = []
    if pr['k']:
        rest.append(S.factor(S.numer(S.cancel(conds[-1].subs(b_, bsol)))))
    thsol = S.cancel(theta.subs(b_, bsol))
    rest.append(S.factor(S.numer(S.cancel(thsol**2 - Rat(pr['d'], 3)))))
    excl = [S.numer(S.cancel(r)) for r in roots[1:]]
    excl += [S.numer(S.cancel(r1 - r2)) for r1, r2 in combinations(roots, 2)]
    excl += [S.denom(S.cancel(r)) for r in roots[1:]]
    return {'roots': roots, 'q': q, 'm': m, 'eta': eta, 'N_T': N_T,
            'Den': Den, 'Phat': Phat, 'What': What, 'rows': rows,
            'rinf': rinf, 'minors': minors, 'b': bsol, 'theta': thsol,
            'rest': rest, 'excl': excl, 'conds': conds}


# ------------------------------------------ pole basis and sign structure

def strip_excl(poly, excl, var):
    """Remove every exclusion factor (root = 0, coincident roots, root at
    infinity) from a polynomial in var."""
    P = S.Poly(poly, var)
    for e in excl:
        pe = S.Poly(e, var)
        if pe.degree() < 1:
            continue
        while P.degree() >= pe.degree() and P.rem(pe).is_zero:
            P = P.quo(pe)
    return P


def pole_basis(pr, fam, sval, bval):
    """Decomposition of T = -b Phat + What at the numerical configuration
    s = sval into the pole basis: contact alpha_i: (alpha_i - y)^(-j),
    j = 1..2e_i; simple-A beta: (y - beta)^(-1).  Returns a list of columns
    {loc, j, l0, l1, linf, c, w, v} with (l0, l1, linf) the values of the
    functionals (value at 0, derivative at 0, residue at infinity) on the
    basis function, c and w its coefficients in Phat and What, and
    v = w - b c its coefficient in T.  Columns are sorted by l1/l0 (the
    order in which the 2 x N functional matrix is TP2 when all locations
    are real and the contacts positive)."""
    z = S.Symbol('z')
    roots = [S.nsimplify(r) if isinstance(r, (int, float)) else r
             for r in fam['roots']]
    rv = [S.N(r.subs(s_, sval), 30) for r in roots]
    N_T = fam['N_T'].subs(s_, sval)
    Den = fam['Den'].subs(s_, sval)
    cols = []
    for i, e in enumerate(pr['H']):
        al = rv[i]
        # Laurent coefficients of N_T/Den at alpha in powers of (al - y)^-j
        rest = S.Integer(1)
        for i2, e2 in enumerate(pr['H']):
            if i2 != i:
                rest *= (y - rv[i2])**(2 * e2)
        for i2, (f2, ty2) in enumerate(pr['J']):
            if ty2 == 's':
                rest *= (y - rv[pr['t'] + i2])
        restz = S.Poly(S.expand(rest.subs(y, al + z)), z)
        rco = [restz.coeff_monomial(z**n) for n in range(restz.degree() + 1)]
        inv = series_inverse([S.N(c, 30) for c in rco], 2 * e)
        NTz = S.Poly(S.expand(N_T.subs(y, al + z)), z)
        for j in range(1, 2 * e + 1):
            # coefficient of z^(-j): sum_n [z^n]N_T * inv[2e - j - n]
            co = sum(NTz.coeff_monomial(z**n) * inv[2 * e - j - n]
                     for n in range(2 * e - j + 1))
            co = S.expand(co)  # linear in b
            c = -co.coeff(b_, 1) * (-1)**j
            w = co.coeff(b_, 0) * (-1)**j
            cols.append({'loc': 'al%d' % (i + 1), 'j': j,
                         'l0': al**(-j), 'l1': j * al**(-j - 1),
                         'linf': -1 if j == 1 else 0,
                         'c': S.N(c, 20), 'w': S.N(w, 20)})
    for i, (f, ty) in enumerate(pr['J']):
        if ty == 's':
            be = rv[pr['t'] + i]
            cols.append({'loc': 'be%d' % (i + 1), 'j': 1, 'l0': -1 / be,
                         'l1': -1 / be**2, 'linf': 1, 'c': 0, 'w': 1})
    for col in cols:
        col['v'] = S.N(col['w'] - bval * col['c'], 20)
        col['ratio'] = S.N(col['l1'] / col['l0'], 20)
    cols.sort(key=lambda c: S.re(c['ratio']))
    return cols


def sign_changes(vals, tol=1e-12):
    signs = [1 if S.re(v) > tol else (-1 if S.re(v) < -tol else 0)
             for v in vals]
    signs = [s for s in signs if s != 0]
    return sum(1 for a, b in zip(signs, signs[1:]) if a != b)


# ------------------------------ msolve system of the alpha_1 = 1 family

def family_system(pr, fam, with_theta=True):
    """The normalized local stage in the alpha_1 = 1 normalization:
    variables s (and r3 at m = 0), b, th; equations num(l_n T) = 0 for the
    vanishing origin rows, the quadratic origin row at m = 0, th = l_inf T,
    3 th^2 = d; saturation of the exclusions (roots nonzero, distinct,
    finite) and b != 0.  An independent formulation of system(pr, 'L')."""
    d = pr['d']
    params = [s_] + ([S.Symbol('r3')] if pr['k'] else [])
    polys = []
    for cnd in fam['conds']:
        polys.append(S.numer(S.cancel(cnd)))
    theta = fam['rinf'][1] - b_ * fam['rinf'][0]
    polys.append(S.numer(S.cancel(th_ - theta)))
    if with_theta:
        polys.append(3 * th_**2 - d)
    sats = [S.numer(S.cancel(e)) for e in fam['excl']] + [b_]
    sats = [e for e in sats if e.free_symbols]
    ws = list(S.symbols('w1:%d' % (len(sats) + 1)))
    for wi, e in zip(ws, sats):
        polys.append(S.expand(wi * e - 1))
    syms = params + [b_, th_] + ws
    return syms, [S.expand(p) for p in polys if p != 0]
