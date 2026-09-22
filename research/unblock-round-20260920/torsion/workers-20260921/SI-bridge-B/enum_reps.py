#!/usr/bin/env python3
"""SI-bridge-B, script 5: enumerate ALL transitive permutation representations
rho: pi_1(S^3 minus K) -> S_mu with rho(meridian) = one e-cycle + (mu-e) fixed points,
for a closed-braid knot K, by propagating the Wirtinger relations from the images
of the n top arcs (the images of all other arcs are then determined), then test the
cap-lattice constraint (Lambda1)  rho(lam_K) = rho(mu_K)^{2g}  on the e moved sheets
(chirality c = -1 calibrated on the trefoil, see 02-result 4.1: the Seifert longitude
is lam = (prod o^{-s}) * mu^{w} and (Lambda1) reads rho(lam) = rho(mu)^{-2g c}).
Classes are taken up to conjugation in S_mu.  Output: a GAP file with the surviving
classes (all Wirtinger generator images), consumed by fill_reps.g.

Usage: python3 enum_reps.py NAME nstrands braidword(comma list) genus mu e [outfile [a2]]
"""
import sys
from itertools import permutations, combinations
from wirtinger_cable import wirtinger


def mul(x, y):            # GAP convention: i^(x*y) = (i^x)^y
    return tuple(y[i] for i in x)


def inv(x):
    r = [0] * len(x)
    for i, xi in enumerate(x):
        r[xi] = i
    return tuple(r)


def power(x, k):
    n = len(x)
    ident = tuple(range(n))
    if k < 0:
        x = inv(x); k = -k
    r = ident
    for _ in range(k):
        r = mul(r, x)
    return r


def ecycles(mu, e):
    """all e-cycles in S_mu (as tuples), fixing the other points"""
    out = []
    for supp in combinations(range(mu), e):
        first = supp[0]
        for rest in permutations(supp[1:]):
            cyc = (first,) + rest
            p = list(range(mu))
            for a, b in zip(cyc, cyc[1:] + (cyc[0],)):
                p[a] = b
            out.append(tuple(p))
    return out


def conj(x, p):            # p^-1 x p
    return mul(mul(inv(p), x), p)


def transitive(perms, mu):
    seen = {0}; stack = [0]
    while stack:
        i = stack.pop()
        for p in perms:
            for j in (p[i], inv(p)[i]):
                if j not in seen:
                    seen.add(j); stack.append(j)
    return len(seen) == mu


def evaluate(word, img):
    n = len(next(iter(img.values())))
    r = tuple(range(n))
    for (g, e) in word:
        r = mul(r, img[g] if e == 1 else inv(img[g]))
    return r


def main():
    name, n, word, g, mu, e = sys.argv[1], int(sys.argv[2]), [int(x) for x in sys.argv[3].split(',')], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    out = sys.argv[7] if len(sys.argv) > 7 else "reps_%s_%d_%d.g" % (name, mu, e)
    ngen, rels, closure, lam_bb, w = wirtinger(n, word)
    # crossings in order: rebuild from rels: rel = [(new,1),(over,s),(under,-1),(over,-s)]
    cross = [(r[1][0], r[2][0], r[0][0], r[1][1]) for r in rels]
    lam_word = [(o, -s) for (o, s) in lam_bb] + [(1, 1)] * w if w >= 0 else [(o, -s) for (o, s) in lam_bb] + [(1, -1)] * (-w)
    cyc = ecycles(mu, e)
    ident = tuple(range(mu))
    x1 = cyc[0]                                   # WLOG rho(x_1) = (1 2 ... e)
    # centralizer of x1 in S_mu and orbit representatives of e-cycles for rho(x_2)
    allperms = [tuple(p) for p in permutations(range(mu))]
    cent = [p for p in allperms if mul(p, x1) == mul(x1, p)]
    seen = set(); reps2 = []
    for c in cyc:
        if c in seen:
            continue
        orb = {conj(c, p) for p in cent}
        seen |= orb
        reps2.append(c)
    total = 0; valid = 0; trans = 0; lam_ok = 0
    classes = {}
    others = [cyc] * (n - 2)
    import itertools
    for x2 in reps2:
        for rest in itertools.product(*others):
            total += 1
            img = {1: x1, 2: x2}
            for i, xi in enumerate(rest):
                img[3 + i] = xi
            ok = True
            for (o, u, v, s) in cross:
                po = img[o]
                img[v] = conj(img[u], inv(po)) if s == 1 else conj(img[u], po)   # v = o^s u o^-s : i^v = i^(o^s u o^-s)
            for (f, init) in closure:
                if img[f] != img[init]:
                    ok = False; break
            if not ok:
                continue
            valid += 1
            gens_top = [img[i] for i in range(1, n + 1)]
            if not transitive(gens_top, mu):
                continue
            trans += 1
            # (Lambda1): rho(lam) = rho(mu)^{2g} on the moved points of rho(mu)=x1
            lam = evaluate(lam_word, img)
            mu2g = power(x1, 2 * g)
            M = [i for i in range(mu) if x1[i] != i]
            if any(lam[i] != mu2g[i] for i in M):
                continue
            lam_ok += 1
            # canonical form up to conjugation
            key = min(tuple(conj(img[i], p) for i in range(1, n + 1)) for p in allperms)
            if key not in classes:
                classes[key] = img
    with open(out, "w") as f:
        f.write("# %s mu=%d e=%d : raw=%d valid=%d transitive=%d lambda_ok=%d classes=%d\n" % (name, mu, e, total, valid, trans, lam_ok, len(classes)))
        a2 = int(sys.argv[8]) if len(sys.argv) > 8 else 0
        f.write('reps.("%s_%d_%d") := rec(name := "%s", mu := %d, e := %d, g := %d, a2 := %d, lam := %s, images := [\n' %
                (name, mu, e, name, mu, e, g, a2, [[o, s] for (o, s) in lam_word]))
        items = list(classes.values())
        for k, img in enumerate(items):
            f.write("  [%s]%s\n" % (", ".join("PermList(%s)" % [i + 1 for i in img[j]] for j in range(1, ngen + 1)), "," if k < len(items) - 1 else ""))
        f.write("]);\n")
    print("%s mu=%d e=%d : raw=%d valid=%d transitive=%d lambda_ok=%d classes=%d -> %s" % (name, mu, e, total, valid, trans, lam_ok, len(classes), out))


if __name__ == "__main__":
    main()
