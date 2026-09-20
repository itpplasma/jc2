"""Embedded resolution and plumbing presentation for the Chau m'=1 nonproper set.

S_F: irreducible affine plane curve, image of xi -> (p(xi), q(xi)) with
deg p = r, deg q = s, gcd(r,s) = 1, 1 <= r < s, exactly `delta` ordinary
nodes and no other singularity, one place at infinity at O = [0:1:0].

D = closure(S_F) u L in P^2, L = line at infinity {t = 0}.
This module produces:
  * the embedded resolution D' of D (blow-ups at O + one blow-up per node),
  * per-component self-intersection, genus, multiplicities in pi^* L and
    pi^* Sbar, and the dual graph with all edges (double edges at nodes),
  * the intersection matrix A_Gamma,
  * the standard plumbing presentation of pi_1(M(Gamma)) = pi_1(d W),
  * the meridian dictionary (m = fibre of Sbar', lambda = fibre of L,
    fibre of every exceptional curve as a word in m, lambda),
  * two independent computations of H_1(M(Gamma)).

Conventions and references are stated in
  01-resolution-and-plumbing-presentation.md  (same directory).

Author: Claude (Opus 5) for the jc2 torsion lane, 2026-09-20.  Read-only
w.r.t. the rest of the repository.
"""
from __future__ import annotations

from sympy import Matrix, eye, zeros
from sympy.matrices.normalforms import smith_normal_form

# ---------------------------------------------------------------------------
# 1. Embedded resolution at O
# ---------------------------------------------------------------------------
#
# Chart at O = [0:1:0]: (u', t) = (u/v, t/v) = (P/Q, 1/Q).  The single place
# of Sbar at O is parametrised by
#       (u', t) = (eta^(s-r) * unit, eta^s)                       (a = s-r, b = s)
# so it has multiplicity a = s-r, one characteristic pair (a; b), gcd(a,b)=1,
# and (Sbar . L)_O = ord_eta(t) = s = deg Sbar.  L = {t = 0} is its tangent.
#
# Blow-up simulation.  State at the current centre:
#   axX  : name of the component that is the local axis {X = 0}  (or None)
#   axY  : name of the component that is the local axis {Y = 0}  (or None)
#   (alpha, beta) : (ord_eta X, ord_eta Y) of the strict transform of the
#                   branch of Sbar; its multiplicity at the centre is
#                   m = min(alpha, beta).
#   at_centre : the list of components through the centre.
# Blow-up (X,Y) = (X1, X1*Y1) is used when alpha < beta (E = {X1=0}, the
# strict transform of {Y=0} survives at the new centre, that of {X=0} does
# not); the transposed chart when alpha > beta.  alpha == beta forces
# alpha = beta = 1 (gcd is a subtraction invariant), the branch then meets E
# at a free point and the configuration is normal crossing: stop.


def resolve_at_O(r, s):
    """Return (curves, edges, steps) for the resolution of D at O only."""
    assert 1 <= r < s and _gcd(r, s) == 1
    a, b = s - r, s
    curves = {
        'L': dict(selfint=1, multL=1, multS=0, genus=0),
        'S': dict(selfint=s * s, multL=0, multS=1, genus=0),
    }
    edges = []                      # finalised edges, list of (u, v)
    axX, axY = None, 'L'
    alpha, beta = a, b
    at_centre = ['L', 'S']
    steps = []
    k = 0
    while True:
        k += 1
        m = min(alpha, beta)
        E = 'E%d' % k
        mult = {z: (m if z == 'S' else 1) for z in at_centre}
        cL = sum(curves[z]['multL'] * mult[z] for z in at_centre)
        cS = sum(curves[z]['multS'] * mult[z] for z in at_centre)
        curves[E] = dict(selfint=-1, multL=cL, multS=cS, genus=0)
        for z in at_centre:
            curves[z]['selfint'] -= mult[z] ** 2
        # every pair of components meeting at the centre is separated
        edges = [e for e in edges if not (e[0] in at_centre and e[1] in at_centre)]
        for z in at_centre:
            edges.append((E, z))
        steps.append(dict(k=k, E=E, orders=(alpha, beta), mult_branch=m,
                          centre=list(at_centre), multL=cL, multS=cS))
        if alpha == beta:
            assert alpha == 1, "alpha == beta > 1 contradicts gcd(s-r,s)=1"
            break                                   # NC reached: E and Sbar' only
        elif alpha < beta:
            axX, beta = E, beta - alpha
            at_centre = [E] + ([axY] if axY else []) + ['S']
        else:
            axY, alpha = E, alpha - beta
            at_centre = [E] + ([axX] if axX else []) + ['S']
    return curves, edges, steps


