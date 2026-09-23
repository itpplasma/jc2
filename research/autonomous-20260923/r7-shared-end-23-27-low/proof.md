# Shared infinity ends of types (2,3)/(2,7)

Owner: r7_shared_end_23_27_low. Status: AUTHOR-PROOF plus EXACT-COMPUTATION-SCOPED; all fourteen certified presentation cases pass; no authority promotion.
Source base: c2defdd1fc577e92ab70a1f9e5265fe0cca2394b.

## Claim and carrier

Let F:C²→C² be a hypothetical plane Keller map. Suppose its complete ramified support, after killing unramified meridians, consists of exactly two irreducible polynomially parametrized curves C1,C2 of degree types (2,3),(2,7) in the same affine coordinates. Both therefore have sole infinity point q=[0:1:0]. Then this source is excluded, including arbitrary nongeneric affine mutual contacts and arbitrary finite normalizer Y.

The added implication is that for generic translations w the based meridian normal closures of C1 and C2+w commute in the full affine complement group. This is not inferred from local slopes. The first checkpoint is a certified global Zariski–van Kampen presentation for each of fourteen connected equisingular strata. The consumer is reviewed Theorem SE and Lemma G in research/coord-20260922/bb5-shared-end-product/{proof.md,review-opus/review.md}. Those results already retain the original plane source, monodromy, and nongeneric-contact transport. We do not replace their source with a finite quotient.

The closest control/previous theorem is CP, types (2,3)/(2,5); the removed restriction is the second y-degree five. SP_k requires separated ends and does not apply. Equal leading ends and parallel parabolas can change contact under translation; the present orders forbid that. No claim is made about arbitrary type pairs, more than two active components, equal leading ends, or JC2 in general. The 3D normalization control has no plane-curve complement or reviewed source-local Theorem A input.

## Infinity and affine count

Normalize C1=(t²,t³+αt) by affine transformations preserving q and parameter changes. Every C2 is, after completing the square in its quadratic x parameter,

    x=b+a s²,  y=E(s²)+s H(s²),

where a≠0, E has degree at most three, and H has degree exactly three. Parameter and y leading scalings are nonzero and do not create additional strata. In coordinates u=x/y,v=1/y at q, C1 is smooth with v=κu³+O(u⁴), κ≠0. On C2, ord(u)=5, ord(v)=7. Hence the intersection multiplicity is min(15,7)=7 for every position and every translate. Translation fixes q and preserves these leading orders. Bézout gives 3·7−7=14 affine mutual intersections counted with multiplicity. This proves SE(A), including at the original nongeneric position.

## Complete own-singularity strata

Equality of x values identifies only s and −s. Their y difference is 2sH(s²). At a nonzero root r of H of multiplicity m, the image has two smooth branches of contact m: type A_(2m−1). At s=0, if H has zero multiplicity m0, subtracting E(x) locally gives (s²,s^(2m0+1) times a unit), hence A_(2m0) for m0>0 and a smooth point for m0=0. No triple points are possible. Thus the complete list, encoded by zero multiplicity and nonzero-root partitions, is:

| j | H(z) sample | own type |
|---|---|---|
|0|z³|A6|
|1|(z−1)³|A5|
|2|z(z−1)²|A2+A3|
|3|z²(z−1)|A4+A1|
|4|(z−1)²(z−4)|A3+A1|
|5|z(z−1)(z−4)|A2+2A1|
|6|(z−1)(z−4)(z−9)|3A1|

For C1, α=0 gives A2; α≠0 gives A1. Each of the fourteen parameter spaces is irreducible: use ordered distinct nonzero roots with prescribed multiplicities, arbitrary E,a,b and nonzero leading factors, then take its image under the finite root-permutation identification. The translated pairs with fourteen transverse smooth affine mutual points form a nonempty Zariski-open subset in each space. Consequently this subset is connected.

The embedded topological type of the projective union C1∪C2∪L∞ is constant over it: own types are fixed as above, all mutual affine intersections are ordinary nodes, and the three infinity branches have fixed individual types and pairwise intersection multiplicities (3,7,7). We use precisely the same quoted equisingular triviality input as reviewed CP, without enlarging that input. Therefore the marked complement group, with its two meridian conjugacy classes, is constant throughout each stratum. Generic translates of any given pair belong to the relevant open subset.

## Global presentation checkpoint

check.sage constructs, over QQ in variable order x,y,

    z=x−1/3,
    f1=y²−x(x−i)², i∈{0,1},
    f2=(y−2/7−z³/5)²−z H_j(z)².

The corresponding parametrizations are C1=(t²,t³−it), C2=(s²+1/3,sH_j(s²)+s⁶/5+2/7). Thus they have the required common infinity point, and not separated ends. It verifies the mutual resultant has degree fourteen and is squarefree, then calls Sage 10.9 fundamental_group_arrangement with projective=False (certified sirocco/ZvK). Files case-i-j.json retain every relator and the component meridian dictionary. Each dictionary word is checked to be a single generator; their disjoint union is every presentation generator. For every pair of generators a,b belonging to different components, the relator list contains [a,b], up to cyclic permutation/inversion.

This is a direct presentation proof, not a search for finite quotients. If all fourteen records report cross=true, the two generated subgroups commute, generate G, and are normal. Their meridian normal closures therefore commute. Connectedness transports this exact property to every generic translated pair of the same stratum. SE(A) and SE(B), together with the positive affine intersection count, invoke reviewed SE to exclude the stated actual Keller carrier.

Each presentation process is bounded by timeout 120 seconds. Logs retain failures. The initial JSON serialization failed after the presentation calculation because Sage integers were not converted to native integers; the corrected script explicitly converts them and reruns every case. No finite quotient or floating sample is used as a universal inference.

## Evidence scope

This proof uses a finite exhaustive list only after the symbolic classification and connectedness argument. The global computation is exact/certified evidence; a fresh independent review must reconstruct the classification, marked-group transport, and global presentation interpretation. The reused SE/CP scoped review is unchanged. Review must not be performed by this author. No graph, PLAN, route-ledger, commit, or push is authorized to this worker.

Completed run: all fourteen processes exited zero; all fourteen records have cross=true. Presentation generator counts for i=0 are (4,3,3,3,3,3,3), and for i=1 are (3,2,2,2,2,2,2).
