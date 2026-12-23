# Graded Keller system in the second chart of Y_e (q = x).  Used by run_*.sage.
#
# Chart (a,b), Z = a^e b, W = a(Z-1), h = 1 + a^e (Z-1)^(e-1), dx^dy = h^(e-1) da^db.
# A = K[b, ab, ..., a^e b, a^(e+1) b - a] is graded by wt a = 1, wt b = -e:
#   A_m = (Z-1)^m K[Z] a^m (m > 0),  A_m = a^m Z^ceil(-m/e) K[Z] (m <= 0).
# Write P = sum_m a^m F_m(Z), Q = sum_n a^n G_n(Z).  Then
#   J_{a,b}(a^m F, a^n G) = a^(m+n+e-1) (m F G' - n F' G),
# and the Keller condition J_{a,b}(P,Q) = kappa h^(e-1) is, for every weight s,
#   (E_s)  sum_{m+n = s-e+1} (m F_m G_n' - n F_m' G_n) = kappa C(e-1, s/e) (Z-1)^((s/e)(e-1))
# (right side zero unless e | s and 0 <= s <= e(e-1)).
#
# A normal form fixes the top components F_M, G_N (M + N = (e-1)^2), the fibre degrees
# mP, mQ (a-degree; a^m Z^k has a-degree m + e k) and the b-degrees DP, DQ.  E_s is solved
# downwards in s: at weight s the new unknowns are F_(s-e+1-N) and G_(s-e+1-M), and they enter
# E_s linearly with constant coefficients.  Each step is solved by an extended echelon form over
# the coefficient field K; free unknowns become parameters, and the rows outside the rank
# become polynomial constraints in the earlier parameters.  The output is the list of
# constraints; the system has a solution over the algebraic closure of K iff they have a
# common zero.
from sage.all import (QQ, GF, PolynomialRing, matrix, vector, binomial, ceil, floor, Ideal)


def pbasis(e, m, mdeg, D, Zr):
    """Basis of the allowed weight-m components: a-degree <= mdeg, b-degree <= D."""
    Z = Zr.gen()
    kmax = min(D, floor((mdeg - m) / e))
    if m > 0:
        if kmax < m:
            return []
        return [(Z - 1)**m * Z**j for j in range(kmax - m + 1)]
    kmin = max(0, ceil(-m / e))
    return [Z**k for k in range(kmin, kmax + 1)]


def solve_normal_form(e, K, M, N, FM, GN, mP, mQ, DP, DQ, npool=4000, verbose=False,
                      fix_F0=False, eliminate=True, nsteps=None, cap=None):
    """FM, GN: polynomials in Z over QQ (top components).  Returns dict with constraints."""
    Zk = PolynomialRing(K, 'Z')
    R = PolynomialRing(K, npool, 't')
    RZ = PolynomialRing(R, 'Z')
    tg = R.gens()
    used = [0]

    def newp():
        i = used[0]
        used[0] += 1
        if i >= npool:
            raise RuntimeError('parameter pool exhausted')
        return tg[i]

    FM = Zk(FM)
    GN = Zk(GN)
    top = M * FM * GN.derivative() - N * FM.derivative() * GN
    rhs_top = (Zk.gen() - 1)**((e - 1)**2)
    kappa = top.leading_coefficient() / rhs_top.leading_coefficient() if top != 0 else K(0)
    if top != kappa * rhs_top:
        return {'status': 'top-not-proportional', 'kappa': kappa}
    F = {M: RZ(FM)}
    G = {N: RZ(GN)}
    mlow = -e * DP
    nlow = -e * DQ
    stop = M + N + e - 1
    smin = mlow + nlow + e - 1
    cons = []
    Zr = RZ.gen()
    if nsteps is not None:
        smin = max(smin, stop - nsteps)
    for s in range(stop - 1, smin - 1, -1):
        mn = s - e + 1
        m_new = mn - N
        n_new = mn - M
        # right side
        if s % e == 0 and 0 <= s // e <= e - 1:
            k = s // e
            S = RZ(kappa * binomial(e - 1, k)) * (Zr - 1)**(k * (e - 1))
        else:
            S = RZ(0)
        for m, Fm in F.items():
            n = mn - m
            if n in G and not (m == M and n == n_new) and not (m == m_new and n == N):
                S -= m * Fm * G[n].derivative() - n * Fm.derivative() * G[n]
        bx = pbasis(e, m_new, mP, DP, Zk) if m_new >= mlow else []
        by = pbasis(e, n_new, mQ, DQ, Zk) if n_new >= nlow else []
        if fix_F0 and m_new == 0:
            bx = []
        cols = []
        for f in bx:
            cols.append(m_new * f * GN.derivative() - N * f.derivative() * GN)
        for g in by:
            cols.append(M * FM * g.derivative() - n_new * FM.derivative() * g)
        dmax = max([S.degree()] + [c.degree() for c in cols] + [0])
        Svec = [S[i] for i in range(dmax + 1)]
        if cols and not eliminate:
            # no elimination: every coefficient is a fresh unknown, every equation a constraint
            x = [newp() for j in range(len(cols))]
            for i in range(dmax + 1):
                c = sum((x[j] * cols[j][i] for j in range(len(cols)) if cols[j][i] != 0), R(0)) - Svec[i]
                if c != 0:
                    cons.append(c)
            Fn = sum((x[i] * RZ(bx[i]) for i in range(len(bx))), RZ(0))
            Gn = sum((x[len(bx) + j] * RZ(by[j]) for j in range(len(by))), RZ(0))
        elif cols:
            L = matrix(K, dmax + 1, len(cols), lambda i, j: cols[j][i])
            E = L.extended_echelon_form()
            nc = len(cols)
            Rr = E[:, :nc]
            T = E[:, nc:]
            rank = Rr.rank()
            TS = [sum(R(T[i, j]) * Svec[j] for j in range(dmax + 1) if T[i, j] != 0)
                  for i in range(dmax + 1)]
            piv = Rr.pivots()
            x = [None] * nc
            for j in range(nc):
                if j not in piv:
                    x[j] = newp()
            for i, pj in enumerate(piv):
                x[pj] = TS[i] - sum(R(Rr[i, j]) * x[j] for j in range(nc) if j not in piv and Rr[i, j] != 0)
                if cap is not None and len(x[pj].monomials()) > cap:
                    # keep expressions small: name the eliminated coefficient, record its equation
                    tnew = newp()
                    cons.append(tnew - x[pj])
                    x[pj] = tnew
            for i in range(rank, dmax + 1):
                if TS[i] != 0:
                    cons.append(TS[i])
            Fn = sum((x[i] * RZ(bx[i]) for i in range(len(bx))), RZ(0))
            Gn = sum((x[len(bx) + j] * RZ(by[j]) for j in range(len(by))), RZ(0))
        else:
            for c in Svec:
                if c != 0:
                    cons.append(c)
            Fn = RZ(0)
            Gn = RZ(0)
        if m_new >= mlow:
            F[m_new] = Fn
        if n_new >= nlow:
            G[n_new] = Gn
        if verbose:
            print('  s=%d m_new=%d n_new=%d unknowns=%d params=%d constraints=%d' %
                  (s, m_new, n_new, len(bx) + len(by), used[0], len(cons)))
    return {'status': 'ok', 'kappa': kappa, 'cons': cons, 'nparams': used[0], 'R': R,
            'F': F, 'G': G}


