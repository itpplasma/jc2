#!/usr/bin/env python3
"""Reviewer checker for review-fable-tube-model-20260921.md (independent of the packet's own scripts).

Runs, in a scratch directory (default /mnt/storage/claude-scratch/jc2/review-tube-model/run):
  1. Sage: right-Artin-action conventions and an independent regeneration of the frozen c295_data.g fields.
  2. GAP: on c295, reconstruct the Artin action from `rels`, check X_t invariance, K^(j) ∋ g_j, packet cocycle vs
     true F_n cocycle (mod relators, tested in all transitive actions of index <= 8), fibre-level transported disk
     group = c K^(j') c^-1 in G, trivial cocycle for sheets outside a local disk, node-loop cocycle = other node
     meridian; then the 5.2 tube system (hypertree words, transported clusters, star property, coset index in G,
     and on c295 the telescoping K_t(tube) = x X_t^ch x^-1 with x in the previous chain group) for the seven curves.
  3. Python: abstract test of the 3.3 re-rooting algorithm (literal and conjugated-loop variants) and of the 5.2
     star property on random planar-free configurations; the F4/j0=1 failure of the literal algorithm.
Usage: python3 check_review_tube_model_fable.py [scratchdir]
"""
import os, subprocess, sys, textwrap, random
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else "/mnt/storage/claude-scratch/jc2/review-tube-model/run"
os.makedirs(OUT, exist_ok=True)

SAGE = r'''
from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form
import re, random
B3 = BraidGroup(3); F3 = FreeGroup(3); g = F3.gens(); s = B3.gens()
print("g1.s1 =", g[0]*s[0], "; g2.s1 =", g[1]*s[0], "; g1.s1^2 =", g[0]*s[0]^2, "; g2.s1^2 =", g[1]*s[0]^2)
random.seed(int(1)); ok = True
for _ in range(50):
    a = B3([int(random.choice([1,-1,2,-2])) for _ in range(5)]); b = B3([int(random.choice([1,-1,2,-2])) for _ in range(5)])
    ok = ok and all((x*a)*b == x*(a*b) for x in g)
print("right action (x*a)*b == x*(a*b):", ok)
S.<t> = QQ[]; p = -5*t^4-2*t; q = 4*t^5+t^2
T.<tt,x,y> = QQ[]; Fxy = (p(tt)-x).resultant(q(tt)-y, tt); R.<X,Y> = QQ[]; Fc = R(Fxy(0,X,Y))
bm, dic, dv, d = braid_monodromy(Fc); n = d; B = BraidGroup(n); FG = FreeGroup(n)
def tz(w): return [int(a) for a in w.Tietze()]
def split(w):
    L = tz(w); i, j = 0, len(L)-1
    while i < j and L[i] == -L[j]: i += 1; j -= 1
    assert i == j and L[i] > 0; return L[i], L[:i]
rels = []; perm = []; conj = []
for b in bm:
    pr = []; cj = []
    for j in range(n):
        rels.append(tz(FG.gen(j)^-1*(FG.gen(j)*b))); k, v = split(FG.gen(j)*b); pr.append(k); cj.append(v)
    perm.append(pr); conj.append(cj)
pieces = []
for i, b in enumerate(bm):
    for alpha, glist in conjugate_positive_form(b):
        gam = prod(glist) if glist else B.one(); assert gam*alpha*gam^-1 == b
        atz = alpha.Tietze(); strands = sorted(set([abs(a) for a in atz]+[abs(a)+1 for a in atz]))
        Xg = [FG.gen(a-1)*gam^-1 for a in strands]; Sv = [split(xg) for xg in Xg]
        pieces.append((i+1, len(strands), sum(1 if a>0 else -1 for a in atz), [tz(xg) for xg in Xg], [k for k,v in Sv], [v for k,v in Sv]))
txt = open(DATAFILE).read()
def getfield(name):
    m = re.search(name + r' := (.*?);;', txt, re.S); return eval(m.group(1).replace('[ ]','[]'))
recs = re.findall(r'rec\(braid:=(\d+), m:=(\d+), expsum:=(\d+), X:=(.*?), S:=(.*?), v:=(.*?)\),\n', txt, re.S)
frozen = [(int(a),int(b),int(c),eval(X.replace('[ ]','[]')),eval(Sx),eval(v.replace('[ ]','[]'))) for a,b,c,X,Sx,v in recs]
print("c295 frozen rels/perm/conj/pieces reproduced:", getfield('rels') == rels, getfield('braid_perm') == perm, getfield('braid_conj') == conj, frozen == pieces)
print("perms", [b.permutation().cycle_string() for b in bm], "total exponent sum", sum(1 if a>0 else -1 for a in prod(bm).Tietze()), "total perm", prod(bm).permutation().cycle_string())
'''

