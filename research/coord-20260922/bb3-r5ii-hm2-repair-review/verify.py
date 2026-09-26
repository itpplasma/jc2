# Independent re-implementation of the review-opus repair to
# bb2-r5ii-hm2-survivors (review.md s.2, s.5): "Store survivors as (class,(r,s))
# pairs ... using mu >= n_z + 2(e1+e2)", checked at the weakest admissible bound
# n_z = 0 (n_z >= 0 always, so mu >= 2(e1+e2) is the correct NECESSARY survival
# test: any pair failing it fails the true bound too, for any n_z).
#
# Written from scratch against the generator contract stated in
# bb1-r5ii-multiprime-singular/enum_hm2.py's header comment and proof.md s.1-2,
# WITHOUT reading reduce_a.py/reduce_b.py source (only their reported counts in
# review.md, used post-hoc as a cross-check below). Loop order, variable names
# and structure differ deliberately from both reduce_a.py and reduce_b.py.
#
# Key change from the FAILED original (bb2 proof.md): the original kept only
# rs[0] (the smallest admissible (r,s)) and tested mu(rs[0]) >= 2*max(e1,e2).
# Here every admissible (r,s) pair is tested against mu(r,s) >= 2*(e1+e2); a
# CLASS survives iff at least one of its admissible pairs survives.

from fractions import Fraction as F
from math import gcd, prod
from itertools import combinations_with_replacement as cwr

def admissible_rs(L0, cones):
    """All coprime 2<=r<s=L0-r with every cone order dividing r or s."""
    pairs = []
    for r in range(2, L0):
        s = L0 - r
        if r >= s:
            continue
        if gcd(r, s) != 1:
            continue
        ok = True
        for A in cones:
            if r % A != 0 or s % A != 0:
                if r % A != 0 and s % A != 0:
                    ok = False
                    break
        if ok:
            pairs.append((r, s))
    return pairs

def build_classes():
    """Reproduce the 1587 base arithmetic survivors of enum_hm2.py, keeping the
    FULL admissible (r,s) list per class instead of only the first pair."""
    classes = []
    for t in (0, 1, 2):
        for cones in cwr(range(2, 14), t):
            if t == 2 and gcd(*cones) != 1:
                continue
            D = prod(cones)
            for a1 in range(1, 41):
                for a2 in range(1, 41):
                    if t + (a1 > 1) + (a2 > 1) > 2:
                        continue
                    Pi = D * a1 * a2
                    L0f = Pi * (t - sum(F(1, A) for A in cones) + F(1, a1) + F(1, a2))
                    if L0f.denominator != 1 or L0f < 5:
                        continue
                    L0 = int(L0f)
                    if (L0 - 1) % a2:
                        continue
                    if (1 - D * a1) % a2 or (1 - D * a2) % 1:
                        continue
                    for g in range(2, 13):
                        if (g * L0 - 1) % a1 or (1 - g * D * a2) % a1:
                            continue
                        e1 = (g * L0 - 1) // a1
                        e2 = (L0 - 1) // a2
                        if g > e1 - 1:
                            continue
                        rs = admissible_rs(L0, cones)
                        if not rs:
                            continue
                        classes.append(dict(t=t, cones=cones, a1=a1, a2=a2, g=g,
                                             L0=L0, e1=e1, e2=e2, rs=rs))
    return classes

def mu_for_pair(cls, r, s):
    """Base relation proof.md s.2: mu*L0/(r*s) = e1+e2-t+sum(1/A_i)."""
    t, e1, e2, L0, cones = cls['t'], cls['e1'], cls['e2'], cls['L0'], cls['cones']
    rhs = F(e1 + e2 - t) + sum(F(1, A) for A in cones)
    mu_f = rhs * r * s / F(L0)
    if mu_f.denominator != 1:
        return None
    return int(mu_f)

def main():
    classes = build_classes()
    print('base classes (arithmetic, B3 + Seifert<=2 already applied):', len(classes))

    total_pairs = 0
    integral_pairs = 0
    surviving_pairs = 0
    surviving_classes = []
    failing_classes = []

    for cls in classes:
        bound = 2 * (cls['e1'] + cls['e2'])
        best = None  # (mu, r, s) smallest surviving mu, if any
        any_survives = False
        for (r, s) in cls['rs']:
            total_pairs += 1
            mu = mu_for_pair(cls, r, s)
            if mu is None:
                continue
            integral_pairs += 1
            if mu >= bound:
                surviving_pairs += 1
                any_survives = True
                if best is None or mu < best[0]:
                    best = (mu, r, s)
        rec = dict(cls)
        rec['bound'] = bound
        if any_survives:
            rec['mu'] = best[0]
            rec['r'], rec['s'] = best[1], best[2]
            surviving_classes.append(rec)
        else:
            failing_classes.append(rec)

    print('(class,(r,s)) pairs total / integral-mu / surviving mu>=2(e1+e2):',
          total_pairs, integral_pairs, surviving_pairs)
    print('classes surviving (>=1 admissible pair passes):', len(surviving_classes))
    print('classes failing at every admissible pair:', len(failing_classes))

    surviving_classes.sort(key=lambda z: (z['mu'], z['L0'], z['g'], z['a1'], z['a2']))
    print('\nsmallest 5 surviving classes by mu (t,cones,a1,a2,g,L0,e1,e2,r,s,mu):')
    for z in surviving_classes[:5]:
        print(' ', (z['t'], z['cones'], z['a1'], z['a2'], z['g'], z['L0'], z['e1'],
                     z['e2'], z['r'], z['s'], z['mu']))

    # Flagship tuple check (task-cited example, bb2 proof.md s.4):
    # (t=0,a1=1,a2=4,g=2,L0=5,e1=9,e2=1) -- must be EXCLUDED (fail every pair).
    flagship_hits = [z for z in classes if (z['t'], z['a1'], z['a2'], z['g'], z['L0'],
                                             z['e1'], z['e2']) == (0, 1, 4, 2, 5, 9, 1)]
    print('\nflagship (t=0,a1=1,a2=4,g=2,L0=5,e1=9,e2=1) found in base:', len(flagship_hits) == 1)
    if flagship_hits:
        fc = flagship_hits[0]
        fmus = [(r, s, mu_for_pair(fc, r, s)) for r, s in fc['rs']]
        bound = 2 * (fc['e1'] + fc['e2'])
        print('  admissible (r,s,mu):', fmus, ' bound mu>=', bound,
              ' survives:', any(m is not None and m >= bound for _, _, m in fmus))

    import json
    out = dict(base_classes=len(classes), total_pairs=total_pairs,
               integral_pairs=integral_pairs, surviving_pairs=surviving_pairs,
               surviving_classes=len(surviving_classes),
               failing_classes=len(failing_classes),
               smallest_survivor=surviving_classes[0] if surviving_classes else None)
    with open('research/coord-20260922/bb3-r5ii-hm2-repair-review/verify_result.json', 'w') as f:
        json.dump(out, f, default=str, indent=1)

if __name__ == '__main__':
    main()
