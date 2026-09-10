VERDICT: PASS
REVIEWED SCOPE: Classification of rational solutions of n h F'=c for h a nonzero complex polynomial, n a positive integer, c!=0; and the finite denominator locus for the explicitly supplied rational normalization with leading coefficients h^n,h^m. The algebraic-h case is expressly excluded.
FIRST BAD BRIDGE: none.
FROZEN REVIEWED FILE: 034bb36c2b62f8715603cbd1a284db823187e8141607580a8b597edd75f375bd /tmp/jc2-two-line-20260910/terminal-scalar-row.md
The initially assigned fdf0aef7... revision was superseded before review. The controller confirmed 034bb36c... as the author’s final freeze. This PASS binds that final revision, including its denominator-locus paragraph.

EVIDENCE:
1. At a finite pole, differentiating a rational function with leading term a(x-r)^(-q), q>=1, produces leading term -q a(x-r)^(-q-1). Thus a rational derivative cannot have a simple pole. Every root of nonconstant h therefore has multiplicity e_i>=2. The derivative equation also implies F has no other finite poles and has order exactly e_i-1 at each such root.

2. For d=deg h>=2, F'=c/(nh) has an exact nonzero leading term of order x^(-d) at infinity. The polynomial part of F must consequently be constant. Termwise expansion at infinity then gives F-F_infinity a zero of EXACT order d-1, since the antiderivative coefficient divides by 1-d!=0 in characteristic zero.

3. The reduced denominator of F-F_infinity has degree sum(e_i-1)=d-s: subtracting a constant does not cancel any existing pole. Its numerator is a nonzero polynomial, hence its vanishing order at infinity is at most d-s. Combining with d-1 gives s<=1. Nonconstant h has at least one complex root, so s=1. This forces h=eta(x-r)^e, e>=2. Direct integration gives exactly F=F0+c/[n eta(1-e)](x-r)^(1-e). Conversely this expression satisfies the equation. If h is constant, direct integration instead gives a nonconstant affine F.

4. Under the separately stated actual-input normalization assumptions, k=[y^(n-1)]P/(n h^(n-1)) lies in C[x,h^-1]. Expanding the polynomial input after y=(t-k)/h uses only that localization. Formal monic root and Laurent coefficient recursions divide only by fixed nonzero integers and otherwise use polynomial operations on these coefficients. Therefore they add no new finite denominator locus. In the nonconstant case all such possible poles lie at the single root r. This is a restriction on possible pole LOCATIONS, not a proof that resonance parameters are regular there.

REPLACEMENT ARGUMENT: none required.
NON-CLAIMS: No rational normalization exists automatically for arbitrary noncoprime vertical degrees; no regularity of the remaining resonance parameters is proved; no extension to algebraic h on a ramified coefficient curve is made.
REOPENING CONDITION: Extending to algebraic h or eliminating the remaining single-point poles requires a separate argument.
