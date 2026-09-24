# Independent assembly audit: same-type trigonal unions

Date: 2026-09-24.

## Frozen inputs

- Base commit: `a0e9639ee5278ca8d550477c7e6b098dbde3d757`.
- Candidate proof SHA-256: `b5a2fd2bb6d64aae3f0a07b274d421d5c486dc25096b653bb23941d75c3dbc5d`.
- Candidate patch SHA-256: `e60c5205a72dd71ce066c4116c4657681ac570d24087119f195e5a77edd3ffcc`.
- Smooth-contact reduction proof/review: `ad928330d846cdd1d989a3ef4855a2f524c131381d9258dc7cc195116fe08273` / `417578934be927597e12cde6919ef81af5d2af40f0d5ecbf2303e75aa9967180`.
- Trigonal theorem proof/algebra review/topology review: `d1ada349b903a29f4111b323d74453bdce589ec247346c59b9472db91675bb78` / `c0653e1f2c780acca434fa8f47203f4a1535b14157f3e850343dcc5c967701ff` / `1da004f9a5a05a3b7b34fb284a607e0a8064d65d33222f5ed407e44574c6db0d`.
- Saturation proof/review: `a69d636543c0633466ed9b95d8bd51c69d27df39edcfd27027b5bdd24766f313` / `164bac83509d7e11aefca123b0bb129ab2603732942ae4e69e8e794132cebe49`.
- Branch-factor proof/review: `8ba3f7a3886b516b8e0c0d2cccd83a49e3a56f2a301ce30fc42fb086dc9c8e43` / `67a852638944fcf45a865466c1aaff0e5134d67de3fc864288aeabbbbfd0dfb8`.

The proof, patch and cited files match these frozen hashes.

## Verdict

**PASS WITH SCOPE** for the stated same-coprime-type `(3,s)` complete-divisor carrier with distinct weighted ends, smooth two-branch mutual contacts, no triple points, and exactly two isolated unibranch `A_even` cusps on every component. No bound on `s`, the number of components, contact orders, covering degree, residue degrees or index-one omissions is needed. This is an assembly of reviewed implications, not a new complement presentation.

## Decisive interface checks

1. The smooth-contact `R_k` reduction applies to the complete original divisor: all components have the same coprime type and distinct weighted leading constants, while every mutual point has exactly two smooth branches and avoids intrinsic singularities. Its conclusion is about the original source action. It gives one component `B` with nontrivial meridian normal image and factors that same action through the original complement of `B`; it does not assert a product decomposition for the original union.
2. This is enough to identify the sole active component. A nontrivial generic meridian has nontrivial inertia and is supplied by ramified missing primes over that component. Components killed by the factorization have no ramified missing primes. The complete divisor remains the original union; `B` is not relabelled as the complete nonproper divisor, and no new Keller map is constructed by filling components.
3. The selected `B` retains its finite birational degree-three normalization projection, its two isolated unibranch even cusps, and only smooth two-branch self-contacts elsewhere. The no-triple and mutual-intersection hypotheses ensure that neither cusp acquires another component branch. These are within the reviewed trigonal consumer's actual-source contract. The other components are permitted inactive decorations.
4. The saturation calculation stays on the original finite normalizer and its original open source. `U` includes the plane and every index-one missing prime, including those over inactive components; it is not reset to the plane. Consequently `chi_c(U)=1+u` with the full omission count `u`. For the active support `B`, smooth self-contacts have zero defect because their individual branch factors are cyclic; smooth points where inactive components meet `B` do not become singularities of the active support. The only nonzero active-support defects are the two cusp terms. Thus the original-source identity is

   ```text
   w + delta_0 + delta_1 = mu - 1 - u,
   (mu-w) - delta_0 - delta_1 = 1+u > 0.
   ```

5. The trigonal marked quotient preserves the original action's image, transitivity, generic-meridian support `w`, and the two cusp subgroup images. Actual-source branch separation makes the action factor through the quotient that the reviewed nodal all-action theorem tests. That theorem gives `(mu-w)-delta_0-delta_1 <= 0`, contradicting the identity above. Both sides concern the same source action; the auxiliary nodal curve is not assigned a Keller source or an Euler budget.

## Prior coverage and novelty boundary

The ordinary graph-dual, cubic-inclusive graph-dual and exact first-`E6` graph-dual all-contact exclusions cover their literal overlaps only. They do not include the general two-cusp nongraph-dual `(3,s)` components here. The transverse same-type case already follows by composing the reviewed transverse `R_k` reduction with the trigonal consumer. The new scope is the composition for smooth mutual contacts of arbitrary finite order.

## First bad bridge and surviving suffix

First bad bridge: **none found** in the stated scope. In particular, the two likely assembly risks—losing inactive index-one omissions from the Euler budget, or requiring the active component itself to be the complete nonproper divisor—are avoided by the cited saturation and trigonal contracts.

The conclusion does not cover coincident weighted ends, mixed or noncoprime types, mutual intersections at intrinsic singularities, triple points, or normalization projection degree above three. It does not prove universal source admission, arbitrary R7 closure, or JC2. Reopen review if the source action, saturation set, cusp/contact hypotheses, or the cited theorem contracts change.
