# Focused audit: full-discriminant / compact-tube repair

## Freeze and provenance

Review mode: `REVIEW` / focused repair audit.  The exact review base is

```text
af415e03a061f59e5ab26fbdbc863cecf51770dc
```

The worktree had only the pre-existing unrelated changes to
`scripts/README.md`, `scripts/gate.py`, and
`research/r24-common-prefix/global-prefix-verification.json`; this audit did
not touch them.  No authoritative file was edited.

The candidate and inherited inputs were re-hashed at this freeze:

| input | SHA-256 | git blob |
|---|---|---|
| `03-repair-full-discriminant-tube.md` | `f1c2e6a2c8660eee79ccdc31f32d5875f4a8aa231b014f1c62486a178e57751f` | `0a50c5754ef2f1a89dcd2226047e7cbf80433c18` |
| prior fold-inclusive review | `4081bca12f454f75937820bb48e2bcc1b2ad3d42b685390d2a15d13ed15a0538` | `d7534158dc9932d03d6d08c624b870660e942e1b` |
| inherited W1 `R1-nofold/02-result.md` | `0204a5d80ca92b7494d638c1c040972c86163801ace884bfccbce0931d0530b2` | `41b3549da9b69bae8f92e34908ca9e85547cbed8` |
| inherited W1 tube review | `e37247082e3d758820a37186c0694800c7a45ae25d242325842393db4fe4eac6` | `e6a0c2b8522e6b5f54a48fb6da76366b5765305a` |
| C/284 tube-frame repair | `0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7` | `5b6ef6cfd829196cf6b0be27109cab67eb2967c1` |
| C/285 independent review | `8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5` | `3a7fc90f2db6bde6ed054361d7d7de2bfe991e02` |
| C/31 source/Euler input | `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0` | `63a86c532c783ea0722164d5e3111b27cf0403f5` |
| C/126 branch-separation review | `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065` | `ee7313cd1d7a4da094d91d0278128519ec0edad7` |

The inherited W1 review is consumed only at its stated scope: full affine
Zariski--van Kampen relators, finite `x`-projection, products of geometric
basis loops, and a normal tube over the compact projected path set.  It is
not being reused as a universal fold-clean-chain or independent
Sage/sirocco braid certification.

## Verdict

**VERDICT: PASS WITH SCOPE for the repair.**  The new text does repair the
specific node-value error and, together with the independently reviewed W1
adapter, supplies the marked compact vertical-to-normal-tube/cocycle bridge
for the fold-inclusive packet at the scope below.  Theorem 2 can therefore
move from `REPAIR` to `PASS-WITH-SCOPE` for that scope.  No universal producer
or unrestricted JC2 status changes.

### 1. Full discriminant: the flagged error is actually removed

The old assertion that `p`-noncritical fibres are smooth fibres of the plane
curve was false at an ordinary node.  The repair defines

```text
Disc_x = {x : the fibre has fewer than n distinct image points}
```

and explicitly includes both the critical values of `p` (bad points and
smooth folds) and all node values.  For `x` outside this set, distinct roots
of `p(t)=x` have distinct images; `p'(t) != 0` gives a transverse vertical
line; and, in the packet's stated singularity scope, a singular point is
excluded either because it is unibranch with `p'=0` or because it is a
multibranch node value.  Thus the compact arms and circle boundaries really
lie over `C^o` and have `n` distinct smooth points.

This is not merely a label correction.  The elementary exact control

```text
p=t^2, q=t^3-t:   F=-x^3+2x^2-x+y^2,
disc_y(F)=4*x*(x-1)^2;
```

has a node at `(x,y)=(1,0)` with `p'(1)=2`, `p'(-1)=-2`, while the only
critical value of `p` is `0`.  The added node value `1` is therefore exactly
what the old sentence omitted and what the repair excludes.

The scope here is ordinary nodes plus unibranch bad points and smooth folds,
as in the fold-inclusive target.  The phrase “node or worse” in the repair
must not be read as a new theorem for arbitrary multibranch singularities.

### 2. Compact vertical tube and marked endpoint adapter

Over the repaired compact set `K`, the finite cover of parameter roots has
no collisions and every image point is smooth with `p' != 0`.  The vertical
line is consequently a transverse complex normal line.  Compactness gives a
uniformly small positive radius (or a continuous radius), so the vertical
circles and disks form an embedded normal tube over the lifted compact path
set in `C^o`.

The inherited W1 review proves the needed marked adapter, not just an
abstract bundle assertion:

* the horizontal lift is taken in the actual finite `x`-projection;
* the far lift is null in the affine complement because the resultant is
  monic in `y`;
