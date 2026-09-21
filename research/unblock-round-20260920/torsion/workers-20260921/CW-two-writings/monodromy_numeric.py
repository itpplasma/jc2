#!/usr/bin/env python3
"""Numerical monodromy oracle for the two-writings identity (i).

Independent of the exact Sage place data: sheets over v are tracked by
root continuation along explicit loops; permutations are read off.
Convention: perm[i] = sheet reached by lifting the loop from sheet i;
for a concatenation gamma then delta: perm(gamma*delta)[i] = perm(delta)[perm(gamma)[i]].
Geometric basis at base point v0 = 3i: for each branch point v_j the loop
 seg(v0 -> c_j) . circle_j (ccw, radius r) . seg(c_j -> v0), c_j the point of
 the circle nearest to v0.  Large circle: |v| = 3 from v0, ccw.
The identity tested: perm(large circle) == product of the loops in the
cyclic order of the arguments of (v_j - v0) (both orientations tried; the
matching order is reported).  Cycle types are order-independent.

Control A: fibre of F_A = (x*y*(y-1), y^3/3 - y^2/2) over P = 1, sheets =
  roots of y^3 - (3/2) y^2 - 3 v (y in {0,1} removed = escaping sheets).
  Branch points = D-points {0, -1/6} only.  Expect: transposition at each,
  product = 3-cycle = large circle (pole partition (3)).
Control F2: fibre of F_2 = (g^2 + y, g^3) over P = 1 in the (g,x) model
  g^3 = v, x^3 (g^2 - 1) + x - g = 0 (9 sheets).  Branch points: D-points
  {+1,-1} (escape 2-cycles), v = 0 (three 3-cycles), four simple critical
  values v = g^3 with 27 g^4 - 27 g^2 + 4 = 0.  Expect: large circle = 9-cycle
  = product over ALL seven points; the D-only product is NOT a 9-cycle.
"""
import numpy as np, sys, itertools, cmath
np.random.seed(0)
ok = True
def check(label, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + label); ok = ok and cond

