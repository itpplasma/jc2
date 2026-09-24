# Independent Luna Low review: low-degree quartic A4+2A2 carrier

Date: 2026-09-24.

## Frozen inputs

- Base commit: `35d8834cee42a01a10e16f4c198dce18e12fa219` (present in local
  history; current main may be later).
- Proof SHA-256: `1ccc30f27199e8d62af65b091d8f302c69b7a657149f9dbae8ca0cdb8fcf8f50`.
- Checker SHA-256: `8c0145c2f4219f41cb49977f2e633fad59e50981f1bc72f0b2322d3429e668ed`.
- Checker output SHA-256: `74db31ba31535da5ad8e3404cc83ed04429fa79e022d1e2a23920edc4d1db414`.
- Candidate patch SHA-256: `9de4c6f09feeae3621177ed39213919bd43ab5b921e05f7409a050cc8683d026`.
- All hashes match `freeze.json`; `git apply --cached --check` succeeds at the
  frozen base. The uncommitted packet is reproducible review input.

## Verdict

**PASS WITH SCOPE.** Theorem 1 proves the low-degree nodal carrier and its
all-action defect inequality for `s=7,9,11,13,15`. Theorem 2's varying-`p`
and varying-`q` deformation, marked contact quotient, and unchanged
source-action consumer are valid when read as the same five low degrees.
Theorem 2 should state that degree set explicitly; its phrase “same source
exclusion” currently relies on the preceding theorem for the low-degree
scope, while its imported all-contact packet covers only `s>=17`.

This excludes only sources admitted to the displayed sole-active quartic
carrier and satisfying the imported original-normalizer branch-separation
and saturation contracts. It does not prove arbitrary source admission,
general row-8c closure, or JC2.

## Theorem 1: exact collision audit and nodal anchors

For `p=t^4-2t^2`, equality `p(t)=p(z)` off the diagonal splits into the
opposite-pair branch `z=-t` and the complementary branch `t^2+z^2=2`.
On the latter, `U=t+z`, `tz=(U^2-2)/2`; the divided difference is a scalar
multiple of `(U^2-4)B_s(U)`. The supplied exact checker reconstructs these
five `B_s` and verifies squarefreeness, nonvanishing at `U=0,±2`, and hence
simple complementary collisions away from the diagonal and critical pair.
Each root `U` gives one unordered pair; opposite roots give distinct pairs.
On `z=-t`, `q=t^5 A_s(t^2)`. The checker proves `A_s` squarefree,
`A_s(0)A_s(1)A_s(2) != 0`, and
`gcd(A_s(y),A_s(2-y))=1`. Thus its roots give simple transverse opposite
nodes, avoid the critical parameters and the extra points over the middle
cusp, and preclude triple fibres. Together the two branches give node
counts `5,8,11,14,17`.

I reran `check.py`; all exact rational-polynomial assertions pass. The
independent genus/delta check is also consistent: arithmetic genus
`(s-1)(s-2)/2`, infinity delta `(s-5)(s-1)/2`, cusp delta `4`, and residual
delta `3(s-1)/2-4`, matching those five node counts. This is a separate
geometric count and detects omitted singularity contribution once the listed
transverse nodes and the fixed infinity branch are accounted for; it is a
consistency certificate, not a replacement for the pair/triple analysis.

At the anchor, `q'=p'H` with `H=t^3` for `s=7` and
`H=t^3+t^(s-4)` otherwise. The exact cusp jets and distinct cusp images
follow from these formulas; `A_s(2)!=0` isolates the middle cusp and the
outer cusp fibre is exactly `{−1,1}` with unequal `q`-values. The proof's
pair decomposition covers all complex collisions, not only those on the
real corridor.

## Coefficient locus, common frame, and infinity transport

The labelled coefficient space is correctly parametrized by distinct
simple roots `c_i` of `p'`, `q'=p'H`, free additive constants, and
`H=h_0+sum_{j=2}^{s-4}h_j(t-c_2)^j`, with top coefficient nonzero. The
remaining exact `A2` and `A4` tests are nonvanishing open conditions. This
space is smooth and irreducible also at `s=7` (then `deg H=3`). The collision
conditions are algebraic; regular diagonals are excluded by local
injectivity of `p`, critical diagonals by the fixed odd cusp coefficients,
and escape to infinity by the coprime leading degrees. The five anchors
therefore show that the nodal, distinct-cusp-image locus is nonempty and
dense in this coefficient space. The connectedness used is that of a
nonempty Zariski open in this irreducible complex coefficient space, not of
an unspecified equisingular moduli space.

