#!/usr/bin/env python3
"""Handover section 5.3, steps (iii) and (iv): homology of the mu-fold covers
of dW = M(Gamma) for the Chau m'=1 nonproper set with delta nodes.

Input: the embedded resolution and the plumbing presentation of
`plumbing_presentation.py` (note 01 in this directory).

1. Tietze-reduces the plumbing presentation of pi_1(dW) to the generators
       lam = h_L      (meridian of the line at infinity L),
       v   = h_E1     (meridian of the first exceptional curve over O),
       t_1 .. t_delta (the HNN stable letters of the delta node double edges),
   with the meridian m = h_S of S_F recovered as an explicit word in lam, v.
   The O-part collapses to the (r,s) torus-knot relation lam^r = v^s, which is
   the expected link at infinity; this is asserted, not assumed.
2. Enumerates rho: pi_1(dW) -> S_mu up to simultaneous conjugation, subject to
   (C1) transitivity and the Keller-necessary cycle type of rho(m).
3. Computes H_1 of the induced mu-fold cover of dW by abelianised
   Reidemeister-Schreier (Fox calculus) and Smith normal form.
4. Tests (C5): torsion(H_1) = 0 and rank = 2c - chi(Sigma).

Conventions: permutations are 0-indexed tuples acting on the RIGHT, i^p = p[i],
and a word g_1 g_2 ... g_k is evaluated left to right.  Words are lists of
(generator name, +-1).
"""
import itertools
import os
import random
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plumbing_presentation as PP                                  # noqa: E402

CASES = [(2, 3), (3, 4), (2, 5), (3, 5)]

# ---------------------------------------------------------------------------
# 0. free-group words
# ---------------------------------------------------------------------------

def expand(w):
    out = []
    for g, e in w:
        st = 1 if e > 0 else -1
        out.extend([(g, st)] * abs(e))
    return out


def freduce(w):
    out = []
    for g, e in w:
        if out and out[-1][0] == g and out[-1][1] == -e:
            out.pop()
        else:
            out.append((g, e))
    return out


def cycred(w):
    w = freduce(w)
    while len(w) >= 2 and w[0][0] == w[-1][0] and w[0][1] == -w[-1][1]:
        w = freduce(w[1:-1])
    return w


def winv(w):
    return [(g, -e) for g, e in reversed(w)]


def wsubst(w, g, val):
    out = []
    for h, e in w:
        if h == g:
            out.extend(val if e == 1 else winv(val))
        else:
            out.append((h, e))
    return freduce(out)


def wstr(w):
    return ' '.join(g if e == 1 else g + '^-1' for g, e in w) or '1'


def _dedupe_relators(rels):
    seen, out = set(), []
    for r in rels:
        keys = set()
        for k in range(len(r)):
            rot = tuple(r[k:] + r[:k])
            keys.add(rot)
            keys.add(tuple(winv(list(rot))))
        if keys & seen:
            continue
        seen |= keys
        out.append(r)
    return out


def tietze(gens, rels, protected):
    """Eliminate every non-protected generator occurring exactly once in some
    relator.  Returns (generators, relators, ordered substitution list)."""
    gens, subs = list(gens), []
    rels = [cycred(expand(r)) for r in rels]
    changed = True
    while changed:
        changed = False
        for i in sorted(range(len(rels)), key=lambda j: len(rels[j])):
            R = rels[i]
            cnt = defaultdict(int)
            for g, _ in R:
                cnt[g] += 1
            cand = [g for g in cnt if cnt[g] == 1 and g not in protected]
            if not cand:
                continue
            g = min(cand, key=lambda z: (not z.startswith('x_'),
                                         not z.startswith('h_N'), z))
            k = [j for j, (h, _) in enumerate(R) if h == g][0]
            Rr = R[k:] + R[:k]
            val = freduce(winv(Rr[1:]) if Rr[0][1] == 1 else Rr[1:])
            rels = [cycred(wsubst(S, g, val)) for j, S in enumerate(rels) if j != i]
            rels = [x for x in rels if x]
            gens.remove(g)
            subs.append((g, val))
            changed = True
            break
    return gens, _dedupe_relators(rels), subs