def ctype(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen: continue
        c, j = 0, i
        while j not in seen: seen.add(j); c += 1; j = p[j]
        out.append(c)
    return tuple(sorted(out, reverse=True))

def compose_seq(perms):
    """product of loops in the given order (first loop first)."""
    n = len(perms[0]); cur = list(range(n))
    for p in perms:
        cur = [p[c] for c in cur]
    return tuple(cur)

def track(fibre, path, n_steps=4000):
    """fibre(v) -> array of sheet points (complex vectors); track along path(t), t in [0,1].
    Returns permutation: index of final sheet nearest to initial ordering."""
    pts0 = fibre(path(0.0)); n = len(pts0)
    cur = pts0.copy(); t = 0.0; dt = 1.0 / n_steps
    while t < 1.0 - 1e-15:
        t1 = min(1.0, t + dt)
        new = fibre(path(t1))
        # nearest-neighbour matching with injectivity + separation check
        d = np.abs(cur[:, None] - new[None, :])
        idx = d.argmin(axis=1)
        sep = np.min(np.abs(new[:, None] - new[None, :]) + np.eye(n) * 1e9)
        moved = np.max(d[np.arange(n), idx])
        if len(set(idx)) < n or moved > 0.3 * sep:
            dt /= 2
            if dt < 1e-9: raise RuntimeError("step too small")
            continue
        cur = new[idx]; t = t1; dt = min(dt * 1.5, 1.0 / n_steps)
    final = cur
    d = np.abs(final[:, None] - pts0[None, :])
    perm = tuple(int(i) for i in d.argmin(axis=1))
    assert sorted(perm) == list(range(n)), "final matching not a permutation"
    return perm

def loops(v0, bpts, r, R):
    """geometric basis and large circle as parametrized paths"""
    def loop(vj):
        u = (v0 - vj) / abs(v0 - vj); c = vj + r * u
        def path(t):
            if t < 1/3: s = 3 * t; return v0 + (c - v0) * s
            if t < 2/3: s = 3 * (t - 1/3); return vj + r * u * cmath.exp(2j * cmath.pi * s)
            s = 3 * (t - 2/3); return c + (v0 - c) * s
        return path
    def big(t): return R * cmath.exp(1j * (cmath.pi / 2 + 2 * cmath.pi * t))
    return [loop(b) for b in bpts], big

def run(name, fibre, bpts, labels, r, expect_big=None, dpoints=None):
    print(f"== {name} ==")
    v0 = 3j; R = 3.0
    assert all(abs(b) < R for b in bpts)
    ls, big = loops(v0, bpts, r, R)
    perms = [track(fibre, l) for l in ls]
    pbig = track(fibre, big)
    for lab, b, p in zip(labels, bpts, perms):
        print(f"  loop around {lab} v={b:.4f}: perm {p} type {ctype(p)}")
    print(f"  large circle: perm {pbig} type {ctype(pbig)}")
    order = sorted(range(len(bpts)), key=lambda j: cmath.phase(bpts[j] - v0))
    prod_fwd = compose_seq([perms[j] for j in order])
    prod_rev = compose_seq([perms[j] for j in reversed(order)])
    print(f"  product in argument order {[labels[j] for j in order]}: {prod_fwd} type {ctype(prod_fwd)}")
    print(f"  product in reverse order: {prod_rev} type {ctype(prod_rev)}")
    match = "increasing-argument" if prod_fwd == pbig else ("decreasing-argument" if prod_rev == pbig else "NONE")
    check(f"{name}: large circle equals the ordered product of ALL local monodromies (order: {match})", match != "NONE")
    if expect_big is not None:
        check(f"{name}: large-circle cycle type = pole partition {expect_big}", ctype(pbig) == expect_big)
    if dpoints is not None:
        dl = [j for j in order if labels[j] in dpoints]
        pd = compose_seq([perms[j] for j in dl])
        print(f"  D-only product (labels {[labels[j] for j in dl]}): type {ctype(pd)}")
        return pbig, pd, perms
    return pbig, None, perms

# ---------------- Control A -----------------
def fibreA(v):
    return np.roots([1.0, -1.5, 0.0, -3.0 * v]).astype(complex)
pbig, pd, perms = run("Control A (fibrewise etale, non-Keller): mu=3", fibreA,
                      [0.0 + 0j, -1/6 + 0j], ["D:v=0", "D:v=-1/6"], r=0.04,
                      expect_big=(3,), dpoints=["D:v=0", "D:v=-1/6"])
check("A: both D-point monodromies are transpositions (escape length 2 each, exact Sage data)", all(ctype(p) == (2, 1) for p in perms))
check("A: D-only product = large circle (the two-writings identity holds)", ctype(pd) == (3,))
# mutation: replace one local monodromy by the identity ("retain" the escaping pair)
mut = compose_seq([perms[0], tuple(range(3))])
check("A mutation: dropping one D-point monodromy breaks the identity (type becomes (2,1))", ctype(mut) != (3,))

# ---------------- Control F2 -----------------
a = 1.0
# sheets are pairs (g,x); embedded as g + (0.7+0.3i) x (a generic linear functional keeps the 9 points separated)
def fibreF2(v):
    out = []
    for k in range(3):
        g = abs(v) ** (1/3) * cmath.exp(1j * (cmath.phase(v) + 2 * cmath.pi * k) / 3)
        xs = np.roots([g * g - a, 0.0, 1.0, -g])
        for xr in xs: out.append(g + (0.7 + 0.3j) * xr)
    return np.array(out, dtype=complex)
gg = np.roots([27.0, 0.0, -27.0 * a, 0.0, 4.0])
crit = sorted([complex(g ** 3) for g in gg], key=lambda z: z.real)
bpts = [0.0 + 0j, 1.0 + 0j, -1.0 + 0j] + crit
labels = ["v=0", "D:v=+1", "D:v=-1"] + [f"crit{j}" for j in range(4)]
print("  F2 branch points:", [f"{b:.4f}" for b in bpts])
minsep = min(abs(p - q) for p, q in itertools.combinations(bpts, 2))
pbig, pd, perms = run("Control F2 (non-Keller, Q|_G has critical points): mu=9", fibreF2, bpts, labels,
                      r=0.3 * minsep, expect_big=(9,), dpoints=["D:v=+1", "D:v=-1"])
check("F2: v=0 monodromy is three 3-cycles", ctype(perms[0]) == (3, 3, 3))
check("F2: both D-point monodromies are transpositions (escape length 2, exact Sage data)", ctype(perms[1]) == (2,) + (1,) * 7 and ctype(perms[2]) == (2,) + (1,) * 7)
check("F2: the four critical values give transpositions", all(ctype(p) == (2,) + (1,) * 7 for p in perms[3:]))
check("F2: the D-only product is NOT the large circle (two-writings identity fails without fibrewise etaleness)", ctype(pd) != (9,))
print("SUMMARY:", "ALL_NUMERIC_CONTROLS_PASS" if ok else "SOME_NUMERIC_CONTROL_FAILED")
sys.exit(0 if ok else 1)