def _gcd(x, y):
    while y:
        x, y = y, x % y
    return x


# ---------------------------------------------------------------------------
# 2. Full dual graph: resolution at O + one blow-up at each of the delta nodes
# ---------------------------------------------------------------------------

def build_graph(r, s, delta):
    """Dual graph Gamma of the total transform D' of D = Sbar u L.

    Returns a dict with keys 'vertices' (ordered list of names), 'data'
    (name -> selfint/genus/multL/multS), 'edges' (multiset of unordered pairs;
    a node contributes TWO edges between its exceptional curve and Sbar'),
    'A' (intersection matrix), 'b1' (first Betti number of Gamma).
    """
    curves, edges, steps = resolve_at_O(r, s)
    edges = [tuple(e) for e in edges]
    for i in range(1, delta + 1):
        N = 'N%d' % i
        curves[N] = dict(selfint=-1, multL=0, multS=2, genus=0)
        curves['S']['selfint'] -= 4          # node has multiplicity 2 on Sbar
        edges.append((N, 'S'))               # double edge: the two branches
        edges.append((N, 'S'))
    order = ([k for k in curves if k.startswith('E')] +
             [k for k in curves if k.startswith('N')] + ['L', 'S'])
    order.sort(key=lambda z: (z[0] not in 'EN', z[0], int(z[1:]) if z[1:] else 0))
    idx = {v: i for i, v in enumerate(order)}
    n = len(order)
    A = zeros(n, n)
    for i, v in enumerate(order):
        A[i, i] = curves[v]['selfint']
    for (u, v) in edges:
        A[idx[u], idx[v]] += 1
        A[idx[v], idx[u]] += 1
    return dict(vertices=order, data=curves, edges=edges, A=A,
                b1=len(edges) - n + 1, steps=steps, r=r, s=s, delta=delta)