def resubstitute(word, subs):
    """Undo a chain of Tietze eliminations, in elimination order."""
    for g, val in subs:
        word = wsubst(word, g, val)
    return freduce(word)


# ---------------------------------------------------------------------------
# 1. reduced presentation of pi_1(dW)
# ---------------------------------------------------------------------------

def reduced_presentation(r, s, delta):
    """pi_1(dW) on (lam = h_L, v = h_E1, t_1..t_delta), m = h_S as a word."""
    pres = PP.presentation(r, s, delta)
    G = pres['graph']
    tg = [g for g in pres['generators'] if g.startswith('t_')]
    prot = ['h_L', 'h_E1'] + tg
    gens, rels, subs = tietze(pres['generators'], pres['relators'], prot)
    m = resubstitute([('h_S', 1)], subs)
    assert set(gens) <= set(prot), gens
    assert set(g for g, _ in m) <= {'h_L', 'h_E1'}, m
    tors = [('h_L', 1)] * r + [('h_E1', -1)] * s
    keys = set()
    for R in rels:
        for k in range(len(R)):
            rot = R[k:] + R[:k]
            keys.add(tuple(rot))
            keys.add(tuple(winv(rot)))
    assert tuple(tors) in keys, 'torus-knot relation lam^r = v^s not found'
    order = ['h_L', 'h_E1'] + tg
    gens = [g for g in order if g in gens]
    return dict(gens=gens, rels=rels, m=m, tgens=tg,
                z=[('h_L', 1)] * r, e_S=G['data']['S']['selfint'], graph=G,
                r=r, s=s, delta=delta, full=pres, subs=subs)


def node_commutator(P, t):
    """[t^-1 m t, m]: the two branch meridians at the node commute."""
    a = [(t, -1)] + P['m'] + [(t, 1)]
    return cycred(a + P['m'] + winv(a) + winv(P['m']))


def _same_relator(R, W):
    for k in range(len(W)):
        rot = W[k:] + W[:k]
        if R == rot or R == winv(rot):
            return True
    return False


def split_relators(P):
    """base: relators in lam, v only.  single[t]: the node relator at t,
    matched against [t^-1 m t, m].  joint: the remaining relators (the fibre
    relation at the vertex S, which couples all nodes)."""
    tg = set(P['tgens'])
    base, single, joint = [], defaultdict(list), []
    for R in P['rels']:
        used = set(g for g, _ in R) & tg
        if not used:
            base.append(R)
            continue
        t = sorted(used)[0]
        if len(used) == 1 and _same_relator(R, node_commutator(P, t)):
            single[t].append(R)
        else:
            joint.append(R)
    for t in P['tgens']:
        assert len(single[t]) == 1, 'node relator missing for %s' % t
    return base, single, joint


# ---------------------------------------------------------------------------
# 2. permutations
# ---------------------------------------------------------------------------

def pid(mu):
    return tuple(range(mu))


def pmul(p, q):
    return tuple(q[p[i]] for i in range(len(p)))


def pinv(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)


def ppow(p, e):
    if e < 0:
        p, e = pinv(p), -e
    r = pid(len(p))
    for _ in range(e):
        r = pmul(r, p)
    return r


def cycle_type(p):
    seen, ct = [False] * len(p), []
    for i in range(len(p)):
        if not seen[i]:
            l, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            ct.append(l)
    return tuple(sorted(ct, reverse=True))


def ct_str(ct):
    c = defaultdict(int)
    for l in ct:
        c[l] += 1
    return '(' + ','.join('%d^%d' % (l, c[l]) if c[l] > 1 else '%d' % l
                          for l in sorted(c)) + ')'


def missing_multiset(ct):
    c = defaultdict(int)
    for l in ct:
        if l > 1:
            c[l] += 1
    return sorted((e, f) for e, f in c.items())


def fixed(p):
    return [i for i, j in enumerate(p) if i == j]


def wperm(word, env):
    mu = len(next(iter(env.values())))
    r = pid(mu)
    for g, e in word:
        r = pmul(r, env[g] if e == 1 else pinv(env[g]))
    return r


def transitive(perms, mu):
    seen, st = {0}, [0]
    while st:
        i = st.pop()
        for p in perms:
            for q in (p, pinv(p)):
                j = q[i]
                if j not in seen:
                    seen.add(j)
                    st.append(j)
    return len(seen) == mu


