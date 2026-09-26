# Independent review: retained m=9 cusp–genus budget

**Verdict: PASS WITH SCOPE.** I found no bad bridge in the frozen result. The same-source plane branch correction, genus/Riemann–Hurwitz identity, inequality, and conditional block estimate are valid as stated. They are necessary constraints for a retained source factor carrying the cusp and the specified same-factor marked block; they do not supply a degree ceiling, establish that grouping, or exclude the m=9 case.

## Freeze and inputs

I loaded the live capsule with `proof_context.py job ROW8C_GEOMETRY/m9-all-source-obstruction/pencil-sections`. The result SHA-256 is `e190ccd0537f36098a254822e44e0171c28782235c3586eec3528a302867b986`, and the add-file patch SHA-256 is `9484f3469cb72e098d3e9345722c39ffeccda95dfcc332fe4698252f97021d28`; both match `freeze.json`. All 12 declared input hashes also match their live bytes. This includes the same-source derivation, its prior independent reviews and repair, the source-boundary RH result, the nonlinear RH continuation, the cusp corrigendum, and its two reviews.

## Source branch and plane defect

On the fixed (M_0) source chart the branch identities are (t=xy), (w=x-t^{-2}), (D=1+t^2w), (x=D/t^2), (y=t^3/D). At the marked cusp take its normalized parameter (sigma), with (t=sigma^2) and (w-w_0=asigma^3+O(sigma^4)), (a\ne0). Direct substitution gives
\[
D=1+w_0\sigma^4+a\sigma^7+O(\sigma^8),\quad
x=\sigma^{-4}+w_0+a\sigma^3+O(\sigma^4),\quad
y=\sigma^6-w_0\sigma^{10}-a\sigma^{13}+O(\sigma^{14}).
\]
For the original source-plane closure ([X:Y:Z]=[x:y:1]), its chart at ([1:0:0]) has (U=Y/X=y/x), (V=Z/X=1/x). Thus
\[
V=\sigma^4-w_0\sigma^8-a\sigma^{11}+O(\sigma^{12}),\qquad
U=\sigma^{10}-2w_0\sigma^{14}-2a\sigma^{17}+O(\sigma^{18}).
\]
The branch is primitive: after the analytic parameter change (tau=V^{1/4}), the nonzero order-17 term drops the gcd from 2 to 1. If (w_0\ne0), order 14 is an intermediate noncharacteristic term and does not change that gcd; if (w_0=0), it is absent. The gcd-drop exponents 10 and 17 give plane-branch δ-invariant \( ((4-2)10+(2-1)17-4+1)/2=17 \). Equivalently, the proximity multiplicities ((4,4,2,2,2,2,2)) contribute (6+6+5=17). This is the defect of the image branch in the original source plane, not the chart cusp defect 1. Additional branches at ([1:0:0]) and their intersections only increase the total plane defect there.

## RH, adjunction, and the complete remainders

For the same irreducible source factor, the normalization map to ℙ¹_z has degree δ_B and geometric genus (g_B). Each of its (r) distinct marked points has index three, hence contributes exactly two to RH. With (R_B^{\rm rest}\ge0) containing every other ramification contribution, in particular all points over (z=\infty),
\[
2r+R_B^{\rm rest}=2g_B-2+2\delta_B.
\]
For a projective plane curve of degree (d_B), plane adjunction uses arithmetic genus ((d_B-1)(d_B-2)/2) and subtracts the sum Δ_B^plane of all local plane δ-invariants to obtain geometric genus. Substitution gives exactly
\[
R_B^{\rm rest}+2\Delta_B^{\rm plane}
=(d_B-1)(d_B-2)+2\delta_B-2r-2.
\]
Thus arithmetic and geometric genus are kept distinct, and no genus-zero assertion is transferred to the retained factor.

Splitting the total defect into Δ_B^infinity at ([1:0:0]) and Δ_B^other at every other finite or infinite source-plane singularity preserves the identity. Since Δ_B^infinity\ge17 and both remaining terms are nonnegative,
\[
(d_B-1)(d_B-2)+2\delta_B
\ge 2r+2+2\Delta_B^{\infty}\ge2r+36.
\]
This sign and constant are correct. The result leaves every other plane singularity in Δ_B^other and every other map ramification term, including the full fiber over infinity, in (R_B^{\rm rest}). Its missing-data statement is therefore accurate.

## Conditional block estimate and scope

Only if the cusp-carrying factor carries an (r)-mark block to which (d_B\ge2r+2) applies, combine that floor with δ_B\ge3 to get
\[
(d_B-1)(d_B-2)+2\delta_B\ge(2r+1)(2r)+6=4r^2+2r+6.
\]
This implies the necessary (2r+36) bound for (r\ge3). For (r=1,2), the lower estimates are respectively 12 and 26, below 38 and 40; they neither rule out nor realize those blocks. The result correctly states that the same-factor grouping and complete ledgers are not established. It claims no m=9 exclusion or JC2 conclusion.

**First bad bridge:** none found within the stated scope.
