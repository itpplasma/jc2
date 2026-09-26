# Full source-degree and contact ledger on the split-chart carriers

**Disposition: exact cross-ledger identities; no uniform bound is derivable from the pinned inputs.** The generic-fiber Bézout identity can be substituted into the complete m=9 contact ledger and the complete m=7 normalizer/contact ledger. It produces an exact source-valid residual equality in each carrier. The residuals retain all actual primes, infinity terms, exceptional corrections, and signed source valuations. The inputs supply no independent upper bound or cancellation for those residuals. This is not a source-realized family with unbounded degree or a carrier exclusion.

## Scope and inputs

Fix one hypothetical polynomial Keller pair F=(P,Q) from the source affine plane A²_(x,y) to the target affine plane A²_(P,Q), with J(P,Q)=1. Its generic degree is μ=[C(x,y):C(P,Q)]. Let d_P=deg P and d_Q=deg Q, and let ι∞ be the full projective intersection multiplicity on the source line at infinity of the degree-homogenized equations P−a=Q−b=0 for generic (a,b). The reviewed same-source Bézout identity is
\[
\mu+\iota_\infty=d_Pd_Q,
\qquad \iota_\infty\ge1\text{ if }F\text{ is nonlinear}.
\tag{1}
\]
All terms over source infinity remain in \(\iota_\infty\). This is distinct from target-infinity points in residue-map and elliptic-end ledgers.

For every actual prime (Z\mid\Gamma_3), retain its normal index \(\rho_Z\), residue degree \(f_Z\), marking, and signed source coefficient (a_Z=\operatorname{ord}_Z(xy)\). The all-prime rank identity and reviewed m=7 full-Jacobian inequality are
\[
\mu=\sum_Z\rho_Zf_Z,
\qquad
\mu-\sum_Za_Zf_Z=\sum_Z(\rho_Z-a_Z)f_Z\ge0.
\tag{2}
\]
Every (a_Z), including zero and negative values, stays signed in (2). The m=7 CAP is a separate positive-sector statement: (C(P)\ge4+2n\sum_{B\to\Gamma_3,\ a_B>0}a_B\delta_B). It does not bound (C(P)) from the pinned chart or control the (a_B\le0) terms.

The carrier-specific contact identities used below are the reviewed actual-source identities. They apply only to the registered distinct-image split-chart carriers and the same unchanged source and completion. In particular, no two-distinct-missing-prime marked-crossing antecedent is imported.

## m=9: exact source-infinity/contact equality

For each actual (B\mid\Gamma_3), retained or missing, the complete finite-root contact row for either (i\in\{0,1\}) is
\[
4\delta_B=3I_{i,B}+T^{\rm ret}_{i,B}+T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B}.
\tag{3}
\]
Here (I_{i,B}) is the full (M_i) contact; each (T) includes all actual components in its class with actual coefficients and intersection multiplicities. Define the complete weighted contact sum
\[
\mathcal C_i:=\sum_{B\mid\Gamma_3}\epsilon_B\bigl(3I_{i,B}+T^{\rm ret}_{i,B}+T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B}\bigr).
\]
The complete DVR rank formula (mu=\sum_B\epsilon_B\delta_B), (1), and (3) give
\[
\boxed{\mathcal C_i=4\mu=4d_Pd_Q-4\iota_\infty.}
\tag{4}
\]
For nonlinear (F), this yields only the source-degree-dependent estimate (mathcal C_i\le4d_Pd_Q-4). For an actual missing (B), separation makes (I_{i,B}=T^{\rm miss}_{i,B}=0), so its row remains the full equality (4\delta_B=T^{\rm ret}_{i,B}+T^{\rm exc}_{i,B}). Retained-prime contacts and every exceptional term stay in (4).

Equation (4) is a cancellation identity, but both sides encode the same (mu). It does not bound (d_Pd_Q-\iota_\infty) or (mathcal C_i) numerically. Neither target-infinity ramification nor conductor/bad-locus corrections can be substituted for (iota_\infty): their supports and ledgers differ. No relation in the reviewed inputs converts the signed (a_B) data into an upper bound for (4); in m=9 the (a_B)'s remain separate, signed valuation entries, not contact weights.

## m=7: complete contact residual with signed normal balance

