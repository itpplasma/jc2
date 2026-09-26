# Independent audit: elliptic fibre with one mate-polar end

22 September 2026. Fresh independent Astra Low audit. No escalation needed.
The proof-audit skill was applied; only this review directory was written.

VERDICT: PASS.

REVIEWED SCOPE: An original complex plane polynomial Keller pair cannot
have geometric generic first-coordinate genus one and exactly one pole
of its actual second coordinate. The assertion includes singular finite
normalizers and all special fibres. It applies in every polynomial target
coordinate system covered by the unchanged directional source theorem.

FIRST BAD BRIDGE: none.

## Frozen inputs and primary checks

Author base: `028f36e592eafa998160ecd98f3747bb053f52ce`.
The following SHA-256 values were independently recomputed:

```text
../proof.md
9e4ce65f44d436baf7d8299f1e28efdaf9628e3b79144e90b2d89a713e2bbfe7
/tmp/jc2-elliptic-one-polar-author.patch
0d8ae19674169c70a94344e1ef61271ff5dbf9ca2204f5e8a1c24befa355ade5
../../two-polar-source-sections/proof.md
fe535bb6f1f41070a07826738f65cda8a76a47e4cf0c508297fb73c24a30d837
../../two-polar-source-sections/review-astra/review.md
01c2c65055768bc8b3a7de6364c6a03c190f0e2e957bcd2e4eedb08315d92350
../../universal-two-map-geometry-max/01-directional-ramification-bound.md
aaf2125c0c8267ffc55cb64e2244a8b95f6cb206803ef0bdef97e4118aba3dac
../../universal-two-map-geometry-max/review-astra/review.md
3125995e4b2cc4965981daf18f093f9d926a767ab7751b61c6023d7c39953d70
```

The exact dependencies and their scoped reviews were read. Their unchanged
primary-source reviews are reused, not represented as a fresh Chau audit.
The two-polar continuation and its source review were read for comparison;
its conic presentation is not a dependency. The carrier contract and C3
control were read. Git fetch succeeded; concurrent integration was preserved.

