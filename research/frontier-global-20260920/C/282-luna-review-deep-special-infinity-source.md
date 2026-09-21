# Independent audit: deep special-infinity local source exclusion

VERDICT: PASS (scoped to the explicit family and the stated complete
actual-source hypothesis)

REVIEWED SCOPE:

I froze `astra-deep-special-infinity-fibre-control.md`, SHA-256
`987d6232706ed4e78d4d6f02ff6a9113da276f051da604eb6acf00d24dd432ad`.
The relevant imported reviews are C267, SHA-256
`7a9ba962565d6cf1e995f9f1ea9766ca0326a34eca7676aaea6df7b425bd0c79`,
C124's direct monic fibre-surjection support,
`766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9`,
and the actual-source interfaces C201/C202,
`1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be` and
`ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`.
The bounded algebra checker has SHA-256
`4c219fb7c643386170237780d8addbb9c3d53aba72707ddb810f8cdeaed840f9` and
exits 0; I use it only as algebra regression evidence.

FIRST BAD BRIDGE: none in the requested explicit-family/source composition.

1. ACTUAL CURVE INTERFACE

For `a=1`, the parametrization is `(p,q)=(t^4+t,t^6+3t^3/2)`. The exact
identities in the frozen packet give `C(p,q)=C(t)` and finiteness because
`t` is integral over `C[p]`. Thus `C[t]` is the finite normalization of the
image, and the monic degree-four equation is the reduced irreducible image
equation: birationality makes the minimal polynomial of `q` over `C(p)`
have degree four, while the displayed monic equation has degree four.
The immersion calculation and distinct tangent slopes at `u=t^3=-1` give
one ordinary triple point and no other multiple-image point. Hence the
normalization is A1 and the local singularity used in §5 is exactly the
actual curve singularity, not a degree-budget surrogate.

For `a!=0`, the stated cube-root parameter rescaling followed by the target
affine scaling sends `C_a` to `C_1`. If this is used inside a Keller-source
argument, it is composition with a polynomial affine target automorphism;
it preserves the source, Jacobian condition, generic degree, and complete
nonproper support. It is not a deformation of the Keller source. The report
does not use this transport to assert any universal member theorem.

2. §5 LOCAL GENERATION

The real corridor supplies a regular vertical fibre `x=x_0` with four
punctures: three in a small disk `D` in the ordinary-triple local ball and
the fourth outside `D`. The real interval between the two real punctures is
disjoint from the nonreal pair and collapses at the unique real simple
projection tangency. A thin neighbourhood `E` of its transported interval
can therefore be chosen so that `D intersect E` is a disk containing only
the common puncture and `D union E` is a disk containing all four. This is
the exact geometric input required by the lemma; it is not an arbitrary
combinatorial arc.

With the common basepoint in `(D intersect E)` minus the common puncture,
van Kampen on the two punctured disks gives the full rank-four fibre group
from `F_D` and the second meridian `beta`. The genuine simple-tangency chart
identifies the two positive meridians `alpha=beta` in the actual complement,
with the same transported connectors. Since `alpha` is already in the local
triple-ball image, the image of the full regular fibre group is contained in
the local image.

C267's direct one-polynomial Zariski--van Kampen lemma then makes that fibre
image the whole `pi_1(A2 minus C)`: the image equation is monic in `y`, a
large constant vertical section kills base loops over the finite critical
disks, and monicity supplies no escape at infinity. This is a fixed-curve
argument. It does not import C124's universal incidence group or identify a
generic member by deformation. The only based interface that must remain
literal is the equality of `alpha` with the common-puncture meridian in D;
§4--5 explicitly choose that same basepoint and transported vanishing arc.

3. ACTUAL KELLER CONTRADICTION

Assume, exactly as §6 does, that this irreducible A1-normalized curve is the
COMPLETE reduced nonproper divisor of an actual Keller map of degree
`mu>1`. C201/C202 give the connected finite etale complement cover and the
original retained sheet action, so the global complement group acts
transitively on the `mu` sheets. The local-generation conclusion makes the
ordinary-triple local group act transitively as well.

C267 applies at the actual-source scope: completeness and irreducibility
give a missing prime over the component and retained degree `d<mu`; its
orbitwise C126 missing-branch statement rules out transitivity at a
multibranch value. This is stronger than pairwise support disjointness and
is exactly the source input needed here. Therefore the explicit `a=1`
family cannot be a complete irreducible nonproper divisor for any `mu>1`.

CONDITIONAL SUFFIX THAT SURVIVES:

The local-generation lemma is reusable for any monic finite reduced curve
with the displayed D/E marked geometry and a genuine simple-tangency arc.
The source exclusion is only for a COMPLETE irreducible A1-normalized
component with C201/C202/C126 actual-source hypotheses.

NON-CLAIMS:

The packet does not prove the false collapsed-affine-fibre implication, does
not classify all deepest-infinity members, and does not cover a component of
a larger divisor, `a=0`, or a universal coefficient-space group. It does not
construct or deform a Keller source from the curve.

REOPENING CONDITION:

Reopen if the D/E corridor is not supplied with a common based meridian, if
the tangency arc is only combinatorial rather than transported from an
actual simple tangency, if the image equation is not monic/reduced, or if
completeness/actual retained labels are dropped. No repository or Git state
was changed by this review.
