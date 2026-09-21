# Independent proof audit — unibranch local saturation/Euler obstruction

VERDICT: PASS (conditional on the frozen actual-source C31/C126/C201--202
interfaces; no first bad bridge in the replacement argument)

## REVIEWED SCOPE

I froze the author packet
`/home/ert/proj/jc2-scratch.WuqWEE/codex-unibranch-local-saturation-euler.md`,
SHA-256
`f7144910a60e6990cdf05723b988bc4602f47fb31f15dffc52f308da5c551cbf`.
The scope is the general unibranch source-Euler lemma and its totally ramified
parametrization corollary.  I do not rely on the superseded exact smooth-
branch intersection count.

Frozen research checkout: `21d6b9a166435cbbfc63535ca79f9a85c1329f72`.
Relevant source/review SHA-256 values:

| input | SHA-256 |
|---|---|
| C/31 source Euler/retention | `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0` |
| C/67 fresh C31 repair review | `7dd045048a76b8180ea98131994ff719fc8b2807df9fc636aceeebd34ce27275` |
| C/126 branch-separation review | `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065` |
| C/126 underlying source | `2a871f323347a6389a026b7ae11ee23964342f169a0ed5a40394cc0d89a15a87` |
| C/201 actual-source interface | `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be` |
| C/202 interface review | `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236` |
| C/124 affine fibre-surjection support | `766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9` |

## FIRST BAD BRIDGE

None after restricting the conclusion to the stated actual-source interface.

## EVIDENCE

1. **Actual retained upper bound.**  For a finite stratification set `S`
   containing all singular points and the selected unibranch point `y0`,
   C31 gives the source Euler decomposition with local terms
   `n_y=#F^(-1)(y)`.  Since the irreducible normalization is `A1`, the
   normalization has exactly `b_y` points over `y`, and

       chi(C minus S)=1-sum_y b_y,
       chi(A2 minus C)=sum_y(b_y-1).

   The smooth stratum has one common retained degree `d`: the smooth locus
   of an irreducible curve minus finitely many values is connected, and C31's
   no-isolated-omission argument makes the retained covering constant there.

   Every actual source point over `y` is etale, hence gives a singleton local
   orbit retained by every incident branch test.  Distinct source points give
   distinct sheets, so

       n_y <= |intersection_j R_(y,j)|.

   C126's actual missing-branch separation makes the complements of the
   `R_(y,j)` pairwise disjoint.  With `|R_(y,j)|=d`, inclusion-exclusion gives

       n_y <= b_y*d-(b_y-1)*mu.                         (1)

   This is only an upper bound; it does not identify every intersection sheet
   with an actual source point and does not assume smooth incident branches.

2. **Euler sign and saturation.**  Applying C31 on the original source
   `X=A2` gives `chi(X)=1` and therefore

       1 = mu*sum_y(b_y-1)+d*(1-sum_y b_y)+sum_y n_y
         = d + sum_y [n_y-b_y*d+(b_y-1)*mu].             (2)

   Each bracket is nonpositive by (1).  At the selected unibranch point,
   `b_y0=1`, so its bracket is `n_y0-d`.  Discarding the other nonpositive
   brackets yields

       1 <= d+(n_y0-d)=n_y0.

   Thus the actual source fibre over every unibranch value is nonempty.  This
   direction of the inequality is correct; no exact singular-fibre formula
   is being smuggled in.

3. **Local transitivity contradiction.**  An actual source point over `y0`
   supplies an etale local section, hence a sheet fixed by the whole local
   group `L_y0`.  If its image in the global complement group is transitive
   on `mu>1` sheets, such a fixed sheet cannot exist.  This proves the
   abstract actual-source lemma.  C31's finite-normalization converse and
   C201--202's no-isolated-omission/full-SNC interface are exactly the needed
   source conditions; no abstract cover or freely chosen retained labels are
   substituted.

4. **Totally ramified coordinate.**  For `(u,v)=(t^r,q(t))`, `u=0` has only
   the normalization preimage `t=0`, so `y0=(0,q(0))` is unibranch.  For a
   sufficiently small regular nonzero `epsilon`, all `r` roots of
   `t^r=epsilon` lie near zero; birationality makes their `q`-values distinct
   off the finite discriminant set.  One vertical disk inside a small ball
   about `y0` therefore contains the entire generic vertical fibre and all
   its puncture meridians.

   The resultant is monic of degree `r` in `v`.  Bounded `u` bounds every
   root `t` of `t^r=u`, and then bounds `q(t)`, so there is no finite-base
   escape.  Affine Zariski--van Kampen (equivalently the reviewed monic
   fibre-surjection lemma) says the generic vertical puncture group surjects
   onto `pi_1(A2 minus C)`.  Choosing its basepoint in the small disk puts all
   those generators in the image of `L_y0`, hence `L_y0 -> G` is surjective.

   The actual complement action is transitive, so the local action is
   transitive as well.  This contradicts the nonempty fixed sheet from (2),
   and excludes the complete curve for every `mu>1`, without a coprimality,
   reality, or other-singularity assumption.

## CONDITIONAL SUFFIX THAT SURVIVES

The theorem is established at the imported actual-source scope.  The result
does not assert that every special-infinity curve has a totally ramified
coordinate, does not cover a component inside a larger divisor, and does not
construct a Keller source from monodromy data.

## UNNECESSARY DEPENDENCIES / REOPENING

C168--169 and the superseded exact smooth-branch lemma are unnecessary.
Reopen if a consumer drops completeness, actual finite normalization labels,
the no-isolated-omission/full-SNC boundary hypotheses, connectedness of the
finite complement cover, or the no-escape condition needed for vertical
Zariski--van Kampen.