GAP = r'''
Wd := function(F, tz) return AssocWordByLetterRep(FamilyObj(One(F)), tz); end;;
Split := function(F, w) local L, i, j; L := LetterRepAssocWord(w); i := 1; j := Length(L);
  while i < j and L[i] = -L[j] do i := i+1; j := j-1; od;
  if i <> j or L[i] < 0 then return fail; fi; return [L[i], Wd(F, L{[1..i-1]})]; end;;
MakeCocycle := function(F) return function(word, j) local c, jj, e, i, k; c := One(F); jj := j;
    for e in word do i := AbsInt(e);
      if e > 0 then c := c*Wd(F, braid_conj[i][jj]); jj := braid_perm[i][jj];
      else k := Position(braid_perm[i], jj); c := c*Wd(F, braid_conj[i][k])^-1; jj := k; fi; od;
    return [jj, c]; end; end;;
CoreChecks := function(file)   # c295 model checks
  local F, gF, G, hom, nb, act, ok, i, j, s, pc, Xs, inv, cont, Cocycle, ActWord, InvActWord, Lidx, acts, InCyc, w, tw, y, bad, k, Xb, z, fib, alg, same, incl, triv, other, v, mother, c;
  Read(file); F := FreeGroup(n); gF := GeneratorsOfGroup(F); G := F / List(rels, r -> Wd(F, r));
  hom := GroupHomomorphismByImages(F, G, gF, GeneratorsOfGroup(G)); nb := Length(braid_perm);
  act := List([1..nb], i -> GroupHomomorphismByImages(F, F, gF, List([1..n], j -> gF[j]*Wd(F, rels[(i-1)*n+j]))));
  ok := true;
  for i in [1..nb] do for j in [1..n] do s := Split(F, Image(act[i], gF[j]));
    if s[1] <> braid_perm[i][j] or s[2] <> Wd(F, braid_conj[i][j]) then ok := false; fi; od; od;
  Print("[core] perm/conj fields agree with Artin action reconstructed from rels: ", ok, "\n");
  for pc in pieces do Xs := Subgroup(F, List(pc.X, w -> Wd(F, w)));
    inv := ForAll(GeneratorsOfGroup(Xs), x -> Image(act[pc.braid], x) in Xs);
    cont := ForAll([1..Length(pc.S)], k -> gF[pc.S[k]] in Subgroup(F, List(pc.X, w -> Wd(F, pc.v[k])^-1*Wd(F, w)*Wd(F, pc.v[k]))));
    Print("[core] piece braid ", pc.braid, " (m,exp)=", [pc.m, pc.expsum], " S=", pc.S, " X beta-invariant ", inv, " g_j in v^-1Xv ", cont, "\n"); od;
  Cocycle := MakeCocycle(F);
  ActWord := function(w, word) local e, i; for e in word do i := AbsInt(e);
    if e > 0 then w := Image(act[i], w); else w := PreImagesRepresentative(act[i], w); fi; od; return w; end;
  InvActWord := function(w, word) local e, i; for e in Reversed(word) do i := AbsInt(e);
    if e > 0 then w := PreImagesRepresentative(act[i], w); else w := Image(act[i], w); fi; od; return w; end;
  Lidx := LowIndexSubgroupsFpGroup(G, 8); acts := List(Filtered(Lidx, U -> Index(G, U) > 1), U -> FactorCosetAction(G, U));
  InCyc := function(a, g) return ForAll(acts, r -> Image(r, Image(hom, a)) in Group(Image(r, Image(hom, g)))); end;
  ok := true;
  for w in [[], [1], [1,3], [1,3,6], [3], [6], [-1], [-3,1], [1,-3,6,2]] do for j in [1..n] do
    tw := Cocycle(w, j); s := Split(F, ActWord(gF[j], w));
    if tw[1] <> s[1] or not InCyc(tw[2]^-1*s[2], gF[tw[1]]) then ok := false; fi; od; od;
  Print("[core] packet cocycle = true F_n cocycle mod right g_j' powers in all ", Length(acts), " quotients (9 words x 4 sheets): ", ok, "\n");
  bad := Filtered(pieces, pc -> not (pc.m = 2 and pc.expsum = 2)); ok := true;
  for i in [1..Length(bad)] do for w in [[1],[1,3],[1,3,6],[-1],[3]] do pc := bad[i]; tw := Cocycle(w, 1); k := Position(pc.S, tw[1]);
    if k = fail then continue; fi;
    Xb := List(pc.X, xw -> InvActWord(Wd(F, xw), w)); z := fail;
    for y in Xb do s := Split(F, y); if s <> fail and s[1] = 1 then z := s[2]; fi; od;
    if z = fail then ok := false; continue; fi;
    fib := List(Xb, y -> z^-1*y*z); alg := List(pc.X, xw -> tw[2]*Wd(F, pc.v[k])^-1*Wd(F, xw)*Wd(F, pc.v[k])*tw[2]^-1);
    same := ForAll(acts, r -> Group(List(fib, u -> Image(r, Image(hom, u)))) = Group(List(alg, u -> Image(r, Image(hom, u)))));
    if not same then ok := false; fi; od; od;
  Print("[core] fibre-level transported disk group (unique conjugate of X.beta^-1 containing g_1) = c K^(j') c^-1 in all quotients: ", ok, "\n");
  ok := true;
  for i in [1..nb] do for j in [1..n] do if braid_perm[i][j] = j then
    incl := ForAny(pieces, pc -> pc.braid = i and j in pc.S); triv := InCyc(Wd(F, braid_conj[i][j]), gF[j]);
    if incl = triv then ok := false; fi; fi; od; od;
  Print("[core] fixed sheet: cocycle trivial mod g_j in G  <=>  sheet outside every local disk of that fibre: ", ok, "\n");
  ok := true;
  for pc in Filtered(pieces, pc -> pc.m = 2 and pc.expsum = 2) do for k in [1,2] do j := pc.S[k]; other := 3-k; v := Wd(F, pc.v[k]);
    mother := v^-1*Wd(F, pc.X[other])*v; c := Wd(F, braid_conj[pc.braid][j]);
    if not (InCyc(c^-1*mother, gF[j]) or InCyc(c*mother, gF[j])) then ok := false; fi; od; od;
  Print("[core] node loop on a node sheet: cocycle = other node meridian (mod g_j) in all quotients: ", ok, "\n");
end;;
'''
GAP += r'''
Check52 := function(file, j0, limit, doquot)   # 5.2 tube system built from the frozen data
  local F, gF, G, hom, bad, Cocycle, paths, entry, done, pos, pc, jp, word, k, r, x, i, tw, gens, tab, idx, cl, comps, star, Lidx, acts, mer, prev, cs, z, v, K, rr, imgK, img, imgprev, ok, found, name;
  Read(file); F := FreeGroup(n); gF := GeneratorsOfGroup(F); G := F / List(rels, r -> Wd(F, r));
  hom := GroupHomomorphismByImages(F, G, gF, GeneratorsOfGroup(G)); bad := Filtered(pieces, pc -> not (pc.m = 2 and pc.expsum = 2));
  Cocycle := MakeCocycle(F); paths := []; entry := []; done := [];
  repeat
    pos := First([1..Length(bad)], i -> not i in done and ForAny(bad[i].S, s -> IsBound(entry[s]) or s = j0));
    if pos = fail then break; fi; pc := bad[pos]; Add(done, pos);
    jp := First(pc.S, s -> s = j0 or IsBound(entry[s])); if jp = j0 then word := []; else word := entry[jp]; fi; paths[pos] := word;
    for k in pc.S do if k <> jp and not IsBound(entry[k]) and k <> j0 then
      r := 0; x := jp; repeat r := r + 1; x := braid_perm[pc.braid][x]; until x = k or r > n;
      if x = k then entry[k] := Concatenation(word, List([1..r], q -> pc.braid)); fi; fi; od;
  until false;
  cl := List([1..Length(bad)], i -> Filtered([1..n], j -> Cocycle(paths[i], j)[1] in bad[i].S)); comps := List(cl, c -> Difference(c, [j0]));
  star := ForAll(cl, c -> j0 in c) and Sum(List(comps, Length)) = n - 1 and Length(Union(comps)) = n - 1;
  gens := [];
  for i in [1..Length(bad)] do tw := Cocycle(paths[i], j0); k := Position(bad[i].S, tw[1]);
    Append(gens, List(bad[i].X, xw -> tw[2]*Wd(F, bad[i].v[k])^-1*Wd(F, xw)*Wd(F, bad[i].v[k])*tw[2]^-1)); od;
  tab := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(G), RelatorsOfFpGroup(G), List(gens, w -> UnderlyingElement(Image(hom, w))) : max := limit, silent := true);
  if tab = fail then idx := "limit"; else idx := IndexCosetTab(tab); fi;
  name := file{[Length(file)-11..Length(file)]};
  Print("[5.2] ", name, " j0=", j0, " words ", paths, " clusters ", cl, " star ", star, " index in G ", idx, "\n");
  if doquot then
    Lidx := LowIndexSubgroupsFpGroup(G, 6); acts := List(Filtered(Lidx, U -> Index(G, U) > 1), U -> FactorCosetAction(G, U));
    mer := []; mer[j0] := gF[j0]; prev := [];
    for i in done do pc := bad[i]; jp := First(pc.S, s -> IsBound(mer[s])); k := Position(pc.S, jp); v := Wd(F, pc.v[k]);
      cs := LetterRepAssocWord(mer[jp]); z := Wd(F, cs{[1..(Length(cs)-1)/2]}); K := List(pc.X, xw -> (z*v^-1)*Wd(F, xw)*(z*v^-1)^-1);
      for x in K do cs := LetterRepAssocWord(x); rr := cs[(Length(cs)+1)/2]; if not IsBound(mer[rr]) then mer[rr] := x; fi; od;
      tw := Cocycle(paths[i], j0); pos := Position(pc.S, tw[1]);
      imgK := List(pc.X, xw -> tw[2]*Wd(F, pc.v[pos])^-1*Wd(F, xw)*Wd(F, pc.v[pos])*tw[2]^-1); ok := true;
      for rr in acts do img := Group(List(K, w -> Image(rr, Image(hom, w)))); imgprev := Group(Concatenation([()], List(prev, w -> Image(rr, Image(hom, w)))));
        found := ForAny(Elements(imgprev), y -> Group(List(imgK, w -> Image(rr, Image(hom, w)))) = img^y); if not found then ok := false; fi; od;
      Print("[5.2] telescoping: piece braid ", pc.braid, " K_t(tube) = x X_t^ch x^-1, x in previous chain group, in all ", Length(acts), " quotients: ", ok, "\n");
      Append(prev, K); od;
  fi;
end;;
CoreChecks(Concatenation(DIR, "c295_data.g"));
for j0 in [1..4] do Check52(Concatenation(DIR, "c295_data.g"), j0, 100000, j0 = 1); od;
for N in ["A1", "A2", "A3", "F4"] do for j0 in [1..4] do Check52(Concatenation(DIR, N, "_data.g"), j0, 100000, false); od; od;
for N in ["E5", "H3"] do for j0 in [1..5] do Check52(Concatenation(DIR, N, "_data.g"), j0, 100000, false); od; od;
QUIT;
'''

