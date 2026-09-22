#!/usr/bin/env python3
"""Independent small-degree oracle for the frozen SI-bridge-B packet.

This deliberately does not import any packet code.  It rebuilds the braid
Wirtinger propagation, permutation enumeration, and Lambda filter for the
three survivor records used in the packet, and also runs one non-survivor
mutation where the Lambda filter removes a transitive representation.
It is a representation-level oracle; the GAP filling computations are
reported separately in review.md.
"""
from __future__ import annotations

from itertools import combinations, permutations, product
from dataclasses import dataclass
import json
import sys


def compose(p, q):
    # Right action: i^(p*q) = (i^p)^q.
    return tuple(q[p[i]] for i in range(len(p)))


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def power(p, k):
    if k < 0:
        return power(inverse(p), -k)
    r = tuple(range(len(p)))
    while k:
        if k & 1:
            r = compose(r, p)
        p = compose(p, p)
        k >>= 1
    return r


def conjugate(x, p):
    return compose(compose(inverse(p), x), p)


def cycles(mu, e):
    out = []
    for support in combinations(range(mu), e):
        a = support[0]
        for tail in permutations(support[1:]):
            c = (a,) + tail
            p = list(range(mu))
            for u, v in zip(c, c[1:] + c[:1]):
                p[u] = v
            out.append(tuple(p))
    return out


def moved(p):
    return [i for i, j in enumerate(p) if i != j]


def is_transitive(gens, mu):
    seen = {0}
    todo = [0]
    invs = [inverse(g) for g in gens]
    while todo:
        i = todo.pop()
        for g, h in zip(gens, invs):
            for j in (g[i], h[i]):
                if j not in seen:
                    seen.add(j)
                    todo.append(j)
    return len(seen) == mu


@dataclass(frozen=True)
class Diagram:
    n: int
    crossings: tuple
    closures: tuple
    longitude: tuple
    writhe: int


def diagram(n, braid):
    # labels at the current top/bottom positions
    pos = list(range(1, n + 1))
    crossings = []
    labels = n
    for s in braid:
        i = abs(s) - 1
        if s > 0:
            over, under, sign = pos[i], pos[i + 1], 1
        else:
            over, under, sign = pos[i + 1], pos[i], -1
        labels += 1
        new = labels
        crossings.append((over, under, new, sign))
        if s > 0:
            # The over-strand exits at the right position; the new under
            # label exits at the left position in the packet convention.
            pos[i], pos[i + 1] = new, over
        else:
            pos[i], pos[i + 1] = over, new
    closures = tuple((pos[i], i + 1) for i in range(n))
    under = {u: (o, s, v) for o, u, v, s in crossings}
    close = {bottom: top for bottom, top in closures}
    word = []
    label = 1
    starts = set()
    steps = 0
    while True:
        while label in under:
            o, s, v = under[label]
            word.append((o, s))
            label = v
        label = close[label]
        steps += 1
        if label == 1:
            break
        if label in starts or steps > 10 * n:
            raise AssertionError("braid closure is not a knot")
        starts.add(label)
    if steps != n:
        raise AssertionError(f"expected one component, traversed {steps}/{n} tops")
    return Diagram(n, tuple(crossings), closures, tuple(word), sum(braid))


def eval_word(word, images):
    r = tuple(range(len(next(iter(images.values())))))
    for label, sign in word:
        r = compose(r, images[label] if sign > 0 else inverse(images[label]))
    return r


def close_image(images, d):
    for bottom, top in d.closures:
        if images[bottom] != images[top]:
            return False
    return True


def classify(d, mu, e, genus, lambda_sign=+1, lambda_offset=0):
    """Return raw/valid/transitive/Lambda/class counts.

    lambda_sign=+1 tests rho(lambda)=rho(mu)^(+2g), the frozen chi=-1
    convention; lambda_offset is a deliberate exponent mutation.
    """
    all_cycles = cycles(mu, e)
    x1 = all_cycles[0]
    all_perms = list(permutations(range(mu)))
    all_perms = [tuple(p) for p in all_perms]
    centralizer = [p for p in all_perms if compose(p, x1) == compose(x1, p)]
    x2_reps = []
    seen = set()
    for x in all_cycles:
        if x in seen:
            continue
        orbit = {conjugate(x, p) for p in centralizer}
        seen.update(orbit)
        x2_reps.append(x)

    raw = valid = trans = lam_ok = 0
    classes = set()
    rest_cycles = all_cycles
    for x2 in x2_reps:
        for rest in product(rest_cycles, repeat=d.n - 2):
            raw += 1
            img = {1: x1, 2: x2}
            img.update({3 + i: x for i, x in enumerate(rest)})
            good = True
            for over, under, new, sign in d.crossings:
                # new = over^sign * under * over^(-sign)
                want = conjugate(img[under], inverse(img[over])) if sign > 0 else conjugate(img[under], img[over])
                img[new] = want
            if not close_image(img, d):
                continue
            valid += 1
            if not is_transitive([img[i] for i in range(1, d.n + 1)], mu):
                continue
            trans += 1
            lam_word = tuple((o, -s) for o, s in d.longitude)
            lam_word += (tuple((1, 1) for _ in range(d.writhe)) if d.writhe >= 0
                         else tuple((1, -1) for _ in range(-d.writhe)))
            lam = eval_word(lam_word, img)
            target = power(x1, lambda_sign * 2 * genus + lambda_offset)
            M = moved(x1)
            if any(lam[i] != target[i] for i in M):
                continue
            lam_ok += 1
            key = min(tuple(conjugate(img[i], p) for i in range(1, d.n + 1))
                      for p in all_perms)
            classes.add(key)
    return {"raw": raw, "valid": valid, "transitive": trans,
            "lambda_ok": lam_ok, "classes": len(classes)}


def main():
    records = {
        "C23_7_mu7_e4": (diagram(4, [2, 1, 3, 2] * 3 + [1]), 7, 4, 5),
        "C25_5_mu5_e2": (diagram(4, [2, 1, 3, 2] * 5 + [-1] * 5), 5, 2, 6),
        "C25_17_mu5_e2": (diagram(4, [2, 1, 3, 2] * 5 + [1] * 7), 5, 2, 12),
        "mutation_C23_5_mu6_e4": (diagram(4, [2, 1, 3, 2] * 3 + [-1]), 6, 4, 4),
    }
    out = {}
    for name, (d, mu, e, genus) in records.items():
        out[name] = {"frozen": classify(d, mu, e, genus, +1)}
        if name.startswith("mutation"):
            out[name]["wrong_lambda_exponent"] = classify(d, mu, e, genus, +1, 1)
    print(json.dumps(out, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
