#!/usr/bin/env python3
"""Step 2: numerical braid monodromy of xi -> (p(xi), q(xi)) w.r.t. the pencil P = c,
Artin right action, Zariski-van Kampen relators, GAP input. Usage: python3 bm_braid.py "<p>" "<q>" name"""
import sys, json, itertools, numpy as np, sympy as sp
xi = sp.symbols('xi')
def setup(pstr, qstr):
    p, q = sp.sympify(pstr), sp.sympify(qstr)
    fp = sp.lambdify(xi, p, 'numpy'); fq = sp.lambdify(xi, q, 'numpy'); dpf = sp.lambdify(xi, sp.diff(p, xi), 'numpy')
    pc = [complex(c) for c in sp.Poly(p, xi).all_coeffs()]
    r = len(pc) - 1
    # critical values: p(critical points) and node values (from bm_setup2 logic, recomputed here)
    et = sp.symbols('eta')
    d1 = sp.cancel((p - p.subs(xi, et)) / (xi - et)); d2 = sp.cancel((q - q.subs(xi, et)) / (xi - et))
    crit = []
    for v in fp(np.roots([complex(c) for c in sp.Poly(sp.diff(p, xi), xi).all_coeffs()])):
        if not any(abs(v - c) < 1e-6 for c in crit): crit.append(v)
    if sp.degree(d1, et) >= 1:
        res = sp.Poly(sp.resultant(d1, d2, et), xi)
        rts = np.roots([complex(c) for c in res.all_coeffs()])
        f1 = sp.lambdify((xi, et), d1, 'numpy'); f2 = sp.lambdify((xi, et), d2, 'numpy')
        for a, b in itertools.combinations(rts, 2):
            if abs(a-b) > 1e-9 and abs(f1(a, b)) < 1e-6 and abs(f2(a, b)) < 1e-6:
                v = fp(a)
                if not any(abs(v - c) < 1e-6 for c in crit): crit.append(v)
    return p, q, fp, fq, dpf, pc, r, crit
def roots_at(pc, c):
    cc = list(pc); cc[-1] = cc[-1] - c
    return np.roots(cc)
def match(prev, new):
    # greedy nearest matching of root lists
    new = list(new); out = []
    for z in prev:
        j = int(np.argmin([abs(z - w) for w in new])); out.append(new.pop(j))
    return np.array(out)
def track(pc, fq, path, r):
    """Follow the r roots of p = c along the discretised path, return list of z-configurations (q-values)."""
    xs = roots_at(pc, path[0]); confs = [fq(xs)]
    for c in path[1:]:
        xs = match(xs, roots_at(pc, c)); confs.append(fq(xs))
    return np.array(confs)  # shape (steps, r), columns = strands
def braid_word(confs, theta=0.3):
    """Crossings of strands in the projection Re(e^{i theta} z). Returns list of +-j (1-based)."""
    rot = np.exp(1j*theta); word = []
    order = list(np.argsort((confs[0]*rot).real))
    for k in range(1, len(confs)):
        z = confs[k]*rot; neworder = list(np.argsort(z.real))
        # bubble from old order to new order, emitting adjacent swaps
        cur = order[:]
        changed = True
        while cur != neworder:
            for j in range(len(cur)-1):
                a, b = cur[j], cur[j+1]
                if z[a].real > z[b].real:  # they must swap
                    # sign: strand a (left) passes strand b (right); + if a has smaller Im at crossing
                    sgn = 1 if z[a].imag < z[b].imag else -1
                    word.append(sgn*(j+1)); cur[j], cur[j+1] = b, a
        order = cur
    return word
def free_reduce(w):
    out = []
    for x in w:
        if out and out[-1] == -x: out.pop()
        else: out.append(x)
    return out
def artin(word_g, b, r):
    """Right Artin action of one braid generator b=+-j on a free-group word (list of +-i)."""
    j = abs(b); out = []
    for x in word_g:
        i, e = abs(x), (1 if x > 0 else -1)
        if b > 0:   # sigma_j: g_j -> g_j g_{j+1} g_j^-1, g_{j+1} -> g_j
            if i == j: img = [j, j+1, -j]
            elif i == j+1: img = [j]
            else: img = [i]
        else:       # sigma_j^-1: g_j -> g_{j+1}, g_{j+1} -> g_{j+1}^-1 g_j g_{j+1}
            if i == j: img = [j+1]
            elif i == j+1: img = [-(j+1), j, j+1]
            else: img = [i]
        out += img if e == 1 else [-y for y in reversed(img)]
    return free_reduce(out)
