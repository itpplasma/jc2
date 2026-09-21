# Independent Luna audit: BP21-02 no-fixed-sheet packet

Date: 2026-09-21. Reviewer: fresh Luna review at the frozen shared
checkout. This is an evidence review, not an authoritative promotion.

## Frozen candidate and dependencies

The review base is

    51b82ecfd4c577a14b622ad4ccfa2c08cd68f9e0.

The candidate directory is
`research/unblock-round-20260920/torsion/workers-20260921/R1-no-fixed-sheet/`.
The principal candidate SHA-256 values at freeze are:

```text
README.md               91f3cdc9513cb4cd5b4e1f68bad61f78785b35b665d3e9421a4343203c73442c
01-target-and-bridge.md dc40ba73f1133e68700ee19746133d97244972767ae9ca388c202e9df33e258e
02-result.md             200395107a0292a258c7368aff5db39f7efc1c153acf79ba8aaddda9b5764663
deps_blobs.txt           eb479c6a50009b22879e575c53e03cb653b9de847651fa84d03dc37b19bbd579
receipt.txt              f16ec46cb17aa62de3393d700eda1153b4bb4b74ce26bf7b4216abe0f42788fc
local_model_enum.py      1ee3c0b1654d959f4eee9a2096964da83f089679f36a43c0ed7a3a0f0f4b09faec
bm_curve.sage            bcc2255662a9aa86f485c4bd104aabb7a06849592341420696bd8a5426f64ed0
bm_k38_direct.sage       6dd37543a71230cf41d2bc76949cddb4354691ac92c546307f198e8a760fcad1
k38_profile.sage         02d8f7e46770b8d4774edf47fbd7c5467c20211eb108c1c481e7c2b172b9e003
cyclic_test.g            65afbfb5b2375f31975adb04b33480841b5dd6caf2903933e0cee6af14d66371
gen_test.g               a07415ef090cfaa58b4cb1d8c9c1a9510729ce03695b96f1d2b49758e7074e6f
nfs_test.g               128d90542842e9850d4f27771cd135f699bb861df929c0826b637391b431a8ab
A6_data.g                43a0f8ff9034cff82b92e29e561db8ca4cd08ac117e8d16bc1669d8dff5513fa
A6swap_data.g            d46369a502096f52332e891a3f557db363dac93c6c08317d60329795e382e965
A6p_data.g               80bc627f4c6c41f1f30d32c0ce91ce4a5104fc4f7bfb5e07f88caf0badc116c9
K38n_data.g              2c203a665f30aea789fffa87c220ae3dcfaca915e27a389e0c3ae21fdef03e88
C295_data.g              bccd01f79f7184ce5fb067f0bdd3027add8f16f0deddfe09de29684d903cfb76
```

The reviewed source dependencies were read at these SHA-256 pins:

```text
C/31  426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0
C/126 6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065
C/284 0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7
C/285 8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5
source-equality-04b870fa/proof.md
      14e7c4bd0d3a7f244e71eb03786586ff81fe31119c5c58e9ad540e8ca67eaa52
R1-nofold/02-result.md
      0204a5d80ca92b7494d638c1c040972c86163801ace884bfccbce0931d0530b2
```

The source-equality and R1-nofold files are author-level inputs here; they
are not treated as independently reviewed theorems. C/285 and the BP21-01
review are used only at their stated scopes. No authoritative PLAN, graph,
or route ledger was edited.

## Verdicts

| Claim | Verdict | Exact scope |
|---|---|---|
| Theorem 1.1, pure counting and cusp divisibility | **PASS WITH SCOPE** | Actual complete irreducible divisor, normalization `A1`, `N>=1` nodes, one unibranch `A_(2h)` point; C/284--285, C/126, C31 and the reviewed `e>=2` gate retained. |
| Lemma 2.1, path-independent fixed count | **PASS WITH SCOPE** | The permutation identity is correct, but its application to all admissible tube images is conditional on the author-level R1-nofold formula (1.1) and residue degree one. |
| Instance (I), two-critical `A6` member | **PASS WITH SCOPE** | Exact group arithmetic gives `G=Z` for the frozen sirocco presentations; the reviewed abelian-complement consumer then excludes the literal curve, conditional on the presentation being the actual affine Zariski--van Kampen presentation. |
| Instance (II), normalized `(3,8)` `A2+A8` member | **FAIL WITH SCOPE** | The frozen presentation has index-one joint subgroup, but the identification of those words with C/284's actual same-normal-tube local groups is still the unreviewed R1-nofold/CLEAN-CHAIN bridge. |