def decide(res, K, algorithm=None):
    """Return (is_unit_ideal, dim, groebner basis) for the constraints in the used params."""
    n = res['nparams']
    cons = [c for c in res['cons'] if c != 0]
    if not cons:
        return False, None, []
    if any(c.is_constant() for c in cons):
        return True, -1, [1]
    vs = sorted(set(v for c in cons for v in c.variables()), key=str)
    S = PolynomialRing(K, [str(v) for v in vs] + ['dummy_'], order='degrevlex')
    I = Ideal([S(str(c)) for c in cons])
    gb = I.groebner_basis() if algorithm is None else I.groebner_basis(algorithm)
    if list(gb) == [1]:
        return True, -1, gb
    try:
        d = I.dimension()
    except AttributeError:
        d = 0
    return False, d, gb


def assemble(e, res, point, Rab):
    """Build P, Q in K[a,b] from F, G and a substitution point for the params."""
    a, b = Rab.gens()
    R = res['R']
    sub = dict(point)
    P = Rab(0)
    Q = Rab(0)
    Zab = a**e * b
    for m, Fm in res['F'].items():
        for i, c in enumerate(Fm.list()):
            if c != 0:
                cv = Rab.base_ring()(c.subs(sub)) if c.parent() is R else Rab.base_ring()(c)
                if cv != 0:
                    mon_a = m + e * i
                    assert mon_a >= 0
                    P += cv * a**mon_a * b**i
    for n, Gn in res['G'].items():
        for i, c in enumerate(Gn.list()):
            if c != 0:
                cv = Rab.base_ring()(c.subs(sub)) if c.parent() is R else Rab.base_ring()(c)
                if cv != 0:
                    mon_a = n + e * i
                    assert mon_a >= 0
                    Q += cv * a**mon_a * b**i
    return P, Q


def decide_msolve(res, p, path='/tmp/wsys_ms', threads=4, timeout=600):
    """Unit-ideal test of the constraints with msolve (F4) over GF(p), p > 0.
    Returns True (unit ideal), False (not unit), or None (timeout)."""
    import subprocess
    cons = [c for c in res['cons'] if c != 0]
    if not cons:
        return False
    if any(c.is_constant() for c in cons):
        return True
    vs = sorted(set(str(v) for c in cons for v in c.variables()), key=lambda s: int(s[1:]))
    with open(path + '.ms', 'w') as f:
        f.write(','.join(vs) + '\n' + str(p) + '\n')
        f.write(',\n'.join(str(c).replace(' ', '') for c in cons) + '\n')
    try:
        subprocess.run(['msolve', '-g', '1', '-t', str(threads), '-f', path + '.ms', '-o', path + '.out'],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=timeout, check=True)
    except subprocess.TimeoutExpired:
        return None
    out = open(path + '.out').read()
    body = out[out.index('[', out.index('#---', out.index('#---') + 4)):]
    return body.strip().startswith('[1]')
