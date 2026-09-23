# Independent Luna audit: complete generic-infinity (4,6), I=1 composition

**VERDICT: PASS WITH SCOPE.** The frozen composition excludes the stated actual plane Keller source cell: degree pair (4,6), generic infinity, intrinsic finite excess I=1, and normalization A1 for the complete irreducible nonproper divisor. Its finite multibranch branch is covered for every possible index e by the parent and extension reviews and the explicit bounded census at e=2,3,4. Its all-finite-points-unibranch branch is covered by the independently reviewed node-free exclusion. I find no unsupported bridge in this composition.

## Frozen input

I audited `research/autonomous-20260923/r6-generic-46-i1-low/composition/proof.md` with base commit `26cd10dfb1f83db8b1dfe5fe569d86bee798d57d`. Its SHA-256 is `9e5a558a91ffad11ec4a1fff9b8d21a9949b3d341ee3526a8a3ece48d5c9eef6`; the candidate patch SHA-256 is `133d7e1df6506a5d7018029a3b966b687dc8f3458d14afa70bcdef589460c143`. Both agree with the composition freeze manifest. I wrote only this review.

## Reconstruction of the source partition

The source is the actual unchanged plane `X=Spec C[x,y]`, with `R=C[P,Q]` and `Y` its normalization in `Frac C[x,y]`. Thus the source Euler identities, the actual complement cover, and the actual source boundary are in scope; the argument does not infer a Keller source from an abstract curve or end action.

The finite-point alternatives are exhaustive. If every finite point of the complete divisor is unibranch, the cited node-free theorem applies exactly: a nonempty complete irreducible nonproper divisor of an actual plane Keller map, with finite normalization A1 and every finite point unibranch. It makes no degree or infinity assumption. Its reviewed proof uses the Lin–Zaidenberg/Palka target reduction and the actual-source local fixed sheet; it does not silently assume a node or the generic end adapter.

If some finite point is multibranch, the reviewed I=1 source composition applies without a degree-pair restriction. It supplies `mu=2e`, `e>=2`, one missing prime of residue degree one and index e, smooth Y, `Y minus M=X=A2`, and the unique cusp of type `(2,2e-1)`. Its finite multibranch points are pairs of smooth branches. This is precisely the smooth one-prime residue-one source contract consumed by the cap and bounded end-cover results. In particular, the proof has not conflated the node-free and multibranch cases.

## Bound and low-index coverage

The bound `e<=9` is valid. The birational parametrization makes the projective closure a rational degree-six plane curve, with arithmetic genus 10 and total delta 10. At its unique place at infinity, the projective coordinate orders are 2 and 6, so the branch multiplicity is 2 and its delta is at least 1. The unique finite cusp contributes `e-1`; any finite multibranch point contributes at least 1 more. Hence `delta_fin>=e`, while `delta_fin<=9`, proving `e<=9`. This uses the reviewed finite-source cusp identity and elementary plane-curve genus/multiplicity facts, not the sharper approximate-root computation or a special-infinity cutoff.

For `e=2` and `e=3`, `mu=2e` gives `(mu,e)=(4,2)` and `(6,3)`. Both lie in the independently reviewed bounded theorem's range `mu<=6`, `2<=e<mu`. For `e=4`, `(mu,e)=(8,4)` lies in its distinct range `mu in {7,8}`, `e<=4`. The degree-level table in the underlying Bridge B result explicitly enumerates the (4,6) levels `a2 in {1,3,5,7,9,11}`; the generic level is `a2=11`. Therefore the potentially omitted cell at `mu=8,e=4` is included. The Luna review rejected the separate universal Proposition 6.1 in the unknot/solid-torus case, but expressly preserved the bounded S3-consistent exclusions under the literal actual-source marked-cap contract. This composition consumes only that bounded theorem, not Proposition 6.1 or its invalid universal formula.

For `e=5`, the prior fresh Luna review covers the actual generic (4,6), I=1 source at `mu=10`. For `e=6,7,8,9`, the separate fresh Luna extension review covers the corresponding actual-source cells and reconstructs the companion/filling cases, including the special peripheral-map work at e=8. These reviews have the hashes pinned in the frozen manifests. Together with `e<=9`, they exhaust the multibranch case. The e=5 and e=6..9 arguments are not being generalized beyond their reviewed scopes.

## Generic cap adapter

Genericity is the nonvanishing coefficient condition stated in the proof. In the literal corner parameter `u=q^(-1/6)`, it gives first nonmultiple exponent `j=1`. Thus `m'=2`, `(r,s)=(2,3)`, and `gcd(m',j)=1`; the reviewed CAP-SI Lemma A' applies to this generic end. Its moving-tube argument uses the nonzero linear separation term, so it does not import the special-infinity cutoff. The endpoint cable is `C_(2,11)(T(2,3))`.

CAP-SI's hypotheses SP1 and SP3 are supplied in the multibranch branch by the I=1 source composition. Its actual marked-cap contract retains the original source compactification and S3 boundary, with the normal meridian and cap meridian distinct. Bridge B's reviewed peripheral data then give `c_inf=14`, `B=8`, and the stated cap action. The actual cover exterior is connected: it is the complement in the connected source S3 of the retained end tubes and missing cap tube. This supports transitivity without changing which filling produces the source S3. I find no unsupported transfer from an abstract cable type to the source.

## First bad bridge and scope

None within the frozen claim. The result excludes only the stated generic-infinity (4,6), I=1 actual-source cell. It does not cover other degree pairs, I>=2, reducible support, higher-depth ends, or unrestricted JC2. The global `e<=9` bound is specific to this degree and source profile; it is not a bound for other R6 cells.

**Reopening condition:** a concrete defect in the actual I=1 source identities or finite-delta bound; a failure of CAP-SI's generic `j=1` marked-cap application at its reviewed scope; an omission of (4,6), `a2=11` from the bounded result; or a defect in the frozen e=5/e=6..9 reviews would reopen this composition.