# ---- 3. abstract combinatorics: lemma 3.3 (literal / conjugated) and the 5.2 star property ----
def rand_config(n):
    whites = [0]; blacks = []; nb = {}
    while len(whites) < n:
        d = random.randint(2, min(4, n - len(whites) + 1)); w0 = random.choice(whites)
        new = list(range(len(whites), len(whites) + d - 1)); whites += new
        b = len(blacks); blacks.append(b); nb[b] = [w0] + new; random.shuffle(nb[b])
    vals = []
    for b in blacks:
        cand = [v for v in vals if all(set(nb[b]).isdisjoint(nb[b2]) for b2 in v)]
        if cand and random.random() < 0.6: random.choice(cand).append(b)
        else: vals.append([b])
    return n, blacks, nb, vals, {b: i for i, v in enumerate(vals) for b in v}
def sigma(cfg, c, r=1):
    n, blacks, nb, vals, val_of = cfg; perm = list(range(n))
    for b in vals[c]:
        cyc = nb[b]; m = len(cyc)
        for i, w in enumerate(cyc): perm[w] = cyc[(i + r) % m]
    return perm
def star_52(cfg, j0):
    n, blacks, nb, vals, val_of = cfg
    adj = {('w', w): [] for w in range(n)}
    for b in blacks:
        adj[('b', b)] = [('w', w) for w in nb[b]]
        for w in nb[b]: adj[('w', w)].append(('b', b))
    parent = {('w', j0): None}; order = [('w', j0)]
    for v in order:
        for u in adj[v]:
            if u not in parent: parent[u] = v; order.append(u)
    clusters = {}
    for b in blacks:
        path = []; v = ('b', b)
        while v is not None: path.append(v); v = parent[v]
        path = path[::-1]; word = []
        for i in range(1, len(path) - 1, 2):
            t = path[i][1]; cyc = nb[t]; word.append((val_of[t], (cyc.index(path[i+1][1]) - cyc.index(path[i-1][1])) % len(cyc)))
        cl = set()
        for j in range(n):
            x = j
            for (c, r) in word: x = sigma(cfg, c, r)[x]
            if x in nb[b]: cl.add(j)
        clusters[b] = cl
    comps = [clusters[b] - {j0} for b in blacks]
    return all(j0 in clusters[b] for b in blacks) and sum(map(len, comps)) == n - 1 and len(set().union(*comps)) == n - 1, clusters
