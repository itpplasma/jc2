#!/usr/bin/env python3
"""Joint-resolution ledger: roles, pullback divisors A = phi^*(oo),
B_Q = psi^*(oo), canonical class, ramification divisor, and the identities
(a)-(d) of the CI-04b target, computed from a resolved Surface (blowup_engine).
Returns a list of (name, bool) checks plus a data table.  Evidence only.
"""
import sympy as sp
from blowup_engine import Surface, X, Y


def role_of(d):
    P_nonconst, Q_nonconst = d['degP'] > 0, d['degQ'] > 0
    P_inf, Q_inf = d['ordP'] < 0, d['ordQ'] < 0
    if P_nonconst and Q_inf:
        return 'Ps'
    if Q_nonconst and P_inf:
        return 'Qs'
    if P_nonconst and Q_nonconst:
        return 'Dd'
    if P_nonconst or Q_nonconst:
        return 'BAD(horizontal/vertical line in D)'
    if P_inf and Q_inf:
        return 'C'
    if Q_inf:
        return 'VP'
    if P_inf:
        return 'VQ'
    return 'VF'


def intersection_matrix(S, comps):
    n = len(comps)
    idx = {c: i for i, c in enumerate(comps)}
    M = sp.zeros(n, n)
    for c in comps:
        M[idx[c], idx[c]] = S.selfint[c]
        for b in S.nbrs[c]:
            M[idx[c], idx[b]] = 1
    return M, idx


def signature(M):
    ev = M.eigenvals()
    pos = sum(m for e, m in ev.items() if e > 0)
    neg = sum(m for e, m in ev.items() if e < 0)
    return pos, neg


