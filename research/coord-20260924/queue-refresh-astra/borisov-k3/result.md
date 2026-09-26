# Borisov k=3 isotope: source screen and local remainder

24 September 2026. **NARROWED** at the stated source-screen checkpoint. This is
not a realization or exclusion of the proposed framework as a whole.

## Claim and scope

Assume an actual plane Keller pair has a full source/target boundary map of the
Borisov k_iso=3 isotope, with Figure 30 corrected by adjunction. The checked
source data force four distinct index-one missing primes and one distinct
index-seven missing prime. The reviewed original-source budget forces residue
degree one on the index-seven prime and bounds its local orbit at the marked
finite point by eleven sheets. Under the resulting Stein local contraction,
the marked point is a scalar cyclic quotient of order four. The one-Puiseux-
pair branch case is impossible. The first unresolved local case narrows further
to multiplicity four and at least two Puiseux pairs, with the specified finite
degree, quotient, and polar data.

The hypothesis “actual Keller pair realizing the complete framework” is not
established by Borisov. The paper explicitly leaves tubular-neighborhood and
framework realization open (Question 5, p.27; see also Question 7). Every
conclusion below is conditional on that source entrance.

## Primary-source dictionary

Source: Borisov, Frameworks for two-dimensional Keller maps, EJC 27(3)
(2020), P3.54, DOI 10.37236/9210. The author-hosted published PDF is frozen at
../literature/borisov-frameworks-2020.pdf, SHA-256
e8058e3aa7968198880031171ebc94242bca0016b57705e22771ac2e7147a855. Figures
29–30 were rendered and inspected.

- On p.4, a curve with augmented-canonical label a, self-intersection E^2,
  and r neighboring curves of labels a_i satisfies
  -2 = a E^2 + sum_i a_i - r. In Figure 30 the terminal leaf has label 2,
  sole neighbor label 2k+1, and its self-intersection is printed as -k.
  Substitution gives E^2 = -(k+1), so the printed value is an apparent
  diagram typo. At k=2, Figure 13 gives -3, confirming the correction. For
  k_iso=3, use a -4 leaf; the typo does not refute the intended framework.
- On pp.20–21, Figure 29 contributes 3k-5 type-3 curves with label 1; Figure
  30 contributes one type-3 curve with label 2k+1. The p.20 text says the
  Figure 29 image intersects F0 transversally at one point and the other maps
  are 1-to-1. Keep image degree distinct from normal index; the budget below
  does not assume residue degree one for the index-one primes. Figure 30
  states that the terminal type-3 image is an affine-target curve and that
  φ(E2) is a point in A2. Type 3 therefore survives as a distinct missing
  prime under Stein factorization; target image curves may coincide without
  identifying their source primes.
- The total-degree pairs are (36k+27, 24k+18): k=2 gives (99,66), and k=3
  gives (135,90). GGHV22-125, Theorem 2.1, printed p.2, excludes pairs with
  maximum degree below 125 except (72,108) and its transpose. Thus (99,66)
  is excluded, while that theorem does not eliminate k=3. The isotope also
  adds a Figure 29 branch at k=2, so matching a Belyi map or degree pair does
  not make its full graph identical to the earlier First Framework.

## Reviewed budget application

The source inputs are the reviewed original-source saturation/boundary budget
in research/connector-20260923/multi-active-saturation/proof.md and
research/connector-20260923/multi-active-saturation/review-luna/review.md,
with the source-prime separation and normalizer conventions in
research/coord-20260922/genus-drop-attack/proof.md. This is an application of
those reviewed identities, not a new theorem. It sums over actual missing
primes separately and permits coincident or intersecting target image curves.

A type-3 curve is noncontracted because its affine image is a curve. Its
augmented-canonical label is its normal index: the generic relative canonical
coefficient is e-1, and affine-boundary augmentation adds one. The four
index-one primes are omitted unramified primes; the index-seven prime has
support weight 7 f_7, where f_7 is its residue degree on the image
normalization. The reviewed budget therefore charges at least
(3k-5)+(2k+1)=5k-4, with right side at most 16-1=15. Hence k<=3; all isotope
values k>=4 are excluded at this source-screen scope, without assuming
distinct target images or index-one residue one.

For k_iso=3, the four index-one primes are distinct source omissions and the
index-seven prime has f_7>=1. The same budget charges at least 4+7 f_7<=15,
hence f_7=1. All remaining Euler-support defect at all target points is at
most four. For the local orbit of the index-seven prime at the Figure 30
affine point, the reviewed same-source orbit decomposition gives

    7 <= N = 7 + Delta_loc <= 11.

Here N is the local degree/orbit size on the finite normalizer and Delta_loc
is its Euler-support excess. It is not the cyclic-chart Milnor surplus below.

## Normalized degrees and marked quotient

The p.12–13 target coordinate pole table gives pole orders 9 and 6 at the
relevant terminal boundary end. In Figure 30, the displayed pullback of F0
has coefficient 1 on E_(2k-1); for k=3 this is E5, which meets the type-3
curve E_(2k+1)=E7 once. Thus the restriction to E7 has one simple point at
infinity. Together with f_7=1, the induced normalization parameter is
degree one, so the active image has normalized coordinate degrees (9,6).
The target blowup chart in the pole table fixes y1^2/y2^3=1 at this 3:2 end;
the same marked weighted direction descends along the target blowups. This
makes the proposed Chau leading-invariant test compatible, not contradictory.

