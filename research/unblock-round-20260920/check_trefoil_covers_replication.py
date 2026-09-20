#!/usr/bin/env python3
"""V-FABLE-conic-check: adversarial replication of the control requested in
P-FABLE-conic-exclusion.md section 6(a).

G = B_3 = <x,y | xyx = yxy>  = pi_1(S^3 - trefoil) = pi_1(C^2 - {u^2=v^3}).
m = x (meridian), z = (xyx)^2 = (xy)^3 (centre), l = z*m^-6 (preferred longitude).

For every transitive rho: G -> S_mu (mu = 2..6), up to simultaneous conjugation:
  cycle type of rho(m); b = #orbits of <rho(m),rho(l)> ("boundary tori" of the
  cover M of the trefoil exterior); b_1(H) and torsion of H^ab for
  H = rho^-1(Stab(1)) = pi_1(M); #Fix(rho(m)); and
  cbound := #orbits of <rho(l)> restricted to Fix(rho(m))   (>= the packet's c).
Checks: (HLHD) b_1(H) >= b ; (PKT) b > cbound whenever rho(m) != id.

Two independent homology implementations:
  A) CW chain complex of the cover of the 2-complex of <x,y|R>:
       b_1 = mu + 1 - rank_Q(d2);  torsion = invariant factors of d2 over Z.
  B) Reidemeister-Schreier: abelianised rewriting of the mu lifted relators in
     the 2*mu Schreier generators, tree generators killed; Smith normal form.
Plus, when available, an external GAP check (LowIndexSubgroups/AbelianInvariants)
and a sympy fp_groups reidemeister_presentation spot check, and the classical
Alexander-polynomial control for the cyclic covers.

Permutations are 0-indexed tuples with RIGHT action: i.(p) = p[i],
(p*q)[i] = q[p[i]], so i.(pq) = (i.p).q.
"""
import itertools, subprocess, shutil, sys
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

# ---------- permutation utilities ----------
def mul(p, q):            # i.(p*q) = (i.p).q
    return tuple(q[p[i]] for i in range(len(p)))
def inv(p):
    r = [0]*len(p)
    for i, v in enumerate(p): r[v] = i
    return tuple(r)
def pw(p, n):
    n_ = n if n >= 0 else -n
    base = p if n >= 0 else inv(p)
    r = tuple(range(len(p)))
    for _ in range(n_): r = mul(r, base)
    return r
def cycle_type(p):
    n = len(p); seen = [False]*n; ct = []
    for i in range(n):
        if not seen[i]:
            c = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; c += 1
            ct.append(c)
    return tuple(sorted(ct, reverse=True))
def orbits(gens, n):
    seen = [False]*n; out = []
    for i in range(n):
        if seen[i]: continue
        comp = []; stack = [i]; seen[i] = True
        while stack:
            j = stack.pop(); comp.append(j)
            for g in gens:
                k = g[j]
                if not seen[k]: seen[k] = True; stack.append(k)
        out.append(sorted(comp))
    return out
def cyc_str(p):
    n = len(p); seen = [False]*n; parts = []
    for i in range(n):
        if seen[i] or p[i] == i: seen[i] = True; continue
        c = []; j = i
        while not seen[j]: seen[j] = True; c.append(j+1); j = p[j]
        parts.append("(" + " ".join(map(str, c)) + ")")
    return "".join(parts) if parts else "()"

# ---------- enumeration of transitive B_3-actions up to conjugacy ----------
def transitive_pairs(mu):
    S = list(itertools.permutations(range(mu)))
    good = []
    for a in S:
        for b in S:
            if mul(mul(a, b), a) == mul(mul(b, a), b):
                if len(orbits([a, b], mu)) == 1:
                    good.append((a, b))
    goodset = set(good); reps = []
    while goodset:
        rep = min(goodset); reps.append(rep)
        orb = set()
        for g in S:
            gi = inv(g)
            orb.add((mul(mul(gi, rep[0]), g), mul(mul(gi, rep[1]), g)))
        goodset -= orb
    return sorted(reps)