def is_hypertree(edges, n):
    inc = {}; V = set()
    for i, e in enumerate(edges):
        for w in e: inc.setdefault(w, []).append(i); V.add(w)
    if V != set(range(n)) or sum(map(len, edges)) != len(edges) + n - 1: return False
    seen = {('e', 0)}; st = [('e', 0)]
    while st:
        v = st.pop(); nxt = [('w', w) for w in edges[v[1]]] if v[0] == 'e' else [('e', i) for i in inc[v[1]]]
        for u in nxt:
            if u not in seen: seen.add(u); st.append(u)
    return len(seen) == len(edges) + n
def lemma33(cfg, j0, conjugate):
    n, blacks, nb, vals, val_of = cfg; pi = {b: list(range(n)) for b in blacks}
    T = lambda b: set(pi[b][w] for w in nb[b])
    for step in range(4 * len(blacks) + 4):
        if not is_hypertree([T(b) for b in blacks], n): return 'broken', step
        missing = [b for b in blacks if j0 not in T(b)]
        if not missing: return 'star', step
        found = next(((bi, b1) for bi in missing for b1 in blacks if j0 in T(b1) and len(T(bi) & T(b1)) == 1), None)
        if not found: return 'no-adjacent', step
        bi, b1 = found; j1 = list(T(bi) & T(b1))[0]; c = val_of[b1]
        if conjugate:
            p = pi[b1]; pinv = [0]*n
            for a in range(n): pinv[p[a]] = a
            base = sigma(cfg, c); tau = [p[base[pinv[a]]] for a in range(n)]
        else: tau = sigma(cfg, c)
        r = None; x = j1
        for k in range(1, n + 1):
            x = tau[x]
            if x == j0: r = k; break
        if r is None: return 'no-power', step
        taur = list(range(n))
        for _ in range(r): taur = [tau[a] for a in taur]
        inc = {}
        for b in blacks:
            for w in T(b): inc.setdefault(w, []).append(b)
        seen_b = {b1}; st = [b1]
        while st:
            b = st.pop()
            for w in T(b):
                if w == j1: continue
                for b2 in inc[w]:
                    if b2 not in seen_b: seen_b.add(b2); st.append(b2)
        for b in [b for b in blacks if b not in seen_b]: pi[b] = [taur[pi[b][a]] for a in range(n)]
    return 'loop', step