In the corrected complete Figure 30 graph, the sole -4 leaf is E2, it maps
to the affine point, and it meets E7 once. Figure 30 marks no other type-4
curve; its other contracted curves are type 2 and map off the affine target.
Under the complete-diagram hypothesis, this is the entire fiber: the original
Keller map is quasi-finite on A2 and fibers of the birational Stein contraction
are connected, so no additional exceptional curve can enter over this
affine point. Contracting this isolated -4 rational curve in the smooth
resolved source gives the cyclic quotient 1/4(1,1), with strict E7 as marked
boundary. This local geometry is a conditional consequence of the hypothesized
full diagram; the paper does not realize that diagram for an actual map.

The reviewed ADM/BGV cyclic-chart adapter
(research/a1-20260923/cyclic-chart-local-surplus/proof.md and
research/a1-20260923/cyclic-chart-local-surplus/review-astra/review.md) gives
the local smooth cover (u,c) -> (epsilon u, epsilon^(-7)c) =
(epsilon u, epsilon c), with quotient order g=4, sole Jacobian divisor u=0
of index 7, and boundary-cover degree 4. Since the global residue degree is
one, the local residue on the cover is 4. For target branch multiplicity m
and normalizer local degree N, its reviewed local polar identity is

    b = 6m - N + 1,       mu(H) = 4b - 3.

The singular quotient forces b>=1. Do not identify b with Delta_loc=N-7;
the latter is what the whole-source Euler budget bounds. This identity alone
is not being counted as a new obstruction.

If the individual target branch has one Puiseux pair (p,q), the reviewed
LC-k signature in research/connector-20260923/torus-cusp-residue/proof.md
and review-luna/review.md, applied upstairs and divided by the actual
order-four cover, requires

    N = 28 p q / (4p + 4q - 1),   2 <= p < q, gcd(p,q)=1.

This is incompatible with integral 7<=N<=11: for p=2, q=3,5 give
nonintegers and every allowed q>=7 gives N>11; for p>=3, the minimum is
p=3,q=4, which gives N=336/27>11. A smooth target branch is also impossible:
m=1 would give b=7-N<=0, contrary to b>=1. Thus a surviving branch has at
least two Puiseux pairs; multiplicity two cannot survive because every
multiplicity-two irreducible plane branch has one Puiseux pair.

## Multiplicity screen and exact first gap

The normalized coordinate degrees (9,6) imply m<=6 at any finite
normalization point. A branch with at least two Puiseux pairs has composite
multiplicity, so only m=4 or 6 can survive the preceding one-pair screen.
The m=6 case is also excluded by the reviewed pure-power-coordinate consumer
in section 3 of research/connector-20260923/multi-active-saturation/proof.md
(with its independent review): at a finite point of multiplicity six, both
coordinate functions vanish to order at least six; the degree-six coordinate
therefore has the form a+c(t-t0)^6. There is only one ramified active image
component, while the four index-one omissions are allowed as inactive
decorations. Swapping target coordinates puts this sole component in the
reviewed pure-power class, which forces degree one of the original Keller
map, contradicting a counterexample.

The only remaining multiplicity is therefore m=4, with at least two
Puiseux pairs. Its local degree N is one of 7,8,9,10,11; the polar identity
calibrates mu(H)=97-4N, hence the five possible values are 69,65,61,57,53.
No finite classification or exclusion of these multi-Puiseux germs was
established.

## Applicability, controls, and first gap

- The common Chau ray is compatible: the global degree pair (135,90) and
  active normalized pair (9,6) both have ratio 3:2 and the weighted leading
  invariant is 1. This is a compatibility check, not an exclusion.
- The reviewed R6 (6,9), I=1 source adapter
  (C_20260923_R6_69_I1_SHARED_EDGE_PARTIAL_EXCLUSION) requires a complete
  irreducible source with its single residue-one entrance. Four index-one
  omissions plus the index-seven prime violate that entrance; proportional
  normalized degrees do not make the packages the same. Do not import its
  scalar exclusions.
- Sole-active trigonal carriers and reviewed (4,6) special classes do not
  match (9,6). The G14 source-J and row-8c two-index-three packages have
  different marked source data. The index-seven prime is homogeneous by
  itself; no mixed nontrivial cycle at that prime is forced. Distinct
  missing-prime disjointness is compatible with the diagrams.

**First unsupported bridge:** exclude or construct the order-four marked
finite germ for a multiplicity-four branch with at least two Puiseux pairs,
local orbit N in {7,8,9,10,11}, and the polar data above. Then verify
compatibility with both global boundary maps of degrees 16 and 13 and the
full source/target Stein diagram. The k=3 isotope remains an open conditional
carrier until that local bridge and the paper's explicit tubular-neighborhood
realization gap are resolved.

**Cheapest falsifiers already checked:** type-3 count, label-to-normal-index
dictionary, and the Figure 30 adjunction typo. The count and dictionary support
the budget; the printed -k requires the -4 correction rather than an automatic
refutation.

