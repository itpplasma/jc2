# Fresh independent review: G16 coincident nodal images

VERDICT: PASS WITH SCOPE.

## Frozen inputs and provenance

- Base commit: `061ec7d2c27abf19288bc585be142a29ab13d451`.
- Candidate: `result.md`, SHA-256 `d2289e91e9262dca5a70a2ced4f29ac3a0a19c8f553ff2f1211a785e88b8b12d`.
- Candidate patch SHA-256: `f9db12a5d2749c1bd58167157b6b6cfaddb3b3c1520f9ad268757e8aae8bfda2`.
- Freeze and manifest hashes match the packet. All 25 listed source entries match when read at the frozen base (or at their recorded external path).
- The worktree `docs/literature-statements.yaml` now hashes to `ce8c3b4e6651e3f828ab602882f1838614c4d9da14615438e8e6b91871a9bb7a`; the frozen-base blob is `c2f37059002cc9374f328c8a2dda4e1b94e504bc18fe9276089684ff7ed2782b`, exactly the manifest value. I used the frozen statement and checked the cited primary PDFs directly. This live documentation edit is not a proof premise.
- For the R25 support bound I also checked the already reviewed source-index identity at the frozen base: proof SHA-256 `14e7c4bd0d3a7f244e71eb03786586ff81fe31119c5c58e9ad540e8ca67eaa52`, review SHA-256 `0418272bd6c603598b177519b265059812ad60e49dba023f7a03cd5d669216a1`. The G16 manifest does not list this alternate support-bound input; record it alongside the R25 source if the packet is refreshed.

## Reviewed scope

The result is valid for one actual plane Keller source and its complete reduced nonproper divisor, under the reviewed S14 split-face source contract in the original common output frame. It requires the same-coordinate gate that every active image component has (n_P≥2), or the stated literal projection menu `(2,3),(3,2)`. It assumes the two produced primes have the same image component and that this component is nodal. It proves a local four-orbit equation, the common-image criterion, and the stated degree consequences. It does not prove that the split source is realized, that the coefficient equalities occur, or that the cusp stratum is excluded.

FIRST BAD BRIDGE: none under that contract.

## Source primes, residue degree, and labelled leading terms

The S14 application gives the marked prime (M) at (p_0=(t=0,s=0)) with restrictions ((P,Q)|_M=(w^2,-w^3-w)). The two restriction degrees are (2,3), so its residue degree divides both and is (f_M=1). Its source-form order is two, giving normal index (e_M=3).

At (p_1=(t=0,s=1)), the root budget is (2=\sum_Z a_Z f_Z n_P(W_Z)). The complete active-support gate in the same (P) frame makes every summand at least two. Thus exactly one prime occurs there and (a_Z=f_Z=1, n_P(W_Z)=2). The first-blowup regularity argument in the reviewed S14 application makes (Q|_N) a cubic; its leading coefficient is nonzero. The source-form order gives (e_N=3), and its restriction degrees ((2,3)) independently force residue degree one. Vertical active components are excluded by the gate; the root budget and positive summands leave no omitted prime at (p_1).

The two primes are distinct by the reviewed RM application: distinct leading roots on the same boundary component give disjoint sets of actual missing primes. This disjointness is a theorem input, not a consequence merely of the labels (p_0≠ p_1).

The two restrictions use the same original (P,Q). Directly from the labelled leading terms,

\[
 t^{-2}[s(s-1)]^2\big|_{s=tw,\,t=0}=w^2,
 \qquad t^{-3}\lambda[s(s-1)]^3\big|_{s=tw,\,t=0}=-\lambda w^3,
\]

whereas (s=1+tw) gives (w^2) and (+\lambda w^3). Lower pole layers only alter lower powers in these restrictions. Completing the square in each source parameter preserves these leading coefficients and yields the displayed (L_0=-\lambda,L_1=\lambda). There is no separate target-frame change between the two primes.

For (X_i=v^2+B_i, Y_i=L_i v^3+C_i v^2+D_i v+E_i), elimination gives the reduced monic equation

\[
g_i=(Y-C_i(X-B_i)-E_i)^2-\lambda^2(X-B_i)(X-B_i+\delta_i)^2,
\qquad \delta_i=D_i/L_i.
\]

Since the equations are monic in (Y), equality of the image curves is equivalent to equality of the equations. Comparing their (Y)-coefficients and the simple/double roots of the remaining cubic factor gives exactly (B_0=B_1, C_0=C_1, F_0=F_1, \delta_0=\delta_1), where (F_i=E_i-C_iB_i). This is equivalent to equality of (B,C,E) and (D_1=-D_0). The two parameterizations then identify by (v_1=-v_0). The common curve is nodal precisely for (\delta≠0); (\delta=0) is the cusp case left outside the four-orbit claim. No step says the full Jacobian identity forces coincidence.

## Four local orbits in one fibre

For each of (M,N), (f=1) makes the finite map of smooth normalizations to (W^ν) an isomorphism. The node has two distinct points on (W^ν); hence each prime has two distinct points over the node. Theorem A gives unibranchness at finite source points and pairwise disjoint missing primes, so these are four distinct points of (Y) over (p).

Take one target ball at (p), one local basepoint, and one connector to the common sheet fibre. The reviewed C/126 rule partitions that local action into orbits indexed by points of \(π^{-1}(p)\); distinct points give disjoint subsets of this same fibre. At each of the four points the selected missing germ lies over one smooth branch of (W). C/126 makes every other branch meridian pointwise trivial on that orbit. After filling those other branches, the remaining one-branch complement has cyclic group, and its action on the local orbit is transitive. Thus its meridian is one cycle. With local (e=3,f=1), the C/126 count (|O_q|=ef+r_q) forces (r_q=0), so each orbit has size three.