Thus the packet supplies a sound source-counting residual and two useful
computational controls. It does not independently close the second named
curve or the universal H_A producer.

## Theorem 1.1: independent reconstruction

The source identity used here is the reviewed C/284--285 identity, not an
assumed projection or the author-level source-equality packet. With `k=1`,
C/284 (4.2) gives

    n_y = |R intersect Fix(K)| = 1.

At an ordinary node, C/126's reviewed branch separation gives
`n_node=2d-mu>=0`. Writing `e=mu-d`, this is `mu>=2e`, equivalently
`d>=e`. The reviewed BP21-01 gate supplies `e>=2` for an irreducible
complete divisor with `mu>1`.

Let `s_1` and `s_2` be the two cusp meridians in the local
`T(2,2h+1)` group, with

    s_2 = (s_1 s_2)^h s_1 (s_1 s_2)^(-h).

The unique source point counted by `n_y=1` is a singleton `K`-orbit
`{omega_0}`. For every other `K`-orbit `O` meeting `R`, put
`r_O=|O intersect R|` and `a_O=|supp(s_1) intersect O|`. Since `s_2` is
conjugate to `s_1` by an element of `K`, a non-singleton such orbit has
`a_O>=1`, and the transitive two-generator index graph gives

    |O|-1 <= ind(s_1|O)+ind(s_2|O)
           = 2 ind(s_1|O) <= 2(a_O-1).

Because `s_1` fixes `R` pointwise, `a_O<=|O intersect M|`, where
`M=Omega\\R`, and therefore

    r_O <= |O intersect M|-1.

If `d=1`, `mu>=2e` and `mu=d+e` force `e<=1`, contrary to the gate. Hence
`d>=2`, and summing over the `t>=1` retained-containing non-singleton
orbits gives

    d-1 <= e-t <= e-1.

Thus `d<=e`; together with `d>=e`, this forces

    d=e,  mu=2e,  t=1.

Equality forces the one nontrivial orbit to contain all `M`, to have size
`2e-1`, and to carry one `e`-cycle for each cusp meridian. The two supports
cover the orbit and each has size `e`, so their intersection has one sheet.
The generic source meridian cycle decomposition then has exactly one
nontrivial cycle and no missing fixed cycle. Since generic missing primes
of index `a_j` and residue degree `f_j` contribute `f_j` cycles of length
`a_j`, this proves one missing prime with `(a,f)=(e,1)`. This step is the
actual source-index identity; it is not the unsupported inference “one local
missing point implies residue degree one.”

For the divisibility, `w=s_1s_2` restricts to a `(2e-1)`-cycle on the
nontrivial orbit. The central element `w^(2h+1)` preserves
`Fix(s_1|O)=O intersect R`, which has size `e-1`. Every cycle of a power of a
`(2e-1)`-cycle has length dividing `2e-1`; invariance of a set of size
`e-1` forces that length to divide `e-1`. Since
`gcd(2e-1,e-1)=1`, the central element is trivial on `O`, and hence

    2e-1 divides 2h+1.

The converse local model in the packet is correct: with
`a=(1 ... e)`, `b=(e ... 2e-1)`, one has `ab` a `(2e-1)`-cycle and the
torus relation exactly when `h == e-1 (mod 2e-1)`. No finite action
enumeration is needed for this implication. The exhaustive Python output
was replayed and agrees with the theorem for `h=1,2,3,4`; its mutations
also enlarge the residual when the ledger, node inequality, or `e>=2` gate
is removed. Those checks are controls, not the proof.

No unsupported bridge was found in this theorem. It does not require the
author-level R1-nofold model, the author-level source-equality proof, or a
classification of cusp actions beyond the displayed local relation.

## Lemma 2.1: what is and is not path-independent

