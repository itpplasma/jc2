# Independent audit: single-boundary source ideal control

VERDICT: PASS WITH SCOPE (INDEPENDENT-PASS-WITH-SCOPE).

REVIEWED SCOPE: The explicit degree-seven polynomial in the frozen packet is a plane submersion. Its specified residue-degree-one horizontal divisor has volume order -2. The complete degree-at-most-five positive-valuation space excludes 1 and generates the source unit ideal. On the generic curve the two specified complete marked differential spaces have literal source lattices C[u]x and C[u]x+C[u]xr, both with source ideal (x). The relative volume has nonzero residues and no rational primitive.

FIRST BAD BRIDGE: none.

## Frozen input

Base commit: `53a8c37b25a604f17d7a0254739f8ebc0f7e2180`.
Owned patch SHA256: `2ebc16103fd49d77505dbeff3e32a492fd54dca94fdc2a8c73e98bdbe307832f`.
Proof SHA256: `b2a5ce45551e53c1ee3f257154394e9ccd0e7871507d7baed4b14dbb9402f6da`.
Checker SHA256: `b501093ffc61f29ea5281f886c56497be8e59d9617edad2fa26bd88dfea7c26d`.
All three file hashes were checked against freeze.json. This review neither edits nor promotes the author's inputs.

## Independent reconstruction

On x nonzero, r=x^3y-1+x is an invertible coordinate replacement, and the equation is xu=r(r+1). A critical point of its u-projection would require u=0 and r=-1/2, inconsistent with the equation. At x=0 the original partial derivative u_x is 1. This proves nonsingularity without a finite search.

The chart x=t, y=(1+st)/t^3 induces the full rational source field, so t=0 is a divisorial valuation, not a formal arc. Its residue field is C(s), u reduces to s+1, and the volume is t^-2 dt wedge ds. Thus its horizontal degree and volume order have exactly the claimed meanings. Since x and x^3y-1 vanish there and generate the unit ideal in C[x,y], the asserted complete space generates the unit ideal even though 1 has valuation zero.

For the generic ring, u+1 is x times a polynomial, so x is already a unit after extending to K=C(u). Then xu=r(r+1), with u a unit, makes both r and r+1 units. Conversely the displayed rational x,y formulas lie in K[r,1/(r(r+1))] and recover the source coordinates. This establishes equality of rings, including all punctures, rather than just equality of fields.

I independently obtained the relative form as -dx/u_y on the generic curve. It is -u dr/(r^2(r+1)^2). At 0 and -1 its residues are respectively 2u and -2u; at infinity its differential order is 2. Nonzero residues preclude a rational primitive over K or its algebraic closure. A polynomial Keller mate would supply such a primitive after nonzero constant rescaling, so none exists.

For completeness of the marked spaces, write a=x b. The differential x alpha=-dr/(r(r+1)) has simple poles at 0 and -1 and is regular nonvanishing at infinity. For marking D, b can have no pole anywhere, so b is constant. For marking E, b can have only a simple pole at infinity, so b is linear in r. This proves both full spaces with no Riemann--Roch citation required.

For the literal source intersections, any nonzero constant combination of x and xr has degree at most 5, whereas every nonzero polynomial multiple of u-c has degree at least 7. Therefore these two elements remain linearly independent over C in every fibre quotient, including c=0 and c=-1. Reducing a cleared-denominator expression modulo each root c of its denominator forces both numerator coefficients to vanish at c. Repeated cancellation removes all multiplicities. Independence over K also follows directly from the transcendence of r over K. This justifies saturation and completeness at exceptional fibres as well as generically. Both resulting source ideals are exactly (x).

## Exact evidence

The author's checker ran successfully. The separate `oracle.py` constructs the full Laurent-coefficient linear system on all 21 monomials of degree at most five, without supplying candidate generators. Its kernel has dimension 7 and basis

`x, x^2, x^3, x^4, x^5, x^3 y-1, x^4 y`.

An exact Groebner computation gives source ideal (1). The oracle also checks exclusion of 1, a deliberately spoiled positive-valuation candidate, and derives the differential from the Hamiltonian identity independently of the author's coordinate-Jacobian route. It verifies the partial fractions and both logarithmic basis forms. These finite computations corroborate the specific example; the preceding arguments prove complete lattices in all degrees.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: the whole claimed scoped result passes; no universal producer is established.

UNNECESSARY DEPENDENCIES: Riemann--Roch and previous abstract module controls are unnecessary for this explicit calculation. The result is elementary rational-curve geometry plus a degree argument.

NON-CLAIMS: D is the full pole support of this relative volume, not an actual polynomial-mate marking. The example is not Keller, has no rational slice, and supplies no counterexample to the full geometric adjoint unit-section producer. It refutes only the implication from the specified single positive boundary valuation to a proper source ideal. No independent literature novelty audit was performed.

REOPENING CONDITION: a change to u, the boundary valuation, the markings, or a proposed transfer to an actual Keller source requires a new audit of that changed scope.
