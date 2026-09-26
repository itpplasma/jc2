# Independent review: coincident branch with no finite crossing

25 September 2026. **VERDICT: PASS WITH SCOPE.** The conditional all-at-infinity classification and its actual-prime ledgers are valid under the frozen same-source hypotheses. The result forces one critical-level cubic if the actual active component is disjoint from the coincident marked image in the affine target. It does not rule out that source profile or construct a Keller pair.

## Freeze and provenance

The author base commit `5c9c0c366e59439176a9131c6fcb939174ffd7f8` exists. The packet result and candidate patch match their declared SHA-256 hashes. I verified every one of the 18 input hashes against its frozen origin: Git inputs via `git show` at the stated commit, and `literature/chau-2004.pdf` against its exact worktree bytes. No mismatch was found. The new review is frozen separately against checkout HEAD `8a44db0c56751685010244fb8eb0c421b243ad39`; its freeze records the author manifest and all transitive input digests.

I read Chau 2004, Theorem 1, printed pp. 203–204, from the pinned local PDF. It gives polynomial parametrizations with degree pair ((md,me)) and common leading invariant (B^d/A^e). In the frozen same-output frame, ((d,e)=(2,3)) and the invariant is (lambda^2), yielding ((deg p,deg q)=(2n,3n)) and the leading-coefficient relation used here. The earlier same-source review is an exact frozen input and already audits that adapter. No transfer from an unrelated curve or target frame is used.

## Conditional classification

Assume the packet's one unchanged Keller pair, finite normalizer, (d=0) common chart, two distinct missing primes (M_0,M_1) over (Gamma=(g=0)), and another actual active image (Gamma_3\ne\Gamma). The same-frame Chau normalization is an actual birational polynomial map ((p,q):\mathbb A^1\to\Gamma_3), with degrees (2n,3n), (n\ge1), and the same (lambda^2). These are source hypotheses, not consequences of coincident target equations alone.

If (Gamma_3\cap\Gamma=\varnothing) in the affine target, (g(p(z),q(z))) has no root in (mathbb A^1). It is not identically zero because the irreducible image (Gamma_3) differs from (Gamma); over (mathbb C), it is therefore a nonzero constant (kappa). The birational parametrization has image degree (max(2n,3n)=3n). Since it is contained in the cubic (g=\kappa), (3n\le3), so (n=1); the irreducible degree-three image consumes the full degree, hence (Gamma_3=V(g-\kappa)).

In coordinates (s=X-\beta), (V=Y-\theta X-\zeta), and (\rho=\alpha+3\beta/2), the projective level cubic is
\[
V^2Z-\lambda^2s(s+\rho Z)^2-\kappa Z^3=0.
\]
Its only point at infinity is ([0:1:0]), and the (Z)-derivative there is (1), so it is smooth there. Its affine singular points must have (V=0) and (s=-\rho) or (s=-\rho/3), with level values (0) and (4\lambda^2\rho^3/27), respectively (coincident when (\rho=0)). The curve is rational by its actual normalization, so the irreducible plane cubic cannot be smooth. Since (\kappa\ne0), (\rho\ne0), and the only possible singular level is
\[
\kappa=4\lambda^2\rho^3/27\ne0.
\]
Thus the forced cubic has a node at (s=-\rho/3,V=0); its sole infinity point is smooth. The displayed parametrization in the packet follows by substituting (s=z^2-4\rho/3) and (V=\lambda z(z^2-\rho)). It is birational (the generic (V) distinguishes (z) from (-z)) and finite, so it is the normalization. The projective closures have just the common infinity point; because their affine parts are disjoint, Bézout puts all nine intersection units there.

## Prime, degree, norm, and infinity ledgers

For each target curve separately, the finite-normalizer DVR formula is
\(\mu=\sum_C\epsilon_C\delta_C\). For (\Gamma), the two distinct missing primes each have ((\epsilon,\delta,a)=(3,1,1)), giving the stated (6+\sum_{C\ne M_0,M_1}\epsilon_C\delta_C). For (\Gamma_3), all actual primes (B), retained and missing, remain in the separate sum \(\mu=\sum_B\epsilon_B\delta_B\); active status ensures at least one missing prime. The prime sets are not paired across images.

The valuation of the field norm is \(\operatorname{ord}_\Gamma N(xy)=\sum_C\delta_Ca_C\), and separately \(\operatorname{ord}_{\Gamma_3}N(xy)=\sum_B\delta_Ba_B\). The residue degree, not \(\epsilon\), weights these signed sums. The two marked terms contribute (+2) over \(\Gamma\); no sign is assigned to the remaining terms and no lower bound follows from (+2). The formulas and marking statuses are consistent with the cited independent norm check.

For every (B\to\Gamma_3), the normalization map to \(\widetilde\Gamma_3\) has degree \(\delta_B\). The target intersection divisor is supported at the unique smooth infinity point with multiplicity nine, so its pullback has total degree (9\delta_B) and local orders (9e_b(q_B)). Thus the stated infinity ledger is correct when \(\mathcal T_B^\infty\) is understood as the complete contribution in the chosen projective resolution, with every boundary and exceptional term retained. The Riemann–Hurwitz identity has degree (2g(\widetilde B)-2+2\delta_B); with no finite \(\Gamma\)-\(\Gamma_3\) crossing, the earlier finite simple-crossing marks are absent. All other finite and infinity ramification terms remain. No hidden bound on the residual valuations, signed norms, or infinity terms is obtained.

The finite divisor identity (10) is also valid: on \(\Gamma_3\), (g\) restricts to the nonzero constant \(\kappa\), so every finite intersection with a component of the total transform of (g\circ\pi) is absent. Its effective finite terms therefore vanish. This does not identify any prime over \(\Gamma\) with a prime over \(\Gamma_3\), and it transfers neither (M_i) marking.

## Verdict, scope, and first remaining obligation

**FIRST BAD BRIDGE:** none within the stated conditional classification or ledgers.

**CONDITIONAL SUFFIX THAT SURVIVES:** if the hypothesized actual active \(\Gamma_3\) has no finite contact with \(\Gamma\), it must be precisely the nonzero critical level above, and all projective target contact is at infinity. This is a source-conditional restriction, stronger than the prior simple-crossing adapter's observation that no crossing had been forced.

**NON-CLAIMS:** the restriction does not show that this actual source profile is impossible; equations (8)–(12) retain, rather than bound, the other actual-prime contributions. It neither excludes (d=0) nor proves JC2. The explicit polynomial normalization is forced conditionally and is not itself a Keller source.

**REOPENING CONDITION:** an actual-source theorem must exclude the critical-level image with the full retained/missing prime decomposition and its signed norm, boundary, and ramification data, or independently force a finite intersection. Until then this packet has no unconditional exclusion to promote.

**Consumer:** the distinct-image/coincident-branch geometry scope only; no shared authority state is changed by this review.