def checks(G):
    """Geometric cross-checks.  Returns dict of (name -> (ok, detail))."""
    V, d, A, idx = G['vertices'], G['data'], G['A'], {}
    idx = {v: i for i, v in enumerate(V)}
    n = len(V)
    out = {}
    # (a) pi^*L and pi^*Sbar are orthogonal to every exceptional curve, and
    #     (pi^*L)^2 = 1, (pi^*Sbar)^2 = s^2, (pi^*L . pi^*Sbar) = s.
    tL = Matrix([d[v]['multL'] for v in V])
    tS = Matrix([d[v]['multS'] for v in V])
    exc = [i for i, v in enumerate(V) if v[0] in 'EN']
    rowsL = [(A * tL)[i] for i in exc]
    rowsS = [(A * tS)[i] for i in exc]
    out['pullback_L_orthogonal_to_exceptional'] = (all(x == 0 for x in rowsL), rowsL)
    out['pullback_S_orthogonal_to_exceptional'] = (all(x == 0 for x in rowsS), rowsS)
    sq_L = (tL.T * A * tL)[0, 0]
    sq_S = (tS.T * A * tS)[0, 0]
    cross = (tL.T * A * tS)[0, 0]
    out['pullback_L_selfint_is_1'] = (sq_L == 1, sq_L)
    out['pullback_S_selfint_is_s^2'] = (sq_S == G['s'] ** 2, sq_S)
    out['pullback_L_dot_S_is_s'] = (cross == G['s'], cross)
    # (b) adjunction / genus formula on the strict transform of Sbar:
    #     0 = p_a(Sbar) - sum_O m_i(m_i-1)/2 - delta.
    s = G['s']
    pa = (s - 1) * (s - 2) // 2
    dO = sum(st['mult_branch'] * (st['mult_branch'] - 1) // 2 for st in G['steps'])
    out['delta_invariant_at_O'] = (dO == (s - G['r'] - 1) * (s - 1) // 2, dO)
    out['adjunction_genus_zero'] = (pa - dO - G['delta'] == 0,
                                    dict(p_a=pa, delta_O=dO, delta=G['delta'],
                                         forced_delta=pa - dO))
    # (c) adjunction on Sbar' in the blown-up surface: 2g-2 = C^2 + C.K,
    #     with K = -3 pi^*H + sum_j E_j^{tot}; equivalently the genus formula
    #     above.  Independent numeric form: Sbar'^2 = s^2 - sum m_i^2 - 4 delta.
    sq = s * s - sum(st['mult_branch'] ** 2 for st in G['steps']) - 4 * G['delta']
    out['strict_transform_selfint'] = (d['S']['selfint'] == sq, sq)
    # (d) rank deficiency: |V| = b_2(V) + 1 whenever S_F is non-empty, so
    #     A_Gamma is singular with a one-dimensional kernel.
    b2 = 1 + len([v for v in V if v[0] in 'EN'])
    out['rank_deficient'] = (A.rank() == n - 1 and n == b2 + 1,
                             dict(rank=A.rank(), n=n, b2=b2))
    out['b1_equals_delta'] = (G['b1'] == G['delta'], G['b1'])
    return out


# ---------------------------------------------------------------------------
# 3. Plumbing presentation of pi_1(M(Gamma)) = pi_1(d W)
# ---------------------------------------------------------------------------
#
# Convention (Neumann, "A calculus for plumbing applied to the topology of
# complex surface singularities and degenerating complex curves", Trans. AMS
# 268 (1981), sec. 2 and 5; Hirzebruch-Neumann-Koh, "Differentiable manifolds
# and quadratic forms" (1971), sec. 5; Mumford, Publ. IHES 9 (1961) for the
# negative-definite tree case; Eisenbud-Neumann (1985) for the cyclic pieces).
#
# M(Gamma) is glued from Seifert pieces M_v = (circle bundle over
# Sigma_v = D_v minus d_v open discs), d_v = valence of v.  Sigma_v has
# genus g_v = 0 here, so M_v = Sigma_v x S^1 and
#     pi_1(M_v) = < x_{v,e} (e at v), h_v | h_v central,
#                   prod_{e at v} x_{v,e} = h_v^{-e_v} >
# where h_v is the S^1 fibre (= the MERIDIAN of the curve D_v) and x_{v,e}
# the boundary loop of the chosen section, the section being the one supplied
# by the disc bundle of Euler number e_v = D_v^2.
# Plumbing at an edge e = {v,w} glues the boundary tori by fibre <-> section:
#     x_{v,e} = h_w,  h_v = x_{w,e}.
# Fix a spanning tree T of Gamma.  Edges of T give amalgamations (relations
# (C) below); the remaining b_1(Gamma) edges give HNN stable letters t_e with
#     t_e x_{v,e} t_e^{-1} = h_w,   t_e h_v t_e^{-1} = x_{w,e}.
#
# Words are lists of (generator, exponent) pairs; a conjugate is written
# explicitly, e.g. t e h_S e t e^{-1} = [('t_e',1),('h_S',1),('t_e',-1)].


def spanning_tree(G):
    V, edges = G['vertices'], G['edges']
    seen, tree, extra = {V[0]}, [], []
    pending = list(edges)
    changed = True
    while changed:
        changed = False
        rest = []
        for (u, v) in pending:
            if (u in seen) != (v in seen):
                seen.add(u); seen.add(v); tree.append((u, v)); changed = True
            else:
                rest.append((u, v))
        pending = rest
    extra = pending
    assert len(seen) == len(V), "Gamma is not connected"
    return tree, extra


def presentation(r, s, delta):
    """Standard plumbing presentation of pi_1(M(Gamma)).

    Returns dict with 'generators', 'relators' (each a word), 'meridians'
    (dictionary m / lambda / exceptional fibres as words), 'graph'.
    """
    G = build_graph(r, s, delta)
    V, d = G['vertices'], G['data']
    tree, extra = spanning_tree(G)
    # name the ends: edges are indexed, each edge e has two ends (e, v)
    eidx = list(enumerate(G['edges']))
    tset = _multiset_indices(G['edges'], tree)
    gens = ['h_%s' % v for v in V]
    gens += ['x_%d_%s' % (i, u) for i, (u, v) in eidx] + \
            ['x_%d_%s' % (i, v) for i, (u, v) in eidx]
    gens += ['t_%d' % i for i, _ in eidx if i not in tset]
    rel = []
    # (A) h_v central in pi_1(M_v): commutes with every boundary loop at v
    for i, (u, v) in eidx:
        rel.append(_comm('h_%s' % u, 'x_%d_%s' % (i, u)))
        rel.append(_comm('h_%s' % v, 'x_%d_%s' % (i, v)))
    # (B) fibre relation at each vertex: prod_e x_{v,e} = h_v^{-e_v}
    for v in V:
        w = []
        for i, (a, b) in eidx:
            if a == v:
                w.append(('x_%d_%s' % (i, a), 1))
            if b == v:
                w.append(('x_%d_%s' % (i, b), 1))
        w.append(('h_%s' % v, d[v]['selfint']))
        rel.append(w)
    # (C)/(D) edge relations
    for i, (u, v) in eidx:
        xu, xv, hu, hv = ('x_%d_%s' % (i, u), 'x_%d_%s' % (i, v),
                          'h_%s' % u, 'h_%s' % v)
        if i in tset:
            rel.append([(xu, 1), (hv, -1)])
            rel.append([(xv, 1), (hu, -1)])
        else:
            t = 't_%d' % i
            rel.append([(t, 1), (xu, 1), (t, -1), (hv, -1)])
            rel.append([(t, 1), (hu, 1), (t, -1), (xv, -1)])
    return dict(generators=gens, relators=rel, graph=G, tree=tree,
                extra_edges=[G['edges'][i] for i, _ in eidx if i not in tset],
                meridians=meridian_words(G))


def _comm(a, b):
    return [(a, 1), (b, 1), (a, -1), (b, -1)]


def _multiset_indices(edges, tree):
    """Indices of `edges` realising the chosen spanning tree (multi-edge safe)."""
    used, out = [], set()
    for te in tree:
        for i, e in enumerate(edges):
            if i in out:
                continue
            if set(e) == set(te):
                out.add(i); break
    return out


def meridian_words(G):
    """Meridian dictionary.

    m      = h_S      : meridian of S_F (fibre of the strict transform Sbar')
    lambda = h_L      : meridian of the line at infinity L
    h_{E_k}           : fibre of the k-th exceptional curve over O, as a word
                        in m and lambda.  Rule: at a blow-up with centre p,
                        the (-1)-vertex relation prod_e x_{E,e} = h_E gives
                        h_E = prod_{Z through p} (meridian of Z)^{mult_p(Z)},
                        the neighbours of E being exactly the strict
                        transforms of the branches through p, joined to E by
                        mult_p(Z) edges.  Abelianised this is
                        h_E = m^{multS(E)} lambda^{multL(E)} (asserted below).
    h_{N_i}           : fibre of the i-th node exceptional curve
                        = m_{i,1} m_{i,2}, the two branch meridians at the
                        node, with [m_{i,1}, m_{i,2}] = 1 forced by the
                        centrality relation at N_i.
    """
    word = {'L': [('h_L', 1)], 'S': [('h_S', 1)]}
    for st in G['steps']:
        w = []
        for z in st['centre']:
            mult = st['mult_branch'] if z == 'S' else 1
            w += word[z] * mult
        word[st['E']] = w
        ab = _abelianise_word(w)
        assert ab.get('h_S', 0) == G['data'][st['E']]['multS']
        assert ab.get('h_L', 0) == G['data'][st['E']]['multL']
    out = {'m': [('h_S', 1)], 'lambda': [('h_L', 1)]}
    for st in G['steps']:
        out[st['E']] = word[st['E']]
    tree, extra = spanning_tree(G)
    tset = _multiset_indices(G['edges'], tree)
    node_edge = {}
    for i, (u, v) in enumerate(G['edges']):
        if u.startswith('N') and i not in tset:
            node_edge[u] = i
    for i in range(1, G['delta'] + 1):
        N, j = 'N%d' % i, node_edge['N%d' % i]
        b1 = [('h_S', 1)]
        b2 = [('t_%d' % j, 1), ('h_S', 1), ('t_%d' % j, -1)]
        out[N] = b1 + b2
        out['branch_%s_1' % N] = b1
        out['branch_%s_2' % N] = b2
    return out


def _abelianise_word(w):
    d = {}
    for g, e in w:
        d[g] = d.get(g, 0) + e
    return {k: v for k, v in d.items() if v}


# ---------------------------------------------------------------------------
# 4. H_1, computed twice independently
# ---------------------------------------------------------------------------

def _invariants(M):
    """(free rank, sorted torsion invariant factors) of coker(M: rows->cols)."""
    if M.rows == 0:
        return M.cols, []
    S = smith_normal_form(Matrix(M))
    diag = [S[i, i] for i in range(min(S.rows, S.cols))]
    nz = [abs(x) for x in diag if x != 0]
    free = M.cols - len(nz)
    tors = sorted(x for x in nz if x != 1)
    return free, tors


def h1_from_presentation(pres):
    """H_1 by abelianising the plumbing presentation and taking Smith form."""
    gens = pres['generators']
    gi = {g: i for i, g in enumerate(gens)}
    rows = []
    for w in pres['relators']:
        ab = _abelianise_word(w)
        if not ab:
            continue
        row = [0] * len(gens)
        for g, e in ab.items():
            row[gi[g]] += e
        rows.append(row)
    return _invariants(Matrix(rows))


def h1_from_intersection_matrix(G):
    """H_1 = coker(A_Gamma) + Z^{b_1(Gamma)} (Neumann 1981, Mumford 1961)."""
    free, tors = _invariants(G['A'])
    return free + G['b1'], tors


def h1_report(r, s, delta):
    G = build_graph(r, s, delta)
    pres = presentation(r, s, delta)
    a = h1_from_presentation(pres)
    b = h1_from_intersection_matrix(G)
    return dict(presentation=a, intersection_matrix=b, agree=(a == b),
                graph=G, pres=pres)


def h1_empty_case():
    """S_F empty: D = L only, Gamma = one vertex with e = L^2 = 1.
    M(Gamma) = d(neighbourhood of a line in P^2) = S^3, so H_1 = 0."""
    A = Matrix([[1]])
    free, tors = _invariants(A)
    return (free + 0, tors)


def fmt_h1(h):
    free, tors = h
    parts = ([] if free == 0 else ['Z^%d' % free]) + ['Z/%d' % t for t in tors]
    return ' + '.join(parts) if parts else '0'


def forced_delta(r, s):
    """delta is NOT free: adjunction forces delta = (r-1)(s-1)/2.

    p_a(Sbar) = (s-1)(s-2)/2, geometric genus 0, delta-invariant at O is
    (s-r-1)(s-1)/2 (one characteristic pair (s-r; s)), so the number of
    ordinary nodes is (s-1)(s-2)/2 - (s-r-1)(s-1)/2 = (r-1)(s-1)/2.
    """
    return (r - 1) * (s - 1) // 2


def c5_rank_check(r, s, delta):
    """Degree-one instance of (C5) of the handover, section 4.

    (C5) predicts rank H_1(d W~) = 2c - chi(Sigma).  At mu = 1 the cover is
    trivial, c = 1 (S_F irreducible) and chi(S_F) = chi(A^1) - delta = 1 - delta
    (delta nodes each glue two points of the normalisation A^1 into one), so
    the prediction is rank = 2 - (1 - delta) = 1 + delta.
    """
    G = build_graph(r, s, delta)
    free, tors = h1_from_intersection_matrix(G)
    return dict(rank=free, predicted=1 + delta, torsion=tors,
                ok=(free == 1 + delta and tors == []))


def word_str(w):
    return ' '.join(g if e == 1 else '%s^%d' % (g, e) for g, e in w)


def _main():
    r, s, delta = 2, 3, 1
    R = h1_report(r, s, delta)
    G, P = R['graph'], R['pres']
    print('=== (r, s, delta) = (%d, %d, %d)   [forced delta = %d] ===' %
          (r, s, delta, forced_delta(r, s)))
    print('branch at O: (u\',t) = (eta^%d, eta^%d) + h.o.t.;  (Sbar.L)_O = %d'
          % (s - r, s, s))
    print('\nvertices (all genus 0):')
    print('  name  self^2  mult in pi*L  mult in pi*Sbar')
    for v in G['vertices']:
        d = G['data'][v]
        print('  %-4s %6d %13d %16d' % (v, d['selfint'], d['multL'], d['multS']))
    print('\nedges (double edge N_i = Sbar\' at each node):')
    print('  ' + ', '.join('%s-%s' % e for e in G['edges']))
    print('\nintersection matrix A_Gamma (order %s):' % G['vertices'])
    print(G['A'])
    print('\ngeometric checks:')
    for k, (ok, det) in checks(G).items():
        print('  %-42s %-4s %s' % (k, 'OK' if ok else 'FAIL', det))
    print('\nplumbing presentation: %d generators, %d relators'
          % (len(P['generators']), len(P['relators'])))
    print('  spanning tree      :', P['tree'])
    print('  HNN stable letters :', [g for g in P['generators'] if g.startswith('t_')])
    print('\nmeridian dictionary:')
    for k in ['m', 'lambda'] + ['E%d' % (i + 1) for i in range(len(G['steps']))] \
            + ['N%d' % (i + 1) for i in range(delta)]:
        print('  %-10s = %s' % (k, word_str(P['meridians'][k])))
    for i in range(1, delta + 1):
        print('  branch meridians at node %d: %s  and  %s   (they commute)' %
              (i, word_str(P['meridians']['branch_N%d_1' % i]),
               word_str(P['meridians']['branch_N%d_2' % i])))
    print('\nH_1(M(Gamma)) cross-check:')
    print('  from presentation (Smith form)  : %s' % fmt_h1(R['presentation']))
    print('  from coker(A_Gamma) + Z^b1(Gamma): %s' % fmt_h1(R['intersection_matrix']))
    print('  agree: %s   b_1(Gamma) = %d = delta' % (R['agree'], G['b1']))
    print('  (C5) at mu=1, rank 2c - chi(S_F) = 1 + delta: %s' % c5_rank_check(r, s, delta))
    print('  control, S_F empty (D = L, M = S^3): H_1 = %s' % fmt_h1(h1_empty_case()))
    print('\nsweep over the requested cases (r, s, delta):')
    for (rr, ss) in [(2, 3), (2, 5), (3, 4), (3, 5)]:
        for dd in sorted({1, 2, forced_delta(rr, ss)}):
            RR = h1_report(rr, ss, dd)
            adj = checks(RR['graph'])['adjunction_genus_zero'][0]
            print('  (%d,%d,%d) H_1 = %-8s agree=%s  adjunction=%s%s'
                  % (rr, ss, dd, fmt_h1(RR['presentation']), RR['agree'],
                     'OK' if adj else 'FAIL',
                     '' if adj else '  (delta must be %d)' % forced_delta(rr, ss)))


if __name__ == '__main__':
    _main()