def ledger(S, P, Q, mu, label, check, expect_tree=True):
    comps = sorted(S.selfint, key=lambda c: (c != 'L', len(c), c))
    data = {c: S.component_data(c, P, Q) for c in comps}
    M, idx = intersection_matrix(S, comps)
    r = len(comps)
    print('  components (%d):' % r)
    for c in comps:
        d = data[c]
        d['role'] = role_of(d)
        d['m'] = max(0, -d['ordP'])
        d['n'] = max(0, -d['ordQ'])
        print('    %-4s E^2=%3d nbrs=%-18s ordP=%3d ordQ=%3d degP=%d degQ=%d lam=%3d role=%s'
              % (c, S.selfint[c], ','.join(sorted(S.nbrs[c])), d['ordP'], d['ordQ'],
                 d['degP'], d['degQ'], d['lambda'], d['role']))
    # tree / unimodularity / signature
    nedges = sum(len(S.nbrs[c]) for c in comps) // 2
    det = M.det()
    pos, neg = signature(M)
    check('%s: boundary is a tree (edges = r-1)' % label, nedges == r - 1)
    check('%s: intersection form unimodular (det=%s)' % (label, det), det in (1, -1))
    check('%s: signature (1, r-1) = (%d,%d)' % (label, pos, neg), (pos, neg) == (1, r - 1))
    # lambda from the tree vs from the Jacobian of the charts
    rhs = sp.Matrix([-2 - S.selfint[c] for c in comps])
    lam_tree = None
    if det in (1, -1):
        kco = M.LUsolve(rhs)
        lam_tree = {c: kco[idx[c]] + 1 for c in comps}
        check('%s: lambda_E from tree (K.E=-2-E^2) equals ord_E(dx^dy)+1 from charts' % label,
              all(lam_tree[c] == data[c]['lambda'] for c in comps))
    vec = lambda key: sp.Matrix([data[c][key] for c in comps])
    A = vec('m')
    B = vec('n')
    K = sp.Matrix([data[c]['lambda'] - 1 for c in comps])
    AE, BE, KE = M * A, M * B, M * K
    check('%s: A.E = deg(phi|_E) for every E (A = phi^*(oo))' % label,
          all(AE[idx[c]] == data[c]['degP'] for c in comps))
    check('%s: B_Q.E = deg(psi|_E) for every E' % label,
          all(BE[idx[c]] == data[c]['degQ'] for c in comps))
    A2, B2, AB = (A.T * M * A)[0], (B.T * M * B)[0], (A.T * M * B)[0]
    check('%s: A^2 = 0, B_Q^2 = 0' % label, A2 == 0 and B2 == 0)
    check('%s: A.B_Q = mu = %d (got %s)' % (label, mu, AB), AB == mu)
    K2 = (K.T * M * K)[0]
    check('%s: K^2 = 10 - r (K^2=%s, r=%d)' % (label, K2, r), K2 == 10 - r)
    KA, KB = (K.T * M * A)[0], (K.T * M * B)[0]
    check('%s: K.A = 2g-2 even, g>=0 (K.A=%s)' % (label, KA), KA % 2 == 0 and KA >= -2)
    check('%s: K.B_Q = 2g\'-2 even, g\'>=0 (K.B=%s)' % (label, KB), KB % 2 == 0 and KB >= -2)
    R = K + 2 * A + 2 * B
    check('%s: R = K + 2A + 2B_Q effective' % label, all(x >= 0 for x in R))
    ok = True
    for c in comps:
        d, rc = data[c], R[idx[c]]
        if d['role'] == 'Ps':
            ok &= rc == d['n'] - 1
        elif d['role'] == 'Qs':
            ok &= rc == d['m'] - 1
        elif d['role'] == 'Dd':
            ok &= rc == d['lambda'] - 1 and d['lambda'] >= 1
    check('%s: R_E = multiplicity - 1 on Ps (n_i-1), Qs (n\'_k-1), Dd (e_j-1)' % label, ok)
    # Theorem E / Theorem S structure
    Ps = [c for c in comps if data[c]['role'] == 'Ps']
    Qs = [c for c in comps if data[c]['role'] == 'Qs']
    Dd = [c for c in comps if data[c]['role'] == 'Dd']
    Cc = [c for c in comps if data[c]['role'] == 'C']
    bad = [c for c in comps if data[c]['role'].startswith('BAD')]
    check('%s: no boundary component maps onto a horizontal/vertical line of the target' % label,
          not bad)
    check('%s: P-pole components are sections of phi (deg 1)' % label,
          all(data[c]['degP'] == 1 for c in Ps))
    check('%s: Q-pole components are sections of psi (deg 1)' % label,
          all(data[c]['degQ'] == 1 for c in Qs))
    check('%s: sum n_i = mu over P-pole sections (b_p=%d)' % (label, len(Ps)),
          sum(data[c]['n'] for c in Ps) == mu)
    check('%s: sum n\'_k = mu over Q-pole sections (b_q=%d)' % (label, len(Qs)),
          sum(data[c]['m'] for c in Qs) == mu)
    check('%s: P-sections pairwise disjoint; Q-sections pairwise disjoint' % label,
          all(b not in Ps for a in Ps for b in S.nbrs[a]) and
          all(b not in Qs for a in Qs for b in S.nbrs[a]))
    okatt = True
    for c in Ps:
        lam = [b for b in S.nbrs[c] if data[b]['m'] > 0 or data[b]['role'] == 'Qs']
        okatt &= len(lam) == 1 and data[lam[0]]['m'] == 1 and data[lam[0]]['role'] in ('C', 'Qs')
        okatt &= all(data[b]['role'] in ('VP',) for b in S.nbrs[c] if b not in lam)
    for c in Qs:
        lam = [b for b in S.nbrs[c] if data[b]['n'] > 0 or data[b]['role'] == 'Ps']
        okatt &= len(lam) == 1 and data[lam[0]]['n'] == 1 and data[lam[0]]['role'] in ('C', 'Ps')
        okatt &= all(data[b]['role'] in ('VQ',) for b in S.nbrs[c] if b not in lam)
    check('%s: each section meets the other polar tree once, at a reduced C or crossing section; other nbrs private' % label, okatt)
    okd = True
    for c in Dd:
        cn = [b for b in S.nbrs[c] if data[b]['role'] == 'C']
        okd &= len(cn) == 1 and data[cn[0]]['m'] == data[c]['degP'] and data[cn[0]]['n'] == data[c]['degQ']
        okd &= all(data[b]['role'] == 'VF' for b in S.nbrs[c] if b not in cn)
    check('%s: each D-type dicritical meets one corner component E_c with d_j=m_Ec, d\'_j=n_Ec' % label, okd)
    # resonance (A.2): lambda_E >= alpha_E + beta_E
    res = all(data[c]['lambda'] >= data[c]['shiftP'] + data[c]['shiftQ'] for c in comps)
    check('%s: resonance lambda_E >= alpha_E + beta_E on every component' % label, res)
    return data, M, idx, dict(Ps=Ps, Qs=Qs, Dd=Dd, C=Cc, r=r, K2=K2, KA=KA, KB=KB, R=R)
