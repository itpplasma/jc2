"""Small presentation of a braid-closure knot group from the braid MONODROMY
(Artin action on the free group F_n), independent of the Wirtinger-arc
expansion used in bb3/bb4. n generators (one per strand), n relations
(one redundant), instead of n + 4*(#crossings) generators.

sigma_j : x_j -> x_j x_{j+1} x_j^{-1},  x_{j+1} -> x_j   (others fixed)
sigma_j^{-1}: x_j -> x_{j+1},  x_{j+1} -> x_{j+1}^{-1} x_j x_{j+1}
Composition convention: apply letters of the word LEFT TO RIGHT to the
current images of x_1..x_n (standard mapping-class/Artin action on F_n
used to present braid-closure groups).
"""
from sage.all import FreeGroup


def cable_word(s, a):
    # (2,a)-cable of T(2,s) as a closed braid on 4 strands: (s2 s1 s3 s2)^s * s1^(a-2s)
    base = [2, 1, 3, 2] * s
    tail = [1] * (a - 2 * s) if a - 2 * s >= 0 else [-1] * (2 * s - a)
    return base + tail


def braid_group_presentation(n, word):
    F = FreeGroup(n)
    gens = F.gens()
    images = list(gens)

    def apply_gen(j, images):
        # j: 1-indexed braid generator index, positive = sigma_j, negative = sigma_j^{-1}
        idx = abs(j) - 1  # 0-indexed strand position of x_j
        new_images = list(images)
        if j > 0:
            xj, xj1 = images[idx], images[idx + 1]
            new_images[idx] = xj * xj1 * xj**-1
            new_images[idx + 1] = xj
        else:
            xj, xj1 = images[idx], images[idx + 1]
            new_images[idx] = xj1
            new_images[idx + 1] = xj1**-1 * xj * xj1
        # substitute into every OTHER image too (they may reference x_idx, x_idx+1)
        sub = {gens[idx]: new_images[idx], gens[idx + 1]: new_images[idx + 1]}
        out = []
        for k, im in enumerate(new_images):
            if k in (idx, idx + 1):
                out.append(im)
            else:
                out.append(im)
        return out

    # We must substitute consistently: represent images as words in ORIGINAL
    # generators x_1..x_n throughout, updating via free-group homomorphism.
    for j in word:
        idx = abs(j) - 1
        xj, xj1 = images[idx], images[idx + 1]
        if j > 0:
            new_xj, new_xj1 = xj * xj1 * xj**-1, xj
        else:
            new_xj, new_xj1 = xj1, xj1**-1 * xj * xj1
        images[idx], images[idx + 1] = new_xj, new_xj1

    relators = [gens[i] * images[i]**-1 for i in range(n)]
    return F, relators


if __name__ in ("__main__", "sage.all"):
    import sys
    s, a = int(sys.argv[1]), int(sys.argv[2])
    word = cable_word(s, a)
    F, rels = braid_group_presentation(4, word)
    print("word length", len(word))
    for r in rels:
        print(r)