def combinatorics():
    random.seed(20260921); stats = {}; bad52 = 0; ntrials = 0
    for trial in range(4000):
        cfg = rand_config(random.randint(3, 7)); multi = any(len(v) > 1 for v in cfg[3])
        for j0 in range(cfg[0]):
            ntrials += 1
            if not star_52(cfg, j0)[0]: bad52 += 1
            for name, conj in (('literal', False), ('conjugated', True)):
                res = lemma33(cfg, j0, conj)[0]; stats[(multi, name, res)] = stats.get((multi, name, res), 0) + 1
    print("[3.3] root/config trials:", ntrials, " 5.2 tube-system star failures:", bad52)
    for k in sorted(stats): print("[3.3]", "multi-point value" if k[0] else "single-point values", k[1], "->", k[2], ":", stats[k])
    # F4 (frozen braid_perm [[3,4,1,2],...,[1,3,2,4]], cusps {1,3},{2,4} over braid 1 and {2,3} over braid 4), j0 = 1, 0-based here
    F4 = (4, [0, 1, 2], {0: [0, 2], 1: [1, 3], 2: [1, 2]}, [[0, 1], [2]], {0: 0, 1: 0, 2: 1})
    print("[3.3] F4 j0=1: literal algorithm ->", lemma33(F4, 0, False), "; conjugated ->", lemma33(F4, 0, True), "; 5.2 star ->", star_52(F4, 0))

def run(cmd, log):
    with open(os.path.join(OUT, log), 'w') as f:
        p = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT, text=True, timeout=3600)
    lines = [l for l in open(os.path.join(OUT, log)) if l.startswith('[') or 'reproduced' in l or 'right action' in l or 'g1.s1' in l or 'perms' in l]
    print(''.join(lines), end=''); return p.returncode
if __name__ == '__main__':
    sage = SAGE.replace('DATAFILE', repr(os.path.join(HERE, 'c295_data.g')))
    open(os.path.join(OUT, 'review_regen.sage'), 'w').write(sage)
    gap = 'n := 0;; rels := [];; braid_perm := [];; braid_conj := [];; pieces := [];; DIR := "%s/";;\n' % HERE + GAP
    open(os.path.join(OUT, 'review_checks.g'), 'w').write(gap)
    print("== 1. Sage conventions + regeneration of c295_data.g"); run(['sage', os.path.join(OUT, 'review_regen.sage')], 'review_regen.log')
    print("== 2. GAP model checks (c295) and 5.2 tube systems (seven curves)"); run(['gap', '-q', os.path.join(OUT, 'review_checks.g')], 'review_checks.log')
    print("== 3. Abstract combinatorics of 3.3 and 5.2"); combinatorics()