Let (mathcal M_3) be all actual missing primes over (Gamma_3), and let (mathcal R_3) be all actual retained primes over it. For (B\in\mathcal M_3), write \(\delta_B=f_B\), let (d_i=\deg(g_i\circ\nu_3)) on the target normalization, and retain the complete row
\[
\delta_Bd_i=3I_{iB}+T_{iB},
\tag{5}
\]
where (T_{iB}) contains every retained-source, other-missing, and exceptional contact. Summing (5) and inserting the complete normalizer rank decomposition gives the reviewed all-component identity
\[
\begin{aligned}
&\sum_{B\in\mathcal M_3}(3I_{iB}+T_{iB})
+d_i\sum_{Z\in\mathcal R_3}\rho_Zf_Z
+d_i\sum_{B\in\mathcal M_3}(\rho_B-1)\delta_B\\
&\hspace{28mm}=d_i\mu
=d_i(d_Pd_Q-\iota_\infty).
\end{aligned}
\tag{6}
\]
The second and third terms restore the retained contribution and missing-prime ramification excess needed to recover the same full \(\mu\). Exceptional divisors remain inside each (T_{iB}); they are not extra terms in the finite-map rank sum.

At the same actual primes, the signed full-Jacobian ledger remains
\[
\mu=\sum_Z\rho_Zf_Z,
\qquad
\sum_Z(\rho_Z-a_Z)f_Z\ge0.
\tag{7}
\]
The CAP controls only the stated (a_B>0) missing-prime subtotal and contains the source-dependent (C(P)). It supplies neither a bound for the complete (T_{iB}) in (6) nor an upper bound on (d_Pd_Q-\iota_\infty). The (a_B\le0) sector remains in (7) with its original sign; replacing it by zero, an absolute value, or an effective contact weight would change the ledger. The full source-infinity term in (6) is not identified with any (a_B), Wronskian correction, (T_{iB}), target-infinity pole, or resolution discrepancy.

## First missing bridge and next test

The exact cross-ledger substitution proves no independent upper estimate: it rewrites the generic degree as the complete contact capacity (m=9) or as the complete marked-plus-retained-plus-ramification residual (m=7). The first missing bridge is a same-source inequality that bounds either (i) (d_Pd_Q-\iota_\infty) independently of those contact sums, or (ii) the complete right side of (4) or (6) by a fixed numerical constant. For m=7 it must also control the full signed sum in (7), including nonpositive (a_Z), rather than only the positive CAP sector. The pinned evidence gives no such inequality. Degree variation by itself would not prove an unbounded family of Keller maps.

**Next test:** on one same-source compactification, compute the complete generic-fiber intersection at source infinity and the complete component-resolved contact divisor over \(\Gamma_3\), with every retained, missing, affine, exceptional, and infinity contribution. Test whether a divisor relation on that same source links the source-line-at-infinity intersection to the weighted contact and signed (a_Z) ledgers. For m=7 include the first nonzero transverse Wronskian coefficient with its full resolution divisor; for m=9 allow both (B_0=B_1) and (B_0\ne B_1), retaining all four root fibers and all target-infinity terms. Do not reuse the excluded two-missing-prime marked-incidence antecedent.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE`, scoped to the current m=7/m=9 distinct-image split-chart carriers. **Nonclaims:** no uniform (mu) ceiling, actual source construction, unbounded Keller family, profile admission or exclusion, parent closure, or JC2 conclusion.

## Reviewed input provenance

The cross-ledger statements above use these reviewed artifacts (SHA-256 shown so the source scope is reproducible):

- m=9 source-degree/infinity identity and independent review: `source-capacity/continuation-20260925.md` (`e3d9fc49ecea68669c06f6a3a19e000ebc0ef3c381cb3a050ffc94f7538489fe`) and `source-capacity/review-luna-independent-20260925/review.md` (`3af536cde1598ba4b8653173d468bbba9df0046401925e1c089c04397ec6eccc`).
- m=9 complete all-prime contact identity and retained/missing/exceptional split: `sheet-budget/result.md` (`716060d2300b1ec2e8556ee5c3a6facd7949fd8a8d67b6ec6df02a9e64bd093c`) and the package source-capacity audit `source-capacity/result.md` (`7f5abb82833145cdd05c662726f5191bd4f57ac94bad90f926e31ae4525f8ee1`).
- m=7 all-prime rank, signed Wronskian balance, complete missing-prime residual, and positive-sign CAP: `m7-global-incidence/two-output-coupling/result.md` (`c6c97355e6134f4c81ea9741f269e92df8acc9af6d008184f15e1ba67dde0bef`) with its independent continuation review (`f386219903cf448fb99f0f6448cac6a39543350617c3e915fc848313fc09017b`), and `queue/normalizer-divisors/m7-source-bound/result.md` (`e1584a71b116edeabd78c442ea251848586264b6ec9a25d0de954122ecd67eaa`).
- Remaining-profile boundary and separation scope: `m9-degree-ceiling/result.md` (`cf1ea67b79a7bb01cd689f1c8db0412ffd0b12901a3658ba7441fa3b252a2cde`).
