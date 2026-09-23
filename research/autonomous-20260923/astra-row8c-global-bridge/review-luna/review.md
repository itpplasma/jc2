# Independent Luna review: integral leading root and finite-target places

**Verdict: PASS — INDEPENDENT-PASS-WITH-SCOPE.** The all-N construction, GI1/GI2 calculations, and the lambda dichotomy for valuations centered over the extra root are valid under the claims stated in the frozen proof. The result rules out the proposed root-to-finite-place inference from those weaker hypotheses. It does not establish an original-plane Keller pair with these properties or close row-8c admission.

## Frozen inputs

- Exact base commit: `7a64bc9b6f2e787069f13407053c52b011b05fa5`
- Candidate patch SHA-256: `49812291249db02db8b26cf63ae62a2b8773b462b495d0dd4dc6f659a1c0d5a4`
- Proof SHA-256: `79c9de568a2e9e6f3a2b1362eca29ff77ab7188bc5696af484f01ac28e550467`
- Candidate checker SHA-256: `edad2d2ce3feebc858e0a0cd4c5e4fbfd662d191ecd5bcd8b36c143a94057f6d`
- Frozen source hashes in `freeze.json`: all matched.
- Independent oracle: `review-luna/independent_oracle.py`; run with `timeout 120`, PASS. Its log is `review-luna/independent_oracle.log`.

The frozen proof, checker, and candidate patch were not modified. The oracle starts with the displayed polynomials in `C[x,y]`, independently substitutes the rational chart, checks exact Jacobian restrictions, computes the E/M restrictions, verifies the two primitive tests, checks the lambda=0 exceptional restriction, and checks the weighted initial-form resultant for N=1,2,3. These finite cases calibrate the formulas; the universal N and valuation claims follow from the proof below, not from the finite run.

## Reconstructed proof

Put `B=x^3y^2`, `t=xy`, `d=1/4`, and

\[
 S=x(1-B)(1-4B)^2,\qquad
 T_N=x^{3N+3}y^{2N+1}(B-1)^{3N+1}.
\]

Under `x=B/t^2, y=t^3/B`, direct substitution gives

\[
 S=t^{-2}A(B),\quad T_N=t^{-3}b_N(B),\quad
 A=-16B(B-1)(B-d)^2,\quad b_N=B^{N+2}(B-1)^{3N+1}.
\]

Thus

\[
 P=t^{-4}A^2+\lambda t^{-3}b_N-t^3/B,\qquad
 Q=t^{-6}A^3+(3/2)\lambda t^{-5}A b_N+t^{-2}A-(3/2)t,
\]

exactly. These chart formulas come from original polynomials, not a Laurent replacement.

At E, `B=1+ts`, one has `S=-9s/t+O(1)`, while
`v_E(T_N)=3N-2` and `v_E(ST_N)=3N-3`. At M, `B=1+t^2w`,
`S=-9w+O(t)`, and both perturbation orders are `6N-1>0`. Hence every
N and lambda preserve the exact E poles `(2,3)`, M-regularity, and the
M restriction `(81w^2,-729w^3-9w)`. Since the perturbation orders tend
to infinity, the family agrees with its lambda=0 member to every fixed
E/M Laurent cutoff for sufficiently large N. With `z=-9w`, the M
restriction is `(z^2,z^3+z)`, an immersed nodal parametrization.

For GI1, let `v^2=B(B-1)` and `u=alpha(B-d)v`, where `alpha^2=-16`.
Then `u^2=A`, so u is a fourth root of the P leading coefficient
`A^2` and a sixth root of the Q leading coefficient `A^3`. In the
rational parameter `z`, `B=(1-z^2)^(-1)` and
`v=z(1-z^2)^(-1)`. Direct differentiation gives

\[
 u\,dB/B=d\bigl((\alpha/2)(B-1)v\bigr).
\]

The oracle independently verifies this identity.

For GI2, the inverse coefficient is the same for the two outputs:
`v_2=lambda*b_N/(4A)`. This follows from `v_2=b*u^2/(r*a)`: use
`(r,a,b)=(4,A^2,lambda*b_N)` for P and
`(6,A^3,(3/2)*lambda*A*b_N)` for Q. Therefore