def orbits(perms, points):
    pts = list(points)
    idx = {p: k for k, p in enumerate(pts)}
    par = list(range(len(pts)))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a

    for p in perms:
        for x in pts:
            y = p[x]
            assert y in idx, 'generator does not preserve the retained sheets'
            a, b = find(idx[x]), find(idx[y])
            if a != b:
                par[a] = b
    return len({find(k) for k in range(len(pts))})


def sym(mu):
    return [tuple(p) for p in itertools.permutations(range(mu))]


def class_reps(S):
    reps = {}
    for p in S:
        reps.setdefault(cycle_type(p), p)
    return reps


def centralizer(S, p):
    return [g for g in S if pmul(g, p) == pmul(p, g)]


def is_abelian(perms):
    return all(pmul(a, b) == pmul(b, a) for a in perms for b in perms)


# ---------------------------------------------------------------------------
# 3. enumeration of rho: pi_1(dW) -> S_mu up to simultaneous conjugation
# ---------------------------------------------------------------------------

def t_blocks(P, R):
    """Split a relator into constants and one contiguous block per t_i:
    R = c_0 b_1 c_1 b_2 ... b_k c_k."""
    tg = [g for g in P['tgens'] if any(x == g for x, _ in R)]
    span = {}
    for g in tg:
        pos = [i for i, (x, _) in enumerate(R) if x == g]
        span[g] = (min(pos), max(pos))
    order = sorted(tg, key=lambda g: span[g][0])
    for a, b in zip(order, order[1:]):
        assert span[a][1] < span[b][0], 'the t-blocks of a relator overlap'
    consts, blocks, cur = [], [], 0
    for g in order:
        lo, hi = span[g]
        consts.append(R[cur:lo])
        blocks.append((g, R[lo:hi + 1]))
        cur = hi + 1
    consts.append(R[cur:])
    return consts, blocks


