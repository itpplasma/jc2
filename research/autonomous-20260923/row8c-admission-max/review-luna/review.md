# Independent Luna review: adjacent-divisor row-8c admission

23 September 2026. Fresh hostile proof audit.

## Frozen inputs

- Base commit: `2acd3a8459d16680dd7132de5cc06fc106198415` (matches the review checkout).
- Candidate patch SHA-256: `31ee8c01843ed9849431c2e968ad682333a333d7f03fa055b3409191c6672d0c` (matches `candidate.patch`).
- Proof SHA-256: `c66f37f63c04976d25c0c60faba70d84ef578d2b1026f0108baefc785cda5513`.
- I checked the exact reviewed short-stub coordinate theorem, the retained-line non-stub control, the row-8c twoform/non-stub control, the line-injectivity adapter and its review, and the frozen source inputs named by `freeze.json`.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE** for Theorem A and Theorem B exactly as stated. Theorem A is conditional on a global source coordinate of E-pole one and the numerical/regularity hypotheses (K). Theorem B supplies that entrance only when the actual adjacent divisor E is monomial in global source coordinates and the actual Keller pair has the specified (2,3) E poles and is regular at the same marked M. This does not produce either hypothesis from arbitrary row-8c cable data, supply the E2/N or TD/T contract, or settle row 8c or JC2.

FIRST BAD BRIDGE: none found within the stated hypotheses.

## Theorem A: residue parameter, same-M chart, and degree transfer

Adjunction at the (-1) leaf M, with only its one boundary incidence, gives `ord_E(omega)=1`. With `v_E(f)=-1`, `z=1/f` is a uniformizer at E. In the completed function field, the order-one identity for `df wedge du0` forces the first nonconstant coefficient of the z-expansion of `u0` to occur at z^3. Earlier coefficients are constants; subtracting the terms of exponent at most zero is a finite polynomial shear in f and retains a global complementary coordinate. Thus `lambda=f^3u-af^2-bf` has valuation zero and nonconstant residue.

The Gaussian residue-field step is justified, not assumed: `C(f,u)=C(z,lambda)` because this is a rational invertible substitution. The induced valuation on this field has uniformizer z and transcendental residue of lambda, so its residue field is exactly `C(lambda-bar)`. Since the field is also the original `C(x,y)` and E is a divisor of the smooth original-plane completion, its residue field is `C(E)`. Hence lambda-bar generates `C(E)`; no degree-one map to E was smuggled in.

The source-only contraction of M is valid because M is a smooth (-1)-curve. Its image p lies on E and on no other boundary curve since M was a leaf. It is used only to identify the free point and reverse blowup; the target map is not claimed to descend. If `f=e^-1h` had h vanishing at p, the reversed exceptional valuation M would have nonnegative value on f; it also has positive value on u, which vanishes along E. As `(f,u)` generate the original coordinate ring, this would give the valuation a centre in X. The same valuation already has centre M in the separated completion S, a contradiction. Thus h is a unit, and z is a local equation at p.

The exact identities `u=az+bz^2+z^3 lambda` and `df wedge du=-z dz wedge dlambda` then show `(z,lambda-l)` are regular parameters at p. Blowing up this very point gives `lambda=l+zw` on the chart containing M minus its node with E. Choosing a constant shift to make ell nonzero and applying only the stated polynomial shear gives (EM). The valuation on this exceptional curve is the original M: this is literally the inverse of the source contraction, not a replacement valuation. For any polynomial R(f,u), substitution is a finite Laurent polynomial in z with polynomial w-coefficients; `v_M(R)>=0` makes every negative-z coefficient vanish, so R lies in `C[z,w]`. This establishes joint regularity of P,Q on the same M from (K).

For (DT), substitution of u in terms of f,lambda yields coefficients `b_j(f)` in a Laurent polynomial expansion in lambda. Transcendence of lambda-bar implies the leading z terms of distinct lambda powers cannot cancel, so each `b_j` has largest f exponent at most p. Replacing lambda by `f^3u-af^2-bf`, a term `f^i lambda^j` has total degree at most `i+4j`. The resulting polynomial is the original R; cancellation of Laurent terms cannot increase its degree. This proves the claimed bound in the actual coordinates `(f,u)`, without silently transporting it to an older frame. I found no gap in either the Gaussian claim or degree bookkeeping.

## Theorem B: monomial forcing and line injectivity

For a normalized monomial divisorial valuation, the two weights are primitive. At least one is negative because E has no centre on X. The toric differential calculation gives `ord_E(dx0 wedge dy0)=alpha+beta-1`, including opposite-sign weights; adjunction at M fixes this order at one, hence alpha+beta=2. After swapping, the weights are `(-m,m+2)` with m positive odd.

For m>=3, any nonconstant x0-term in `P(x0,0)` has E-value at most `-m`, contradicting `v_E(P)=-2`; hence the restriction is constant (including zero). Restricting the actual constant Jacobian to the complete source coordinate line gives `-P_y0 Q_x0=kappa`. Since both factors are polynomials in C[x0] and their product is a nonzero constant, each is a nonzero constant. Therefore Q on the line is affine with nonzero slope, and F is injective on the whole line. The version-pinned Gwozdziewicz Theorem 1.1 applies to this plane Keller map and gives a polynomial automorphism. Its polynomial inverse would put x0,y0 in the valuation ring at M whenever P,Q are M-regular, giving M a centre in X, impossible. Thus m>=3 is excluded and m=1 supplies the global pole-one coordinate required by A. This argument has no mate-degree bound and addresses both orientations by the initial coordinate swap.

## Hostile controls and dimensional boundary

The reviewed non-stub carrier is not a counterexample: it has weights `(-3,5)` and the same volume-order pattern, but its exhibited outputs are dependent and its Jacobian is zero. The new line argument uses precisely what that control lacks: a genuine constant nonzero Jacobian together with the fixed E pole orders and M-regularity. The prior obstruction that no coordinate has M-pole one therefore does not contradict B; B proves that no Keller pair satisfying (K) can live on that marked carrier.

The reviewed twoform/formal control also remains outside the claim. It supplies an exact formal volume-preserving pair along the whole retained leaf and arbitrary finite polynomial Jacobian jets, but no global constant-Jacobian polynomial pair. The candidate's decisive line restriction needs the latter globally. It does not infer a source coordinate from local or formal twoform data.

Finally, the three-dimensional normalization control is not inverted: the proof uses a smooth surface boundary divisor, its curve adjunction and monomial valuation, a complete source line in the original polynomial plane, and the dimension-two Gwozdziewicz theorem. None of these bridges is asserted for the threefold control. This matches the required dimension-specific boundary.

## Scope retained

No actual arbitrary-row-8c producer for a global monomial adjacent E or pole-one coordinate is established. In particular, the result supplies neither the full bb2/short-stub incidences nor an E2/N valuation identification, and cannot be used as a universal chart-admission result. Conditional downstream degree consumers remain conditional on their separate entrances. No authority files were changed.
