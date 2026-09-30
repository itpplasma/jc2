# Independent review: ramification-gap localization

Candidate: `research/jobs/W16_GLOBAL/ramified/well-founded-source-reduction/ramification-gap-localization-20260927/result.md`, frozen at commit `b748b5ac9a1cd6c8aa0c63a83ed0c86612415792`, blob `57df28ce7636e6e06c9561596a5760a66dd1a704`. Full hashes and inputs are in [freeze.json](freeze.json).

**VERDICT: PASS**, at the conditional scopes below. This review does not certify the pending source-pole reduction or promote any W16 or JC2 statement.

**REVIEWED SCOPE:** The exact gcd-drop identity and both support bands; the phase-preserving (2:3) exclusion; the common-factor countercontrol for every positive integer (d); and its open affine-plane realization and section-ring calculation.

**FIRST BAD BRIDGE:** None in these scopes. In the affine-open argument, the height-one valuation center must be read as the generic point of its closed divisor (D); the calculation below verifies that (D) is a boundary component to which BGV Corollary 11.4 applies.

## Gcd budget and localization

For a terminal record (q=da, r=db, n=N_0+m), with (N_0=(a-1)r), the first exponent (-r) contributes

\[
(q-d)(-r)=-dN_0.
\]

For later support exponents (s_j<n), let (h_0=d), (h_j=\gcd(h_{j-1},s_j)), and (g=h_t). Since \(\sum_j(h_{j-1}-h_j)=d-g\),

\[
\Sigma=gn-dN_0+\sum_j(h_{j-1}-h_j)s_j
       =dm-C,\qquad
C=\sum_j(h_{j-1}-h_j)(n-s_j)\ge0.
\]

Thus \(\Sigma>0\) gives the exact integer bound \(C\le dm-1\). This is valid for arbitrary finite support, including zero-drop exponents. If there is no later gcd drop, (C=0) and the off-phase conclusions are vacuous.

The sign premise is correctly conditional on the admitted chart and its key-form adapter. With \(\delta=-\nu\), \(\delta(x)>0\), and the last key form (G) factoring over the distinct conjugates of the Puiseux prefix, the matching factor has order (n). At a drop (h_{j-1}\to h_j), (h_{j-1}-h_j) root lifts first separate there, with each terminal conjugate counted (g) times. Hence

\[
\nu(G)=n+\frac1g\sum_j(h_{j-1}-h_j)s_j=\Sigma/g.
\]

Mondal’s key-form factorization and sign theorem apply to this divisorial valuation centered at infinity: \(\delta(x)>0\), and \(\nu(x)<0\). If \(\Sigma\le0\), then \(\delta(G)\ge0\), so Theorem 1.4(1) gives \(\nu(F)\le0\) for every nonconstant source polynomial (F). Every (F\in I=S\cap\mathcal O_\nu\) then has value zero; its residue map into a field contained in \(\mathbb C(z)\) is injective. Its image has transcendence degree at most one, which rules out an algebraically independent constant-Jacobian pair. Therefore an actual Keller pair in such an admitted chart forces \(\Sigma>0\). The chart-admission and source-pole adapter that supply this chart remain author-pending inputs.

Let (s) be the first exponent not divisible by (d), and (h=\gcd(d,s)\le d/2). Its one budget term gives

\[
(d-h)(n-s)\le C\le dm-1<dm,
\]

so (n-s<2m), and integrality yields \(N_0-m+1\le s\le N_0+m-1\). All later off-phase exponents are larger and still below (n), so they lie in the same band. If (d\ge2m-1), the band is empty of off-phase integers when (m=1), since it contains only (N_0\), divisible by (d). Thus an off-phase exponent forces (m\ge2). If (s\le N_0), put (k=N_0-s\in[1,m-1]). Then (h=\gcd(d,k)\le k), and the budget gives

\[
(d-h)(m+k)<dm\quad\Longrightarrow\quad d<m+k\le2m-1,
\]

a contradiction. Therefore (s=N_0+t) with (1\le t\le m-1), the first drop leaves gcd at most (m-1), and the total number of proper drops is at most (1+\lfloor\log_2(m-1)\rfloor). The threshold is necessary: for (q=4,r=6,e=4), (d=2,m=2,N_0=6,n=8), support ({-6,5}) has \(\Sigma=1\) and an early off-phase exponent (N_0-1); it is only an arithmetic control.

## Phase-preserving (2:3) strip

Under (q=2d,r=3d,e=d+m,1\le m\le d), if every exponent is divisible by (d), the allowed phases are (-3d,-2d,-d,0,d,2d,3d). The source shear removes (-2d) and (0). For a hypothetical pair (P,Q\in I) with (J(P,Q)=\kappa\ne0), the polynomially exact form

