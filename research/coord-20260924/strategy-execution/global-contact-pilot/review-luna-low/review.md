# Independent proof audit: global marked-contact pilot

24 September 2026. Fresh independent audit of the frozen candidate. The author result and its inputs were treated as immutable.

## Verdict

**PASS** for the stated conditional contact lemma and its actual-source R4 four-double application, and **PASS WITH SCOPE** for the S12 transfer diagnosis. No unsupported load-bearing implication was found in the reviewed result. The common-model and complete-ledger hypotheses are essential and are not supplied for S12.

## Reviewed scope and freeze

Reviewed `result.md` at SHA-256 `b3d35636be806391c05f7a76da34982e50c46e98ac114da9268771cc7fc5a0b9`, on base `de4c2a107186eeec260021c83740fa3a409a2290`, with worktree patch digest `bcc41392aff64bbd238b9657d55f3e3681ef6dd64474ff5581a98b469c37afe6`. The freeze manifest SHA-256 is `20557b5ad06ebe3c438785305f20c8f960290c9075c040644ab4816c1c029f0c`. Every file hash listed in `review-freeze.json` was recomputed and matched. The pinned R4 proof/review and carrier-closure review hashes, and S12 proof/review/dependency hashes are exactly those listed in that manifest/result.

The external primary source was read at [García Barroso–Płoski, “An approach to plane algebroid branches,” arXiv:1208.0913v1](https://arxiv.org/pdf/1208.0913v1), pp. 9–11, especially Lemma 2.1 and Theorem 2.2. Its hypotheses concern three distinct plane branches and one common smooth reference branch. The candidate uses precisely the normalized intersection distance with that common reference; it does not replace the reference intersection numbers by multiplicities except in the transverse-boundary application.

## Evidence

### 1. Bidegree and complete blowup subtraction

For a birational normalization map to a curve in `P1 x P1`, the two projection degrees are its intersections with the opposite ruling fibres. With the candidate convention, `[H_i]=d_i[F_u]+r_i[F_t]`, so `H_i.H_j=r_i d_j+r_j d_i`. This convention is consistent with `H_i.F_u=r_i`, `H_i.F_t=d_i` and `F_u.F_t=1`.

In the total-transform exceptional basis, distinct exceptional classes are orthogonal and each has square `-1`; hence strict-transform intersection is the original product minus `sum_p m_{i,p}m_{j,p}`. This is Noether's formula with multiplicities at every common blowup centre, including infinitely-near centres. The residual strict-transform intersection is exactly the finite intersection not removed by the chosen centres. Therefore it vanishes only when the finite ledger is complete. Any omitted finite or infinitely-near common contact leaves a positive residual term and prevents identifying the remainder with the full infinity intersection. Centres where one multiplicity is zero have no effect. The distinct-curve and birational-parametrization qualifications are necessary and correctly stated.

### 2. Unequal-slope Puiseux formula and multiple infinity branches

For one local branch over infinity, write `x=s^e`, `y=a s^delta+...` in a primitive normalization parameter. After passing to a common ramified parameter, the roots of one branch have leading `y` order `e_j delta_i/e_i` along the other branch, while the other has order `delta_j`. If `delta_i/e_i != delta_j/e_j`, the orders differ, so no leading cancellation is possible in any root difference. The resultant/Weierstrass product gives

`I_q(H_i,H_j)=min(e_j delta_i,e_i delta_j)`.

This is the candidate's formula (with the same two terms reordered). It remains valid for singular branches and non-coprime initial exponents, provided the parameters are primitive and the boundary indices are local. For several points over infinity, it applies separately at each common point with its local `e_i,e_j`; global projection degrees cannot be substituted there. The candidate explicitly keeps this distinction. In the R4 source there is exactly one point on each normalization above infinity, so the local indices equal four and the one local contact is the whole infinity contribution. Equal slopes are correctly excluded from the formula absent coefficient data.

### 3. Three-branch contact inequality

The cited Theorem 2.2 states that `I(C_i,C_j)/(I(C_i,ell)I(C_j,ell))` is a logarithmic distance for branches distinct from a fixed smooth branch `ell`. Thus its strong triangle inequality gives the claimed `c_ij >= min(c_ik,c_jk)`.

The direct valuation reconstruction also checks out. After a common ramified substitution splitting all Weierstrass roots, `ord(a-b)` is an ultrametric. The finite-list alternative is exactly Lemma 2.1 of the cited source. In alternative (I), summing root valuations and applying the normalization formula gives `I(C_i,C_k)/I(C_i,ell) <= I(C_i,C_j)/I(C_i,ell)`; in alternative (II), it gives `I(C_j,C_k)/I(C_j,ell) <= I(C_i,C_j)/I(C_i,ell)`. Each yields the required minimum inequality after dividing by the remaining positive boundary intersection. The candidate's displayed finite-list contradiction is the same maximum-pair argument in Lemma 2.1. In the section application, the marked section meets the boundary transversely, so its boundary intersection is one; the stated scaled inequality follows. This is a compatibility bound, not an equal-slope coefficient calculation.

### 4. R4 four-double carrier

The actual-source instantiation is correctly tied to the reviewed same mate and same normalizer: `E` has `u=w^4`, `v=w^6`; `E'` has polynomial `u=U(z)` of degree four. The reviewed three-mark stabilization is an isomorphism on the complete generic fibre and contracts exactly the four distinct terminal curves. It therefore preserves both degree-four residue fields and makes both image parametrizations birational. Their t-projection degrees are the finite marked counts `d,e`, yielding bidegrees `(d,4)` and `(e,4)` in the stated equation convention.

The original missing curves are disjoint. At a contraction curve `C`, the blowdown product is `(E.C)(E'.C)=kn`; the strict-transform product is zero. All finite intersections lie at the four recorded centres, and the carrier review confirms their distinct fibres and no omitted centre. The two normalizations each have a unique point over infinity because their u-maps are degree-four polynomials. Thus the global identity `I_infinity=4(d+e)-sum kn` applies with exactly one branch on each side. The six unequal-order rows use the verified local formula; rows A and F use separate coefficient/jet arguments for equal orders. The reviewed four-double proof supplies those computations and its exact checker corroborates the finite census. This is an instance of the lemma's actual-source hypotheses, not a transfer from target branch maps.

### 5. S12 adapter failure claims

The S12 packet and its scoped review establish the fork `(g,k)=(0,4)` or `(1,2)`. The rational fork produces a four-mark conic model and bounded cross-ratio but expressly stops before a common birational three-mark product retaining all marks. A rational generic fibre permits a rational parameter, but does not by itself prove a chosen parameter generates the source function field together with `u`, gives a birational global map, or simultaneously embeds both actual missing primes birationally with a complete contact ledger. The candidate lists these as missing data and does not infer the global contact formula. In the elliptic fork, a birational ruled model would identify the generic elliptic function field with a rational function field over `C(u)`, which is impossible by genus invariance. It correctly keeps the genus-one fork outside the lemma rather than claiming an exclusion of the source.

## First bad bridge

None in the reviewed conditional result. For an attempted S12 application, the first missing bridge is construction of one source-admissible birational ruled model with `C(Z)=C(u,t)` and the complete joint labelled finite/infinity adapter for both actual primes. No such bridge is claimed to have been proved.

## Conditional suffix that survives

The ruled-surface bidegree and Noether identity, the local unequal-slope formula, and the normalized three-branch inequality hold under their stated hypotheses. The R4 four-double exclusion remains the reviewed actual-source consequence. S12's rational fork remains open pending its adapter; its elliptic fork cannot enter this ruled-model lemma.

## Non-claims and reopening condition

No conclusion here applies to target branches absent the adapter; no S12 source realization or contradiction, no broader R4 exclusion, and no JC2 conclusion follows. Reopen S12 transfer only with a construction proving the common birational generator, birationality on both actual primes, preservation of all four labelled sections and all infinity points, and a complete finite plus infinitely-near contact ledger on that same model.