For any actual group element `c`, the equality

    R intersect Fix(c K c^(-1))
      = c( Fix(K) intersect c^(-1)R )

is an immediate permutation identity. If the generic meridian has exactly
one residue-degree-one missing prime, then

    R = Fix(g_(j0)),

because there are no missing unramified one-cycles. The R1-nofold relation
`c g_(j') c^(-1)=g_(j0)` then gives
`c^(-1)R=Fix(g_(j'))`, and `g_(j') in K^(j')` gives
`Fix(K^(j')) subset Fix(g_(j'))`. Therefore

    |R intersect Fix(c K^(j') c^(-1))| = |Fix(K^(j'))|.

The count is consequently independent of the chosen connector `c`; the
canonical rebased local groups for different entries in one cluster are
conjugate, so their fixed-set cardinalities agree as well.

The limitation is exact. The premise that every admissible R1 tube image
has the displayed form is §1.1 of the author-level R1-nofold packet. C/285
does not prove that formula; it proves the common retained-set theorem for
paths already chosen in the actual normal tube. If residue-degree-one is
dropped, `R` need not equal `Fix(g_(j0))`; only the inequality stated in the
packet survives. Thus this lemma is not a general arbitrary-connector
theorem and cannot itself certify the `(3,8)` tube choices.

## Instance (I): exact group result and source consumer

The frozen `A6_data.g`, `A6swap_data.g`, and `A6p_data.g` presentations were
rebuilt independently with the new `check_independent.py`, using Sage's
`libgap` interface but not the packet's GAP procedures. The result was:

```text
A6_data.g     simplified_gens=1 relators=0 meridian_images=[f1,f1,f1,f1]
A6swap_data.g simplified_gens=1 relators=0 meridian_images=[f1,f1,f1,f1,f1]
A6p_data.g    simplified_gens=1 relators=0 meridian_images=[f1,f1,f1,f1]
C295_data.g   simplified_gens=4 relators=6 meridian_images=[f1,f2,f3,f4]
PASS: independent libgap replay
```

For each frozen presentation, GAP's simplification is an exact isomorphism,
so the conditional group statements are `G ~= Z` for the A6 inputs and a
nonabelian presentation with four generators/six relators for the C/295
control. The receipt also records the two-projection calculation and the
low-index cyclic profile. The C/295 control is useful evidence that the
pipeline did not simply collapse every presentation to `Z`.

The reviewed consumer
`UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM` applies directly once the
literal A6 complement is established as abelian: an actual complete
nonproper set with abelian complement forces `mu=1`. This gives a valid
per-curve exclusion at the frozen computational presentation scope and does
not depend on the unreviewed tube model. The alternative C/284 reading
(`K` contains a meridian generating `G`) is also group-theoretically sound,
but its identification of the particular tube image uses the same R1 model
and is not needed for the abelian composition.

The remaining qualification is computational: both braid datasets were
produced by Sage/SIROCCO, and no second braid-monodromy implementation or
independent path-tracking certificate was supplied. The exact libgap replay
verifies the presentation-to-group step, not the specification-to-presentation
step. Therefore this is not a universal R1 result or an independently
certified all-input proof.

## Instance (II): normalized `(3,8)` calculation

The independently rerun `k38_profile.sage` reports degree `8`, squarefree
and irreducible resultant, total Tjurina number `12`, one `A_8`, one `A_2`,
and two conjugate nodes at the displayed parameter values. This supports the
literal curve identification; it does not certify the source realization.

The frozen `K38n_data.g` presentation was rebuilt and the chain subgroup was
constructed directly from the record fields `X`, `v`, and `S`, with common
base sheet `j0=3`. The independent result was

subgroup_words = [f3,
  f2^-1*f3^-1*f2^-1*f1*f2*f3*f2,
  f2, f3]