\[
x\,dy-\kappa^{-1}P\,dQ=dT
\]

has zero (u^{-1}du) residue after pullback: (P\,dQ) is regular and the derivative of a Laurent polynomial has zero residue. Since the (u^{2d}) term is the only term of (x\,dy) with a residue, its coefficient vanishes. This gives the full chart (10), not a truncated jet.

For its displayed (H=y^2-C(x)), the pullback has leading term (2Azu^m); all possible constant terms left after subtracting (C(x)) start at order (2d>m). Thus \(\nu(H)=m\). Every source polynomial has a unique finite expansion in (x^iy^jH^k), (j\in\{0,1\}), with value \(-2di-3dj+mk\). At fixed (k) no distinct (i,j) tie; across different (k), leading coefficients have distinct powers of the transcendental (z), so no leading cancellation occurs. A regular nonconstant polynomial therefore lies in (HS) up to an additive constant: (I\subset\mathbb C+HS). Writing (P=p_0+HU, Q=q_0+HV) makes (J(P,Q)) divisible by the nonconstant (H), contradicting a nonzero constant. This excludes exactly the stated all-divisible (2:3) strip. It does not exclude the later off-phase band.

The residue argument is for one actual pair (P,Q\in I); it is not inferred from a chart alone. Its transfer to an actual terminal remains conditional on the source adapter.

## Common-factor countercontrol

For every (d\ge1), the stated chart has (m=2), support (-3d,3d+1,3d+2), \(g=1\), and \(\Sigma=d+1>0\). Direct expansion gives

\[
H=2u+2u^2z+u^{6d+2}(1+uz)^2,
\]

and, for (c=2^{2d}), (K=xH^{2d}-c=2dc\,uz+O(u^2)). Hence \(\nu(H)=\nu(K)=1\), and all four source polynomials in (16) lie in (I). With (E=2x\partial_x+3y\partial_y),

\[
J(xA^{2d},yA^{3d})=A^{5d-1}(A+dE(A)).
\]

Applying this to (A=H) and (A=K) gives exactly the two complete source Jacobians in (17). Modulo (H), (K=-c) and (J_1=(-c)^{5d}). The displayed certificate (19) is also exact: with (N=5d), (A=12d^2+2d+1), (Z=xH^{2d}/c), one has

\[
J_1/(-c)^N=(1-Z)^{N-1}(1-AZ)=F(Z).
\]

The stated quadratic (B(Z)) is the inverse of (F(Z)) modulo (Z^3), so (T=(BF-1)/Z^3\in\mathbb C[Z]), and (Z^3=x^3H^{6d}/c^3) yields (19). Thus ((J_0,J_1)=S), ruling out a single nonunit polynomial dividing Jacobians of every pair in (I), for every (d).

This says nothing about producing one pair in (I) with constant Jacobian. The ideal generated by Jacobians of several pairs is not one Jacobian.

## Affine-plane-open realization and localization

The algebraic construction checks out, with BGV applied at its exact scope. Let (A_0) be the finite-type subalgebra in (20). Its generators lie in (I\subset S\cap\mathbb C[u,z]). The localizations are exact:

\[
(A_0)_H=S_H\quad(x=(K+c)/H^{2d},\ y=(yH^{3d})/H^{3d}),
\]

\[
(A_0)_K=S_K\quad(x=(xK^{2d})/K^{2d},\ y=(yK^{3d})/K^{3d}),
\]

and ((H,K)S=S) because (xH^{2d}-K=c\in\mathbb C^*\). Therefore \(\operatorname{Spec}S\) is the open (D(H)\cup D(K)) in \(\operatorname{Spec}A_0\). In particular the entire source plane is included: its (x=0) line lies in (D(K)), where (K=-c).

Since \(\operatorname{Frac}(A_0)=L\), its normalization (B_0) in (L) is finite (finite-type (mathbb C)-algebras are Nagata). Integrality and normality put (B_0\subset S\cap\mathbb C[u,z]); normalization commutes with localization, so \((B_0)_H=S_H\) and \((B_0)_K=S_K\). Thus (Y_0=\operatorname{Spec}B_0) is a connected affine normal surface and \(X=\operatorname{Spec}S\) is an open subvariety.

For the boundary step, write \(\mathfrak p=\{b\in B_0:\nu(b)>0\}\). The residue image of (A_0) is exactly \(\mathbb C[z]\): (H,K) have zero residue; (yH^{3d},xK^{2d},yK^{3d}) have constant, (z^{2d}), and (z^{3d}) residues; (xH^{2d-1}K) has a nonzero scalar multiple of (z). Since (B_0) is integral over (A_0) and its residue image lies in \(\mathbb C(z)\), normality of \(\mathbb C[z]\) gives (B_0/\mathfrak p=\mathbb C[z]\). Hence \(\mathfrak p\) has height one and residue field \(\mathbb C(z)\). Also (H,K\in\mathfrak p), both of value one. The open complement is (V(H,K)\); a height-one prime containing this ideal is minimal over it, so the closure (D=V(\mathfrak p)\) is an irreducible component of (Y_0\setminus X). The valuation is the normalized divisorial valuation at (D): it has value group \(\mathbb Z\) because \(\nu(H)=1\), and its DVR center is \(\mathcal O_{Y_0,\eta_D}\).

