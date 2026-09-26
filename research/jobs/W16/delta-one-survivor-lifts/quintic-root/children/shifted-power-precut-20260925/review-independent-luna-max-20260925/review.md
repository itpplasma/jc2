# Independent review: quintic-root coupled zero-shift cut

**VERDICT: PASS WITH SCOPE.** The R3 valuation argument for `(2,3)` and the
combined R3/E2/E3 cut are correct. For `(3,2)`, E2 forces the displayed
leading coefficient of `A2`, while R3 forces an incompatible one for each
`delta=0,...,4`. These are necessary local conditions on one coefficient
array; they do not decide the remaining high-order cases or the full system.

## Frozen inputs and scope

I audited
`research/jobs/W16/delta-one-survivor-lifts/quintic-root/children/shifted-power-precut-20260925/result.md`
with result SHA-256
`b8759ce8d6cf2133126a08aa7343019e3b30a45a9b9e3bdf9803cb21e95f3ede`,
verifier SHA-256
`6b290863ed6da0dfe5598b24b650315899caa331b1239e183540118150393580`, and
candidate patch SHA-256
`fa5bc6ec505e22cb507187c163ed5bc5ec4a156752bc9f491867acd67c22d362`.
All three hashes match the child freeze; its 20 frozen input hashes and
worktree-patch digest also match. The frozen base
`b16ccaa51b28fce3bd21aa82c21215c774082b1b` exists and is an ancestor of the
review-time HEAD `490f88f015aad3475733061899fe82cf9deac4d6`.

The scope is the selected `q_chart=1,n=3,beta=s` quintic-root carrier, even
`d>=6`, the two profiles `(h,k)=(2,3),(3,2)`, and the same polynomial
coefficient arrays for one unchanged pair. I use the reviewed R2/A1 input
only for its stated root-order bounds. The E-row-only hostile control remains
a row-local control that fails at `R_D`; it is not a full-array witness and
does not weaken or replace the same-array hypotheses here.

The requested verifier completed with
`PASS: 193 exact raw-convolution/Jacobian cases; mutation rejected`. This is
bounded exact checking; the all-even-`d` conclusions below follow from the
order comparisons, not extrapolation from those sample values.

## Independent reconstruction for `(2,3)`

Here `M=5d`, `N=15d/2`, `C=5d/2+5`, and `D=5d-2>3`, so R3 is an unshifted
row. Solving R1--R3 in the rational function field gives

```text
B3=(3/2)(B0/A0)A3 +(3/4)(B0/A0^2)A1*A2
                         -(1/16)(B0/A0^3)A1^3.
```

For `v=ord(A1)<5d/2`, the cubic summand has order `3v-15d/2=-3delta`,
where `delta=5d/2-v>0`; the mixed summand has order at least `v-5d/2=-delta`,
and the linear summand has order at least `5d/2`. The cubic term is uniquely
lowest with nonzero coefficient. Polynomiality of `B3` therefore forces
`A1=0` or `v>=5d/2`.

For nonzero `A1`, write `v=5d/2+epsilon`. When `epsilon<5d/6`, the first
term in the frozen E1 expression for G1 has order `5+epsilon`, strictly
below the correction term's order `C-4=5d/2+1`; its leading coefficient is
`(w*c0/(p*alpha))*a != 0`. In E2, the `(A1,G1)` order is
`C-1+2epsilon`, below `M-1`, and the RHS `2*kappa*B1` has order `M+epsilon`.
The `(A0,G2)` term has order at least `M-1`. The only remaining possible
cancellation below `M-1` is `(A2,G0)`. Its derivative factor
`F2(n)=w*n-(p-2)*C` vanishes first at `n=5(d-1)`, which is above
`2epsilon<5d/3`. Thus `ord(A2)=2epsilon`; matching coefficients gives
`[A2]_(2epsilon)=(d-2)*a^2/(4*d*alpha)`. The stated E2 factors reduce to
`L2=(d-2)*(5*(d-1)/2-epsilon)` and
`F2(2epsilon)=(d+2)*(2epsilon-5*(d-1))`, confirming this coefficient.

In E3, `(A2,G1)` then has order `3epsilon+4` and coefficient factor
`4epsilon-10(d-1)`, which is nonzero in the range. The other left terms
have respective lower bounds `5d/2+epsilon-1`, `C-1`, and `M-1`; the RHS
`2*kappa*B2` has order at least `5d/2+2epsilon`. Each is strictly higher:
the tightest comparison is
`5d/2+epsilon-1-(3epsilon+4)=5d/2-2epsilon-5>0`, using
`epsilon<5d/6` and `d>=6`. So E3 cannot hold. Since epsilon is an integer,
excluding every `epsilon<5d/6` gives the claimed bound
`ord(A1)>=5d/2+ceil(5d/6)` or `A1=0`.

## Independent reconstruction for `(3,2)`

Here `M=15d/2`, `N=5d`, `C=5d/2+5`, and `D=5d-2>3`. Starting from the
reviewed bound `ord(A1)>=5d-5`, put
`ord(A1)=5d-5+delta`, `0<=delta<=4`. The first E1/G1 summand has order
`delta`, below the correction term of order `C-4`; its leading coefficient
is nonzero. In E2, `(A1,G1)` has order `5d-6+2delta`, below `M-1`, while
the RHS `6*kappa*B0*B1` has order `M-5+delta`, also above that target.
For `(A2,G0)` to cancel at the target requires

```text
ord(A2)=5d/2-10+2delta,
[A2]_(5d/2-10+2delta)=(d-1)*a^2/(3*d*alpha).
```

Indeed the E2 factors are `(d-1)*(5(d+1)-2delta)` and
`F3(n)=w*n-(p-2)*C`; the kernel `n=15d/2-5` lies strictly above the
matching order for every `d>=6`, `delta<=4`, and the factor at the matching
order is nonzero. Hence no lower A2 term can cancel invisibly.

The exact R3 recurrence is

```text
B3=(2/3)(B0/A0)A3 -(2/9)(B0/A0^2)A1*A2
                         +(4/81)(B0/A0^3)A1^3.
```

Using the E2-forced order of A2, the mixed and cubic terms both have order
`-5d/2-15+3delta`, at least three below the linear term's lower bound
`-5d/2`. Polynomiality requires cancellation of their nonzero leading
coefficients, giving
`[A2]_(5d/2-10+2delta)=2*a^2/(9*alpha)`. Equating the E2 and R3 values
forces `d=3`, impossible for even `d>=6`. Therefore none of
`delta=0,...,4` occurs, and the reviewed initial bound yields
`A1=0` or `ord(A1)>=5d`.

## First unresolved gap

No invalid bridge was found. The checker confirms exact coefficient identities
and representative E/J evaluations, not the universal inequalities or any
shifted row. Both results leave `A1=0` and the stated higher orders possible.
The full shifted power rows `R_D,...,R_(D+w)`, all literal H-membership rows,
and both lowest-t endpoints still need to be coupled to the same arrays. No
full-array existence or obstruction, source admission, integrality transfer,
or JC2 conclusion follows.