For each fixed `s`, the real corridor `-1<x<0` has four ordered real
punctures. Every encountered collision is one of the transverse nodes.
The pair-supported half-twist detours change at most one meridian by
conjugation by its partner; the actual node relation makes this conjugation
trivial in the full affine complement. Disjoint pair disks handle
simultaneous nodes, and the endpoint cusp disks give the three consecutive
pair subgroups in that same frame. Properness over bounded `x` and affine
Zariski--van Kampen give full-complement fibre generation. The adjacent-set
bound follows by growing along the four generator supports: each new support
adds at most `w` minus its intersection with the preceding support, so
`mu <= sum_i |supp(K_i)|-2w`.

The infinity branch has one coprime pair `(s-4,s)` for each of these five
degrees and fixed line contact `s`. The relative point-resolution argument
therefore transports the marked pair `(P^2,C union L_infinity)` along a
compact path in the nodal locus, including the meridians and cusp inclusions.
The theorem uses the actual real corridor and actual full-complement node
relations. It does not use the AP CLEAN-CHAIN route as a substitute for this
frame: CLEAN-CHAIN's R1 tube-generation hypotheses concern a different
vanishing-disk producer. The dirty-basis control in
`research/coord-20260922/w4r3-gen-p-shelling/proof.md` refutes mixing
connector bases; it does not refute this argument, whose corridor and later
ambient transport carry all labels together in one frame.

## Theorem 2: variable-p contact quotient and original source action

The original contact curve lies in the same exact-cusp coefficient locus.
Since the nodal locus is dense, a nearby nodal point can be chosen; a generic
short complex arc avoids the contact discriminant except at its initial
point. Simple critical points and exact cusp types persist. Every other
normalization parameter is regular for `p`, so each pair of contact branches
remains a graph over the varying first coordinate. A contact of order `n`
has `n` zeros in its pair disk counted with multiplicity; the nearby nodal
member has `n` simple zeros with the same boundary braid. Disjoint disks and
one transported generic four-puncture fibre provide the common F4 frame,
including when different singularities share a critical x-value.

The embedded B2 contact-to-node calculation adds the based relator
`[r_j,s_j]` for each original smooth contact, with the same external
connector. Compact exterior transport and the fixed coprime infinity pair
keep the rest of the marked complement presentation in place, so the nearby
group is the original group modulo those relators, with cusp subgroup images
retained. In the original finite normalizer the two smooth branch factors
at each contact have disjoint sheet supports under the imported
branch-separation contract. Their based permutations commute, so the
original action factors through this quotient with its transitivity,
meridian support, and cusp actions unchanged. The source budget is evaluated
on the original normalizer and still gives positive defect `1+u`; the
low-degree nodal inequality applies to the factored same action and gives
nonpositive defect. This is a valid contradiction. No deformed curve is
treated as a Keller source.

The prior all-contact review (`quartic-all-contact-source`) establishes this
marked quotient and unchanged-action assembly for its stated `s>=17`
carrier. Its local embedded-B2 and source-factorization steps are degree
independent; the current proof supplies the low-degree nodal consumer by
Theorem 1. State explicitly that Theorem 2's added scope is
`s in {7,9,11,13,15}` (and retain the earlier `s>=17` theorem separately).
This avoids accidentally claiming an unreviewed even-degree or `s<7`
extension.

## Review fields

**FIRST BAD BRIDGE:** None in the intended stated scope. The one required
edit is an explicit low-degree quantifier in Theorem 2, not a missing
mathematical premise.

**CONDITIONAL SUFFIX THAT SURVIVES:** If the contact quotient is applied to
an admitted original source, the original action factors through the
nearby nodal complement; Theorem 1 then yields the same-action defect
contradiction with the unchanged saturation ledger.

**UNNECESSARY DEPENDENCIES:** No AP CLEAN-CHAIN theorem or finite index bound
is needed for the common-frame assertion. The exact checker is needed only
for the five explicit anchors; the universal transport is supplied by the
coefficient-space argument.

**NON-CLAIMS:** No arbitrary quartic source admission, no higher projection
degree or other cusp profile, no multiactive support coverage, no general
row-8c resolution, and no JC2 proof.

**REOPENING CONDITION:** Reopen if the based contact relators use different
whiskers than the original branch-separation factors, if a contact is not
exactly two smooth branches, if infinity marking varies, or if the source
budget is transferred to the perturbed curve.