BGV Corollary 11.4 applies over \(\mathbb C\): (Y_0) is a connected affine normal surface with a nonsurjective open embedding (\mathbb A^2_\mathbb C=X\). It gives (D\cong\mathbb A^1_\mathbb C) and says (V=X\cup D) is an open affine subvariety. The embedding is nonsurjective since (x\notin B_0\) (\(\nu(x)=-2d\), while (B_0\subset\mathcal O_\nu\)). Other components of (Y_0\setminus X) need not be absent: BGV selects this one component and removes the others from (V).

For a normal noetherian domain, regular functions on an open set are the intersection of its height-one local rings. Those points in (V) are precisely the height-one points of (X), whose intersection is (S), and the generic point of (D), whose local ring is \(\mathcal O_\nu\). Therefore

\[
\Gamma(V,\mathcal O_V)=S\cap\mathcal O_\nu=I.
\]

The chart map factors through (V): for (u\ne0), (H,K) cannot both vanish because (K=xH^{2d}-c); the generic point (u=0) maps to (D), so the whole (u=0) line maps into (D). No source field is identified with the Kummer cover. The area-form order in (23) is not a target ramification index absent a Keller pair and its finite target normalization.

## Status and limits

The integer budget, both bands, the threshold example, the strip exclusion, the common-factor countercontrol, and the affine-plane-open realization pass at their stated hypotheses. For actual W16 coverage, the pending author adapter must still prove that every relevant source terminal supplies this primitive chart, support convention (s<n), (m\ge1), and (P,Q\in I) in the same source. The remaining phase-breaking band and regular-coordinate terminal remain open; no source-automorphism measure, bound on delay/output degree, target normalization over \(\mathbb C[P,Q]\), or JC2 solution follows.

**CONDITIONAL SUFFIX THAT SURVIVES:** Given the pending source chart and exact-J premises, \(\Sigma>0\) removes the stated budget, the all-divisible (2:3) strip is impossible, and the high-gcd residual must have a nonempty late off-phase band. The explicit countercontrol rules out only the intersection-only universal common-factor replacement.

**UNNECESSARY DEPENDENCIES:** None in the mathematical argument. `verify_gap.py` and `checks.json` are finite corroboration only; they were inspected but not run.

**NON-CLAIMS:** No pair in the countercontrol has constant nonzero Jacobian; no actual Keller source is constructed; the normalization (B_0) is not a target normalization of \(\mathbb C[P,Q]\); no theorem status is promoted.

**REOPENING CONDITION:** Independently review the source-pole adapter for full actual-source coverage and its primitive chart map. Reopen the common-factor route only with additional complete-pair source constraints; the exhibited Jacobian ideal already excludes an intersection-only common divisor.

## Imported statements checked

- Mondal, *Algebraicity of normal analytic compactifications of \(\mathbb C^2\) with one irreducible curve at infinity*, ANT 10 (2016), [primary PDF](https://msp.org/ant/2016/10-8/ant-v10-n8-p02-p.pdf), Theorem 3.17(4), Definition 3.20, Proposition 3.21, printed pp. 1651–1652. The factorization and degree/value transfer were checked; the published proof was not reconstructed.
- Mondal, *How to Determine the Sign of a Valuation on \(\mathbb C[x,y]\)*, Michigan Math. J. 66 (2017), [primary PDF](https://pinakimondal.org/papers/mmj.pdf), Theorem 1.4(1), printed p. 229. Its divisorial-semidegree hypothesis and sign equivalence match \(\delta=-\nu\); the published proof was not reconstructed.
- Borisov–Gabber–Vasiu, arXiv:2609.05746v1, [local PDF frozen in freeze.json](../../../../../../literature/borisov-gabber-vasiu-2026-endomorphisms.pdf), Corollary 11.4, printed p. 55. Its statement has no characteristic restriction and applies over \(\mathbb C\).
- Stacks Project, [Tag 035S](https://stacks.math.columbia.edu/tag/035S): normalization of a Nagata scheme is finite.

The BGV PDF was available in the review filesystem but is ignored and absent from pinned HEAD; its exact SHA256 is recorded in `freeze.json`. The candidate’s checks reported five finite exact check groups and zero independent reviews. No check or test was run for this review.
