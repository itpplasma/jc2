# Independent Luna review: multi-active saturated fixed core

Date: 2026-09-23.

## Frozen input

- Commit: `4dee09ab83c69376cc62a330f3876372f12950b6`.
- Candidate path: `research/connector-20260923/multi-active-fixed-core/proof.md`.
- Git blob: `9fe023a694c76963f28af6509869958d5f0e19a8`.
- Candidate SHA-256: `8ba3f7a3886b516b8e0c0d2cccd83a49e3a56f2a301ce30fc42fb086dc9c8e43`.
- One-fibre active-core proof/review SHA-256: `64248882fd369bfeba59ec15c27b50cb9817e790666c2e096d8c82017c77e695` / `a1c72460031525f1b87978281825135de3238b0107d6a4321c4ecbadc26d9275`.
- Source-preserving active-core proof/review SHA-256: `e9b661f2b42578c4602f376d1c5657614638913f49afe27c0561b7544c3d4752` / `b78c292cdc550ba8e3b3eaa3179eeaf71e66d154b5f08df18fd171cc1fd3cc32`.
- C/267 proof/review SHA-256: `c3dcf4c6bccf9b8009afce4b21ffdede1a9a9212810737573563037cae436b1f` / `7a9ba962565d6cf1e995f9f1ea9766ca0326a34eca7676aaea6df7b425bd0c79`.
- S3 wrong-frame review SHA-256: `8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5`.
- C/287--288 proof/review SHA-256: `ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f` / `f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7`.
- C/305 asynchronous-cluster proof/review SHA-256: `a3ed6a11db2d23e5e68504a1b5c97f1f797a73eaad09fcbe573eddaf73bf7e95` / `9a9cac715ffb65a2fe8fab1de034c2c8fee6a9b2d39c74980ce6789666a654f3`.

## Verdict

**Theorem A: PASS. Theorem B: PASS as a fixed-core consumer. Section 6: PASS as an abstract conditional transport-deficit lemma.** I found no first bad bridge in the actual-source factorization, source Euler accounting, common-fibre generation, per-component fixed-core bound, or orbit/index argument. None of these results supplies generation for arbitrary active supports or closes R7/JC2.

## Theorem A

Theorem A is logically equivalent to §3 of the separately frozen `multi-active-saturation/proof.md`. For a nonconstant complex polynomial, `p_i^{-1}(a)={t_i}` exactly when `p_i(t)-a=c_i(t-t_i)^{r_i}`: factor `p_i-a` over `C`; a singleton set of roots means it has one distinct linear factor. Both statements require actual finite birational polynomial normalizations and one common target value `a` across all active components. This is also precisely the common-fibre condition in the reviewed sole-active packet when `h=1`.

The proof of the multi-active case checks out. Each `p_i` gives a finite projection and, by finite birationality, a monic reduced equation in the second coordinate. Over `a`, component `i` has one normalization point, so it contributes one local analytic branch at its point in `P`; multiple components may share a point of `P`. On a sufficiently close regular vertical fibre, all punctures lie in the corresponding disjoint local disks. A geometric meridian system in that fibre lies in the actual based local groups at `P`; monic affine Zariski--van Kampen makes the fibre group surject onto `pi_1(T minus B)`. The proof uses those same arcs for its based groups and makes no later connector change. Each active component occurs once, so (4)--(5) and the support union bound leave at least `1+u` common fixed sheets, contradicting transitivity for `mu>1`.

