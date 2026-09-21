# Independent Luna audit — heavy-R1 tube-frame repair

Date: 2026-09-21.

## Frozen inputs

* Candidate: `astra-heavy-r1-tube-frame-repair.md`
  SHA-256 `0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7`.
* Checker: `check_heavy_r1_tube_frame.py`
  SHA-256 `e30a0a1c4703f7ef75761ce6a63ec9ca8c1e192c6cd633117251f92bc163d2aa`.
* Research worktree inspected at `5104aec8e7293d4ab4cdf8a6253f6a872dafac4b`.
  The worktree had unrelated dirty/untracked files; no repository files were
  edited by this review.

Frozen dependency hashes read directly:

* C31 local retention/source Euler:
  `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`.
* C62 review of C31:
  `36b9ec530abf2d7c8fde39f2688cbf07c5257d6a168ddb4c2e100039355a459e`.
* C126 branch separation/local orbit review:
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`.
* C3P primary:
  `b0a9e547fc6162e4561d7e6b2b490e357c3e1eea4606f0e98042a4ead902b8df`.
* C3P independent review:
  `f65c6670c2e992ba3986abd21c03ad2899306d9675e3d5d8906f0bd5bbbd747d`.
* C201 actual-source interface:
  `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`.
* C202 review of that interface:
  `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`.

## Verdict

**PASS, scoped to the stated tube-frame repair.** The packet correctly proves
the common-frame retained-set adapter and the source-Euler fixed-sheet
consumer under its explicit actual-source hypotheses. It does not prove the
remaining local-generation implication and does not close heavy R1 or JC2.

## Reviewed scope and checks

### 1. C3P/tube transport and connector restriction

The packet uses one actual normal circle bundle `P -> C^o`, with all connector
paths `tau_i` chosen in this same `P`. This is legitimate: `C^o` is connected,
the smooth normal bundle is locally trivial, and only finitely many compact
paths are needed, so no uniform radius over the noncompact curve is being
claimed. The horizontal lift is the finite etale cover

    `F^{-1}(C^o) -> C^o`

from C31. Thus path lifting sends retained source points to retained source
points, while the normal meridian fixes each retained label. A loop in `P`
may permute labels, but preserves the retained set. This is exactly the
source-faithful content needed; it does not identify `P` with an arbitrary
Zariski--van Kampen connector system.

C3P independently supports the same distinction: its retained orbit count is
intrinsic for the actual peripheral tube, but it expressly does not turn
cycle data or arbitrary connectors into a source-labelled peripheral model.
The packet respects that limitation.

### 2. Node detours and one-frame local C31 sets

A loop around a deleted node is a loop in `C^o` and hence lifts inside the
same `P`; it preserves the common retained set. The packet does not silently
identify this detour with a guessed meridian word. This is the correct
restriction. C126 supplies the node count independently in its actual local
frame, so the proof does not need to align the node word with the unibranch
words.

For each bad unibranch point, the whiskered local group `K_i` is defined from
the actual local ball and the chosen `tau_i`. C31's local fixed-sheet formula,
with one analytic branch, therefore gives

    `n_i = |R intersect Fix(rho(K_i))|`.

No arbitrary conjugation of local groups is used. The equality is valid in the
single common tube frame because the retained set is transported by the
actual finite-etale source curve.

### 3. Euler/capacity calculation

For a rational irreducible curve with `N` nodes and `k` unibranch finite
singularities,

    `chi(C^o) = 1 - 2N - k`,   `chi(A^2 \ C) = N`.

C126 gives the actual node fiber count `n_node = 2d - mu`. Substitution in
C31's source Euler stratification gives

    `1 = mu*N + d*(1-2N-k) + N*(2d-mu) + sum_i n_i`,

and hence

    `sum_i n_i = (k-1)d + 1`.

Writing `T_i = R intersect Fix(rho(K_i))`, the finite-set union bound gives

    `|intersection_i T_i| >= sum_i |T_i| - (k-1)|R| = 1`.

Therefore the actual tube-frame local groups have a common retained fixed
sheet. If they jointly generate a transitive image and `mu>1`, this is a
contradiction. The argument also covers `k=1`; if `d=0`, the equation itself
is already impossible.

Independent symbolic checks recomputed the node cancellation and finite-set
capacity inequalities for all tested `N<5`, `k<6`, `d<6`, `mu<8`, and all
subsets through `d=5`, `k=4`.

### 4. Exact connector countercontrol

The S3 example is correct:

    `L1=< (12) >`, `S1={3}`;
    `L2=< (23) >`, `S2={1}`.

The original groups generate `S3`; after rewhiskering the second entry by
`(13)`, its retained set and group align with the first, and the generated
group becomes the intransitive order-two subgroup. Thus “first generate with
arbitrary connectors, then independently align retained sets” is false even
for the displayed local permutation data. The packet correctly labels this
as a finite permutation countercontrol, not as a curve or Keller realization.

The checker passed unchanged:

    `PASS: S3 arbitrary connectors generate; aligned connectors do not`
    `PASS: independent finite-set checks, 74958 configurations`

Mutation tests were also run on temporary copies: removing the conjugation,
making the union bound strict, and changing the expected local counts all
failed with nonzero status. This confirms that the checker exercises its
load-bearing assertions rather than merely printing a receipt.

## First bad bridge

None inside the reviewed repair. The first open implication is exactly the
one declared by the packet:

> the local groups at the bad unibranch points, using these common-frame tube
> connectors, must be shown to jointly generate a transitive image for every
> intended heavy-R1 curve.

Neither C3P nor C31 supplies this generation statement. The S3 control shows
why arbitrary-connector generation cannot be substituted for it. A later
consumer must provide an actual based Zariski--van Kampen/contact-tree or
source-action proof of joint generation.

## Conditional suffix that survives

The following is safe to consume, under C201/C202's actual Keller-source
interface, C31, and C126:

    actual common normal-tube connectors
    => common retained set R
    => source Euler forces a common fixed element of R
    => any jointly generating local family is nontransitive for mu>1.

This is a uniform heavy-R1 source adapter, not a universal heavy-R1
exclusion. It also does not address multibranch bad points, deep special
infinity, arbitrary nongraph reducible unions, or T123 gluing.

## Unnecessary dependencies

The conductor packets C264--C269, primitive-projection hypotheses, real-form
arguments, and rank estimates are not used by the repair itself. C3P is
useful provenance for the actual peripheral terminology but is not needed for
the Euler/capacity proof once the common tube is constructed. C201/C202 are
needed when importing C126's boundary hypotheses into an actual Keller source.

## Reopening condition

Reopen if a consumer uses arbitrary Zariski--van Kampen connectors, drops the
full actual-source/SNC/no-isolated-omission hypotheses used by C126, treats a
multibranch bad point as unibranch, or asserts joint generation without an
explicit source-faithful based presentation. No repository or authoritative
graph files were edited by this review.
