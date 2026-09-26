# Independent Luna Low audit: H infinity-atypical values

25 September 2026. **VERDICT: PASS WITH SCOPE.** The source-aware reduction is valid as stated. It does not establish (S_H=\{0,\kappa\}), and the complete-boundary criterion correctly leaves all source ends over target infinity unresolved. I found no invalid bridge in the claimed reduction.

## Freeze and source applicability

The assigned result is an untracked addition in the shared checkout. Its actual SHA-256 is `1d3382c086432f9b6b5d3efbfa86332c732b940bb4bedc9ef3713da8c0724318`; the packet does not provide a separate freeze manifest or a claimed digest for this result. Checkout HEAD is the requested `52d985dbccd3bfedf415b08da0ffc47306dfb8f0`, and `git diff --binary HEAD` is the empty-patch digest `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Thus the tracked worktree patch matches the stated empty-patch freeze. The shared status manifest cannot be independently reconstructed from the result's abbreviated digest alone.

Rechecked the cited source digests:

- `d0_infinity/result.md`: `24cb85b45d7eb2ea074acfa19f6558baf2bf57e5c8a3e03c1fbd9c0ec24ef69d` — matches.
- `d0_infinity/review.md`: `fd18045b4603bca51b2d5fb7cafb25ac15a6e354cf196be847f95530b638b648` — matches.
- `critical-level-fibration/result.md`: `d468814a6534df398060ef4600ff5154a13ee56e7c6c7e7e880ce17e62c7aa1b` — matches.
- `evidence-index.md`: `80ea263689f416407710d96c7b478ee1fbb1718d0ed9d73aa03251d4952b7d9a` — matches.

The exact hypothetical source is one unchanged Keller map (F=(P,Q):\mathbb A^2\to\mathbb A^2), (J(P,Q)=1), in the frozen (d=0) frame, and (H=g\circ F). Dominance follows from the nonzero Jacobian. The earlier reviewed no-finite-contact conclusion is used conditionally: it forces an actual active image (\Gamma_\kappa=(g=\kappa)) with (\kappa=4\lambda^2\rho^3/27\ne0). The cited Chau/Jelonek claims concern this same (F) and its nonproper-value set, not the scalar map (H). The local literature adapter explicitly does not transfer a theorem about (F:\mathbb C^2\to\mathbb C^2) to (H:\mathbb A^2\to\mathbb A^1); that scope boundary is correct.

## Derivation audit

In the coordinates (s=X-\beta), (V=Y-\theta X-\zeta),
\[
g=V^2-\lambda^2s(s+\rho)^2,
\qquad \rho\ne0.
\]
The target critical equations are (V=0) and \((s+\rho)(3s+\rho)=0\). Their values are (0) at (s=-\rho), and (4\lambda^2\rho^3/27=\kappa) at (s=-\rho/3). Since (dF) is invertible at every affine source point, (dH=dg(F)\,dF=0) iff (dg(F)=0). Thus (H(\operatorname{Crit}H)\subseteq\{0,\kappa\}), with either value possibly absent. No surjectivity onto these critical target points is presumed.

For an actual active image component (\Gamma_i\subset A_F), each actual prime (C) over it has a finite, dominant residue map (\gamma_C:\widetilde C\to\widetilde\Gamma_i). Hence (g\circ\gamma_C) is constant iff (g|_{\Gamma_i}\) is constant. If the constant is (c), irreducibility gives (\Gamma_i\subseteq V(g-c)), hence equality because both are irreducible curves. Each (g-c=0) is an irreducible cubic: as a quadratic in (V), its right-hand cubic in (s) is not a square. A constant map therefore forces an active component to be that cubic. Jelonek Theorem 15 applies to the dominant polynomial map (F:\mathbb C^2\to\mathbb C^2), so each curve component of (A_F) is uniruled, hence its normalization is rational. A smooth plane cubic has genus one and cannot be such a component. The affine singularity equations above show that only levels (c=0,\kappa) are singular (for the frozen (\rho\ne0)). This proves the claimed restriction on constant maps arising from finite-valued actual active images. For a nonconstant (g\circ\gamma_C), its finite critical values are not restricted by this argument; meeting either special cubic at finitely many points does not make the map constant.

## Compactification and the target-infinity gap

Resolve the rational extension of (H\) on a smooth projective compactification of the same affine source, with SNC boundary (D). On the finite-target open set, proper stratified triviality applies away from (i) affine critical values, (ii) images of zero-dimensional boundary strata, (iii) finite constant values on boundary curves, and (iv) critical values of nonconstant boundary-curve maps. Since the boundary is proper, each nonconstant curve map has finitely many critical values; the strata and point images are finite in number. This gives the stated containment for the finite atypical set. Point strata include crossings and all resolved indeterminacy points. A component mapping identically to infinity contributes no finite values, and extra blowups only add strata to check. The criterion is a containment, not equality: a candidate value's presence in the listed set alone does not prove atypicality.

The finite-normalizer prime ledger covers boundary pieces whose (F)-image is finite and lies in (A_F). It cannot account for a source end at which (P,Q\to\infty) while cancellation in (g(P,Q)) leaves a finite limit. Such an end can give a boundary curve or point of the resolved (H)-map, with a finite constant value or finite critical value. The finite-normalizer primes neither enumerate nor constrain it. This is the first remaining obligation, and the result names it explicitly; there is no bridge from the finite-valued active-image classification to the full boundary of (H).

The closest hostile controls are used with the right scope. The reviewed coincident/no-crossing result validates the conditional (\Gamma_\kappa) geometry but claims no source exclusion. The critical-level adapter's Euler identity requires the full finite atypical set of (H), while the identity-map control (F=\mathrm{id}), (H=g) shows the target pencil alone is consistent. Neither control supplies the missing classification of ends over target infinity.

## Verdict and exact next input

**No invalid bridge found in the reduction.** The affine critical-value calculation and the restriction on constant finite maps over actual finite-valued active images are valid under the frozen source hypotheses. The compactification containment is valid and explicitly includes boundary curves and point strata not represented by the finite-normalizer ledger.

**Surviving conditional suffix:** in the reviewed no-contact branch, an actual active image is the specified nodal cubic (g=\kappa); affine critical values lie in \(\{0,\kappa\}\); constant finite maps arising from actual active image components also have values in \(\{0,\kappa\}\).

**Still unknown:** (S_H\subseteq\{0,\kappa\}) and (S_H=\{0,\kappa\}) are both unsupported. The exact missing input is a classification or exclusion theorem for all resolved boundary strata of (H), especially finite limits and critical values along source ends with (F\to\infty), together with boundary crossings. Until supplied, the Euler consumer cannot substitute \(\{0,\kappa\}\) for (S_H).