Consequently, for the two positive branch meridians,

\[
\rho(\alpha)|_{\Omega_4}=c_{M,+}c_{N,+},\qquad
\rho(\beta)|_{\Omega_4}=c_{M,-}c_{N,-},
\]

with four pairwise disjoint cycle supports and (mu=12+|Ω_{\rm rest}|≥12). Here \(Ω_{\rm rest}\) retains all remaining local orbits, including retained labels, other primes over (W), and sheets associated with every other target component. This is a local common-fibre statement; it does not compare independently transported global clusters or identify Q54 words.

## Chau, Jelonek, and the degree arithmetic

The common image has proper normalization degrees ((2,3)) in the fixed output pair. Chau Theorem 1 applies after one generic linear change of source coordinates making both (y)-degrees equal their total degrees. This preserves the total degrees, Keller condition up to a nonzero scalar, and the target frame. Chau supplies a parametrization of each nonproper component with degrees ((md,me)). Its parametrization of (W) lifts through (W^ν\simeqA1); composition with the proper ((2,3)) normalization multiplies both coordinate degrees by the same positive integer. Hence (d:e=2:3), and ((deg P,deg Q)=(2K,3K)) for an integer (K≥1). The two leading coefficients (1,\pm\lambda) give the same invariant (β^2/α^3=\lambda^2); this is compatible with Chau and is not a contradiction. The argument uses Theorem 1, not the coefficient formulas in Chau's corollaries.

Jelonek Theorem 15 applies to the dominant polynomial map (F:C^2→C^2). Because (F) is Keller, its generic fibre is reduced and the theorem's generic fibre degree is the same (mu) as the finite normalizer. The nonproper set (S) is nonempty and contains the reduced cubic (W), so (deg S≥3), with degree taken for the whole reduced hypersurface. Therefore

\[
3\le\deg S\le\frac{6K^2-\mu}{2K},\qquad \mu\ge12.
\]

For (K=1) the upper bound is negative, impossible. For (K=2), (3\ledeg S\le(24-μ)/4\le3), so (deg S=3) and (mu=12). As (W) is already an irreducible cubic component of the reduced (S), this forces (S=W); it leaves no degree for another nonproper component.

For the (K=2) consumer, the same-image equation with (\delta≠0) is affinely equivalent to (Y^2-X(X-1)^2=0). The two primes of index three make (W) a branch component of the actual finite normalization. The actual-source interface gives \(branch-locus(π)\subset S\), so (S=W) would make (W) the whole branch locus. The exact R25 note-14 producer, hostile-rechecked in note 15 and accepted as a producer by the 20 September scoped review, rules this out: the affine complement has group \(\mathbb Z\); the connected degree-\(μ\) complement cover is transitive, so a meridian would be a \(μ\)-cycle.

The support bound here must count the **complete** source boundary, not just (M,N). The independently reviewed source-index identity supplies a direct actual-source bound: 
\[
\mu-1=\sum_i e_i+\sum_y\Delta_y,\qquad \Delta_y=\sum_z r_z\ge0,
\]
where (e_i) is the generic missing-sheet degree above the (i\)-th complete nonproper component. At a generic point (e_i=\sum_{Z→ D_i}e_Zf_Z). Hence the support of the (W)-meridian is at most its complete missing-sheet degree, which is at most \(\sum_i e_i\leμ-1\). This includes all additional active components, all primes over (W), residue-degree multiplicities, and unramified missing cycles. It contradicts support \(μ\). The source-index theorem's actual-source, C/126/C/287, and A1-normalized-component hypotheses hold here; the A1 condition follows from the finite images of the actual A1-normalized missing primes. This verifies the exact support input without relying on the broader unreviewed boundary-budget manuscript.

The prior R25 review's `REPAIR` verdict concerns its later C0 consumer's unspecified global infinity relation. It separately accepts the note-14 sole-branch-locus producer. This G16 composition uses that producer only after T15 has forced (S=W); it does not consume or repair the broader C0 argument.

## Literature filter, surviving scope, and non-claims

Primary-source extraction confirms Chau Theorem 1, Jelonek Theorem 15, Moh's maximum-degree (100) exclusion, and GGHV Theorem 2.1. Along the (2:3) ray Moh gives (K≥34). GGHV says a counterexample below maximum degree (125) must have degree pair ((72,108)) or its swap; along this ray, the sole exception is (K=36), and maximum degree at least (125) requires (K≥42). Thus the literature filter leaves only (K=36) or (K≥42) for a hypothetical source in this ratio class.

CONDITIONAL SUFFIX: the local four-orbit identity and Chau/Jelonek degree deductions hold throughout the stated nodal coincidence contract. The (K=1,2) R25 exclusion has the exact sole-nodal-cubic scope above; it is not the general R25 C0 consumer.

NON-CLAIMS: no proof that the four coefficient equalities are forced or impossible; no exclusion of the common cusp stratum; no Q54 fibre/cap identification; no Keller realization of the split carrier; no unrestricted JC2 conclusion.

REOPEN if the output frame changes separately between primes, the (n_P≥2) gate is dropped for (N), the full source prime set is truncated in the support bound, either residue degree is not one, the node is replaced by a cusp, or a global/Q54 marking is claimed.