The degree-one endpoint also closes: finite birational normality gives `Y=T`; the original source is an affine open in this plane. By Stacks [Tag 0BCQ, Lemma 31.17.5](https://stacks.math.columbia.edu/tag/0BCQ), a nonempty complement has a codimension-one component. Since a curve in `A2` is principal, its equation restricts to a nonconstant unit on the source `A2`, impossible. Thus the open is all of `T` and the four polynomial inverse identities follow.

## Theorem B

The reducible-support local factorization follows from the actual-source hypotheses, not from assuming a splitting of the abstract local complement group. At a point `p`, local monodromy orbits are the points of the finite fibre. A non-singleton orbit lies on its unique ramified missing prime; disjointness and analytic unibranchness assign it to exactly one target branch `beta`. The actual local summand extends across the other branches, so their meridians act trivially on this orbit. The branch normal-closure images therefore have disjoint supports and together form the local image. Each factor contains a meridian conjugate to the generic meridian of its component, hence `s_(p,beta)=w_i+delta_(p,beta)` with `delta>=0`; its complement consists exactly of the etale singleton orbits. This applies to any number of active components under the stated boundary interface.

The Euler stratification is on the same saturated `U`, including all index-one omissions. With `S` enlarged by finitely many exceptional smooth values, the curve Euler formulas remain valid (an added smooth point has branch count one); the local factor there is cyclic and has `delta=0`. Substitution gives (4) and retains the `u` term. No inactive component is deleted from the source accounting.

For each active component, the chosen normal tube and stem transport every branch factor for that component so it contains the same based meridian `sigma_i`. Its support is therefore `supp(sigma_i)` plus exactly `delta_(p,beta)` further letters. Counting `supp(sigma_i)` once per component and applying the union bound gives

```text
|supp(H)| <= sum_i w_i + sum_(p,beta) delta_(p,beta) = mu-1-u,
|Fix(H)| >= 1+u.
```

The separate component tubes are safe because Theorem B asserts only this fixed-core count. It does not infer transitivity or generation after separate whiskering. The subset refinement follows by omitting the corresponding nonnegative support costs from (4). The normality/setwise-invariance producer in §5 is also correctly conditional: an invariant nonempty proper subset contradicts transitivity, but the proof does not claim such invariance is automatic.

Purity in the saturation dependency is correctly used at a point of an index-one missing prime: the finite map is quasi-finite, the source local ring is normal, the target local ring regular, dimensions agree, and every height-one specialization is unramified. These are the hypotheses of Stacks [Tag 0BMB, Lemma 58.21.4](https://stacks.math.columbia.edu/tag/0BMB). This is already part of the independently reviewed source-preserving dependency; it does not introduce a new smoothness assumption on `Y`.

## Section 6

Since `B` is nonempty, some generic active meridian is nontrivial. Together with `|Fix(H)|>=1+u`, this gives at least `2+u` H-orbits: the fixed letters are singleton orbits and at least one additional orbit lies in the moved support. A permutation `t` has transposition length `ind(t)=mu-#cycles(t)`; each transposition can merge at most two current H-orbits. Therefore if adjoining `t_1,...,t_m` makes the generated action transitive, `sum ind(t_l)>=q(H)-1>=1+u`. The graph on H-orbits with edges `O(x)--O(t_l(x))` has components exactly the orbits of the enlarged group, so its connectivity test is exact. Both claims are correct.

This is a necessary deficit bound, not an actual source producer. The packet properly requires any `t_l` used for a Keller application to come from justified based loops or connector comparisons. The sharp abstract construction is correctly marked as non-Keller data and shows the scalar budget alone cannot force more.

## Relation to prior controls and scope

C/287--288 already contains the weighted source-core budget for the complete nonproper divisor and the common-pure-power fibre producer. Theorem A does not claim new geometry there: it restricts the same producer to the active support and uses the saturated `U` budget to allow arbitrary inactive decorations. The reviewed one-fibre active-core result is its `h=1` case; it does not handle multiple active components. Theorem B generalizes the source-preserving active-core fixed-sheet consumer to reducible `B`, but leaves its generation producer open.

C/305's asynchronous cluster result has its own root-window and based-braid hypotheses; it does not imply generation for arbitrary overlapping active unions. Theorem A instead uses the direct monic common-fibre geometry. C/285's S3 control forbids independently aligning retained sets after generation. Theorem A avoids this by proving generation in the actual vertical-fibre frame and performing no later rewhiskering. Theorem B separately uses component frames only for the support bound and asserts no generation, so it also respects the control.

Theorem A is scoped to a shared collapsed first-coordinate fibre for every active component. Theorem B supplies a fixed core for arbitrary nonempty active support; it does not prove the core invariant, normal, or transitive-generating. Section 6 measures a necessary transport cost but supplies no upper bound. General active R7 configurations and unrestricted JC2 remain open.

First bad bridge: **none within these scopes.**
