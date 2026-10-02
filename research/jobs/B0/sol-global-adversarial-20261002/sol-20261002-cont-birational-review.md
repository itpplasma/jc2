# Independent birational scope review

PASS exact invariant-J node restriction and monomial pole-without-saddle control. No general all-positive multiple-node or noncomplete counterexample is supplied.

Frozen author sol-20261002-cont-positive-birational.md SHA256 f8acaae4d256ae9f606596697a276734f364488f967c26292835e029259e1142. Base 1c31b4fefc97e258b4545d3ac71fca91ccdaab61; full tracked HEAD patch empty SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855. Source hypotheses and checker are specified in author artifact; the review uses independent exact exponent algebra, not its executable.

At a positive nondegenerate node, the linear term has no zero eigenvalue on any positive-degree homogeneous polynomial. Thus a nonconstant analytic invariant is impossible by its lowest Taylor term. If a reduced rational invariant F=A/B has either A or B nonzero at that node, F or its reciprocal is analytic there, contradicting this fact. Consequently every positive node belongs to the simultaneous numerator/denominator zero set of a nonconstant rational invariant.

For E(U)=rU,E(V)=sV, differentiating the pulled-back two-form gives E(J)=(r+s-div E)J. Constant divergence r+s therefore makes the rational Jacobian invariant. The preceding node restriction applies to this exact Jacobian and does not assert that either divisor alone creates saddles.

Independently check the explicit chart U=x^7/y^4,V=x^9/y^5: determinant 7*(-5)-(-4)*9=1; inverse exponent matrix gives x=V^4/U^5,y=V^7/U^9. The diagonal field E=(2x,3y) gives E(U)=(14-12)U=2U and E(V)=(18-15)V=3V. The Jacobian is det(M)*UV/(xy)=x^15/y^10, invariant because 30-30=0. E extends on the entire plane with exactly one zero and the required spectrum (2,3), divergence5 and rational first integral x^3/y^2. Its flow is entire. Hence the auxiliary pole-implies-saddle assertion is false even while ALL source hypotheses survive; this is not a counterexample to uniqueness or completeness.

The two rational chart divisors through the node are real source markings of this birational expression, not deleted source points in the polynomial field. The remaining unproved task is a nonmonomial birational chart producing multiple same-positive-spectrum nodes or noncompleteness while preserving constant divergence and the complete affine zero set. This review does not turn absence of such a construction into a theorem.