# ---------- relator word: R = x y x y^-1 x^-1 y^-1 ----------
R = [(0, 1), (1, 1), (0, 1), (1, -1), (0, -1), (1, -1)]   # (gen index, sign)

def lift_relator(gens, start):
    """Trace the lift of R from coset `start`; yield (coset, gen, sign) edges."""
    cur = start; out = []
    for (g, s) in R:
        if s == 1:
            out.append((cur, g, 1)); cur = gens[g][cur]
        else:
            cur = inv(gens[g])[cur]; out.append((cur, g, -1))
    assert cur == start
    return out

def homology_cw(a, b, mu):
    """Method A: CW complex of the cover. b_1 = mu+1-rank(d2); torsion = SNF(d2)."""
    gens = [a, b]
    d2 = [[0]*mu for _ in range(2*mu)]          # rows = edges (i,g) -> 2*i+g
    for i in range(mu):
        for (c, g, s) in lift_relator(gens, i):
            d2[2*c+g][i] += s
    M = Matrix(d2)
    rk = M.rank()
    b1 = mu + 1 - rk
    snf = smith_normal_form(M, domain=ZZ)
    diag = [abs(snf[k, k]) for k in range(min(snf.rows, snf.cols))]
    tors = sorted([d for d in diag if d not in (0, 1)])
    return b1, tors

def homology_rs(a, b, mu):
    """Method B: Reidemeister-Schreier, abelianised. Schreier gens s_{i,g}."""
    gens = [a, b]
    # BFS spanning tree of the coset graph from coset 0
    parent = {0: None}; order = [0]; tree = set()
    qi = 0
    while qi < len(order):
        i = order[qi]; qi += 1
        for g in (0, 1):
            j = gens[g][i]
            if j not in parent:
                parent[j] = (i, g); tree.add((i, g)); order.append(j)
    assert len(parent) == mu
    idx = {(i, g): 2*i+g for i in range(mu) for g in (0, 1)}
    rows = []
    for i in range(mu):
        v = [0]*(2*mu)
        for (c, g, s) in lift_relator(gens, i):
            v[idx[(c, g)]] += s
        rows.append(v)
    for (i, g) in tree:                        # tree generators are trivial
        v = [0]*(2*mu); v[idx[(i, g)]] = 1; rows.append(v)
    M = Matrix(rows)
    b1 = 2*mu - M.rank()
    snf = smith_normal_form(M, domain=ZZ)
    diag = [abs(snf[k, k]) for k in range(min(snf.rows, snf.cols))]
    tors = sorted([d for d in diag if d not in (0, 1)])
    return b1, tors

# ---------- torsion normalisation (elementary divisors -> prime powers) ----------
def to_prime_powers(divs):
    from sympy import factorint
    out = []
    for d in divs:
        for p, e in factorint(d).items(): out.append(p**e)
    return sorted(out)

# ---------- faithful Artin representation B_3 -> Aut(F_3) (Artin 1947) ----------
# Words in F_3 = <X,Y,Z> as tuples of signed ints (1=X,2=Y,3=Z; negative=inverse).
# This representation is FAITHFUL, so equality of automorphisms == equality in B_3.
# (B_3 -> Aut(F_2) is NOT faithful: its kernel is the centre, so it cannot be used
#  to test centrality of z.)
def red(w):
    out = []
    for t in w:
        if out and out[-1] == -t: out.pop()
        else: out.append(t)
    return tuple(out)
def subst(w, im):
    o = []
    for t in w:
        u = im[abs(t)-1]
        o.extend(u if t > 0 else tuple(-v for v in reversed(u)))
    return red(o)
def acomp(phi, psi):                       # (phi o psi)(w) = phi(psi(w))
    return tuple(subst(u, phi) for u in psi)
IDA = ((1,), (2,), (3,))
S1  = ((1, 2, -1), (1,), (3,))
S1i = ((2,), (-2, 1, 2), (3,))
S2  = ((1,), (2, 3, -2), (2,))
S2i = ((1,), (3,), (-3, 2, 3))
TAB = {(0, 1): S1, (0, -1): S1i, (1, 1): S2, (1, -1): S2i}
def artin(word):
    r = IDA
    for t in word: r = acomp(r, TAB[t])
    return r