Primary statements and proofs checked directly on 22 September 2026:
[Stacks 07VK](https://stacks.math.columbia.edu/tag/07VK),
[0E6R](https://stacks.math.columbia.edu/tag/0E6R),
[0E6P](https://stacks.math.columbia.edu/tag/0E6P),
[0E31, Lemmas 53.4.1–2 and Remark 53.4.3](https://stacks.math.columbia.edu/tag/0E31),
[0E2X](https://stacks.math.columbia.edu/tag/0E2X), and
[0BRT](https://stacks.math.columbia.edu/tag/0BRT).

## Independent reconstruction

The source compactification is faithful: finite normalization localizes,
so its finite V-chart is the actual Y, and its specified open X is the
original plane. The complete nonproper support, including unramified
missing-prime images, is finite over U by the unchanged source theorem.
This bounds V over a relatively compact base disk. Thus the exterior
cover contains all sheets of X and equals the corresponding part of Y.
Each connected annular covering fills uniquely to the standard normal
cyclic disk cover. This calculation does not use genus zero or the number
two. Reduced infinity is finite étale, and its generic degree one here
makes it a single section. There can be no extra vertical infinity points
or special collisions: uniqueness of the finite normal filling excludes
both. The family is smooth along this exhaustive section.

Every component of a special fibre maps onto the target projective line:
a finite morphism preserves the dimension of an integral closed curve.
Consequently each contains the sole infinity point. A smooth point of the
fibre belongs to just one component, so the whole fibre is irreducible.
Its multiplicity is one there, hence at its generic point. The normal
surface is Cohen–Macaulay, and u-c is a nonzerodivisor; its quotient has
no embedded associated primes. Generic reducedness therefore gives a
reduced integral fibre. This also rules out multiple fibres. Torsion-free
modules over C[U] are flat, proving flatness of the family. Properness and
flatness satisfy 07VK for O_Z and make Euler characteristic zero on every
fibre. Integrality gives h0=1, hence arithmetic genus one.

For an integral arithmetic-genus-one curve the normalization equation is
g(normalization)+delta=1. A singular fibre therefore has rational
normalization and just one delta-one singularity. Completion and finite
normalization preserve this quotient length (curves of finite type over
C are excellent). With two branches, the completed local ring is the
entire equal-constant subring of C[[s]] times C[[t]], since both it and
that subring have codimension one. This is the node. With one branch,
an order-one element would be a formal parameter; completeness would
force the ring to be C[[t]]. Otherwise every nonconstant element has order
at least two, so codimension one forces C+t²C[[t]], the cusp. Thus both
singular possibilities are hypersurfaces and Gorenstein; this property
descends from completion. There are no omitted non-Gorenstein delta-one
cases. The generic fibre is smooth, including after field extension.

Curve duality gives h0(omega)=h1(omega)=1 on each integral fibre. A nonzero
section of this invertible sheaf is generically nonzero, so injects O_C
with finite-length quotient. Equal Euler characteristics force that
quotient to vanish. Thus the fibre dualizing bundle is trivial, even at
its node or cusp. This argument concerns dualizing differentials, not
ordinary Kähler differentials at the singular point.

The proper flat finitely presented family has Gorenstein fibres of pure
dimension one, precisely the hypotheses of 0E6R. Its relative dualizing
bundle is invertible and restricts to those fibre dualizing bundles.
For this bundle, 07VK applies because it is flat over the base. Locally
over the base DVR, a perfect complex splits into free summands and
nonzero elementary two-term factors. A nonunit factor contributes extra
cohomology in both adjacent residue degrees, with none generically.
The constant fibre dimensions (one in degrees zero and one, zero in all
others) exclude such factors. Hence the pushforward M is a line bundle
and commutes with fibre base change. Evaluation f* M -> omega is an
isomorphism on all closed fibres and then everywhere by Nakayama.
Pic(A1)=0 gives a nowhere-zero section eta on the unchanged Z.

The identification with relative differentials on the smooth locus is
legitimate. The author does not apply the proper-only statement of 0BRT
to a nonproper open: 0E2X gives restriction of relative dualizing
complexes to opens, and the smooth diagonal Koszul calculation in 0BRT
identifies that restriction with Omega^1[1]. In relative dimension one,
the diagonal has invertible conormal Omega^1 and its Ext calculation
cancels the dual conormal, giving this identification locally and
compatibly. The Keller condition makes the whole X smooth over A1.
Thus du wedge eta is a regular nowhere-vanishing two-form on all of X.
Its coefficient against dx wedge dy is a polynomial with no closed zero,
hence a unit of C[x,y] and a nonzero constant.

Now the actual polynomial mate has relative differential equal to a
nonzero constant times eta. Equality on dense X_K is equality of rational
differentials on the complete smooth curve Z_K. But v has its positive
order pole at the single section. In characteristic zero differentiation
raises the pole order by one, whereas eta has no pole. This is the
required contradiction; there is no inference from local inversion to
whole-source integrality.

## Hostile controls and scope

The author's nonplane control is genuine. On b²=a³-a the affine curve
is smooth: b=0 and 3a²-1=0 cannot also satisfy its equation. Projection
a has degree two and one pole at infinity. Removing b=0 leaves an étale
map to the (u,a)-plane. The invariant differential da/(2b) equals
 db/(3a²-1) wherever the latter expression is used; the denominators
cover the affine curve. At infinity, a has order -2 and b order -3,
so da/(2b) has order zero. On the retained source 2b is a nonconstant
unit, and du wedge da=2b du wedge eta. Thus all the family geometry can
hold on a nonplane source without the decisive constant-ratio conclusion.
These are direct exact identities and local orders, not a bounded search.

As a singular-fibre check, the projective cubic family
b²z=a³+u z³ has an integral cuspidal fibre at u=0 and smooth elliptic
fibres elsewhere. Its total space is smooth near the cusp since the
u-derivative of the affine equation is -1. Its dualizing generator is
regular as a dualizing section at the cusp even though da/(2b) is not
an ordinary regular differential on the normalization there. This checks
the distinction essential to the proof; X only uses the smooth locus.

The C3 control has surface fibres over a target coordinate. The
normalization delta calculation and genus-one dualizing-line argument
used here are curve statements and do not apply to it.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: the entire stated theorem.

UNNECESSARY DEPENDENCIES: no global Weierstrass presentation, smoothness
of Z, bound on the mate's pole order, two-polar conic theorem, or
classification of elliptic polynomial fibrations is required.

NON-CLAIMS: no exclusion of (g,k)=(0,3), all one-polar genera, unrestricted
JC2, or historical novelty. At R_U=mu+1 only the elliptic branch is removed.
No computation is claimed as an independent universal proof certificate.

REOPENING CONDITION: a changed source/polar-support dependency or a
concrete defect in the reconstructed bridges above.