index(G, subgroup) = 1
```

This is a valid, degree-independent group-theoretic certificate for the
following conditional statement:

> If these four words are the two actual C/284 tube-whiskered local groups
> for paths in one common normal circle bundle, then their image is the full
> complement group. C/284--285 then forces a common retained fixed sheet,
> while a transitive degree-`mu>1` action of the full group has none; the
> literal curve is excluded.

The first unsupported bridge is the antecedent. The packet obtains it from
the author-level R1-nofold formula (1.1), calls the arms “trivial base loops,”
and uses the pieces-relator driver `bm_k38_direct.sage`. That driver avoids
the full Artin action of the `s^9` A8 braid; it inserts the local torus/node
relations in transported `X` generators. This may be the right local
adapter, but the exact map from those words to paths in C/284's actual tube
`P` has not been independently proved. The R1-nofold packet itself leaves
the universal CLEAN-CHAIN/source-faithful attachment as its first open
implication and explicitly labels its closed examples author-level.

The low-index ledger output through degree eight is only a supporting finite
control. It cannot replace the index-one computation, and neither can it
prove an all-degree source statement without the actual tube identification.
The index-one computation itself is exact once the presentation and words
are accepted, but it does not repair the geometric bridge.

## Execution and limitations

Replayed checks:

* `timeout 120 python3 local_model_enum.py single`, `mut`, and `pair`: all
  returned the packet's exact lists and mutation controls.
* `sage -python review-luna-51b82ecf/check_independent.py`: passed the three
  cyclic A6 presentations, the C/295 negative control, and the K38 index-one
  calculation.
* `timeout 120 sage k38_profile.sage`: passed the displayed degree,
  squarefree, irreducibility, and Tjurina checks. Sage emitted a generated
  `k38_profile.sage.py`; it was deleted immediately and is not part of this
  review.

The current review host has Sage/libgap but no standalone `gap` executable,
so the packet's exact GAP low-index and original receipt commands were not
rerun independently. The libgap replay is a separate reconstruction of the
presentation and subgroup, but it uses the same underlying GAP library for
the group algorithms. No claim of a second braid implementation is made.

## Proof-audit summary

**VERDICT:** FAIL WITH SCOPE for the packet's claimed universal/source-faithful
`(3,8)` exclusion; PASS WITH SCOPE for Theorem 1.1, Lemma 2.1's algebra under
the stated R1 premise, and the A6 per-presentation abelian exclusion.

**REVIEWED SCOPE:** the exact packet at base `51b82ecf`, its listed reviewed
source identities, and the two frozen computational presentations.

**FIRST BAD BRIDGE:** the author-level identification of the normalized
`(3,8)` chain words with actual same-normal-tube local groups, together with
the unreviewed local-relator/pure-braid adapter used to construct its
presentation.

**EVIDENCE:** pure counting and divisibility are independently derivable;
libgap reconstructs `G=Z` for A6 and index one for K38 from frozen records;
the source consumer C/284--285 is independently reviewed at its actual-tube
scope; the author-level R1-nofold formula is the missing source/path input.

**REPLACEMENT ARGUMENT:** conditional only: prove that the displayed K38
words are the images of the two local groups under explicit paths in one
actual C/284 normal tube, and certify the local-relator map from the literal
braid. Then the index-one certificate composes immediately with C/284--285.

**CONDITIONAL SUFFIX THAT SURVIVES:** Theorem 1.1 reduces every one-bad-point
case with at least one node to `mu=2e`, one residue-one missing prime, and
`2e-1 | 2h+1`; Lemma 2.1 gives the exact fixed-count reduction whenever its
R1 tube formula and residue-one condition hold; A6 is excluded per its
frozen abelian complement presentation; K38 is excluded conditionally on its
actual-tube identification.

**UNNECESSARY DEPENDENCIES:** the author-level source-equality proof is not
needed for Theorem 1.1; the R1-nofold formula is not needed for the A6
abelian-complement consumer; finite low-index enumeration is not needed once
the K38 index-one certificate is accepted.

**NON-CLAIMS:** no universal no-fixed-sheet theorem, no universal R1
generation theorem, no conclusion from a finite degree cutoff, no independent
validation of Sage/SIROCCO braid monodromy, and no unrestricted JC2 proof.

**REOPENING CONDITION:** independently prove the R1-nofold same-tube formula
for this normalized member (including the path/connector map and local
relation convention), or provide an explicit C/284 normal-tube path and
source-labelled Zariski--van Kampen certificate yielding the displayed K38
subgroup.
