"""Clean-room audit of the R1-k38 full-factorisation packet.

This file deliberately does not import artin.py, make_data.py, fold_controls.py,
or gap_checks.g.  Words are tuples and the right Artin action, cocycle
certificates, normal-closure directions, and a finite permutation mutation
control are reconstructed here.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def red(word):
    out = []
    for a in word:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def inv(word):
    return tuple(-a for a in reversed(word))


def mul(*words):
    out = ()
    for word in words:
        out = red(out + tuple(word))
    return out


def conj(u, word):
    return mul(u, word, inv(u))


def power(word, exponent):
    if exponent < 0:
        return power(inv(word), -exponent)
    out = ()
    for _ in range(exponent):
        out = mul(out, word)
    return out


def elementary(n, index, sign):
    """Images of the free generators under the Sage/right Artin letter."""
    image = {j: (j,) for j in range(1, n + 1)}
    if sign == 1:
        image[index] = (index, index + 1, -index)
        image[index + 1] = (index,)
    else:
        image[index] = (index + 1,)
        image[index + 1] = (-(index + 1), index, index + 1)
    return image


def apply_image(image, word):
    out = ()
    for a in word:
        part = image[a] if a > 0 else inv(image[-a])
        out = mul(out, part)
    return out


def act(n, word, braid):
    out = tuple(word)
    for letter in braid:
        out = apply_image(elementary(n, abs(letter), 1 if letter > 0 else -1), out)
    return out


def dword(n, braid, word):
    return mul(inv(word), act(n, word, braid))


def split_conjugate(word):
    """Return (positive generator, prefix) if word=prefix*g*prefix^-1."""
    left, right = 0, len(word) - 1
    while left < right and word[left] == -word[right]:
        left += 1
        right -= 1
    if left != right or not word or word[left] < 0:
        return None
    return word[left], tuple(word[:left])


def local_relator(first, second, exponent):
    W = mul(first, second)
    if exponent % 2:
        h = (exponent - 1) // 2
        return mul(inv(second), power(W, h), first, power(W, -h))
    h = exponent // 2
    return mul(inv(first), power(W, -h), first, power(W, h))


def d_certificate(braid, word):
    """D(word)=product conjugates of D(g_i), independently reconstructed."""
    certificate = []
    for letter in word:
        # D(uv)=v^-1 D(u) v D(v), with v the current letter.
        certificate = [(mul((-letter,), u), k, e)
                       for u, k, e in certificate]
        if letter > 0:
            certificate.append(((), letter, 1))
        else:
            certificate.append(((-letter,), -letter, -1))
    return certificate


def eval_certificate(certificate, base):
    out = ()
    for u, k, exponent in certificate:
        out = mul(out, conj(u, base[k] if exponent == 1 else inv(base[k])))
    return out


def standard_relator_data(n, alpha, strands, exponent):
    first, second = strands
    r = local_relator((first,), (second,), exponent)
    W = (first, second)
    D = {k: dword(n, alpha, (k,)) for k in range(1, n + 1)}
    if exponent % 2:
        base = {
            second: ((), 1),
            first: ((second,), -1),
        }
        reverse = ((), second, 1)
    else:
        h = exponent // 2
        base = {
            first: (power(W, h), -1),
            second: (mul((-second,), power(W, h)), 1),
        }
        reverse = (inv(power(W, h)), first, -1)
    for k, (u, e) in base.items():
        assert D[k] == conj(u, power(r, e))
    for k in range(1, n + 1):
        if k not in strands:
            assert D[k] == ()
    return r, base, reverse


def transported_certificate(certificate, braid):
    return [(act(max_letter(braid), u, braid), k, e)
            for u, k, e in certificate]


def max_letter(word):
    return max((abs(a) for a in word), default=0)


def substitute_with_relator(certificate, base, relator):
    out = ()
    for u, k, e in certificate:
        if k not in base:
            continue
        u0, e0 = base[k]
        out = mul(out, conj(mul(u, u0), power(relator, e * e0)))
    return out


def check_normal_closure_piece(n, beta, alpha, gamma, strands, exponent):
    """Check both N_beta <= <<r_piece>> and <<r_piece>> <= N_beta."""
    ginv = inv(gamma)
    r, base, reverse = standard_relator_data(n, alpha, strands, exponent)
    r_piece = act(n, r, ginv)
    full_base = {j: dword(n, beta, (j,)) for j in range(1, n + 1)}

    # Forward direction: each D_beta(g_j) is a product of conjugates of
    # r_piece, using D_alpha(g_j.gamma) and the standard local identities.
    for j in range(1, n + 1):
        h = act(n, (j,), gamma)
        c = d_certificate(alpha, h)
        assert eval_certificate(c, {
            k: dword(n, alpha, (k,)) for k in range(1, n + 1)
        }) == dword(n, alpha, h)
        local_product = substitute_with_relator(c, base, r)
        assert local_product == dword(n, alpha, h)
        assert act(n, local_product, ginv) == full_base[j]
        # Every factor becomes a conjugate of r_piece under gamma^-1.
        transported = []
        for u, k, e in c:
            if k not in base:
                continue
            u0, e0 = base[k]
            transported.append((act(n, mul(u, u0), ginv), e * e0))
        product = ()
        for u, e in transported:
            product = mul(product, conj(u, power(r_piece, e)))
        assert product == full_base[j]

    # Reverse direction: r_piece is a conjugate of one D_beta(X_k), and
    # D_beta(X_k) is a product of conjugates of the full D_beta(g_j).
    u0, k0, e0 = reverse
    X = act(n, (k0,), ginv)
    assert r_piece == conj(act(n, u0, ginv), power(dword(n, beta, X), e0))
    c = d_certificate(beta, X)
    assert eval_certificate(c, full_base) == dword(n, beta, X)
    terms = c if e0 == 1 else [(u, k, -e) for u, k, e in reversed(c)]
    expanded = eval_certificate(terms, full_base)
    assert r_piece == conj(act(n, u0, ginv), expanded)


def load(name):
    data = json.loads((ROOT / "data" / f"{name}_bm.json").read_text())
    cert = json.loads((ROOT / "data" / f"{name}_cert.json").read_text())
    return data, cert


def check_factorisation(name):
    bm, cert = load(name)
    n = bm["n"]
    assert cert["n"] == n
    full, permutations, cocycles = [], [], []
    for beta in bm["braids"]:
        beta = tuple(beta)
        row_perm, row_cocycle = [], []
        for j in range(1, n + 1):
            image = act(n, (j,), beta)
            split = split_conjugate(image)
            assert split is not None
            k, c = split
            full.append(mul((-j,), image))
            row_perm.append(k)
            row_cocycle.append(c)
        permutations.append(row_perm)
        cocycles.append(row_cocycle)
    assert full == [tuple(x) for x in cert["rels_full"]]
    assert permutations == cert["braid_perm"]
    assert [[list(c) for c in row] for row in cocycles] == cert["braid_conj"]

    piece_relators = []
    for piece, cert_piece in zip(bm["pieces"], cert["pieces"]):
        beta = tuple(bm["braids"][piece["braid"] - 1])
        alpha = tuple(piece["alpha"])
        gamma = tuple(piece["gamma"])
        # Check the braid factorisation on every free generator, not just one.
        for j in range(1, n + 1):
            assert act(n, (j,), beta) == act(n, (j,), gamma + alpha + inv(gamma))
        strands = tuple(piece["strands"])
        X = [act(n, (k,), inv(gamma)) for k in strands]
        split = [split_conjugate(x) for x in X]
        assert all(item is not None for item in split)
        S = [item[0] for item in split]
        V = [list(item[1]) for item in split]
        exponent = piece["expsum"]
        r_piece = local_relator(X[0], X[1], exponent)
        piece_relators.append(r_piece)
        assert X == [tuple(x) for x in cert_piece["X"]]
        assert S == cert_piece["S"]
        assert V == cert_piece["v"]
        assert tuple(piece["alpha"]) == tuple(cert_piece["alpha"])
        assert tuple(piece["gamma"]) == tuple(cert_piece["gamma"])
        check_normal_closure_piece(n, beta, alpha, gamma, strands, exponent)
    assert piece_relators == [tuple(x) for x in cert["rels_pieces"]]
    return len(full), len(piece_relators)


def compose(a, b):
    # Composition convention for permutation words; consistency is all that
    # is needed for relator and orbit checks.
    return tuple(a[b[i]] for i in range(len(a)))


def perm_inverse(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def perm_eval(word, generators):
    identity = tuple(range(len(generators[0])))
    inverses = [perm_inverse(g) for g in generators]
    out = identity
    for a in word:
        out = compose(out, generators[a - 1] if a > 0 else inverses[-a - 1])
    return out


def orbit(generators):
    if not generators:
        return {0}
    all_generators = list(generators) + [perm_inverse(g) for g in generators]
    seen, pending = {0}, [0]
    while pending:
        x = pending.pop()
        for g in all_generators:
            y = g[x]
            if y not in seen:
                seen.add(y)
                pending.append(y)
    return seen


def word_conjugate(u, word):
    return mul(u, word, inv(u))


def tube_and_mutation_words(cert):
    bad = [pc for pc in cert["pieces"] if pc["expsum"] >= 3]
    assert [pc["S"] for pc in bad] == [[2, 3], [3, 1]]
    tube, far = [], []
    for pc in bad:
        k = pc["S"].index(3)
        v = tuple(pc["v"][k])
        tube.extend(word_conjugate(inv(v), tuple(x)) for x in pc["X"])
        far.extend(tuple(x) for x in pc["X"])
    A8, A2 = bad
    k = A2["S"].index(3)
    v = tuple(A2["v"][k])
    K2 = [word_conjugate(inv(v), tuple(x)) for x in A2["X"]]
    wrong = tube[:2] + [word_conjugate((1, 2), w) for w in K2]
    return tube, far, wrong


def find_degree_four_controls(cert):
    """Find an actual degree-four action, independently, for mutations."""
    rels = [tuple(r) for r in cert["rels_full"]]
    tube, far, wrong = tube_and_mutation_words(cert)
    identity = (0, 1, 2, 3)
    permutations = list(itertools.permutations(range(4)))
    found = {}
    for generators in itertools.product(permutations, repeat=3):
        if len(orbit(generators)) != 4:
            continue
        if any(perm_eval(r, generators) != identity for r in rels):
            continue
        for label, words in (("far", far), ("wrong-frame", wrong)):
            if label not in found:
                subgroup = [perm_eval(w, generators) for w in words]
                if len(orbit(subgroup)) < 4:
                    found[label] = (generators, len(orbit(subgroup)))
        if len(found) == 2:
            break
    assert set(found) == {"far", "wrong-frame"}
    for generators, bad_orbit in found.values():
        assert len(orbit(generators)) == 4
        assert len(orbit([perm_eval(w, generators) for w in tube])) == 4
        assert bad_orbit == 3
    return found


def generic_theorem_controls():
    """Exercise Theorem 2.1 beyond the four packet factorisations."""
    tested = 0
    for n in (3, 4, 5):
        for first in range(1, n):
            for exponent in range(1, 9):
                alpha = (first,) * exponent
                gamma = tuple(((-1 if j % 3 == 0 else 1) * (j % (n - 1) + 1))
                              for j in range(1, n + 3))
                beta = gamma + alpha + inv(gamma)
                check_normal_closure_piece(
                    n, beta, alpha, gamma, (first, first + 1), exponent
                )
                tested += 1
    return tested


def main():
    # Basic convention controls.
    assert act(2, (1,), (1,)) == (1, 2, -1)
    assert act(2, (2,), (1,)) == (1,)
    assert act(2, act(2, (1,), (1,)), (-1,)) == (1,)

    counts = {}
    for name in ("K38n", "c295", "R295", "K38y"):
        counts[name] = check_factorisation(name)

    cert = load("K38n")[1]
    tube, far, wrong = tube_and_mutation_words(cert)
    assert tube == [(2,), (3,), (3,), (-2, -3, -2, 1, 2, 3, 2)]
    assert far == [(2,), (3,), (-3, -2, -1, 2, 3, -2, 1, 2, 3),
                  (-3, -2, -1, -3, -2, 1, 2, 3, 1, 2, 3)]
    h = (2, 3, 2)
    assert mul(h, tube[3], inv(h)) == (1,)
    assert len(orbit([tuple((0, 1, 2))])) == 1  # empty sanity, not a group claim
    controls = find_degree_four_controls(cert)
    generic = generic_theorem_controls()

    print("PASS_CLEAN_ROOM_K38_ORACLE")
    print("factorisation/full-piece counts:", counts)
    print("K38n tube words:", tube)
    print("degree-four mutation controls:", controls)
    print("generic Theorem 2.1 controls:", generic)
    print("normal-closure directions: forward and reverse exact for all pieces")


if __name__ == "__main__":
    main()