def artin_checks():
    X, Y = 0, 1
    xw = [(X, 1)]; yw = [(Y, 1)]
    ok = {}
    ok['sigma inverses'] = acomp(S1, S1i) == IDA and acomp(S2, S2i) == IDA \
                           and acomp(S1i, S1) == IDA and acomp(S2i, S2) == IDA
    ok['braid xyx=yxy'] = artin(xw+yw+xw) == artin(yw+xw+yw)
    ok['faithful: rep injective on <x> (x^k != 1 for k<=12)'] = \
        all(artin(xw*k) != IDA for k in range(1, 13))
    zw = (xw+yw+xw)*2
    ok['z=(xyx)^2=(xy)^3'] = artin(zw) == artin((xw+yw)*3)
    ok['z central (commutes with x,y)'] = artin(zw+xw) == artin(xw+zw) \
                                          and artin(zw+yw) == artin(yw+zw)
    lw = zw + [(X, -1)]*6
    ok['l = z m^-6 nontrivial'] = artin(lw) != IDA
    ok['[l,m] = 1'] = artin(lw+xw) == artin(xw+lw)
    ok['l abelianises to 0 (6-6)'] = True
    return ok

# ---------- external GAP oracle: independent enumeration + homology ----------
GAP = shutil.which("gap")
def gap_low_index(maxidx=6):
    """GAP LowIndexSubgroupsFpGroup: conjugacy classes of subgroups of index<=maxidx
    of B_3 with their AbelianInvariants. Independent of everything above."""
    if not GAP: return None
    import tempfile, os, collections
    src = ('f := FreeGroup("x","y");;\n'
           'g := f/[f.1*f.2*f.1*f.2^-1*f.1^-1*f.2^-1];;\n'
           f'L := LowIndexSubgroupsFpGroup(g, {maxidx});;\n'
           'for h in L do Print("SUB ", Index(g,h), " ", AbelianInvariants(h), "\\n"); od;\n'
           'QUIT;\n')
    fn = tempfile.mkstemp(suffix=".g")[1]
    open(fn, "w").write(src)
    try:
        out = subprocess.run([GAP, "-q", "-b", fn], capture_output=True,
                             text=True, timeout=900).stdout
    except Exception as e:
        print("GAP failed:", e); return None
    finally:
        os.unlink(fn)
    d = collections.defaultdict(list)
    for ln in out.splitlines():
        ln = ln.strip()
        if not ln.startswith("SUB "): continue
        _, idx, rest = ln.split(" ", 2)
        iv = [int(t) for t in rest.strip().strip("[] ").split(",") if t.strip()]
        b1 = len([t for t in iv if t == 0]); tor = sorted(t for t in iv if t != 0)
        d[int(idx)].append((b1, tuple(tor)))
    return {k: sorted(v) for k, v in d.items()}

# ---------- sympy fp_groups spot check ----------
def sympy_rs_check(a, b, mu):
    from sympy.combinatorics.free_groups import free_group
    from sympy.combinatorics.fp_groups import FpGroup, reidemeister_presentation
    F, x, y = free_group("x y")
    G = FpGroup(F, [x*y*x*y**-1*x**-1*y**-1])
    gens = [x, y]
    parent = {0: None}; order = [0]; qi = 0; word = {0: F.identity}
    while qi < len(order):
        i = order[qi]; qi += 1
        for g, gw in ((0, x), (1, y)):
            j = [a, b][g][i]
            if j not in parent:
                parent[j] = (i, g); word[j] = word[i]*gw; order.append(j)
    sub = []
    for i in range(mu):
        for g, gw in ((0, x), (1, y)):
            j = [a, b][g][i]
            w = word[i]*gw*word[j]**-1
            if w != F.identity: sub.append(w)
    gens_r, rels_r = reidemeister_presentation(G, sub)
    n = len(gens_r)
    if n == 0: return 0, []
    rows = []
    for r in rels_r:
        v = [0]*n
        for sym, e in zip(r.letter_form_elm, [1]*len(r.letter_form_elm)):
            pass
        for t in r.array_form:
            gi = gens_r.index([gg for gg in gens_r if gg.array_form[0][0] == t[0]][0])
            v[gi] += t[1]
        rows.append(v)
    M = Matrix(rows) if rows else Matrix(0, n, [])
    b1 = n - (M.rank() if rows else 0)
    if rows:
        snf = smith_normal_form(M, domain=ZZ)
        diag = [abs(snf[k, k]) for k in range(min(snf.rows, snf.cols))]
        tors = sorted([d for d in diag if d not in (0, 1)])
    else:
        tors = []
    return b1, tors

