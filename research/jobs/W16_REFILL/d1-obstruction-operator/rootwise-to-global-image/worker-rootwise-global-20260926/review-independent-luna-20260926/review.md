# Independent Luna review: PASS WITH SCOPE

26 September 2026. Reviewer: independent Luna agent `review_rootwise_no_go`.
The review was performed against the frozen base and exact author result named
in `../freeze.json`; the result hash and both source input hashes match.

The three rows used are the literal `H^P_1`, R1, and `H^Q_2` rows in the
frozen `full-array-cut.md`. In `H^P_1`, the nonzero `A0` term has its only
negative exponent at `u^-1`; polynomiality forces `A1` to have degree exactly
4, with that coefficient canceling the `u^-1` term. Higher degree would leave
a lower uncancelled negative exponent, and lower degree could not cancel it.
R1 then gives `B1=(3*beta/(2*alpha))*r*A1`. Since `alpha`, `beta`, and the
cubic `r` are nonzero, `B1` has degree 7 with nonzero leading coefficient.
In `H^Q_2`, this contributes a nonzero `u^-3` term, while the `B0` term starts
at `u^-1`; no cancellation is possible. No vanishing-coefficient exception
or omitted pivot invalidates the contradiction.

The result excludes exactly the same-source branch `d=1,p=2,q=3,deg(r)=3`.
It does not cover other degree/root strata or imply chart admission, source
transfer, or W16 integrality. The hostile falsifier is a shared array satisfying
R1 and both displayed membership rows; their leading terms make that impossible.

No computation was needed. The review relied on direct reconstruction of the
coefficient exponents from the frozen rows.
