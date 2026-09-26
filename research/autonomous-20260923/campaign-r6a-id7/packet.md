# R6(a') id7 off c=1: frozen checkpoint

**Status:** OPEN; exact computations only. This packet freezes the source-family discriminants and the completed ZVK/GAP samples. It does not establish a uniform theorem over the parameter complement. **Owner:** worker packet only; no authority status or Git index changes.

**Terminal claim in scope:** on the genuine E stratum id7 of the special (4,6), I=2, mu=9 family, determine whether the actual polynomial source can support the marked degree-9 monodromy away from the already reviewed c=1 orbit. For a mu=9 survivor the reviewed ledger leaves meridian profile `2^2 1^5` or `3 1^6`. The c=1 result does not give a generic anchor. Any use of these two profiles on a singular parameter component requires rechecking its local source marking.

**Frozen source context:** attack began at base `94a2552d2798d20ac0e6c2796aa9ce65402d7506`; the shared checkout advanced while this packet was being prepared. The tracked reading inputs at that base are hashed in `inputs.sha256`; the self-contained scripts and exact outputs here are hashed in `manifest.sha256`. No authority files or index entries were edited. The reviewed result in `research/coord-20260922/bm3-r6a-genuine-e-strata-pi1/proof.md` is only the c=1 orbit.

## Exact parameter reductions

For id7, `s != 0`, the weighted action `(s,m,k) -> (lambda*s,lambda^2*m,lambda^3*k)` sets `s=1`; write `c=m/s^2`, so `k=54-30c`. Rebuilding from the actual source derivatives gives

```text
p(t) = t^4 + (2c-2)t^2 + 4ct
q(t) = t^6 + (16-6c)t^3 + (18c-3c^2-27)t^2 + (54c-30c^2)t.
```

`stratify.sage` independently rebuilds `Res_t(p-x,q-y)`, its y-discriminant, and the 13 ambient E factors without loading bb8's saved factor object. On id7 their restrictions have the following distinct roots:

```text
4/3, 1/4, 2, 4, 1, -2, 0,
q1: 81c^2-296c+272 = 0,   c=(148 +/- 8 i sqrt(2))/81,
q2: c^2-6c+24 = 0,         c=3 +/- i sqrt(15),
q3: 4c^2-13c+12 = 0,        c=(13 +/- i sqrt(23))/8.
```

The ambient vertical-projection E discriminant therefore has 13 distinct points on the residue line (seven rational points and six quadratic roots). The factor `s` restricts to a nonzero constant and contributes no point. `q3` is not present in the tested direct-source pair discriminant below; this computation does not classify its source-geometric role.

The independent direct-source calculation in `source_nodes.sing` sets
`A=(p(a)-p(b))/(a-b)` and `B=(q(a)-q(b))/(a-b)`. It obtains

```text
Res_b(A,B) = -8 (a^2-2a+1+2c) H6(a,c) (a^2-a+c)^2,
```

where the first two factors are the off-diagonal pair factors, the last factor is the cusp-parameter polynomial squared, and `H6` is the explicit degree-six factor printed in `points/source_nodes.log`. After removing the cusp-square factor, the off-diagonal pair polynomial's exact `Res_a(M,dM/da)` factors over Q(c) are

```text
c, c-2, 4c-1, c^2-6c+24, 3c-4, 81c^2-296c+272, c-1, c+2, c-4.
```

The auxiliary exact incidences are: node/cusp `c, q2, q1, c+2, 4c-1`; node/fold `c-2,c-4,c+2`; cusp-parameter collision `4c-1`; cusp/fold-parameter collision `c+2`. Thus the candidate intrinsic source-discriminant points are the seven rational values and q1/q2, with q3 absent. This candidate detects the computed pair collisions, cusp collisions, and fold incidences; no argument here proves it is a complete discriminant for topological triviality of the affine complement family.

## Actual-source complement computations

