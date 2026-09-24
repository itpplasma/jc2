# Sole-active trigonal [3,3]: residue-two cusp-cost obstruction

24 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Frozen source base: `ef77dcf055aff0aba66da8d315bf4ddb1cf5f5a6`.
Owner: coordinator-assigned R7 residue-two author. No authoritative status,
commit, or publication is changed. The new implication composes the reviewed
multi-prime cusp budget with the reviewed LC-k/ADM source signatures.

## Claim and original carrier

Under the reviewed ADM/BGV actual-source contract, there is no original
plane Keller source of field degree `mu=12` with sole-active branch support
`W`, normalization projection degree three, and generic meridian type
`[3,3]`. Inactive nonproper target components are permitted as in the
reviewed saturated-support budget. The quotient charts are explicit dependencies at their previously reviewed
scope. The componentwise one-singular-point bound is not needed.

Let `Y` be the full finite normalizer containing the original dense source
`X=A2`. The reviewed multi-prime cusp budget, section 5, forces

    H=1, e=3, f=2, u=0, U_+ + U_-=17.

There is exactly one ramified missing prime `M`. In the ADM/BGV contract,
`M=A1`, and the map `psi:M -> W^nu=A1` is polynomial of degree two.
The two trigonal critical images are distinct unibranch cusps `T(2,n_+)`
and `T(2,n_-)`, with odd `n_+,n_- >=3`. The same budget forces all finite
ramification of `psi` above these two normalization values. Thus, after
interchanging signs, the fibre over `+` is one point with local residue
degree `k=2`; the fibre over `-` is two distinct points, each with `k=1`.
This is the actual entire residue polynomial, not a relabelled local cover.

For either cusp, the nontrivial local cusp-group orbits are the normalizer
points on `M`; their full local degrees include their retained sheets.
Their sizes sum to `U_i`, the union support of its two generating meridians.
Indeed an element fixed by both generators would be a singleton orbit and
cannot lie in a nontrivial orbit. Any point off `M` has an unramified local
cover and therefore a singleton orbit. This is the same orbit-to-point
interface used in the reviewed budget. No common meridian triple across the
two cusps is needed.

## Exact local arithmetic

At a point on this index-three prime the ADM quotient order is either
`g=1` (smooth) or `g=2` (the singularity `1/2(1,1)`). The reviewed LC-k
source application gives, for a
`T(2,n)` image and local residue degree `k`,

    N = 6*n*g*k^2 / ((n+2)*g*k-1).                     (1)

This is obtained on the actual smooth uniformizing cover, with residue
degree `g*k` and total degree `g*N`, then dividing by `g`. Other target
branches at that image point do not add a ramification divisor to this
selected source summand. All LC-k alpha/beta restrictions remain in force;
using just integrality of (1) enlarges the candidate set and is sufficient
for the obstruction below.

For `k=1`:

- `g=1` gives `N=6n/(n+1)=6-6/(n+1)`. The even integer `n+1>=4`
  divides 6, so `n=5,N=5`.
- `g=2` gives `N=12n/(2n+3)=6-18/(2n+3)`. The odd integer
  `2n+3>=9` divides 18, so `n=3,N=4`.

For `k=2`:

- `g=1` gives `N=24n/(2n+3)=12-36/(2n+3)`. The odd divisor
  `2n+3>=9` of 36 must be 9, so `n=3,N=8`.
- `g=2` gives `N=48n/(4n+7)=12-84/(4n+7)`. The odd divisor
  `4n+7>=19` of 84 could only be 21. This would give `n=7/2`,
  impossible. There is no integral local degree in this case.

These exhaustive divisor arguments have no bounded search cutoff.

## The two fibres contradict the saturated budget

At `+`, the sole `k=2` point must therefore be smooth, with `n_+=3`
and `N_+=8`. Hence `U_+=8`.

At `-`, the two distinct `k=1` points have the same target cusp exponent.
If `n_-=3`, both have quotient order two and local degree four, so
`U_-=8`. If `n_-=5`, both are smooth with local degree five, so `U_-=10`.
There is no other exponent allowed by (1). In particular `U_-` cannot
be nine, while `U_++U_-=17` and `U_+=8` require exactly `U_-=9`.
This is the contradiction. The two quotient points need not be ruled out
separately; the componentwise one-singular-point bound is unnecessary.

For an equivalent check of the smaller alternative, the reviewed local
orbit-merging bound is `U_i >= mu-s+c+k_i-1`. At the split fibre
`k_i=2`, it gives `U_- >=12-6+2+2-1=9`, excluding `U_-=8`.
The larger alternative `U_-=10` gives cusp excesses 2 and 4, totaling
6, above the entire finite excess budget `12-1-0-6=5`.
The equality formulation already includes both of these inequalities.

## Controls, novelty, and boundary

The closest positive local control is the reviewed polynomial germ

    P=v^4+u*v,
    Q=v^6+(3/2)*u*v^3+(3/8)*u^2,
    Jac(P,Q)=-(3/4)*u^2.

It realizes exactly `e=3,k=2,n=3,N=8`. Thus the ramified fibre itself is
not excluded. The new information is that the OTHER fibre belongs to the
same degree-two polynomial on the same actual prime, and its allowed
costs cannot meet the original-plane budget and orbit-merging bound. Joining
separate local models would not construct that source.

The reviewed [3,3] budget previously retained precisely this degree-twelve
residue-two sector. This argument removes that remaining alternative by
its chart arithmetic and the original-source cost. Together with the
reviewed meridian lower bound and cusp upper bound, the controller may
compose the results to exclude the entire sole-active trigonal [3,3]
profile, but this packet's direct statement is the surviving mu=12 sector.

The decisive dimension-two inputs are the trigonal plane-line cusp budget,
the polynomial map between boundary curves, and the marked smooth-surface
link signature. The three-variable control in docs/control-normalization.md
has none of this combined carrier and is not ruled out by the proof.

The first possible scope failure is application of the ADM/BGV smooth-prime
chart outside its reviewed actual-source contract. No arbitrary normal surface conclusion is claimed. Higher
profiles, higher projection degrees, multiple active components, and JC2
remain open. The new composition requires a fresh independent review.

## Source pins

All dependencies are read at the frozen base above:

- research/coord-20260922/bp1-r7-multiprime-cusp-budget/proof.md,
  sections 2--5; review-luna-max/review.md.
- research/connector-20260923/torus-cusp-residue/proof.md,
  sections 1, 6, 7; source-applications.md, sections 1--2;
  review-luna/review.md.
- research/unblock-round-20260920/torsion/workers-20260921/ADM-singular-residue/review-luna-20260922/review.md,
  Theorem B and componentwise Theorem C.
- research/coord-20260922/bp1-r7-43-adm-closure/proof.md,
  for the adjacent composition's exact orbit-size and chart scope.

No new literature import or numerical census is used. The proof is the
finite divisor derivation plus the already reviewed source budget;
repository consistency checks are not claimed as mathematical tests.