* at a local endpoint, the vertical meridian is the positive meridian of
  the selected smooth branch in the local ball;
* changing the endpoint normal circle or its normal rotation changes the
  connector only by a local meridian/right power already contained in the
  local group; and
* the compact vertical tube can be used as the C/284 tube on the finite
  collection of paths (or related to the chosen oriented normal tube by the
  relative annulus over the path).

This is the correct endpoint statement: it identifies the actual local
group, not merely a conjugacy class of a permutation subgroup.  The fold
does not lie on `K`; it appears only in the local braid factor around the
avoided discriminant value.  The inherited W1 review explicitly checked
that this compact construction is fold-safe.

The new repair itself abbreviates this endpoint step as “C/284 transport
description gives W1 (1.1)”.  That abbreviation is safe only because the
W1 review above is an inherited reviewed dependency.  Integration should
retain the full hypotheses and should not silently replace this marked tube
by an arbitrary Zariski--van Kampen connector.

### 3. Pure braids and composition direction

There is no permutation-only substitution in the repaired bridge.  With the
inherited right Artin convention,

```text
g_j . beta = c_{beta,j} g_{pi_beta(j)} c_{beta,j}^{-1}
```

where `beta` is the **full braid word** of the complete based path, including
pure twists from node values and all intermediate re-rooting loops.  The W1
review checks in the full relator quotient that

```text
c_{beta beta',j} = c_{beta,j} c_{beta',pi_beta(j)},
c_{beta^{-1},pi_beta(j)} = c_{beta,j}^{-1}.
```

Indeed, before passing to `G`, the first factor is acted on by `beta'`; the
full Zariski--van Kampen relators make that action trivial in `G`.  Therefore
the displayed direction

```text
K_t(tube) = c_{beta_t,j0} K_t^(j') c_{beta_t,j0}^{-1},
    j' = pi_{beta_t}(j0)
```

is the correct direction for a path traversed first by `beta_t`, not its
inverse.  Node detours and pure-braid differences remain in `c`; they are
not discarded because their permutations agree.  This is precisely the
source-faithful point supplied by W1 and missing from the old paragraph.

One notation repair is still required before authoritative integration:
`beta_t` in section 2(a''') should be called the full based braid/path word
(the re-rooting product followed by the final arm/local loop), not merely
“the arm”.  If “arm” is intended as that full word, say so explicitly.  A
literal interpretation as only an open arm would make `c_{beta_t,j0}`
undefined, but this is a presentation defect, not a mathematical failure of
the inherited adapter.

### 4. Scope table

| claim | result |
|---|---|
| node values are removed from the vertical-tube path set | **PASS** at the stated ordinary-node/unibranch/fold scope |
| vertical tube over the compact lifted arms and circle boundaries | **PASS WITH SCOPE**, finite `x`-projection and full discriminant required |
| relative endpoint meridian/local-group identification | **PASS WITH SCOPE**, by inherited W1 (1.1) adapter; retain the marked endpoint and normal-rotation hypotheses |
| pure-braid and cocycle composition | **PASS WITH SCOPE**, full Artin action and full ZvK relator set; not permutation data alone |
| fold-inclusive Theorem 2 | **PASS WITH SCOPE** after the repair, for actual tube paths built from products of geometric-basis loops |
| frozen Sage/sirocco instances | unchanged model/evidence scope; no second braid computation in this audit |
| Theorem 3/equicritical transport | **AUTHOR / CONDITIONAL**, including its full-discriminant stratum correction |
| universal fold-clean-chain producer | **OPEN**, unchanged |

## First remaining gap and surviving suffix

There is no first bad implication inside the repaired adapter once W1 is
accepted at its frozen scope.  The first mathematical open implication is
still the producer:

```text
some actual fold-inclusive basis/tube system has
H_all^ch = F_n, or its image is not contained in a proper finite-index
subgroup of the actual complement group.
```

The conditional suffix is valid: if a full-braid chain certificate is
available for one such actual tube system, the repaired W1 identity realizes
the chain groups in the C/284 frame; Lemma F makes fold groups the base
meridian in the same frame; and C/284--285 supplies the common retained
fixed-sheet contradiction.  This does not prove that such a chain exists for
every fold stratum.

## Non-claims

This audit does not promote the universal fold-clean-chain theorem, Theorem
3, arbitrary multibranch bad points, arbitrary connector generation, any
individual finite word computation to a Keller-source exclusion, or JC2.
It also does not turn the marked vertical adapter into a source action for a
deformed curve or a different complement presentation.