def enumerate_rho(P, mu, cap_search=2 * 10 ** 5, per_class=30,
                  sample_tries=10000, valid_cap=1000, seed=20260920,
                  verify=True):
    """All rho: pi_1(dW) -> S_mu with (C1) and a Keller-admissible cycle type
    of rho(m), up to simultaneous conjugation.

    For each class of (rho(lam), rho(v)) the delta-tuples (rho(t_i)) are
    enumerated exhaustively when |valid|^(delta-1) <= cap_search, and
    otherwise sampled with a fixed seed (rec['exhaustive'] = False).  The
    last coordinate is always solved exactly by a table lookup, so a sampled
    class still returns honest solutions of the full relator set, just not
    all of them.
    """
    rng = random.Random(seed)
    r, delta = P['r'], P['delta']
    S = sym(mu)
    base, single, joint = split_relators(P)
    assert len(joint) == 1, 'expected exactly one relator coupling the nodes'
    Jconsts, Jblocks = t_blocks(P, joint[0])
    assert len(Jblocks) == delta
    out = []
    diag = dict(pairs=0, adm=0, classes=[], exhaustive=True)
    for ct, Lam in sorted(class_reps(S).items()):
        Z = ppow(Lam, r)
        Vs = [V for V in S if ppow(V, P['s']) == Z]
        if not Vs:
            continue
        C = centralizer(S, Lam)
        rem = set(Vs)
        while rem:
            V0 = next(iter(rem))
            rem -= {pmul(pmul(pinv(g), V0), g) for g in C}
            env0 = {'h_L': Lam, 'h_E1': V0}
            if any(wperm(R, env0) != pid(mu) for R in base):
                continue
            diag['pairs'] += 1
            M = wperm(P['m'], env0)
            ctM = cycle_type(M)
            if not fixed(M) or max(ctM) < 2:
                continue
            diag['adm'] += 1
            K = [g for g in C if pmul(pinv(g), pmul(V0, g)) == V0]
            valid = [T for T in S
                     if pmul(M, pmul(pmul(pinv(T), M), T))
                     == pmul(pmul(pmul(pinv(T), M), T), M)]
            if verify:
                vs = set(valid)
                t0 = P['tgens'][0]
                for T in valid[:20] + [x for x in S if x not in vs][:20]:
                    env = dict(env0)
                    env[t0] = T
                    assert (all(wperm(R, env) == pid(mu) for R in single[t0])
                            == (T in vs)), 'node relator != [t^-1 m t, m]'
            nvalid0 = len(valid)
            truncated = len(valid) > valid_cap
            if truncated:
                valid = sorted(rng.sample(valid, valid_cap))
                diag['exhaustive'] = False
            Dc = []
            for i, (g, blk) in enumerate(Jblocks):
                pre = wperm(Jconsts[i], env0)
                d = {}
                for T in valid:
                    env = dict(env0)
                    env[g] = T
                    d[T] = pmul(pre, wperm(blk, env))
                Dc.append(d)
            tail = pinv(wperm(Jconsts[delta], env0))
            last = defaultdict(list)
            for T in valid:
                last[Dc[delta - 1][T]].append(T)

            def close(pre):
                acc = pid(mu)
                for i, T in enumerate(pre):
                    acc = pmul(acc, Dc[i][T])
                return last.get(pmul(pinv(acc), tail), ())

            nsearch = len(valid) ** max(delta - 1, 0)
            exhaustive = (nsearch <= cap_search) and not truncated
            if exhaustive:
                src = itertools.product(valid, repeat=delta - 1)
            else:
                diag['exhaustive'] = False
                src = (tuple(rng.choice(valid) for _ in range(delta - 1))
                       for _ in range(sample_tries))
            seen, found, raw = set(), 0, 0
            budget = 4 * sample_tries
            for pre in src:
                budget -= 1
                if budget < 0:
                    exhaustive = False
                    diag['exhaustive'] = False
                    break
                for T in close(pre):
                    tup = pre + (T,)
                    raw += 1
                    if tup in seen:
                        continue
                    if not transitive([Lam, V0] + list(tup), mu):
                        seen.add(tup)
                        continue
                    for k in K:
                        ki = pinv(k)
                        seen.add(tuple(pmul(pmul(ki, X), k) for X in tup))
                    env = dict(env0)
                    for g, X in zip(P['tgens'], tup):
                        env[g] = X
                    assert all(wperm(R, env) == pid(mu) for R in P['rels'])
                    out.append(dict(mu=mu, Lam=Lam, V=V0, M=M, T=tup, ct=ctM,
                                    ctlam=cycle_type(Lam), env=env,
                                    exhaustive=exhaustive,
                                    abelian=is_abelian([Lam, V0] + list(tup))))
                    found += 1
                    if found >= per_class:
                        break
                if found >= per_class:
                    if exhaustive:
                        diag['exhaustive'] = False
                    exhaustive = False
                    break
            diag['classes'].append(dict(ct=ctM, ctlam=cycle_type(Lam),
                                        nvalid=nvalid0, search=nsearch,
                                        exhaustive=exhaustive, kept=found,
                                        raw=raw))
    return out, diag


# ---------------------------------------------------------------------------
# 4. H_1 of the induced mu-fold cover, by abelianised Reidemeister-Schreier
# ---------------------------------------------------------------------------

