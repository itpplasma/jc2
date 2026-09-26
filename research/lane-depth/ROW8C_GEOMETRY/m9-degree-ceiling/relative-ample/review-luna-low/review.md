# Independent proof audit: relative ample continuation

**VERDICT: PASS** (for the stated bookkeeping and route-limitation claim).

## Frozen packet

Reviewed `continuation-174a.md` at base commit `174a539913dec584bfda74d25249a4ac957855c8`.

- Candidate SHA-256: `2cde572d94e0d3b70fccaa78cb0917ef7e10c57151eccd83eb2e060efac8daeb`.
- Freeze manifest SHA-256: `bd4e28585eb6024f7d5b09e4e128f49d7e795fe90865850ed588bbb44d577e3c`.
- All 15 cited input hashes in the manifest match the inspected files; the base commit exists.

## REVIEWED SCOPE

The pullback/intersection accounting on the same resolved projective source, the cited all-root contact restriction and missing-prime separation, and the conclusion that these pinned identities alone supply no independent ample-intersection ceiling. This review does not certify a bound for every invariant derivable from the full Keller source.

## EVIDENCE

Write the complete effective pullback over the cubic as horizontal primes $C_B$ and components $V$ contracted to points of $\bar\Gamma_3$. Numerically, $\bar\Gamma_3\sim3\ell$, so its pullback class is $3A$. For each horizontal prime, the map to the cubic has degree δ_B, and projection formula gives
\[
 A\cdot C_B=\deg(C_B\to\bar\Gamma_3)\,\deg(\ell|_{\bar\Gamma_3})=3\delta_B.
\]
For every contracted component, $A\cdot V=0$, since the pullback of a line has degree zero on a curve mapped to a point. Thus pairing with $A$ gives
\[
3\mu=3\sum_B\epsilon_B\delta_B,
\]
with each retained and missing horizontal prime weighted by its actual generic pullback coefficient ε_B and residue degree δ_B. No vertical term is omitted: it vanishes in this particular pairing.

For ample $H$, the full pairing is
\[
3(A\cdot H)=\sum_B\epsilon_B(H\cdot C_B)+\sum_Vm_V(H\cdot V).
\]
Every term on the right is nonnegative (strictly positive for each curve present), but the identity gives no independent bound for that right side. The Hodge-index direction is
\[
(A\cdot H)^2\ge A^2H^2=\mu H^2,
\]
so it gives a lower bound for $A\cdot H$, not an upper bound for μ. A source-valid upper bound $A\cdot H\le U$ would imply $\mu\le U^2/H^2$; in particular $U^2/H^2<24$ would give the desired strict μ<24. No such $U$ is supplied by the pinned identities. Choosing $H=A$ is not generally permitted because $A$ need not be ample, and would not produce an independent estimate.

The finite-root accounting is consistent with the cited restriction formula. For each $i$, the complete affine zero divisor of φ_i has degree four, including the double root; for each horizontal $B$, summing $S_{i,B,b}=e_bm_i(\alpha)$ over every root and every point above it gives $4\delta_B$, with $\delta_B$ distinct from the local residue indices $e_b$ and generic divisor coefficient $\epsilon_B$. The local divisor sum retains all retained, missing, and exceptional components with their actual coefficients and intersection multiplicities. For a missing $B$, the cited separation applies only to its affine intersections with distinct actual missing primes. It removes those terms, including $M_i$ when distinct, and leaves the exact retained-plus-exceptional identity; it gives no estimate for that remainder. Retained $B$'s and exceptional contacts are not discarded.

The signed source exponent $s_B=\operatorname{ord}_B(xy)$ remains a separate quantity from the positive effective pullback coefficient ε_B. The cited m=7 CAP statement controls only its positive-$s_B$ subsum, with no uniform bound on its capacity and no control of the nonpositive terms. Nothing in the continuation identifies these signed terms with ε_B or inserts them as nonnegative weights into the ample formulas.

## FIRST BAD BRIDGE

None in the stated scoped derivation. The route stops at the absence of an independent bound on $A\cdot H$ (or on the full horizontal-plus-exceptional pairing). Treating that absence in the pinned identities as proof that no source-valid bound exists would be an unsupported strengthening; the continuation correctly makes no such claim.

## REPLACEMENT ARGUMENT

None needed for the scoped conclusion. The useful conditional implication is: a source-valid bound $A\cdot H\le U$ for a specified ample $H$, with $U^2/H^2<24$, would imply μ<24.

## CONDITIONAL SUFFIX THAT SURVIVES

All displayed complete pullback and finite-root identities survive with every ε_B, δ_B, root multiplicity, retained term, exceptional term, and signed $s_B$ kept in its proper role. Under the stated separation hypothesis, only the specified distinct-missing-prime affine contacts vanish. The conclusion is that this ample-intersection route from the pinned data adds no independent ceiling.

## UNNECESSARY DEPENDENCIES

None identified for the displayed identities. The m=7 CAP observation is only needed to delimit the non-transfer claim about signed exponents; it is not used in the pullback or Hodge-index calculation.

## NON-CLAIMS

No μ ceiling, no assertion that a source-valid bound cannot exist, no actual-source unbounded family, no m=9 exclusion, and no unrestricted JC2 conclusion. Abstract contact profiles are not asserted to be realized by an actual source.

## REOPENING CONDITION

Provide a source-verified uniform upper bound for $A\cdot H$ for a specified ample $H$ strong enough that $U^2/H^2<24$, or another source-valid inequality bounding the complete weighted horizontal-plus-exceptional contribution while retaining all actual primes and signed terms in their correct roles.