\[
 v_2\,dB/B=-\frac{\lambda}{64}
 \frac{H_N(B)}{(B-d)^2}\,dB,
 \qquad H_N=B^N(B-1)^{3N}.
\]

Since `H_N'=N*B^(N-1)*(B-1)^(3N-1)*(4B-1)`, the derivative
vanishes at d. Thus `H_N-H_N(d)=(B-d)^2*L_N(B)` with L_N polynomial,
and a primitive is

\[
 -\frac{\lambda}{64}\left(\int L_N(B)\,dB-
                         \frac{H_N(d)}{B-d}\right).
\]

This proves GI2 for every N and lambda, including the zero case.

At `p=(t=0,B=d)`, B and B-1 are valuation units. For lambda=0,
blow up with `B=d+tz`; then `S -> 3z^2`, y and t tend to zero, so
the exceptional valuation has finite nonconstant restriction
`(P,Q)=(9z^4,27z^6+3z^2)`.

For lambda nonzero, take any valuation centered at p and set
`a=v(t)>0`, `b=v(B-d)>0`. The exact orders are

\[
 v(S)=2b-2a,\quad v(T_N)=-3a,\quad v(y)=3a.
\]

If `v(P)>=0`, the two negative candidate terms S^2 and lambda*T_N
must have equal order, because y has positive order. It follows that
`4b-4a=-3a`, hence `b=a/4` and `v(S)=-3a/2`. Also
`S^2+lambda*T_N=P+y` has nonnegative order. Now factor

\[
 S^3+(3/2)\lambda ST_N
   =S\bigl((S^2+\lambda T_N)+(\lambda/2)T_N\bigr).
\]

The bracket has order `-3a`, so this displayed part of Q has order
`-9a/2`. The other terms S and `-3t/2` have orders `-3a/2` and a,
respectively, and cannot cancel it. Thus `v(Q)=-9a/2<0`, contrary to
`v(Q)>=0`. This is valid for every valuation centered at p, not only
divisors in a chosen finite blowup list. Any divisorial place above p
mapping to the affine target would have both values nonnegative, so none
exists for lambda nonzero.

## Original-plane and novelty audit

The E/M charts are those of the original toric source with `m=2,c=1`.
The values `v_E(x)=-2,v_E(y)=3` follow directly from the substitution;
the cited reviewed coordinate-pole lemma therefore excludes a global
polynomial coordinate of E pole one on this carrier. The boundary is
obtained by boundary blowups of the original P2 completion, and the
polynomials remain in the original ring C[x,y]. On the original axes,
direct differentiation gives `J(P,Q)|_{y=0}=1` and
`J(P,Q)|_{x=0}=1-3y/2`. Thus the family is dominant but not Keller.
This is a necessary limitation of the control and is stated correctly
in the candidate.

The closest reviewed positive result is the first global leading-
integral theorem: it forces an additional leading root of multiplicity
divisible by r, while explicitly leaving the passage from that root to
a missing prime/finite-target divisor open. The reviewed GI2 theorem
supplies a further necessary primitive test, but not such a passage.
Here the visible P face is
`a_P=256*B^2*(B-1)^2*(B-d)^4`: with `r=4`, the chosen nonzero root
`c=1` has multiplicity two and the required extra root `d=1/4` has
multiplicity four.
Earlier multichart and formal-nonstub controls already show that local
support, fixed jets, or formal Keller data do not give admission. This
packet sharpens those controls: it gives actual original-plane
polynomials that pass GI1 and GI2, preserve the marked E/M data and
nodal line, and realize the integral-multiplicity extra root, yet have
no finite-target valuation over that root for every lambda nonzero.
The new no-go is precisely for deriving that valuation from the listed
weaker data. It does not challenge any theorem assuming the full global
Jacobian identity, and it supplies no actual Keller source or row-8c
covering.

## First bad bridge and surviving suffix

There is no bad bridge in the candidate's stated scope. The all-N
identities are algebraic; the lambda dichotomy is proved for arbitrary
valuations centered at p; and the family is explicitly marked non-Keller.
The full-J local-to-global producer stated as OPEN in the candidate
remains the correct unresolved bridge. In particular, the no-go does
not show that the full Keller equation permits this simultaneous-pole
configuration; it shows that GI1/GI2 and the listed source data alone
cannot exclude it.