def snf_invariants(rows, ncols):
    """(free rank, torsion invariant factors > 1) of coker(rows -> Z^ncols).
    Plain integer Smith normal form; independent of sympy."""
    A = [list(row) for row in rows if any(row)]
    if not A:
        return ncols, []
    n, m, inv, t = len(A), ncols, [], 0
    while t < n and t < m:
        piv = None
        for i in range(t, n):
            for j in range(t, m):
                if A[i][j] and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                    piv = (i, j)
        if piv is None:
            break
        A[t], A[piv[0]] = A[piv[0]], A[t]
        for row in A:
            row[t], row[piv[1]] = row[piv[1]], row[t]
        while True:
            for i in range(t + 1, n):
                if A[i][t]:
                    q = A[i][t] // A[t][t]
                    for j in range(t, m):
                        A[i][j] -= q * A[t][j]
            bad = next((i for i in range(t + 1, n) if A[i][t]), None)
            if bad is not None:
                A[t], A[bad] = A[bad], A[t]
                continue
            for j in range(t + 1, m):
                if A[t][j]:
                    q = A[t][j] // A[t][t]
                    for i in range(t, n):
                        A[i][j] -= q * A[i][t]
            bad = next((j for j in range(t + 1, m) if A[t][j]), None)
            if bad is not None:
                for row in A:
                    row[t], row[bad] = row[bad], row[t]
                continue
            break
        inv.append(abs(A[t][t]))
        t += 1
    # make the diagonal a divisibility chain
    changed = True
    while changed:
        changed = False
        for i in range(len(inv) - 1):
            a, b = inv[i], inv[i + 1]
            if b % a:
                g = _gcd(a, b)
                inv[i], inv[i + 1] = g, a * b // g
                changed = True
    return ncols - len(inv), [d for d in inv if d > 1]


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def cover_h1(gens, rels, images, mu):
    """H_1 of the index-mu subgroup rho^-1(Stab 0) of <gens | rels>."""
    gi = {g: k for k, g in enumerate(gens)}
    P = [images[g] for g in gens]
    Pi = [pinv(p) for p in P]
    parent, tree, order = {0: None}, set(), [0]
    for c in order:
        for a in range(len(gens)):
            for q, fwd in ((P[a], True), (Pi[a], False)):
                d = q[c]
                if d not in parent:
                    parent[d] = c
                    tree.add((c, a) if fwd else (d, a))
                    order.append(d)
    if len(parent) != mu:
        raise ValueError('rho is not transitive')
    assert len(tree) == mu - 1
    index, k = {}, 0
    for c in range(mu):
        for a in range(len(gens)):
            if (c, a) not in tree:
                index[(c, a)] = k
                k += 1
    ncols = k
    assert ncols == len(gens) * mu - (mu - 1)
    rows = []
    for c0 in range(mu):
        for R in rels:
            row, c = [0] * ncols, c0
            for g, e in R:
                a = gi[g]
                if e == 1:
                    key, c = (c, a), P[a][c]
                    sgn = 1
                else:
                    c = Pi[a][c]
                    key, sgn = (c, a), -1
                j = index.get(key)
                if j is not None:
                    row[j] += sgn
            if c != c0:
                raise ValueError('relator does not close: rho is not a hom')
            rows.append(row)
    return snf_invariants(rows, ncols)


def fmt_h1(free, tors):
    parts = (['Z^%d' % free] if free > 1 else (['Z'] if free == 1 else []))
    parts += ['Z/%d' % d for d in tors]
    return ' + '.join(parts) if parts else '0'


def c5_test(P, rec):
    """(C5): torsion = 0 and rank = 2c - chi(Sigma).

    chi(Sigma) = chi(A^2) - chi(X - Sigma) = 1 - mu (1 - chi(S_F)) and
    chi(S_F) = 1 - delta (rational curve, delta nodes, no other special
    point), so chi(Sigma) = 1 - mu delta.
    c = orbits on the retained sheets Fix(rho(m)) of the pushed-off surface
    group, generated by the second branch meridians N_i = t_i^-1 m t_i.
    """
    mu, delta, M = rec['mu'], P['delta'], rec['M']
    F = fixed(M)
    N = [pmul(pmul(pinv(T), M), T) for T in rec['T']]
    c = orbits(N, F) if F else 0
    chi_sigma = 1 - mu * delta
    return dict(c=c, d=len(F), chi_sigma=chi_sigma, predicted=2 * c - chi_sigma)


# ---------------------------------------------------------------------------
# 5. cross-check against GAP, controls, and the table
# ---------------------------------------------------------------------------

def schreier_tree(gens, images, mu):
    """BFS tree from coset 0; returns (tree, reps) with reps[c] a word."""
    P = [images[g] for g in gens]
    Pi = [pinv(p) for p in P]
    reps, tree, order = {0: []}, set(), [0]
    for c in order:
        for a, g in enumerate(gens):
            for q, e in ((P[a], 1), (Pi[a], -1)):
                d = q[c]
                if d not in reps:
                    reps[d] = reps[c] + [(g, e)]
                    tree.add((c, a) if e == 1 else (d, a))
                    order.append(d)
    if len(reps) != mu:
        raise ValueError('rho is not transitive')
    return tree, reps