def act(word_g, braid, r):
    for b in braid: word_g = artin(word_g, b, r)
    return word_g
def burau(word, r, t):
    M = sp.eye(r)
    for b in word:
        j = abs(b); B = sp.eye(r)
        B[j-1, j-1] = 1 - t; B[j-1, j] = t; B[j, j-1] = 1; B[j, j] = 0
        if b < 0: B = B.inv()
        M = M * B
    return sp.simplify(M)
def main(pstr, qstr, name, base=None, eps=0.15, steps=3000):
    p, q, fp, fq, dpf, pc, r, crit = setup(pstr, qstr)
    crit = np.array(crit)
    if base is None:
        R = 1.5*max(1.0, max(abs(c.imag) for c in crit) + max(abs(c.real) for c in crit))
        rng = np.random.default_rng(20260920)
        for _ in range(200):   # generic base: no two critical values collinear with it, paths clear of other critical values
            cand = complex(rng.uniform(-R, R), R*rng.uniform(0.8, 1.2))
            ok = True
            for k, c in enumerate(crit):
                d = c - cand; u = d/abs(d)
                seg = cand + np.linspace(0, abs(d) - eps, 400)*u
                others = np.delete(crit, k)
                if len(others) and abs(seg[:, None] - others[None, :]).min() < 1.5*eps: ok = False; break
            if ok: base = cand; break
        assert base is not None
    # order critical values by argument of (c - base) increasing (counterclockwise star)
    order = np.argsort([np.angle(c - base) for c in crit])
    words = []
    for k in order:
        c = crit[k]; d = (c - base); u = d/abs(d)
        seg = base + np.linspace(0, abs(d) - eps, steps)*u              # straight in
        loop = c - eps*u*np.exp(1j*np.linspace(0, 2*np.pi, steps))       # ccw small circle starting at c - eps u
        path = np.concatenate([seg, loop, seg[::-1]])
        # safety: min distance of the path to OTHER critical values
        others = np.delete(crit, k)
        if len(others): assert min(abs(path[:, None] - others[None, :]).min(axis=1)) > eps*0.9, "path too close to another critical value; move base"
        confs = track(pc, fq, path, r)
        assert np.allclose(np.sort_complex(confs[0]), np.sort_complex(confs[-1]), atol=1e-6), "strands did not return as a set"
        w = free_reduce(braid_word(confs)); words.append(w)
        print(f"  crit {c:.4f}: braid word {w}  (exponent sum {sum(np.sign(w))})")
    total = free_reduce([x for w in words for x in w])
    s = sp.degree(q, xi)
    t = sp.symbols('t')
    Bt = burau(total, r, t); Binf = burau([j for _ in range(s) for j in range(1, r)], r, t)
    print(f"  total exponent sum {sum(np.sign(total))} (expected (r-1)s = {(r-1)*s}); Burau traces equal: {sp.simplify(Bt.trace() - Binf.trace()) == 0}")
    # relators
    rels = []
    for w in words:
        for i in range(1, r+1):
            img = act([i], w, r); rel = free_reduce(img + [-i])
            if rel: rels.append(rel)
    gens = ','.join(f'g{i}' for i in range(1, r+1))
    def gw(rel): return '*'.join((f'g{abs(x)}' if x > 0 else f'g{abs(x)}^-1') for x in rel)
    gap = f'F := FreeGroup({",".join(chr(34)+"g"+str(i)+chr(34) for i in range(1, r+1))});\n' + '\n'.join(f'g{i} := F.{i};' for i in range(1, r+1)) + '\nrels := [' + ', '.join(gw(rl) for rl in rels) + '];\nG := F/rels;\n'
    open(f'G_{name}.g', 'w').write(gap)
    json.dump(dict(name=name, p=pstr, q=qstr, r=r, s=int(s), crit=[[c.real, c.imag] for c in crit[order]], base=[base.real, base.imag], words=words, rels=rels), open(f'braid_{name}.json', 'w'), indent=1)
    print(f"  {len(rels)} relators written to G_{name}.g")
if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
