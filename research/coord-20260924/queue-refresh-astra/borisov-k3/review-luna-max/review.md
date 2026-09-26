# Independent Luna Max review: Borisov k=3 source screen

24 September 2026. Fresh mathematical review of the frozen source-screen application. No authority files were edited.

## Frozen inputs

- Base commit: `3e89702f16759a9f54ebf6515aa87fe062489340`.
- `result.md` SHA-256: `11dcacabf50a6da372fb5afb4e272af30a3ad2a7deb24032579d4ec719f9ba81`.
- `candidate.patch` SHA-256: `561d0601ecd46f6afdf961608f56b1e3394e7e81a51163f59cd1ade008b5b065`.
- Borisov PDF SHA-256: `e8058e3aa7968198880031171ebc94242bca0016b57705e22771ac2e7147a855`.
- GGHV22 PDF SHA-256: `ac18e80cc2391f204f73b908a6a6557eb1141d9fbb5ebdb9f6e0a22121db80bd`.

I reproduced the frozen result, patch, PDF, and predecessor hashes recorded in `freeze.json`:

- Multi-active proof/review: `a69d636543c0633466ed9b95d8bd51c69d27df39edcfd27027b5bdd24766f313` / `164bac83509d7e11aefca123b0bb129ab2603732942ae4e69e8e794132cebe49`.
- Genus-drop proof: `6f59a9ac5f01bfb142130fbb7e36b3631a40b13a0b5e07672c8397b9a9cf7b79`.
- Cyclic-chart proof/review: `383781ecb9ef1bcbb0fa6c4bda8346675d2860d36309441a125dff5dd7a5e6bb` / `e388c0dfd0436f044c67c88793aef6faf58b5ffc3e28e555d10876a45db68d93`.
- LC-k proof/review: `bbb35f1a05709166032c7f669350eb8dcb40eb2793aab38032e27448ad233290` / `a3e0039df6cf3e0a4287ab156226e6207a4a95366e92dba45c8a38144583d662`.
- Source-preserving proof/review: `e9b661f2b42578c4602f376d1c5657614638913f49afe27c0561b7544c3d4752` / `b78c292cdc550ba8e3b3eaa3179eeaf71e66d154b5f08df18fd171cc1fd3cc32`.
- R6 control proof/review: `582124fccf954d92cde66ad461a7e41d62bb844c5b0dfb399c3365ff189b9dec` / `e42a7f332365619d179ff8d18c221218c3db36c0c8e5def04e4766052aadd1d2`.

## Verdict and scope

**INDEPENDENT-PASS-WITH-SCOPE.** The application correctly narrows the hypothetical, complete Borisov k=3 boundary carrier. I found no invalid bridge in the corrected graph, source-prime count, budget, marked quotient, local orbit bound, normalized degrees, or local exclusions. The result remains conditional on an actual Keller pair realizing the complete framework. The paper does not establish that entrance.

## Primary-source and graph checks

I read Borisov, *Frameworks for two-dimensional Keller maps* (EJC 27(3), 2020), pp. 1–4, 8–15, 20–21, and 25–27, and rendered Figures 13, 29, and 30. The p. 4 adjunction identity is

```text
-2 = a E^2 + sum(neighbor labels) - valency.
```

For Figure 30's terminal `E2`, `a=2`, its sole neighbor has label `2k+1`, and its valency is one. Thus `2 E2^2 + (2k+1) - 1 = -2`, so `E2^2=-(k+1)`. At `k=3` this is a `-4` curve. Figure 13 at `k=2` displays the corresponding `-3` leaf. The printed `-k` in Figure 30 is inconsistent with the paper's own identity; the packet correctly treats it as a diagram typo and uses the forced adjunction correction.