def schreier_words(gens, images, mu):
    """Schreier generators of rho^-1(Stab 0) as words in `gens`."""
    P = [images[g] for g in gens]
    tree, reps = schreier_tree(gens, images, mu)
    out = []
    for c in range(mu):
        for a, g in enumerate(gens):
            if (c, a) in tree:
                continue
            w = freduce(reps[c] + [(g, 1)] + winv(reps[P[a][c]]))
            if w:
                out.append(w)
    return out


def gap_script(P, env, mu):
    idx = {g: k + 1 for k, g in enumerate(P['gens'])}

    def w2g(R, src):
        return '*'.join('%s.%d^%d' % (src, idx[g], e) for g, e in R)
    rel = ', '.join(w2g(R, 'F') for R in P['rels'])
    sub = ', '.join(w2g(R, 'G') for R in schreier_words(P['gens'], env, mu))
    return ('F := FreeGroup(%d);;\n'
            'G := F/[%s];;\n'
            'H := Subgroup(G, [%s]);;\n'
            'Print(Index(G, H), " ", AbelianInvariants(H), "\\n");\n'
            % (len(P['gens']), rel, sub))


def gap_h1(P, env, mu, gap='/usr/bin/gap'):
    """(free rank, torsion) of H_1 of the index-mu subgroup, computed by GAP's
    own Reidemeister-Schreier.  Returns None if GAP is unavailable."""
    import subprocess
    import tempfile
    if not os.path.exists(gap):
        return None
    with tempfile.NamedTemporaryFile('w', suffix='.g', delete=False) as f:
        f.write(gap_script(P, env, mu))
        path = f.name
    try:
        r = subprocess.run([gap, '-q', '-b', '--quitonbreak', path],
                           capture_output=True, text=True, timeout=300)
    finally:
        os.unlink(path)
    line = [l for l in r.stdout.splitlines() if '[' in l]
    if not line:
        return None
    txt = line[-1].strip()
    idx, rest = txt.split(' ', 1)
    if int(idx) != mu:
        return None
    inv = eval(rest.strip())
    return (sum(1 for x in inv if x == 0), sorted(x for x in inv if x > 1))


def primary(tors):
    """Multiset of prime powers, so that invariant factors and GAP's primary
    invariants can be compared."""
    out = []
    for d in tors:
        n, q = d, 2
        while n > 1:
            if n % q == 0:
                e = 1
                n //= q
                while n % q == 0:
                    n //= q
                    e += 1
                out.append(q ** e)
            q += 1
            if q * q > n and n > 1:
                out.append(n)
                break
    return sorted(out)


def full_env(P, env):
    """Push rho forward to the untouched plumbing generators, by undoing the
    Tietze substitutions in reverse order."""
    out = dict(env)
    for g, w in reversed(P['subs']):
        out[g] = wperm(w, out)
    return out


def cover_h1_full(P, env, mu):
    """Same cover, computed from the full 19..40 generator plumbing
    presentation: an independent check of the Tietze reduction and of the
    Reidemeister-Schreier matrix, which has a completely different shape."""
    F = P['full']
    fe = full_env(P, env)
    rels = [expand(R) for R in F['relators']]
    return cover_h1(F['generators'], rels, fe, mu)


def analyse(P, rec):
    f, t = cover_h1(P['gens'], P['rels'], rec['env'], rec['mu'])
    c5 = c5_test(P, rec)
    ok = (not t) and f == c5['predicted']
    d = dict(rec)
    d.update(rank=f, torsion=t, verdict=ok, **c5)
    d['missing'] = missing_multiset(rec['ct'])
    d['rs'] = (P['r'], P['s'], P['delta'])
    return d


