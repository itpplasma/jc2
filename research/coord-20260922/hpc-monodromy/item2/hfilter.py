#!/usr/bin/env python3
"""Filters on a hurwitz census file (R7(v) sole-active, spec of bm3-r7v-sole-active-r3-mu8-4cycle).
usage: hfilter.py CENSUS GAPBIN > CENSUS.flt
Type level (sigma with support s and c nontrivial cycles, r meridians):
  MG  r(s-c) >= mu-1 and s <= mu/2 (bb7 Lemma MG; also HS 2 <= s <= mu/2)
  CB  (r=3) umax = 3s-2c-1-mu >= 0 (cusp budget, bm2 SA7)
Orbit level (r=3 only; r>=4 has no derived local-structure filters, orbits are only counted):
  CUSP  adjacent pairs with a T(2,n) relation (nmin>0) and (D): U >= mu-s+c
  B     two cusps (types may repeat) with (U+ - s) + (U- - s) <= mu-1-s-u for some 0<=u<=umax
  COL   some adjacent disjoint pair (collision), Theorem IB
  GEN   2-2g = mu + c_inf - r(s-c) with g >= 0 an integer
  INF   some class of the orbit has rot-period not divisible by 3 (T fixed by rot^d, 3 !| d)
  F1    NormalClosure(G, Stab(1)) = G and G not nilpotent (GAP, on the orbit representative)
An orbit passing all of these is a PRE-LAT SEED: the remaining decisive test is LAT/MLAT on the
link H_1 of its cusp pairs (SA8 s.3-4), which this census does not compute."""
import subprocess, sys, tempfile, os
f, gap = sys.argv[1], sys.argv[2]
hdr, orbs, done = None, [], None
for l in open(f):
    if l.startswith('#'): hdr = l
    elif l.startswith('O '): orbs.append(l.split())
    elif l.startswith('DONE'): done = l.strip()
if done is None: print('INCOMPLETE census file'); sys.exit(1)
kv = dict(x.split('=') for x in hdr[1:].split(';')[0].split())
mu, r, typ = int(kv['MU']), int(kv['R']), [int(x) for x in kv['TYPE'].split(',')]
s, c = sum(typ), len(typ)
mg = r * (s - c) >= mu - 1 and 2 <= s <= mu // 2
umax = 3 * s - 2 * c - 1 - mu
print(f'# {os.path.basename(f)} mu={mu} r={r} type={typ} s={s} c={c} MG/HS={mg} umax={umax} {done}')
cand = []
for o in orbs:
    size, pt, cinf, pairs, ok3, rep = int(o[2]), o[3], int(o[4]), o[5].split(','), int(o[6]), o[8]
    gen_val = mu + cinf - r * (s - c)
    gen = gen_val <= 2 and gen_val % 2 == 0
    if r != 3:
        cand.append((o, gen, None)); continue
    cus, cty = [], []
    for p in pairs:
        if p == 'D': continue
        U, od, nmin = map(int, p.split('.'))
        if nmin > 0 and U >= mu - s + c: cus.append(U); cty.append(p)
    col = 'D' in pairs
    combos = sorted({'+'.join(sorted((x, y))) for x in cty for y in cty
                     if int(x.split('.')[0]) + int(y.split('.')[0]) - 2 * s <= mu - 1 - s})
    bud = umax >= 0 and bool(combos)
    ok = mg and umax >= 0 and bool(cus) and bud and col and gen and ok3 == 1
    cand.append((o, ok, dict(cusp=sorted(set(cus)), combos=combos, B=bud, COL=col, GEN=gen, INF=ok3 == 1)))
# F1 on the candidates (exact, GAP)
need = [o for o, ok, _ in cand if ok]
f1 = {}
if need:
    with tempfile.NamedTemporaryFile('w', suffix='.g', delete=False) as g:
        for o in need:
            gens = ','.join('PermList([' + ','.join(str(int(x) + 1) for x in p.split(',')) + '])' for p in o[8].split('|'))
            g.write(f'G:=Group({gens});; Print("F1 {o[1]} ", NormalClosure(G, Stabilizer(G,1))=G and not IsNilpotentGroup(G), " ", Size(G), "\\n");\n')
        g.write('QUIT;\n'); gname = g.name
    res = subprocess.run([gap, '-q', '-b', gname], capture_output=True, text=True).stdout
    os.unlink(gname)
    for l in res.splitlines():
        if l.startswith('F1 '): _, root, v, sz = l.split(); f1[root] = (v == 'true', sz)
nseed = 0
for o, ok, d in cand:
    if r != 3:
        continue
    fl = f1.get(o[1], (None, '?'))
    if ok and fl[0]:
        nseed += 1
        print(f'PRE-LAT SEED orbit={o[1]} size={o[2]} P={o[3]} cinf={o[4]} budget-admissible cusp pairs (U.o.nmin)={d["combos"]} '
              f'minper={o[7]} |G|={fl[1]} rep={o[8]}')
if r == 3:
    print(f'# orbits={len(orbs)} pass(type+CUSP+B+COL+GEN+INF)={len(need)} F1pass={sum(1 for v in f1.values() if v[0])} PRE-LAT-SEEDS={nseed}')
else:
    print(f'# r={r}: orbits={len(orbs)} genus-admissible={sum(1 for _, g2, _ in cand if g2)} (no local-structure filter for r>=4; counts only)')
