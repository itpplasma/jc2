# R25 — imported degree filter reset and the actual terminal low-degree frontier

18 September 2026. **OPEN.** This note corrects the live frontier; it does not prove JC2.

Evidence discipline: the external theorem statements used below are already recorded in `docs/literature-statements.yaml` as `QUOTED-CHECKED` from the primary texts. The deductions from them and from the current R25 inequalities are elementary AUTHOR-PROOF arithmetic. Notes 21--22 remain useful diagnostic calculations, but their `(u,v)=(4,5)` packet is not an admissible Keller-counterexample sector.

## 1. Degree translation in the terminal `(r,s)=(2,3)` sector

Put

```text
g = u+v.
```

The RNS leading form gives exactly

```text
deg P = 2g,
deg Q = 3g,
gcd(deg P,deg Q) = g.
```

This identification is already established in R18 and agrees with Heitmann's upper-right corner `(D,E)=(u,v)`.

## 2. The current `(4,5)` frontier is impossible before any R25 topology

Heitmann's theorem, in the primary-text-checked form imported as `HEIT90-T223`, gives

```text
gcd(deg P,deg Q) >= 16
```

for every noninvertible Keller pair. Hence every terminal `(2,3)` survivor has

```text
g >= 16.
```

In particular the note-21/22 packet

```text
(u,v)=(4,5),  g=9,  (deg P,deg Q)=(18,27)
```

cannot be a counterexample. Its source-resolution and monodromy calculations are controls only. No further effort should be spent eliminating its `mu=17,16,15` passports as live JC2 candidates.

The stronger GGHV 2022 result, imported as `GGHV22-125`, says that every hypothetical counterexample degree pair with

```text
max(deg P,deg Q) < 125
```

is excluded except `(72,108)` and its reversal. In the ordered terminal `(2,3)` sector, `max=3g`. Therefore, if `g<=41`, then `3g<125`, and the only possible pair is

```text
(2g,3g)=(72,108),
```

so necessarily

```text
g=36.
```

Thus the corrected terminal degree frontier is

```text
                    g = 36   or   g >= 42.                 (23.1)
```

The GGV prohibition `g != 2p` for prime `p` and the imported compositeness theorem remain additional filters on the `g>=42` branch, but neither removes `g=36`.

## 3. Intersect (23.1) with the current native R25 inequalities

The current source-degree packet has already derived, in this terminal sector,

```text
u > 0 even,
v > u,
v <= 5u-8,
e = 2v-u-1,
2e <= mu <= 3(u+v)-10.
```

At the unique low-degree value `g=36`, write `v=36-u`. Then

```text
36-u > u              -> u < 18,
36-u <= 5u-8          -> u >= 22/3,
u positive even          -> u in {8,10,12,14,16}.
```

Hence the entire low-degree terminal RNS frontier consists of only five corner packets:

| `(u,v)` | `e=2v-u-1` | exact current `mu` interval |
|---|---:|---:|
| `(8,28)`  | 47 | `94 <= mu <= 98` |
| `(10,26)` | 41 | `82 <= mu <= 98` |
| `(12,24)` | 35 | `70 <= mu <= 98` |
| `(14,22)` | 29 | `58 <= mu <= 98` |
| `(16,20)` | 23 | `46 <= mu <= 98` |

This is a real finite reduction. It replaces the inadmissible `(4,5)` packet as the first exact terminal target.

## 4. Hostile review: pair-only source discrepancy data cannot close the old packet

The note-22 strategy proposed testing whether its affine divisor `(a_1,k_1)=(1,e_1+2)` can coexist on one point-blowup tree with the generic-infinity divisor `(a,k)=(18,19)`. At the level of the pair `(a,k)` alone, there is no contradiction.

Start from the ordinary source line at infinity. The first blowup gives an exceptional divisor with

```text
(a,k)=(1,1).
```

Blowing up successively the intersection of the newest exceptional divisor with the strict transform of the source line gives

```text
(2,2),(3,3),...,(18,18).
```

A free blowup at a smooth point of `(18,18)` gives

```text
(18,19).
```

Independently, starting at a different smooth point of the first `(1,1)` divisor, a free-point chain gives

```text
(1,2),(1,3),...,(1,m)
```

for arbitrary `m`. Thus `(1,e_1+2)` and `(18,19)` can coexist in a single source blowup tree. The old pair-only coexistence test is therefore falsified as a closing mechanism.

This does **not** construct a polynomial map. It shows only that the undecorated discrepancy pair `(a,k)` throws away the information needed for a contradiction.

## 5. Correct next object: map-decorated boundary data

The source-infinity route should now retain, for every relevant divisor `E`, at least

```text
(a_E, k_E, nu_E(P), nu_E(Q), f_E, center/incidence data),
```

not merely `(a_E,k_E)`. The Keller discrepancy identity constrains these valuations, while the literal RNS support constrains which centers and valuation vectors can actually arise from the same polynomials.

For `g=36` the generic target-line degree identity starts at the exact literal budget

```text
108
 = sum_{affine dicritical E_j} a_j f_j deg(D_j)
   + sum_{Z -> L_infty} a_Z f_Z.                              (23.2)
```

The selected component still contributes its known term, and the R25 inequalities force the five packets above. Equation (23.2), now with the valuation/incidence decorations retained, is the highest-leverage finite attack.

## 6. Ranked next attack

1. Treat the five `g=36` packets in increasing `u` only after compiling the full map-decorated source-boundary data from the literal RNS support. Do not repeat an `(a,k)`-only tree search.
2. First attack `(u,v,e)=(8,28,47)`: its narrow `94<=mu<=98` interval leaves at most four units between the local lower bound and the global source-degree upper bound, so it is the most rigid packet.
3. If that packet is eliminated by an exact valuation/incidence identity, propagate the same identity through `(10,26)`, `(12,24)`, `(14,22)`, `(16,20)`.
4. Only after `g=36` is exhausted move to `g>=42`, applying the imported `g!=2p` and compositeness filters before any coefficient work.
5. A surviving decorated packet must be reconstructed into exact RNS coefficient equations; a failure of the reconstruction is the desired contradiction, while a successful reconstruction becomes a genuine counterexample candidate to test exactly.

No polynomial inverse and no polynomial Keller counterexample is produced here. JC2 remains OPEN.
