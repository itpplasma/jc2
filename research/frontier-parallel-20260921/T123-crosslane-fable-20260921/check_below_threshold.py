#!/usr/bin/env python3
"""Exact arithmetic for 01-below-threshold-coupling.md (Fable lane-6 cross-lane).

Python 3 standard library only.  Every section is a finite integer check of
statements in the companion note; none of it certifies the geometric premises
(actual caps, corner, transfer) of T123/actual-gluing/02--09.

Sections
  A  strict-threshold classification  (Theorem A)
  B  single-cap families of 09 and the defect budget  (Theorem C / D)
  C  ADE profile enumeration for (3,4),(3,5)  (Section 5 of the note)
  D  local monodromy feasibility at A_{2k} defect points (Theorem E)
  E  positive / negative / mutation controls
Run:  python3 check_below_threshold.py  > check_below_threshold.log
      writes receipt.json next to the script.
"""
import itertools
import json
import math
import os
import sys
import time

# ----------------------------------------------------------------------------
# A. strict-threshold classification
# ----------------------------------------------------------------------------

def threshold_scan(pmax=12, qmax=90):
    """Direct scan: (p,q,b) with 2<=p<q coprime, pq < b(p+q), b(p+q-1) <= pq."""
    out = []
    for p in range(2, pmax + 1):
        for q in range(p + 1, qmax + 1):
            if math.gcd(p, q) != 1:
                continue
            L = p + q
            for b in range(1, p + 2):
                if b * L > p * q and b * (L - 1) <= p * q:
                    out.append((p, q, b))
    return out


def threshold_closed_form(pmax=12, qmax=90):
    """Theorem A: b = p-k, 1<=k<=p-2, and (p-1)(p-k)/k <= q < p(p-k)/k."""
    out = []
    for p in range(2, pmax + 1):
        for k in range(1, p - 1):
            b = p - k
            for q in range(p + 1, qmax + 1):
                if math.gcd(p, q) != 1:
                    continue
                if k * q >= (p - 1) * b and k * q < p * b:
                    out.append((p, q, b))
    return sorted(out)


# ----------------------------------------------------------------------------
# B. single-cap families (09 (P),(D)) and the defect budget
# ----------------------------------------------------------------------------

