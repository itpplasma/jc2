# Independent review: relative Picard class of the complete divisor

**VERDICT: PASS.** The complete same-source divisor identity, its restriction to each geometric generic-fibre component, and the stated degree/Abel-Jacobi scope are valid under the model hypotheses in the result. The packet does not produce an independent Abel-class evaluation, a pointwise sign, a source exclusion, or a JC2 conclusion.

## Freeze and provenance

- The declared base \`89c38626386f21f571971dd9279c9006487d414e\` is the checkout HEAD used for this review.
- The result SHA-256 is \`1321639234485699ac498aab0e78820e120643b2512eb6b65e6f3745499929cd\`, matching freeze.json and the current result bytes.
- The freeze's eight inputs_at_base hashes were recomputed from \`git show <base>:<path>\`; all eight match exactly. The target, proof graph, prior strong-dicritical result/review, vertical-specialization result/review, and earlier relative-Picard result/review are pinned to the declared base.
- The freeze contains no separate candidate.patch or patch-hash field. To pin the untracked result as an addition to the base, I computed \`git diff --binary --no-index -- /dev/null research/jobs/UFC/relative-picard/normal-function/result.md\`; its SHA-256 is \`476869a1f6b7d62505777023ee424ba2f01aa48031e1c9f84779ae1177bb3cbf\` (4,717 bytes). The result-content hash is the freeze's candidate hash; this independently computed addition-patch digest identifies the exact base-to-candidate addition.
- The freeze file's current SHA-256 is \`bf30e9441e46d7ba4676c81ac3e9ca83dc471b7dfa2b14cb719275fb9f4c9c00\`.

## Mathematical reconstruction

Fix the one stated polynomial pair and one smooth projective surface $X$ resolving its $P$-pencil, with $f:X\to\mathbb P^1_P$ and $X\supset U=\mathbb A^2_{x,y}$ an isomorphism over that same affine source. Since $dP\wedge dQ=dx\wedge dy$ is nowhere zero on $U$, $dP$ is nowhere zero there and $dQ$ is a nowhere-zero relative cotangent vector along the $P$-fibres. Thus
\[
\eta=d_{X/P}Q
\]
is regular and invertible on $U$ as a section of the relative dualizing line
\[
\omega_{X/\mathbb P^1}=\omega_X\otimes f^*\omega_{\mathbb P^1}^{-1}.
\]
This relative dualizing line is invertible because $X$ and the base are smooth; no global smoothness of every special fibre is required. Characteristic-zero generic smoothness gives smooth generic-fibre components. The same-source hypotheses keep the model attached to the fixed $P$, not a surrogate pencil.

At the generic point of a horizontal finite-valued boundary prime $D$, use a base differential frame $dP$ for the relative-canonical identification. The Keller identity identifies $\eta$ with $(dx\wedge dy)/dP$, so the coefficient of $D$ is $k_D=\operatorname{ord}_D(dx\wedge dy)$. This remains true if $D\to\mathbb P^1$ ramifies at special points: $dP$ is a frame in the pulled-back base cotangent line. At a horizontal pole $E$, choose a local equation $z=0$ for $E$ and a generic base parameter $t=P$. If $Q=z^{-q_E}u$ with $u$ a unit, then
\[
d_{X/P}Q=\bigl(-q_Eu z^{-q_E-1}+z^{-q_E}\partial_z u\bigr)dz.
\]
Its order is exactly $-(q_E+1)$; the leading coefficient cannot vanish in characteristic zero. The vertical-prime coefficient is, by definition, $c_V=\operatorname{ord}_V(\eta)$. Since $\eta$ has no zero or pole on $U$ and the stated boundary partition is complete, these terms exhaust the divisor. This verifies the full relative-divisor identity.

On the geometric generic fibre, every vertical prime is absent. Restricting the divisor of the meromorphic section $\eta$ to each smooth component $C_i$ gives the complete marked divisor, with every horizontal intersection retained. Adjunction identifies $\omega_{X/\mathbb P^1}|_{C_i}$ with $\omega_{C_i}$, giving (AJ). Equivalently, the difference of the marked line bundle and the canonical line is trivial, so its relative Picard/Abel-Jacobi defect is zero. After removing bad base values, this is the zero section in the relative degree-zero Picard scheme. This is a same-source identity; it does not evaluate the marked class independently.

Taking degrees on $C_i$ gives
\[
\sum_D k_D\deg(B_{iD})-\sum_E(q_E+1)\deg(B_{iE})=2g_i-2.
\]
Summing the geometric components counts each horizontal intersection with its generic degree over the base; the characteristic-zero extensions are separable. This yields the stated complete RH-P budget. For $g_i=0$, $\operatorname{Pic}^0(C_i)=0$, so degree determines the component class. For $g_i>0$, degree alone does not determine a line-bundle class; (AJ) is an additional marked necessary condition. Its truth here is forced by the very section whose divisor defines the marks, and the packet supplies no separate source-derived constraint on those marks that violates it.

## Reviewed scope and first gap

No invalid bridge occurs in the claimed theorem. The first missing input is an independent calculation or specialization law for the complete marked Abel class on this same actual source and model, retaining all horizontal terms and the vertical coefficients in any extension across special fibres. Without it, (AJ) cannot be converted into a positive-gradient-order obstruction.

The conditional suffix is valid: an independent same-source calculation proving that the complete marked line bundle differs from $\omega_{C_i}$ would rule out that marked configuration. A proper sub-divisor class alone is insufficient without the complementary horizontal divisor and actual vertical extension data.

**Non-claims:** no pointwise sign follows from RH-P or the special-fibre weighted cancellation; no source exclusion, parent promotion, or JC2 conclusion follows. The rational full-J control remains only a control, not an actual polynomial Keller source.

## Follow-up patch verification

The author subsequently added `candidate.patch` and its digest to `freeze.json`. I verified that the patch bytes hash to `476869a1f6b7d62505777023ee424ba2f01aa48031e1c9f84779ae1177bb3cbf`, matching the recorded digest, and byte-for-byte equal the binary unified addition generated for `result.md` against `/dev/null` at the declared base (which is still HEAD). The result content remains unchanged at SHA-256 `1321639234485699ac498aab0e78820e120643b2512eb6b65e6f3745499929cd`, matching the freeze. The candidate patch and its provenance are now fully pinned.


## Provenance confirmation (2026-09-25)

Rechecked the frozen bytes: `candidate.patch` SHA-256 is `476869a1f6b7d62505777023ee424ba2f01aa48031e1c9f84779ae1177bb3cbf`; `result.md` SHA-256 is `1321639234485699ac498aab0e78820e120643b2512eb6b65e6f3745499929cd`. The patch bytes exactly equal `git diff --binary --no-index -- /dev/null result.md`, and the result path is absent at base `89c38626386f21f571971dd9279c9006487d414e`. `freeze.json` records those paths and hashes, and its recorded patch/result digests match the files. Its current SHA-256 is `c1cc71a9015b81c3fc7f52b115e0c0089cc3deb8fefd9b2517a66306f29e1db5`.