Figures 29–30 and their text give `3k-5` type-3 curves with label 1 and one type-3 curve with label `2k+1`. In the Stein model, a type-3 curve is not contracted. At its generic point the target image lies in the affine plane, so the target augmented-canonical term has coefficient zero there; the Keller adjunction formula makes the source label equal to the normal ramification index. This does not identify that index with the degree of the map along the curve. The latter remains a separate residue degree `f`.

Distinct type-3 curves remain distinct divisors under the birational Stein map, even when their target image curves coincide. The reviewed source-preserving descent gives disjoint, unibranch missing primes, and the cyclic-chart review independently checks the applicable BGV boundary result for the actual finite normalizer. The four label-one primes therefore count as four distinct omitted etale primes. Their residue degrees need not be set to one for the budget. A label-seven prime over a target branch of residue degree `f7` contributes at least `7 f7` moving sheets to its meridian.

The GGHV22 Theorem 2.1 statement on printed p. 2 excludes maximum degree below 125 except `(72,108)` and its transpose. It excludes Borisov's `k=2` pair `(99,66)`; it does not exclude `k=3`, whose pair is `(135,90)`.

## Budget and local orbit

The reviewed multi-active identity is applied in the original finite normalizer, with all index-one omissions retained in `U`. For generic degree `16`, the budget is

```text
sum(active meridian supports) + total Euler excess = 16 - 1 - u,
```

where `u` counts the etale missing primes. Here `u=3k-5`, and the active support is at least `(2k+1) f7`. Equivalently, the minimum combined charge from the displayed primes is `5k-4 ≤ 15`, giving `k ≤ 3`. This excludes all `k ≥ 4` in the listed isotope range without assuming residue one for the label-one primes.

At `k=3`, `u=4` and the right side is `11`. Hence `7 f7 ≤ 11`, so the integer `f7` is one. The remaining total Euler excess is at most `11-7=4`. Since the degree-one map of the missing prime to its normalized image is an isomorphism, its local residue degree at the marked point is also one. The same-source orbit decomposition identifies the index-seven orbit size as

```text
N = 7 + Delta_loc,     0 <= Delta_loc <= 4,
```

so `7 ≤ N ≤ 11`. The local excess is a summand of the global Euler excess; it is distinct from the cyclic-chart polar surplus `b`.

## Normalized degrees and the marked quotient

For `k=3`, Figure 30 has `E5` adjacent to the type-3 curve `E7`, and the displayed pullback of `F0` has coefficient one on `E5` and none on the contracted leaf `E2`. Therefore `(phi^* F0) . E7 = 1`. The map `E7 -> closure(phi(E7))` and the intersection with `F0` each have positive integral degree, so both are one: the normalization parameter has one simple point at infinity. The target pole table on pp. 12–13 gives pole orders `9,6` at this terminal end. Together with `f7=1`, the active image has normalized coordinate degrees `(9,6)`. The blowup chart records `y1^2/y2^3=1`, matching the same `3:2` leading ray; this is a compatibility check only.

In the corrected complete Figure 30 graph, `E2` is the only contracted curve over its affine image point and it meets `E7` once. The other contracted curves map off the affine target. Quasi-finiteness of the original Keller map on `A2` and completeness of the diagram therefore leave `E2` as the full birational Stein fibre. Contracting its single `-4` exceptional curve gives the cyclic quotient `1/4(1,1)`, with `E7` as the marked boundary. The local action `(u,c) -> (epsilon*u, epsilon^(-7)*c) = (epsilon*u, epsilon*c)` is scalar of order four, and the boundary cover has degree four.

The reviewed cyclic-chart adapter applies to this actual finite normalizer point. Its local polar identity, with target branch multiplicity `m`, local orbit degree `N`, normal index `7`, and local residue one, is

```text
b = 6m - N + 1,       mu(H) = 4b - 3.
```

At a scalar quotient point, a generic invariant line pullback has no linear term, so its Milnor number is at least one and `b >= 1`. No step equates `b` with `N-7`.

## Local exclusions and first gap

