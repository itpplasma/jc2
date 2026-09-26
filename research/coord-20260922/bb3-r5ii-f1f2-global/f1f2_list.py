#!/usr/bin/env python3
"""F1/F2 tuple list with an independent oracle (bb3-r5ii-f1f2-global).
Path A: closed form of bb1 Theorem F.  Path B: raw constraints (E1, E2, RH t<=1, cone
divisibility, Lemma C, B3, oriented lens (L), mu >= 2e), no ansatz on e or |x|.
Extra columns: deltaC=(r-1)(s-1)/2 (coprime type (r,s)), Sigma total d-1=mu-e-1,
beta budget = deltaC-1 (NODE_FREE point elsewhere), edge flag, and whether the
realised family-E germ (p=2, beta=(2,2g-1), delta=g-1) fits the budget.
Writes f1f2_tuples.tsv; prints counts and the first rows by mu."""
from math import gcd
G, AMAX, SMAX, XMAX = 30, 12, 200, 60


def pathA():
    out = set()
    for g in range(2, G + 1):
        for A in range(1, AMAX + 1):
            for x in (1, 2):
                if x == 2 and (g % 2 == 0 or A % 2 == 0):
                    continue
                if (g * A - 1) % x:
                    continue
                D = (g * A - 1) // x
                e = g + x
                if D < 2 or (e * A + 1) % x:
                    continue
                rs = (e * A + 1) // x
                for r in range(2, rs):
                    s = rs - r
                    if s <= r or s >= SMAX or gcd(r, s) != 1:
                        continue
                    if not (A == 1 or r % A == 0 or s % A == 0):
                        continue
                    if (x * r * s) % A:
                        continue
                    mu = x * r * s // A
                    if mu >= 2 * e:
                        out.add((A, g, D, x, r, s, e, mu))
    return out


def pathB():
    out = set()
    for g in range(2, G + 1):
        for A in range(1, AMAX + 1):
            for x in range(1, XMAX + 1):
                if (g * A - 1) % x:
                    continue
                D = (g * A - 1) // x                      # E1
                if D < 2:
                    continue
                for e in range(g + 1, g + x + 1):         # B3 g<=e-1, Lemma C e<=g+|x|
                    if gcd(g, e) != 1 or (e - x) % g:     # B3, lens (L)
                        continue
                    if (e * A + 1) % x:
                        continue
                    rs = (e * A + 1) // x                  # RH
                    for r in range(2, rs):
                        s = rs - r
                        if s <= r or s >= SMAX or gcd(r, s) != 1:
                            continue
                        if not (A == 1 or r % A == 0 or s % A == 0):
                            continue
                        if (x * r * s) % A:               # E2
                            continue
                        mu = x * r * s // A
                        if mu >= 2 * e:
                            out.add((A, g, D, x, r, s, e, mu))
    return out


a, b = pathA(), pathB()
print(f"pathA={len(a)} pathB={len(b)} equal={a == b}")
rows = []
for t in sorted(a, key=lambda t: (t[7], t)):
    A, g, D, x, r, s, e, mu = t
    dC = (r - 1) * (s - 1) // 2
    edge = mu == 2 * e
    fam = "F1" if x == 1 else "F2"
    rows.append((fam, t, dC, mu - e - 1, dC - 1, edge, g - 1 <= dC - 1))
with open("f1f2_tuples.tsv", "w") as f:
    f.write("fam\tA\tg\tD\t|x|\tr\ts\te\tmu\tdeltaC\tSigma\tbeta_budget\tedge\tEgerm_fits\n")
    for fam, t, dC, sig, bud, edge, fits in rows:
        f.write("\t".join([fam] + [str(v) for v in t] + [str(dC), str(sig), str(bud), str(int(edge)), str(int(fits))]) + "\n")
n_fit = sum(1 for r in rows if not r[6])
print(f"rows={len(rows)} F1={sum(r[0]=='F1' for r in rows)} F2={sum(r[0]=='F2' for r in rows)} "
      f"edge={sum(r[5] for r in rows)} Egerm_does_not_fit_budget={n_fit}")
print("first 12 by mu: fam (A,g,D,|x|,r,s,e,mu) deltaC Sigma budget edge Efits")
for r in rows[:12]:
    print(" ", r[0], r[1], r[2], r[3], r[4], int(r[5]), int(r[6]))
print("E-germ does not fit (first 8):", [r[1] for r in rows if not r[6]][:8])
