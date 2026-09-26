# R7 odd-orbit consumer: the mu=10 seven-sheet census rows

24 September 2026. This is a consumer packet only; it does not change
authoritative project state.

Reviewed theorem inputs were
`research/connector-20260924/odd-cycle-cusp-obstruction/odd-orbit-parity.md`
with `review-odd-orbit-luna-max/review.md`, and
`research/coord-20260922/bp1-r7v-lat-engine-mu10/proof.md` with its
`review-luna-max/review.md`.

## Frozen census dependency

The input is the completed item-2 exact Hurwitz census and filter:

```text
research/coord-20260922/hpc-monodromy/item2/out/h_10_3_5.txt.flt
research/coord-20260922/hpc-monodromy/item2/out/h_10_3_3-2.txt.flt
research/coord-20260922/hpc-monodromy/item2/out/h_11_3_5.txt.flt
```

Their SHA-256 digests, in the order shown, are
`66db1d7cdec47c0fb2865bb0b4d2defd4c8e1c2f81b754fa7564972fe164fff8`,
`3aabe35489e741335d3d626b61fa1ff7c286f79c063783f855ec80c95c22d39a`, and
`86aca4d2a77bb6d00b4f5f8ed8a9f370aa0f8c3a9f68276b0c7de0ddf57a8b02`.
The `.flt` rows fix the profiles and root IDs; `witness.c` re-enumerates the
same frozen exact engine at those fixed profiles to recover the permutations.

The current files contain three mu=10 `7.7.7+7.7.7` PRE-LAT seeds:

| profile | orbit | meridian type | budget-admissible pair |
|---|---:|---|---|
| mu=10, r=3 | 7978 | `[5]` | `7.7.7+7.7.7` |
| mu=10, r=3 | 8073 | `[5]` | `7.7.7+7.7.7` |
| mu=10, r=3 | 1806 | `[3,2]` | `7.7.7+7.7.7` |
| mu=11, r=3 | 1805 | `[5]` | `7.7.7+7.7.7` |

The repository README’s “25 PRE-LAT orbits” count is a contemporaneous
miscount: the same historical snapshot already had 26, including orbit 1806.
`collect_h.py` and the current `.flt` files likewise report 26. The count does
not indicate a later addition or historical absence of orbit 1806.

## Exact OP evaluation

For each requested orbit the consumer wrapper recovered a canonical class in
the exact braid orbit whose adjacent pair has code `U.o.nmin`. The Python
consumer then independently formed

```text
c = a b,  x = c^((n-1)/2) a,  h = c^n,
defect = z(x0) + 1 - z(a0) - z(c0),
```

on the central `h`-blocks. It also built the lifted T(2,n) relator matrix and
the actual `a`-cycle meridian filling columns from scratch over `F_2`; in every
row, `N+1-rank_F2(D)` agreed with the cycle-count defect.

For every relevant occurrence, `h=c^7` is the identity on the seven-sheet
component, so the central blocks are singletons. The cycle-type triple below
is `(a0;c0;x0)`; `1^k` means `k` fixed blocks. The all-mode replay examined
every emitted class/adjacent slot in the named orbit and found one constant
outcome per row:

| orbit | local pair witness | all-mode N=7 count | central block cycle types `(a0;c0;x0)` | `(z(a0),z(c0),z(x0))` | defect | independent `b1(F2)` |
|---:|---|---:|---|---|---:|---:|
| 7978 | `U=7,o=7,n=7` | 56 | `5·1^2 ; 7 ; 2^2·1^3` | `(3,1,5)` | 2 | 2 |
| 8073 | `U=7,o=7,n=7` | 56 | `5·1^2 ; 7 ; 2^2·1^3` | `(3,1,5)` | 2 | 2 |
| 1806 | `U=7,o=7,n=7` | 252 | `3·2·1^2 ; 7 ; 2^3·1` | `(4,1,4)` | 0 | 0 |
| 1805 | `U=7,o=7,n=7` | 28 | `5·1^2 ; 7 ; 2^2·1^3` | `(3,1,5)` | 2 | 2 |

The scripts also emit the labelled block permutations for an independently
reproducible representative; the table records their conjugacy-invariant
cycle types. Large all-mode intermediates are not part of this packet.

As a hostile control against reading an orbit-level code as a uniform
defect, the same `[5]` mu=10 orbits also contain `U=9,o=9,n=9` pairs. Every
such occurrence has `(z(a0),z(c0),z(x0))=(5,1,5)` and defect zero (162
occurrences in 7978 and 1296 in 8073). Those
codes are not in the frozen budget-admissible `7.7.7+7.7.7` combination, but
they show why the pair code alone is not a proof of positivity.

## Scope and disposition

The two `[5]` rows 7978 and 8073, and the `[5]` row 1805 at mu=11, are
already excluded by the independently reviewed
`C_20260924_R7_SEVEN_SHEET_ALL_EXPONENT_LAT`. The OP calculation reproduces
the same positive defect (`2`) on their seven-sheet local action; it adds no
new mu=10 closure.

Orbit 1806 is a genuine current PRE-LAT survivor. Its `[3,2]` meridians give
an odd seven-sheet local orbit with zero OP defect. The seven-sheet LAT result
does not apply because its hypothesis is two 5-cycle meridians. Therefore the
first missing condition for an exclusion is a source-specific or odd-primary
link obstruction for this `[3,2]` local action, together with the source
placement needed by OP: the pair must be the complete isolated one-cusp
ramified divisor on the stated connected local orbit in an actual Keller
normalizer. The census supplies the finite orbit and budget code, but does not
supply that geometric placement or global Keller admission.

The 25-versus-26 discrepancy is a count error, not a carrier distinction:
orbit 1806 is present in the same historical snapshot and in the current exact
`.flt` carrier. The zero-defect survivor above therefore remains in the stated
bounded census.

No universal R7 or JC2 conclusion follows. A finite census is used only as
the explicit conditional input named above.

## Reproduction

From the repository root:

```bash
gcc -O3 -std=c99 -o /tmp/r7-odd-witness \
  research/coord-20260922/bp1-odd-orbit-r7-consumer/witness.c
timeout 120 /tmp/r7-odd-witness 10 3 5 7978,8073 /tmp/h10-5.out
timeout 120 /tmp/r7-odd-witness 10 3 3,2 1806 /tmp/h10-32.out
timeout 120 /tmp/r7-odd-witness 11 3 5 1805 /tmp/h11-5.out
python3 research/coord-20260922/bp1-odd-orbit-r7-consumer/consume.py \
  /tmp/h10-5.out /tmp/h10-32.out /tmp/h11-5.out
```

The wrapper includes the frozen `hurwitz.c` engine without modifying it.
`consume.py` has no imports from the reviewed OP checker.