def families(p, q, b0):
    """All (A,r) of 09 at a threshold point with b0 branches.

    A=1 or A>=2 dividing p or q; L*r = 1 (mod A); 1<=r<=floor(b0/(b0*L-pq)).
    Returns dicts with mu,e,d, the (D) value A*(n0+Delta0), budget d-1, and
    the maximal branch count 1+floor(d/e) permitted at any finite point.
    """
    L = p + q
    R = p * q - L
    gap = b0 * L - p * q
    assert gap > 0 and b0 * (L - 1) <= p * q
    rmax = b0 // gap
    fams = []
    divs = [1] + sorted({A for A in range(2, q + 1) if p % A == 0 or q % A == 0})
    for A in divs:
        for r in range(1, rmax + 1):
            if (L * r - 1) % A != 0:
                continue
            mu = p * q * r // A
            e = (L * r - 1) // A
            d = (R * r + 1) // A
            assert mu == d + e, (p, q, A, r)
            Dval = b0 - r * gap          # = A*(n0+Delta0) >= 0
            assert Dval >= 0
            assert A * (mu - b0 * e) == Dval, (p, q, A, r)   # identity (1) at z0
            fams.append(dict(p=p, q=q, b0=b0, A=A, r=r, mu=mu, e=e, d=d,
                             n0_plus_Delta0=mu - b0 * e, budget=d - 1,
                             bmax=1 + d // e, delta_fin=(p - 1) * (q - 1) // 2))
    return fams


def theorem_D_bound(f):
    """d-1 <= (e-1)*( delta_fin - b0(b0-1)/2 ).  Returns (lhs, rhs, ok)."""
    lhs = f['d'] - 1
    rhs = (f['e'] - 1) * (f['delta_fin'] - f['b0'] * (f['b0'] - 1) // 2)
    return lhs, rhs, lhs <= rhs

# ----------------------------------------------------------------------------
# C. ADE profile enumeration for delta_fin <= 4  ((3,4): 3, (3,5): 4)
# ----------------------------------------------------------------------------
# name: (delta, b, mult, cost E_fin, singular_branches)
#   cost = sum of strict-transform multiplicities over the centres of the
#          minimal embedded resolution to SNC transversality (C/02 convention;
#          ordinary nodes are not blown up, cost 0).
#   singular_branches = list of (multiplicity, torus-knot type or None)
#   Every plane-curve singularity with delta<=4 is simple (mu<=8<9=mu(X9)).
ADE = {
    'A1': (1, 2, 2, 0, []),
    'A2': (1, 1, 2, 4, [(2, (2, 3))]),
    'A3': (2, 2, 2, 4, []),
    'A4': (2, 1, 2, 6, [(2, (2, 5))]),
    'A5': (3, 2, 2, 6, []),
    'A6': (3, 1, 2, 8, [(2, (2, 7))]),
    'A7': (4, 2, 2, 8, []),
    'A8': (4, 1, 2, 10, [(2, (2, 9))]),
    'D4': (3, 3, 3, 3, []),
    'D5': (3, 2, 3, 5, [(2, None)]),
    'D6': (4, 3, 3, 5, []),
    'D7': (4, 2, 3, 7, [(2, None)]),
    'E6': (3, 1, 3, 6, [(3, (3, 4))]),
    'E7': (4, 2, 3, 7, [(2, None)]),
    'E8': (4, 1, 3, 7, [(3, (3, 5))]),
}


def check_ade_table():
    """Milnor: mu = 2 delta - b + 1 must equal the ADE index; 2delta from mults."""
    idx = {n: int(n[1:]) for n in ADE}
    for n, (dl, b, m, cost, sb) in ADE.items():
        assert 2 * dl - b + 1 == idx[n], n
        # branch count consistency: number of singular branches <= b
        assert len(sb) <= b and sum(mm for mm, _ in sb) + (b - len(sb)) == m, n
    return True


def profiles(delta_total):
    """Multisets of ADE types with total delta = delta_total (any point count)."""
    names = sorted(ADE)
    out = []

    def rec(i, remaining, acc):
        if remaining == 0:
            out.append(tuple(acc))
            return
        if i == len(names):
            return
        n = names[i]
        dl = ADE[n][0]
        k = 0
        while k * dl <= remaining:
            rec(i + 1, remaining - k * dl, acc + [n] * k)
            k += 1
    rec(0, delta_total, [])
    return out


def filter_profile(prof, f, use_nori=True, budget_shift=0):
    """Apply the note's necessary conditions to one profile under family f.

    Returns (verdict, reason).  verdict in {'excluded','outside','survivor'}.
    'outside' = no strict-threshold point, so the 09 family does not apply.
    budget_shift is a mutation hook: 0 is the theorem (sum Delta = d-1).
    """
    p, q, L = f['p'], f['q'], f['p'] + f['q']
    e, d, mu, A, r = f['e'], f['d'], f['mu'], f['A'], f['r']
    pts = [ADE[n] for n in prof]
    if not any(b * L > p * q for (_, b, _, _, _) in pts):
        return 'outside', 'no strict-threshold point'
    # (B): every point b(L-1)<=pq, and identity (1): b <= 1+d/e
    for (dl, b, m, cost, sb) in pts:
        if b * (L - 1) > p * q:
            return 'excluded', '09 (B) fails: b=%d' % b
        if b > f['bmax']:
            return 'excluded', 'identity (1): b=%d > 1+d/e' % b
    if use_nori and sum(c for (_, _, _, c, _) in pts) < L - 1:
        return 'excluded', 'C/02 Nori cost %d < L-1=%d' % (
            sum(c for (_, _, _, c, _) in pts), L - 1)
    if all(n in ('A1', 'A2') for n in prof):
        return 'excluded', 'C/127-128 ordinary node/cusp coprime exclusion'
    budget = d - 1 + budget_shift
    # per-point defect caps (Theorem B, C/251-252, 09 (D))
    caps = []
    for (dl, b, m, cost, sb) in pts:
        if not sb:
            caps.append(0)                       # hs/01 s5 and Theorem B
            continue
        cap = (e - 1) * (m - b)                  # Theorem B
        if b == 1:
            cap = min(cap, d - 1)                # C/251-252: n_w >= 1
        if b * L > p * q:
            cap = min(cap, f['n0_plus_Delta0'])  # 09 (D) at a threshold point
        caps.append(cap)
    if sum(caps) < budget:
        return 'excluded', 'defect budget d-1=%d > sum of caps %d' % (budget, sum(caps))
    return 'survivor', 'caps=%s budget=%d' % (caps, budget)

# ----------------------------------------------------------------------------
# D. local monodromy at A_{2k} defect points  (Theorem E)
#    local group T(2,2k+1) = <a,b | (ab)^k a = b (ab)^k>, both meridians;
#    need a transitive action on N = e + Delta points with a,b of cycle type
#    (e, 1^Delta).  Two implementations of the same specification:
#    (i) the explicit relation, (ii) the Hurwitz fixed-tuple condition for the
#    local braid sigma_1^(2k+1).
# ----------------------------------------------------------------------------

def compose(f, g):
    """(f*g)(x) = f(g(x)); permutations as tuples."""
    return tuple(f[g[x]] for x in range(len(g)))


def inverse(f):
    inv = [0] * len(f)
    for i, v in enumerate(f):
        inv[v] = i
    return tuple(inv)


def power(f, k):
    r = tuple(range(len(f)))
    for _ in range(k):
        r = compose(r, f)
    return r


def cycle_perm(N, cyc):
    f = list(range(N))
    for i in range(len(cyc)):
        f[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(f)


def transitive(gens, N):
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for g in gens:
            y = g[x]
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == N


def relation_holds(a, b, k):
    ab = compose(a, b)
    lhs = compose(power(ab, k), a)
    rhs = compose(b, power(ab, k))
    return lhs == rhs


def hurwitz_fixed(a, b, k):
    """sigma_1: (P1,P2) -> (P1 P2 P1^-1, P1).  Check sigma_1^(2k+1) fixes (a,b)."""
    P1, P2 = a, b
    for _ in range(2 * k + 1):
        P1, P2 = compose(compose(P1, P2), inverse(P1)), P1
    return (P1, P2) == (a, b)


def candidate_count(e, Delta):
    """Number of e-cycles b whose support contains the Delta points off supp(a)."""
    if Delta == 0:
        return math.factorial(e - 1) * 1
    if Delta > e:
        return 0
    return math.comb(e, e - Delta) * math.factorial(e - 1)


def local_search(e, Delta, k, limit=3_000_000):
    """Return dict(status, count, example).  status: 'exists','none','undecided'."""
    N = e + Delta
    a = cycle_perm(N, list(range(e)))
    if Delta > 0 and Delta >= e:
        return dict(status='none', count=0, reason='supports disjoint or too small')
    cc = candidate_count(e, Delta)
    if cc > limit:
        return dict(status='undecided', count=cc, reason='candidate count over limit')
    others = list(range(e, N))
    found = None
    ncheck = 0
    for inside in itertools.combinations(range(e), e - Delta):
        supp = list(inside) + others
        first = supp[0]
        rest = supp[1:]
        for perm in itertools.permutations(rest):
            b = cycle_perm(N, [first] + list(perm))
            ncheck += 1
            if relation_holds(a, b, k) and transitive([a, b], N):
                assert hurwitz_fixed(a, b, k)
                found = b
                break
        if found:
            break
    return dict(status='exists' if found else 'none', count=ncheck,
                example=found)


def local_search_full_hurwitz(e, Delta, k):
    """Independent brute force over ALL permutations b of S_N (small N only):
    Hurwitz fixed tuple + cycle type + transitivity.  Cross-checks (i)."""
    N = e + Delta
    a = cycle_perm(N, list(range(e)))
    hits = 0
    for b in itertools.permutations(range(N)):
        if sum(1 for x in range(N) if b[x] != x) != e:
            continue
        if hurwitz_fixed(a, b, k) and transitive([a, b], N):
            hits += 1
    return hits

def local_status(e, Delta, k):
    """Wrap the search with the exact trefoil overlap lemma (note, Lemma E.2)."""
    if k == 1 and e >= 3 and Delta == e - 1:
        return dict(status='none', count=0, reason='Lemma E.2: trefoil, overlap one')
    return local_search(e, Delta, k)


def distributions(caps, total):
    if not caps:
        if total == 0:
            yield ()
        return
    c0 = caps[0]
    for x in range(0, min(c0, total) + 1):
        for rest in distributions(caps[1:], total - x):
            yield (x,) + rest


def local_test_profile(prof, f):
    """Combine Theorem B/C caps with Theorem E at every unibranch A_{2k} point."""
    p, q, L = f['p'], f['q'], f['p'] + f['q']
    e, d = f['e'], f['d']
    pts = [(n, ADE[n]) for n in prof]
    sing = [(n, t) for (n, t) in pts if t[4]]
    caps = []
    for n, (dl, b, m, cost, sb) in sing:
        cap = (e - 1) * (m - b)
        if b == 1:
            cap = min(cap, d - 1)
        if b * L > p * q:
            cap = min(cap, f['n0_plus_Delta0'])
        caps.append(cap)
    any_open = False
    for dist in distributions(caps, d - 1):
        ok = True
        undecided = False
        for (n, (dl, b, m, cost, sb)), Dw in zip(sing, dist):
            if b == 1 and sb[0][1] is not None and sb[0][1][0] == 2:
                k = (sb[0][1][1] - 1) // 2
                st = local_status(e, Dw, k)['status']
                if st == 'none':
                    ok = False
                    break
                if st == 'undecided':
                    undecided = True
        if ok and not undecided:
            return 'survivor', dist
        if ok and undecided:
            any_open = True
    return ('undecided', None) if any_open else ('excluded by Theorem E', None)


# ----------------------------------------------------------------------------
# E. controls and main
# ----------------------------------------------------------------------------

def controls():
    c = {}
    c['pos_B3_S3_(e2,D1,k1)'] = local_search(2, 1, 1)['status'] == 'exists'
    c['pos_rs03_(e4,D2,k1)'] = local_search(4, 2, 1)['status'] == 'exists'
    c['pos_T25_(e3,D2,k2)'] = local_search(3, 2, 2)['status'] == 'exists'
    c['pos_cyclic_(e5,D0,k3)'] = local_search(5, 0, 3)['status'] == 'exists'
    c['neg_T25_S3_(e2,D1,k2)'] = local_search(2, 1, 2)['status'] == 'none'
    c['neg_T27_S3_(e2,D1,k3)'] = local_search(2, 1, 3)['status'] == 'none'
    c['neg_(e2,D2,k1)'] = local_search(2, 2, 1)['status'] == 'none'
    c['neg_lemmaE2_bruteforce_(e3,D2,k1)'] = local_search(3, 2, 1)['status'] == 'none'
    c['neg_lemmaE2_bruteforce_(e4,D3,k1)'] = local_search(4, 3, 1)['status'] == 'none'
    # cross-check implementation (i) against the full Hurwitz brute force
    grid = [(2, 1, 1), (2, 1, 2), (3, 1, 1), (3, 2, 1), (3, 2, 2), (3, 1, 2),
            (4, 1, 1), (4, 2, 1), (3, 3, 1), (4, 1, 2), (5, 1, 1), (5, 2, 1)]
    agree = True
    for (e, D, k) in grid:
        s1 = local_search(e, D, k)['status'] == 'exists'
        s2 = local_search_full_hurwitz(e, D, k) > 0
        agree = agree and (s1 == s2)
    c['crosscheck_relation_vs_hurwitz_grid'] = agree
    # mutation: wrong relation exponent flips the (2,1) verdict
    c['mut_exponent_flips_(2,1)'] = (local_search(2, 1, 1)['status'] !=
                                     local_search(2, 1, 2)['status'])
    # mutation: threshold formula with the wrong inequality direction differs
    bad = []
    for p in range(3, 8):
        for k in range(1, p - 1):
            b = p - k
            for q in range(p + 1, 40):
                if math.gcd(p, q) == 1 and k * q > (p - 1) * b and k * q <= p * b:
                    bad.append((p, q, b))
    c['mut_threshold_wrong_direction_differs'] = sorted(bad) != threshold_closed_form(7, 39)
    return c


def main():
    t0 = time.time()
    rec = {'python': sys.version.split()[0], 'argv': sys.argv}
    assert check_ade_table()
    scan = threshold_scan()
    closed = threshold_closed_form()
    assert sorted(scan) == closed, 'Theorem A mismatch'
    rec['A_threshold_triples_p<=12_q<=90'] = closed
    print('A. strict-threshold triples (p,q,b), p<=12, q<=90: %d, closed form agrees' % len(closed))
    print('   ', [t for t in closed if t[0] <= 6])
    fam_all = []
    for (p, q, b0) in closed:
        if p <= 7 and q <= 40:
            for f in families(p, q, b0):
                lhs, rhs, ok = theorem_D_bound(f)
                f['thmD'] = [lhs, rhs, ok]
                fam_all.append(f)
    rec['B_families'] = fam_all
    print('B. single-cap families (p<=7,q<=40): %d; Theorem D bound violated in %d'
          % (len(fam_all), sum(1 for f in fam_all if not f['thmD'][2])))
    for f in fam_all:
        if f['p'] == 3:
            print('   (%d,%d) b0=%d A=%d r=%d mu=%d e=%d d=%d budget=%d n0+D0=%d bmax=%d'
                  % (f['p'], f['q'], f['b0'], f['A'], f['r'], f['mu'], f['e'], f['d'],
                     f['budget'], f['n0_plus_Delta0'], f['bmax']))
    rec['C_profiles'] = {}
    for (p, q) in [(3, 4), (3, 5)]:
        b0 = [t[2] for t in closed if t[:2] == (p, q)][0]
        profs = profiles((p - 1) * (q - 1) // 2)
        print('C. (%d,%d): %d ADE profiles with delta_fin=%d' % (p, q, len(profs), (p-1)*(q-1)//2))
        for f in families(p, q, b0):
            key = '(%d,%d) A=%d r=%d mu=%d' % (p, q, f['A'], f['r'], f['mu'])
            rows = []
            for prof in profs:
                v, why = filter_profile(prof, f)
                if v == 'survivor':
                    lv, dist = local_test_profile(prof, f)
                    rows.append(['+'.join(prof), v, why, lv, dist])
                else:
                    rows.append(['+'.join(prof), v, why, None, None])
            rec['C_profiles'][key] = rows
            surv = [r for r in rows if r[1] == 'survivor']
            print('   %s: arithmetic survivors %d' % (key, len(surv)))
            for r in surv:
                print('      %-14s %s -> %s %s' % (r[0], r[2], r[3], r[4]))
            # mutation controls on the filters
            m1 = sum(1 for prof in profs if filter_profile(prof, f, use_nori=False)[0] == 'survivor')
            m2 = sum(1 for prof in profs if filter_profile(prof, f, budget_shift=1)[0] == 'survivor')
            rec['C_profiles'][key + ' mutations'] = {'no_nori': m1, 'budget_plus_one': m2}
            print('      mutation: without Nori %d survivors; budget d instead of d-1: %d' % (m1, m2))
    table = {}
    print('D. Theorem E feasibility of (e,Delta) at an A_{2k} point, k=1..4, e<=8, 1<=Delta<=e-1')
    for k in range(1, 5):
        row = []
        for e in range(2, 9):
            feas = [D for D in range(1, e) if local_status(e, D, k)['status'] == 'exists']
            und = [D for D in range(1, e) if local_status(e, D, k)['status'] == 'undecided']
            row.append('e=%d:%s%s' % (e, feas, '?' + str(und) if und else ''))
            table['k=%d e=%d' % (k, e)] = {'exists': feas, 'undecided': und}
        print('   k=%d  %s' % (k, '  '.join(row)))
    rec['D_feasibility_table'] = table
    rec['E_controls'] = controls()
    print('E. controls:', all(rec['E_controls'].values()), rec['E_controls'])
    rec['seconds'] = round(time.time() - t0, 2)
    import hashlib
    with open(os.path.abspath(__file__), 'rb') as fh:
        rec['script_sha256'] = hashlib.sha256(fh.read()).hexdigest()
    rec['command'] = 'python3 check_below_threshold.py > check_below_threshold.log 2>&1'
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, 'receipt.json'), 'w') as fh:
        json.dump(rec, fh, indent=1, default=str)
    print('receipt.json written; %.1f s' % rec['seconds'])
    return all(rec['E_controls'].values())


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
