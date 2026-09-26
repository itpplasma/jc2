# Actual-source marking: Low checkpoint and exact Max handoff

22 September 2026. AUTHOR argument / OPEN adapter; no independent review.
Observed base `c0543bc10febd93180a422ae7bdc968cfc4346c0`.
Owner: `c_asymmetric_marked_source_low`. Only this directory is owned.

## Claim being attempted

For the actual immersed degree-six Keller source, use its original ring
inclusion to force a common odd centre of the joint branch polynomials,
or invariance of the full reflected monodromy kernel, or directly exclude
the remaining asymmetric embeddings. The consumer is respectively the
reviewed marked-presentation exclusion or reflection non-lift theorem.
The first checkpoint was whether conductor/differential ideals produce an
intrinsic missing unramified mark with enough functoriality for reflection.
That checkpoint does not produce the required functoriality.

Use `R=C[P,Q] ⊂ A ⊂ S=C[u,v]`, where A is the finite normalizer of R in
Frac(S), and `X=Spec S` is the given open in `Y=Spec A`. These are the
original rings. No quotient is substituted for X.

## What the source algebra actually detects

For every missing prime D of Y, at least one of u,v has negative D-valuation.
Indeed, otherwise `S ⊂ A_D`. The map `Spec A_D -> X -> Y` would agree
generically with the canonical map to Y, hence everywhere by separatedness.
Its closed point would put the generic point of D inside X, a contradiction.

Consequently the full conductor

    (A:S) = {a in A : a S ⊂ A}

is zero if there is any missing prime. Choose a coordinate s with
`ord_D(s)<0`. For nonzero a, the elements `a s^n` have negative valuation
for all sufficiently large n, so cannot all lie in A. Thus this conductor
cannot single out M, E, or any individual boundary component.

A finite denominator ideal does recover the actual boundary:

    I = (A:u) ∩ (A:v),
    (A:u) = {a in A : au in A}.

For a normal Noetherian domain A, membership is tested in its height-one
valuation rings. Therefore

    I = {a in A : ord_D(a) >= max(0,-ord_D(u),-ord_D(v))
                   for every height-one D}.

Only finitely many lower bounds are nonzero. They occur precisely at the
missing primes: on X both coordinates are regular, while the preceding
argument applies to every missing prime. In the reviewed profile the whole
complement is the four disjoint missing lines, so

    sqrt(I) = ideal of Y minus X.

For the radical equality, if a vanishes along all these primes then a
sufficiently high power meets all finitely many valuation lower bounds;
the converse is immediate. This recovers the boundary from the pair
`A ⊂ S`, not from the target ring or the abstract normalizer alone. It is
independent of the chosen polynomial generators after taking the radical.
Together with the labelled image C1 and ramification index one, this
recovers its unique marked missing prime M within that pair.

This is genuine marking information, but it is not reflection invariance.
An automorphism of the pair would preserve the recovered marking; constructing
such an automorphism is precisely the missing conclusion. Applying a target
reflection to the equations constructs a reflected pair, not an
identification of the two pairs. No equality of their finite denominator
ideals on a common source has been supplied.

## Differential and branch-labelled local checkpoint

The Keller condition gives `Omega_(S/R)=0`, hence its zeroth Fitting ideal
is the unit ideal. On the actual finite normalizer the zeroth Fitting
ideal of `Omega_(A/R)` has ramification support E. At every point of M
the reviewed local map is etale, including the two points over each C1
node. Its local differential module is zero. These differential ideals
therefore do not distinguish the unramified missing mark from an etale
retained germ.

At an unramified point over a node, the completed map is an isomorphism
of smooth two-dimensional local rings. The pullback of the target nodal
divisor has its two ordinary transverse germs. Labelling the target
branches labels these two germs, but does not determine which germ is
missing without the pair `A ⊂ S`. The conductor of the nodal target curve
in its normalization records its two preimages of each node; it does not
encode which degree-six sheet contains a missing germ. This local statement
does not deny that the full global finite algebra can contain more data.

In particular, the reviewed non-lift proof already obtains preservation
of M *after assuming a lift*, using the exact four-point node fibre. More
canonical language for that conditional preservation does not construct
the lift or improve its scope.

## Closest hostile control and boundaries

The exact ramified plane-source control in
`../reflection-kernel-source-max/proof.md` has A=S, so its conductor and
finite denominator ideal are both A. Its differential ideal is nonunit,
as expected from its nonconstant Jacobian. Its reflected branch partitions
agree but its fields are not reflected-conjugate. Thus it does not falsify
the full Keller-source assertion; it blocks dropping the new source-boundary
information and retaining merely polynomial source structure and partitions.

No computation or dimension-free invertibility argument is asserted here.
The algebra above applies to general affine opens; it cannot itself be the
dimension-two producer. No asymmetric embedding is excluded by this note.

## Exact Max handoff

Low fails at this first unsupported implication:

    boundary recoverable from (A ⊂ S), plus etale original plane
      => reflected conjugacy of finite algebras / common odd centre.

Use the finite denominator ideal, not the zero full conductor, if retaining
this route. A next attempt must construct a comparison between A and its
reflection using more than branch partitions, or extract a constraint on
the embedded branch polynomials from the actual denominator valuations.
Neither comparison follows from functoriality until its source map exists.
The complete asymmetric sector remains open; unchanged conditional
consumers survive. No authority, index, commit, push, or formal files changed.

Cached dossier: joint quadratic proof and Astra review; reflection-source
proof and Astra review; common odd-centre proof and Astra review; the exact
ramified non-Keller control above. Their source hashes are recorded in that
control's provenance; these versions were read, and no change is proposed.