def mutation_controls(r, s, delta):
    """Deliberate mutations that must break something."""
    P = reduced_presentation(r, s, delta)
    out = []
    env1 = {g: (0,) for g in P['gens']}
    base = cover_h1(P['gens'], P['rels'], env1, 1)
    out.append(('unmutated mu=1 H_1(dW)', fmt_h1(*base),
                'expected Z^%d' % (1 + delta), base == (1 + delta, [])))
    # (a) change the self-intersection of Sbar' by +1: not the resolution of D
    base_, single_, joint_ = split_relators(P)
    bad = [R for R in P['rels']]
    j = bad.index(joint_[0])
    bad[j] = cycred(joint_[0] + P['m'])
    mut = cover_h1(P['gens'], bad, env1, 1)
    out.append(('mutate e_S -> e_S + 1', fmt_h1(*mut),
                'must differ from Z^%d' % (1 + delta), mut != base))
    # (b) drop the node relator at t_1: the local Z^2 at the node disappears
    drop = [R for R in P['rels'] if R is not single_[P['tgens'][0]][0]]
    mut = cover_h1(P['gens'], drop, env1, 1)
    out.append(('drop the node relator [t^-1 m t, m]', fmt_h1(*mut),
                'mu = 1 abelianisation is insensitive (equal)', mut == base))
    # (c) a rho that is not a homomorphism must be rejected
    bad = {g: pid(4) for g in P['gens']}
    bad['h_L'] = (1, 2, 3, 0)
    assert wperm([('h_L', 1)] * r + [('h_E1', -1)] * s, bad) != pid(4)
    try:
        cover_h1(P['gens'], P['rels'], bad, 4)
        okc = False
    except ValueError:
        okc = True
    out.append(('rho violating lam^r = v^s rejected',
                'ValueError' if okc else 'none', 'must raise', okc))
    # (d) the meridian dictionary: lam = -s m in H_1(dW)
    lam_in_m = _lambda_vs_m(P)
    out.append(('H_1(dW): lam = %d m' % lam_in_m, '%d' % lam_in_m,
                'must be -s = %d' % (-s), lam_in_m == -s))
    return out


def _lambda_vs_m(P):
    """In H_1(dW) = Z^{1+delta} the meridian of L is -s times the meridian of
    S_F: a generic line meets closure(S_F) in s affine points."""
    gens = P['gens']
    gi = {g: k for k, g in enumerate(gens)}
    rows = []
    for R in P['rels']:
        row = [0] * len(gens)
        for g, e in R:
            row[gi[g]] += e
        rows.append(row)
    from fractions import Fraction
    # solve over Q: the abelianised relations plus m expressed in the gens
    mrow = [0] * len(gens)
    for g, e in P['m']:
        mrow[gi[g]] += e
    A = [r[:] for r in rows]
    # H_1 has rank 1 + delta; eliminate to express lam and m in a basis by
    # a rational nullspace computation of the relation matrix transpose.
    import sympy
    Mx = sympy.Matrix(A)
    ns = Mx.nullspace()
    assert len(ns) == 1 + P['delta']
    lam = [v[gi['h_L']] for v in ns]
    mm = [(sympy.Matrix([mrow]) * v)[0] for v in ns]
    nz = [k for k in range(len(ns)) if mm[k] != 0]
    assert nz, 'the meridian m is zero in H_1(dW) (Q)'
    ratios = {sympy.Rational(lam[k], mm[k]) for k in nz}
    assert len(ratios) == 1, ratios
    val = ratios.pop()
    assert val.q == 1
    return int(val)


# ---------------------------------------------------------------------------
# 6. driver
# ---------------------------------------------------------------------------

MU_RANGE = range(2, 9)


def run_case(r, s, mu, **kw):
    delta = PP.forced_delta(r, s)
    P = reduced_presentation(r, s, delta)
    recs, diag = enumerate_rho(P, mu, **kw)
    return P, [analyse(P, rec) for rec in recs], diag


def group_rows(rows):
    """Collapse the analysed rho to table rows keyed by the reported data."""
    g = defaultdict(int)
    for x in rows:
        key = (ct_str(x['ct']), ct_str(x['ctlam']), x['d'], x['c'], x['rank'],
               tuple(x['torsion']), x['predicted'], x['verdict'], x['abelian'])
        g[key] += 1
    return sorted(g.items())


def survivor_str(x):
    return ('mu=%d  rho(m)=%s  rho(lam)=%s  d=%d  missing=%s  c=%d  '
            'chi(Sigma)=%d  H_1=%s  predicted rank=%d  abelian image=%s'
            % (x['mu'], ct_str(x['ct']), ct_str(x['ctlam']), x['d'],
               x['missing'], x['c'], x['chi_sigma'], fmt_h1(x['rank'],
               x['torsion']), x['predicted'], x['abelian']))


