#!/usr/bin/env python3
r"""Combinatorial transport of fibre words along base paths (braid/Hurwitz).

For a base path gamma from x_a to x_b the map Phi_gamma: F_{x_a} -> F_{x_b}
on standard loops (basepoint R far above, cuts straight down from each
strand, loops labelled by strand identity) is a substitution obtained from
the sequence of real-order swaps of adjacent strands.  Convention is fixed
by calibration against the bump-isotopy relation words (calibrate()).

A tube loop  omega_j * tube(gamma) * omega_k^{-1}  has class u with
    h_gamma(g_j) = u g_k u^{-1}     (u read off as the first half of the
                                     freely reduced conjugate word).
A journey  omega_j * tube(g1) * Lambda_1 * tube(g2) * ... * omega_k^{-1}
with fibre loops Lambda_i (words in the standard loops of the fibre x_i)
has class   W = h_{g_m}( ... h_{g_2}( h_{g_1}(1) u_1 Lambda_1 ) u_2 ... ) u_m.
The winding of the tube point about its own strand (framing) is a right
factor g_k^m and is immaterial for every set computed downstream.
"""
import cmath, math, json
from zvk_two_cubics import roots_at, match, mindist, X0

def reduce_word(w):
    red = []
    for g in w:
        if red and red[-1] == -g: red.pop()
        else: red.append(g)
    return red
def inv(w): return [-g for g in reversed(w)]
def subst(h, w):
    """apply substitution h: {a: word} (a=1..4) to word w."""
    out = []
    for g in w:
        out += h[g] if g > 0 else inv(h[-g])
    return reduce_word(out)
def compose(h2, h1):
    """(h2 o h1)(g) = h2(h1(g))."""
    return {a: subst(h2, h1[a]) for a in h1}

CONV = {"sigma": 0, "order": 0}   # set by calibrate()

def swap_subst(a, b, below):
    """Strands a (left) and b (right) exchange real order; `below` = a passes
    below b.  Old standard loops expressed in the new ones (derived by
    dragging the vertical arcs; CONV["sigma"]=1 flips the derived rule)."""
    ident = {1: [1], 2: [2], 3: [3], 4: [4]}
    if below != bool(CONV["sigma"]):
        ident[a] = [b, a, -b]          # a passed below b moving right
    else:
        ident[b] = [-a, b, a]          # b passed below a moving left
    return ident

TILT = cmath.exp(-0.13j)     # generic cut direction; start/end fibres unaffected
def track(path, nmin=400):
    """Strand tracking along path; returns list of swap events (a, b, below)
    with a the strand initially left, and final strand positions."""
    strands = roots_at(path(0.0)); events = []
    t = 0.0
    def order(s): return sorted(range(4), key=lambda i: (s[i] * TILT).real)
    while t < 1.0:
        dt = min(1.0 / nmin, 1.0 - t)
        while True:
            xn = path(min(t + dt, 1.0)); cand = roots_at(xn)
            new, d = match(strands, cand)
            o1, o2 = order(strands), order(new)
            diff = [i for i in range(4) if o1[i] != o2[i]]
            small = d < 0.2 * mindist(strands)
            pairs = []
            ok = small
            k = 0
            while ok and k < len(diff):
                if k + 1 < len(diff) and diff[k + 1] == diff[k] + 1 and o1[diff[k]] == o2[diff[k + 1]] and o1[diff[k + 1]] == o2[diff[k]]:
                    pairs.append(diff[k]); k += 2
                else: ok = False
            if ok: break
            dt /= 2
            assert dt > 1e-12, "cannot separate swaps"
        for i in pairs:
            a, b = o1[i], o1[i + 1]
            ima = ((strands[a] + new[a]) * TILT).imag / 2; imb = ((strands[b] + new[b]) * TILT).imag / 2
            assert abs(ima - imb) > 1e-9, "strands meet"
            events.append((a + 1, b + 1, ima < imb))
        strands = new; t = min(t + dt, 1.0)
    return events, strands

def transport(path):
    """Substitution h_gamma: standard loops at start -> words at end."""
    events, final = track(path)
    h = {1: [1], 2: [2], 3: [3], 4: [4]}
    for (a, b, below) in events:
        s = swap_subst(a, b, below)
        h = compose(s, h) if CONV["order"] == 0 else compose(h, s)
    # relabel end-fibre loops by principal-branch ids of roots_at(end)
    ends = roots_at(path(1.0))
    pi = {a + 1: min(range(4), key=lambda i: abs(ends[i] - final[a])) + 1 for a in range(4)}
    assert sorted(pi.values()) == [1, 2, 3, 4]
    rel = lambda w: [pi[g] if g > 0 else -pi[-g] for g in w]
    return {a: rel(h[a]) for a in h}, pi

def conj_root(w):
    """w freely reduced = u g u^-1 ; return (u, g)."""
    w = reduce_word(w)
    assert len(w) % 2 == 1, ("not a conjugate of a generator", w)
    n = len(w) // 2
    assert w[:n] == inv(w[n + 1:]), ("not of the form u g u^-1", w)
    return w[:n], w[n]

def calibrate(relations):
    """relations: {(name, j): word Phi_gamma(g_j)} from bumps, with loops dict."""
    from zvk_two_cubics import circle_path, seg_path, concat
    LOOPS = {
     "x=1":  circle_path(1.0, 0.1, math.pi, 3*math.pi),
     "x=0":  circle_path(0.0, 0.9, 0.0, 2*math.pi),
     "x=1.5": concat([circle_path(1.0,0.1,math.pi,0.0), seg_path(1.1,1.4), circle_path(1.5,0.1,math.pi,3*math.pi), seg_path(1.4,1.1), circle_path(1.0,0.1,0.0,math.pi)]),
     "x=-3": concat([circle_path(0.0,0.9,0.0,math.pi), seg_path(-0.9,-2.85), circle_path(-3.0,0.15,0.0,2*math.pi), seg_path(-2.85,-0.9), circle_path(0.0,0.9,math.pi,0.0)]),
    }
    best = None
    for sg in (0, 1):
        for od in (0, 1):
            CONV["sigma"], CONV["order"] = sg, od
            score = 0; tot = 0
            for name, path in LOOPS.items():
                h, _ = transport(path)
                for j in range(1, 5):
                    tot += 1
                    if reduce_word(h[j]) == reduce_word(relations[(name, j)]): score += 1
            print("convention sigma=%d order=%d : %d/%d relation words match" % (sg, od, score, tot))
            if best is None or score > best[0]: best = (score, sg, od)
    CONV["sigma"], CONV["order"] = best[1], best[2]
    return best

def tube_class(pieces):
    """pieces: list of ('tube', j, path) | ('fibre', word_in_standard_loops).
    Strand ids are tracked; returns the word of the loop at R."""
    W = []; cur_id = pieces[0][1]
    for p in pieces:
        if p[0] == 'tube':
            j, path = p[1], p[2]
            h, pi = transport(path)
            u, g = conj_root(h[j])
            assert g > 0, ("negative middle letter", h[j])
            W = reduce_word(subst(h, W) + u)
            cur_id = g
        else:
            W = reduce_word(W + p[1])
    return W

if __name__ == "__main__":
    rel = json.load(open("relations.json"))
    relations = {(k.split("|")[0], int(k.split("|")[1])): v for k, v in rel.items()}
    best = calibrate(relations)
    print("chosen convention:", CONV, "score", best[0])
    json.dump(CONV, open("hurwitz_convention.json", "w"))