For rational samples, `zvk_oracle.sage` computes a lexicographic elimination equation from `(t,p(t),q(t))`, compares it with the independent resultant, and checks irreducibility/squarefreeness before ZVK. GAP's `LowIndexSubgroupsFpGroup(9)` supplies the finite degree-nine census. The script also applies a provisional cycle-profile filter to the listed ZVK presentation generators; the identification of those generators with the actual-source marked meridians is not independently certified here. The saved exact logs are in `points/`.

| residue c | exact ZVK presentation summary | GAP / mark result |
|---|---|---|
| `3` | prior exact rational run: source-first elimination agreed with resultant (scalar 1); projections `alpha=0,1/3,-2/7` each returned one generator, no relators, abelianization `Z` | each reported one index-9 class and order-9 image with 9-cycle meridian data. The original stdout was not retained in `points/`; this is an execution-record summary, not a frozen raw transcript. |
| `0`, `1/4`, `4/3`, `-2` | both projections `alpha=0,1/3` give `pi_1 = Z` (one generator, no relators); resultant scalar checked exactly | for each, the alpha=0 presentation has one index-9 class and its meridian is a 9-cycle |
| `4` | both projections give 2 generators, 2 relators, abelianization `Z` | index-9 class profile `[1,1,1,2,1,3,1,4,1]`; one index-9 class, image order 9, both tested presentation generators act as 9-cycles |
| `2` | both projections give 4 generators, 6 relators, abelianization `Z` | GAP profile `[1,1,2,9,2,20,7,47,25]`; none of the 25 index-9 actions gives every tested presentation generator cycle profile in `{2^2 1^5, 3 1^6}` |
| `q2`, choosing `c=3+i sqrt(15)` | exact QQbar implicitization/resultant scalar 1. `alpha=0` gives one generator, no relators; `alpha=-2/7` gives 3 generators, 5 relators | alpha=0 GAP finds one index-9 class with tested presentation-generator cycle `[9]`; the provisional filter is empty. GAP simplification leaves the alpha=-2/7 presentation at 3 generators/5 relators; equivalence to `Z` was not established. |

The rational point results are point computations, not component results. At c=2 and q2, the displayed cycle filter is not an exclusion: the local source type may change on these discriminant points, and the map from actual-source marked meridians to the ZVK presentation generators remains to be certified. c=1 was not recomputed here; its reviewed packet is not a generic-id7 proof.

`zvk_algebraic.sage q2` also previously emitted a Sirocco abort on the `alpha=1/3` run; that output is inconclusive. The alpha=-2/7 presentation is not a second group oracle for `Z`, since GAP simplification did not identify it with `Z`. No q1 group computation was run in this lane. A separate fresh Astra lane is handling q1.

## First gap and non-claims

**First gap:** prove topological constancy of the actual affine complements on each genuine parameter component, or stratify further and certify a representative on every resulting component; reconstruct the actual-source marked local meridians in the computed ZVK presentation. The c=3 point is only one sample on the open parameter locus, and its group cannot be transported across the candidate source discriminant without an applicable theorem.

**Non-claims:** the source-pair polynomial is not yet proved to be a complete topological discriminant; q1 is uncomputed here; q2's second projection is unresolved; the marked criterion has not been validated at special local types; no uniform theorem or exclusion for id7 off c=1 follows from this packet. The sheared projection-discriminant attempt timed out at the local 120-second cap and its alternate Singular projection introduced extra projection-dependent factors; neither result is used.

## Reproduction

From the repository root, exact runs used SageMath 10.9 and Singular 4.4.1 with two-minute caps:

```sh
timeout 120 sage research/autonomous-20260923/campaign-r6a-id7/stratify.sage
timeout 120 Singular research/autonomous-20260923/campaign-r6a-id7/source_nodes.sing
timeout 120 sage research/autonomous-20260923/campaign-r6a-id7/zvk_oracle.sage c2 2 0 1/3
timeout 120 sage research/autonomous-20260923/campaign-r6a-id7/zvk_algebraic.sage q2
```

The captured outputs are `points/stratify.log`, `points/source_nodes.log`, `points/c2.log`, and `points/q2.log`, respectively. Other rational samples are retained in the adjacent `points/*.log` files. The exact source scripts, outputs, and this packet are pinned by `manifest.sha256`.
