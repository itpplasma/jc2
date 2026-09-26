# Independent Luna Low review — K=0 non-even special (4,6) family

## Freeze and replay

- Base commit `22ab5f66124dcb48d133a94acf256a33e9284522` matches `HEAD`.
- Candidate patch SHA-256 matches the requested `462c040f5952074048f778804db4ec68c5dcaa820fe8885d38da558f6885f54b`; `result.md` and every listed frozen input hash checked match `freeze.json`. The source snapshot hashes match the source files.
- Read the K!=0 proof and scoped review, Lemma LC proof/review, original-plane abelian-image consumer proof/review, and the two cited (4,6) hostile controls. The replay logs report PASS; the exact anchor computation and two projection computations are clearly distinguished from the parameter-transport argument.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE** for the explicit admissible K=0 parameter family’s full affine complement group, conditional on the cited reviewed transport lemma and the stated original-plane source-transfer consumer. The computation establishes the anchor group; the universal statement comes from the discriminant-locus audit and transport. I found no invalid bridge in that chain. The source conclusion remains conditional on this curve being the complete irreducible nonproper divisor of an original plane Keller map with the cited actual-source hypotheses. No R6 class or unrestricted JC2 conclusion follows.

## Parameter strata, admissibility, and singularities

Substitution `v=(4h^3+126h)/27` gives the stated `B`, `A_-`, `A_+`; the exclusions are consistent, including `h=+/-3/7` from `A_-A_+`. The residual coefficient checks are exact. Its degree-drop polynomial in `u=h^2` has two irrational roots; the listed gcd checks exclude all retained bad loci and the `t^7` coefficient, so degree is exactly seven at all four roots and eight elsewhere on the admissible locus. This degree change is in `q^2-p^3`, not the resultant projection degree, and by itself does not disrupt the complement transport.

The three resultants and the reduced-root discriminant account for the collision loci of the six reduced discriminant roots. Their zero sets are all among the excluded parameters. Thus the retained locus is exactly a complex line minus a finite set and is path-connected. On it, the two cusp roots, fold root, and three node roots stay distinct; `disc_y(F_h)` has fixed x-degree 13 and exactly six distinct roots. The cusps and fold remain ordinary by `A_-A_+ B != 0`; at each H-root the p-fibre is unramified and the order-two discriminant point is one ordinary node. There are no other finite singularities or escaping discriminant roots. The three critical-value lines are avoided by the stated resultants and excluded conditions. The contacts clause is consequently automatic on this locus.

## Anchor computation and universal transport

At `h=1/2`, all displayed coefficients, derivative gcd, cusp determinants, fold value, resultant degree, and discriminant factorization are consistent. The reduced discriminant is squarefree. The saved certified x-projection braid presentation simplifies to one generator and no relators; the separate Artin/GAP reconstruction has one generator and no relators, and the y-projection gives the same group. These are exact anchor computations, not evidence by sampling for every h.

For the universal step, the family resultant is monic in y of fixed degree four. The parameter audit gives fixed x-degree 13 for the y-discriminant and six distinct roots throughout the retained connected locus. These are precisely the hypotheses of the cited Lemma LC; its proof transports full affine van Kampen presentations, not only abelianizations. The anchor belongs to the locus, so `pi_1(C^2\C_h)=Z` on every admissible stratum, including all four residual degree-drop parameters. The positive meridians of this irreducible curve are conjugate and hence coincide as the positive generator in Z.

## Infinity, degree, and controls

The projective parametrization has no base point and has a unique normalization preimage at infinity; the local orders `(2,6)` give a unibranch multiplicity-two end. The discriminant’s nonvanishing establishes generic four distinct q-values over a p-fibre and hence birationality. Degree six and arithmetic genus ten then give delta five at infinity after the two finite A2 cusps and three nodes. For a multiplicity-two unibranch branch, delta five gives the unique odd Puiseux exponent 11, hence type `(2,11)`. This reasoning depends on the verified finite-singularity list and applies unchanged at residual degree seven; that residual degree does not alter the projective map’s degree or its infinity orders.

The packet correctly distinguishes this infinity branch and `I=2` carrier from the uniform finite-cusp ceiling (`I=1`) and from the even-projection family at `h=0`. Those hostile controls do not subsume the present K=0 curve. The standard three-dimensional normalization control is also outside the plane-curve complement/transfer hypotheses.

## Actual-source consumer and scope

Conditionally assume the curve is the complete irreducible nonproper divisor of an original plane Keller map. The cited abelian-image transfer argument provides an affine retained source component over the target divisor, hence a fixed sheet for its positive meridian. The source action factors through the cyclic complement group; a transitive cyclic/abelian action with one fixed point is trivial, and normal generation by component meridians plus transitivity forces source degree one. This contradicts noninvertibility. This uses the original Keller source and does not claim an abstract cover of the curve is itself a Keller source.

**First bad bridge: none found within stated scope.** The family theorem and conditional source exclusion merit the stated scoped status; the exact computation is scoped to the rational anchor, while universal coverage depends on Lemma LC and the exact parameter audit. The argument is not a class theorem for R6 and does not close any other carrier.