def main():
    print('=' * 72)
    print('CONTROLS')
    print('=' * 72)
    for (r, s) in CASES:
        d = PP.forced_delta(r, s)
        for name, got, want, ok in mutation_controls(r, s, d):
            print('  (%d,%d,%d) %-38s %-12s %-40s %s'
                  % (r, s, d, name, got, want, 'OK' if ok else 'FAIL'))
    print()
    print('  positive control, cyclic covers of the trefoil exterior')
    tg, tr = ['u', 'v'], [[('u', 1)] * 3 + [('v', -1)] * 2]
    for mu in (2, 3, 4, 5, 6):
        c = tuple((i + 1) % mu for i in range(mu))
        print('    mu=%d  H_1 = %s' % (mu, fmt_h1(*cover_h1(
            tg, tr, {'u': ppow(c, 2), 'v': ppow(c, 3)}, mu))))
    print()
    xc = dict(gap=[0, 0], full=[0, 0])
    for (r, s) in CASES:
        P, rows, _ = run_case(r, s, 5, per_class=1)
        for x in rows[:2]:
            a = (x['rank'], x['torsion'])
            b = cover_h1_full(P, x['env'], 5)
            xc['full'][1] += 1
            xc['full'][0] += (a == b)
            g = gap_h1(P, x['env'], 5)
            if g is not None:
                xc['gap'][1] += 1
                xc['gap'][0] += (g[0] == a[0] and primary(g[1]) == primary(a[1]))
    print('  cross-check vs the full plumbing presentation: %d/%d agree'
          % tuple(xc['full']))
    print('  cross-check vs GAP AbelianInvariants           : %d/%d agree'
          % tuple(xc['gap']))
    print()
    print('=' * 72)
    print('TABLE')
    print('=' * 72)
    print('| (r,s,delta) | mu | rho(m) | rho(lam) | d | c | rank | torsion | '
          '2c-chi | (C5) | # |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    survivors, summary = [], []
    for (r, s) in CASES:
        d = PP.forced_delta(r, s)
        for mu in MU_RANGE:
            P, rows, diag = run_case(r, s, mu)
            nsurv = sum(1 for x in rows if x['verdict'])
            tf = sum(1 for x in rows if not x['torsion'])
            rk = sum(1 for x in rows if x['rank'] == x['predicted'])
            ab = sum(1 for x in rows if x['abelian'])
            gap = sorted(set(x['predicted'] - x['rank'] for x in rows))
            summary.append((r, s, d, mu, len(rows), nsurv, diag['exhaustive'],
                            diag['adm'], tf, rk, ab, gap))
            survivors += [x for x in rows if x['verdict']]
            for key, n in group_rows(rows):
                ctm, ctl, dd, c, rank, tors, pred, ok, ab = key
                print('| (%d,%d,%d) | %d | %s | %s | %d | %d | %d | %s | %d | '
                      '%s | %d |'
                      % (r, s, d, mu, ctm, ctl, dd, c, rank,
                         ('+'.join('Z/%d' % t for t in tors) if tors else '0'),
                         pred, 'PASS' if ok else 'fail', n))
            if not rows:
                print('| (%d,%d,%d) | %d | -- | -- | -- | -- | -- | -- | -- | '
                      'no admissible rho | 0 |' % (r, s, d, mu))
    print()
    print('=' * 72)
    print('SUMMARY  (exhaustive = the whole conjugacy-class set was searched)')
    print('=' * 72)
    print('  passports = admissible (rho(lam), rho(v)) classes; tf = torsion'
          '-free; rk = rank hit; ab = abelian image;')
    print('  gap = set of 2c - chi(Sigma) - rank over the tested rho')
    for (r, s, d, mu, n, ns, ex, adm, tf, rk, ab, gap) in summary:
        print('  (%d,%d,%d) mu=%d : passports=%-3d rho=%-5d tf=%-4d rk=%-3d '
              'ab=%-3d (C5)=%-3d exhaustive=%-5s gap=%s'
              % (r, s, d, mu, adm, n, tf, rk, ab, ns, ex, gap))
    print()
    print('=' * 72)
    print('SURVIVORS OF (C5)   (%d)' % len(survivors))
    print('=' * 72)
    for x in survivors:
        print('  (%d,%d,%d) %s' % (x['rs'][0], x['rs'][1], x['rs'][2],
                                   survivor_str(x)))


if __name__ == '__main__':
    main()