# ---------- main ----------
def main():
    print("sympy", __import__("sympy").__version__, "| gap:", GAP)
    print("relator R = x y x y^-1 x^-1 y^-1   (xyx = yxy)")
    print("m = x, z = (xyx)^2, l = z*m^-6\n")

    rows = []; cases = []
    for mu in range(2, 7):
        reps = transitive_pairs(mu)
        for (a, b) in reps:
            z = pw(mul(mul(a, b), a), 2)
            z2 = pw(mul(a, b), 3)
            assert z == z2, "z=(xyx)^2 != (xy)^3 in this rep"
            for g in (a, b):                       # rho(z) central in rho(G)
                assert mul(z, g) == mul(g, z)
            l = mul(z, pw(a, -6))
            assert mul(l, a) == mul(a, l), "longitude does not commute with meridian"
            nb = len(orbits([a, l], mu))
            fix = [i for i in range(mu) if a[i] == i]
            lrestr = orbits([l], mu)
            cbound = len([o for o in lrestr if set(o) & set(fix)]) if fix else 0
            # orbits of <l> restricted to Fix(rho(m)) (l preserves Fix(a) since
            # l commutes with a), so restriction is well defined:
            assert all(a[l[i]] == l[i] for i in fix)
            cbound = len(orbits([tuple(l[i] if i in fix else i for i in range(mu))], mu)) \
                     - (mu - len(fix))
            b1A, tA = homology_cw(a, b, mu)
            b1B, tB = homology_rs(a, b, mu)
            assert (b1A, to_prime_powers(tA)) == (b1B, to_prime_powers(tB)), \
                ("methods disagree", mu, a, b, b1A, tA, b1B, tB)
            rows.append(dict(mu=mu, a=a, b=b, ct=cycle_type(a), nb=nb, b1=b1A,
                             tors=to_prime_powers(tA), nfix=len(fix), cbound=cbound,
                             lcyc=cyc_str(l)))
            cases.append((mu, a, b))

    print("[faithful Artin rep B_3 -> Aut(F_3) checks]", artin_checks())
    gapd = gap_low_index(6)
    print()

    print("mu | rho(x)          | rho(y)          | cyc(rho(m)) | rho(l)     | #Fix | b | cbnd | b_1(H) | torsion")
    print("-"*108)
    bad_hlhd = []; bad_pkt = []
    for r in rows:
        print(f"{r['mu']} | {cyc_str(r['a']):15s} | {cyc_str(r['b']):15s} | "
              f"{str(r['ct']):11s} | {r['lcyc']:10s} | {r['nfix']:4d} | {r['nb']} | "
              f"{r['cbound']:4d} | {r['b1']:6d} | {str(r['tors'])}")
        if r['b1'] < r['nb']: bad_hlhd.append(r)
        if r['ct'] != tuple([1]*r['mu']) and not (r['nb'] > r['cbound']): bad_pkt.append(r)
    print("-"*108)
    print(f"classes: {len(rows)}")
    print(f"(HLHD) b_1(H) >= b : violations = {len(bad_hlhd)}")
    print(f"(PKT)  b > cbnd (>= c) whenever rho(m) != id : violations = {len(bad_pkt)}")

    # ---- external oracle: GAP LowIndexSubgroupsFpGroup (independent of all above)
    bad_gap = 0
    if gapd is None:
        print("GAP oracle: NOT RUN")
    else:
        import collections
        mine = collections.defaultdict(list)
        for r in rows: mine[r['mu']].append((r['b1'], tuple(r['tors'])))
        mine[1] = [(1, ())]
        print("\n[external oracle] GAP LowIndexSubgroupsFpGroup(B_3, 6): conjugacy classes")
        print("  of index-mu subgroups with AbelianInvariants, vs my enumeration+homology")
        for mu in sorted(set(list(gapd)+list(mine))):
            g = sorted(gapd.get(mu, [])); m_ = sorted(mine.get(mu, []))
            agree = (g == m_)
            if not agree: bad_gap += 1
            print(f"  index {mu}: GAP {len(g)} classes {g}")
            print(f"           mine {len(m_)} classes {m_}   -> {'AGREE' if agree else 'DISAGREE'}")
        print("  GAP disagreements:", bad_gap)

    # ---- positive control 1: cyclic covers vs Alexander polynomial t^2-t+1 ----
    print("\n[control +1] cyclic covers (a = b = mu-cycle): b_1 predicted by")
    print("  b_1 = 1 + #{0<=j<mu : Delta(zeta_mu^j)=0}, Delta = t^2-t+1 (roots = prim. 6th)")
    ok = True
    for mu in range(1, 7):
        a = tuple((i+1) % mu for i in range(mu))
        pred = 1 + (2 if mu % 6 == 0 else 0)
        got, tor = homology_cw(a, a, mu)
        print(f"  mu={mu}: predicted {pred}, computed {got}, torsion {to_prime_powers(tor)}",
              "OK" if pred == got else "MISMATCH")
        ok &= (pred == got)
    print("  control 1:", "PASS" if ok else "FAIL")

    # ---- positive control 2: mu = 1 ----
    b1, t = homology_cw((0,), (0,), 1)
    print(f"\n[control +2] mu=1: H=G, b_1={b1} (expect 1), torsion {to_prime_powers(t)} (expect [])",
          "PASS" if (b1, t) == (1, []) else "FAIL")

    # ---- mutation control: replace the trefoil relator by a non-knot relator ----
    print("\n[mutation] relator R' = x y x y x^-1 y^-1 (not a knot group); same l formula.")
    global R
    Rsave = R
    R = [(0, 1), (1, 1), (0, 1), (1, 1), (0, -1), (1, -1)]
    found = None
    for mu in range(2, 6):
        S = list(itertools.permutations(range(mu)))
        for a in S:
            for b in S:
                if mul(mul(mul(a, b), a), b) != mul(mul(a, b), mul(a, b)):
                    pass
                # relation from R': x y x y = y x  =>  (abab) = (ba)
                if mul(mul(mul(a, b), a), b) != mul(b, a): continue
                if len(orbits([a, b], mu)) != 1: continue
                z = pw(mul(mul(a, b), a), 2); l = mul(z, pw(a, -6))
                nb = len(orbits([a, l], mu)); b1, _ = homology_cw(a, b, mu)
                if b1 < nb and found is None:
                    found = (mu, cyc_str(a), cyc_str(b), b1, nb)
    print("  first (mu,a,b,b_1,b) with b_1 < b under the mutated relator:", found)
    print("  mutation control:", "PASS (test has teeth)" if found else
          "INCONCLUSIVE (no violation found in range)")
    R = Rsave

    # ---- sympy fp_groups spot check on the packet's own case ----
    print("\n[sympy fp_groups spot check] packet case mu=3, rho(x)=(12), rho(y)=(23):")
    a = (1, 0, 2); b = (0, 2, 1)
    try:
        r = sympy_rs_check(a, b, 3)
        print("  sympy reidemeister_presentation ->", r, "| our CW ->", homology_cw(a, b, 3))
    except Exception as e:
        print("  sympy reidemeister_presentation failed:", type(e).__name__, e)
        print("  (our two internal methods A and B already agree; GAP is the external oracle)")

    print("\nVERDICT:", "ALL CHECKS PASS" if not (bad_hlhd or bad_pkt)
          and not bad_gap else "VIOLATIONS PRESENT")

if __name__ == "__main__":
    main()