On the smooth order-four cover, the boundary residue degree is `4`, and the finite germ has one smooth ramification axis of index `7`. Thus the reviewed LC-k theorem applies upstairs with `e=7, k=4`. Its local degree is `4N`; dividing its necessary signature by the actual cover degree gives, for a one-Puiseux-pair branch `(p,q)`,

```text
N = 28*p*q/(4*p + 4*q - 1),     2 <= p < q, gcd(p,q)=1.
```

This cannot be an integer in `7 <= N <= 11`: for `p=2`, `q=3,5` give nonintegers and `q >= 7` gives `N >= 392/35 > 11`; for `p >= 3`, the minimum is `(p,q)=(3,4)`, giving `336/27 > 11`. A smooth target branch has `m=1`, hence `b=7-N <= 0`, also impossible. Multiplicity two is covered by the one-pair exclusion because every multiplicity-two irreducible plane branch has one Puiseux pair.

The normalized degrees `(9,6)` bound any finite branch multiplicity by six. A branch with at least two Puiseux pairs has composite multiplicity; after excluding the smooth and one-pair cases, only `m=4` or `m=6` remain. At `m=6`, both coordinate functions vanish to order at least six at the marked parameter. The degree-six coordinate must be `a+c(t-t0)^6`, with `c != 0`. There is one ramified active image component; the four index-one omissions are inactive decorations. This satisfies the reviewed pure-power-coordinate consumer in section 3 of the multi-active proof, whose scope allows arbitrary inactive components, and forces degree one. Thus the remaining local profile has `m=4`, at least two Puiseux pairs, `N in {7,8,9,10,11}`, and `mu(H) in {69,65,61,57,53}`. No exclusion or realization of those germs was established.

**First unsupported bridge:** determine whether this order-four marked, multiplicity-four, multi-Puiseux finite germ exists under the stated local degree and polar data. If it survives, check its compatibility with the two global boundary maps of degrees `16` and `13`, then the complete tubular neighborhood and source/target Stein realization. Borisov explicitly leaves the tubular-neighborhood and framework realization questions open (p. 27, Questions 5 and 7). The conditional suffix survives intact; no actual Keller map is supplied or excluded by this package.

## Dependency scope and narrowing assessment

The imported multi-active result is independently reviewed at the actual finite-normalizer carrier and explicitly includes the index-one etale omissions. The cyclic-chart review passes the local formula and BGV/ADM application at its stated cyclic-quotient scope. LC-k is independently reviewed as a necessary signature for a smooth finite germ with one smooth ramification curve and a one-pair target branch. Its use here is on the smooth uniformizing cover, not directly on a singular normalizer. The R6 `(6,9)`, `I=1` exclusions are correctly treated as inapplicable controls; their single residue-one entrance is absent here. The common Chau ray is compatible and yields no exclusion.

One provenance clarification is useful for a promoted copy: the cited `genus-drop-attack/proof.md` contains the same source-boundary conventions, but its own review marked Theorem A as not independently reconstructed. Distinctness needed here is separately supplied by the reviewed source-preserving descent (and the reviewed BGV application in the cyclic-chart packet), so this is not a mathematical gap. Cite that reviewed source explicitly alongside the genus-drop convention to make the evidence chain direct.

The narrowing is substantive: `sharpness_before=L1` is the five literal isotopes; `sharpness_after=L4` removes `k=2`, all `k>=4`, smooth and one-pair branches, and `m=6`, leaving the stated highly constrained finite degree/multiplicity/Milnor profile. This is a genuine source-class reduction, not task splitting. `equivalence_wall: no` is correct for the local germ: settling it would still leave simultaneous boundary gluing and actual framework realization, and would not be equivalent to unrestricted JC2. The analytic multi-Puiseux germs are not classified, so L4 denotes a rigid profile with finitely many displayed numerical cases, not an enumerated list of analytic isomorphism classes.
