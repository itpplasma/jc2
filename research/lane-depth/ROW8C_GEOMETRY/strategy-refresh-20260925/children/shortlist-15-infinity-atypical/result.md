# Full-boundary reduction for the atypical values of H

25 September 2026. **UNREVIEWED SOURCE-VALID REDUCTION; no exclusion claimed.**

## Frozen source and result

Work with one unchanged hypothetical Keller pair (F=(P,Q):\mathbb A^2\to\mathbb A^2), (J(P,Q)=1), in the fixed (d=0) source frame, and (H=g(P,Q)), where
\[
 g=V^2-\lambda^2s(s+\rho)^2,\quad s=X-\beta,\quad V=Y-\theta X-\zeta,\quad
 \lambda\ne0,\quad \rho=\alpha+3\beta/2\ne0.
\]
The two distinct marked missing primes over \(\Gamma_0=(g=0)\) have \((\epsilon,\delta,a)=(3,1,1)\). In the no-finite-contact branch, the independently reviewed result forces the one specified additional actual active image to be \(\Gamma_\kappa=(g=\kappa)\), \(\kappa=4\lambda^2\rho^3/27\ne0\). All other actual active images and primes remain in the source.

Claim proved here: the affine critical values of (H) lie in \(\{0,\kappa\}\), and the only *constant finite boundary maps coming from actual finite-valued active images of (F)* can have these same values. This does not classify all boundary maps of (H) and does not imply (S_H=\{0,\kappa\}\). It gives a complete-boundary criterion showing exactly what else must be controlled.

## Affine critical values

Since (J(P,Q)=1), (dF) is invertible at every affine source point, so
\[
 dH=d(g\circ F)=0\iff dg(F(x,y))=0.
\]
The target critical equations are (V=0), ((s+\rho)(3s+\rho)=0). Their (g)-values are (0) and \(\kappa\), respectively. Thus
\[
 H(\operatorname{Crit}H)\subseteq\{0,\kappa\}.
\]
Either value can be absent if its target critical point is not in (F(\mathbb A^2)).

## Constant versus horizontal maps over the finite nonproper locus

Let (A_F=\bigcup_i\Gamma_i\) be the *complete* nonproper-value set of this same (F). For each actual missing prime (C\) over any \(\Gamma_i\), its residue map to the normalization \(\widetilde\Gamma_i\) is finite and nonconstant. Write its normalization map as \(\gamma_C:\widetilde C\to\widetilde\Gamma_i\), and define the induced boundary map
\[
 h_C=g\circ\gamma_C:\widetilde C\to\mathbb A^1.
\]
It is constant exactly when (g|_{\Gamma_i}) is constant; otherwise it is horizontal (nonconstant).

If constant with value (c), then the irreducible image curve \(\Gamma_i\) lies in (g^{-1}(c)). Each level is an irreducible cubic in this frame. By Jelonek's theorem on the nonproper-value set of a dominant polynomial map (Theorem 15, as checked in the local literature adapter), every curve component of this set is uniruled, hence rational. It cannot equal a smooth plane cubic. The only singular levels are (c=0) and (c=\kappa), as the critical-point calculation above shows. Consequently a constant finite map from such an actual active image can only take value (0) or (\kappa); in the frozen no-contact branch these are realized by the marked primes over \(\Gamma_0\) and the forced \(\Gamma_\kappa\). For every other active component, either its (g)-map is horizontal or it would supply another active component of one of those two singular levels. No active component is discarded by this dichotomy.

For a horizontal component, the possible finite infinity-critical values contributed by this part of the boundary are among the critical values of the actual polynomial map (g\circ\gamma_C). There is no bound in the frozen data putting those values in \(\{0,\kappa\}\). The component can meet either special target curve; that does not make its (g)-map constant.

## Complete compactification criterion

Resolve the rational map defined by (H) on a smooth projective compactification (\bar X) of the same affine source, obtaining a morphism \(\bar H:\bar X\to\mathbb P^1\); let (D=\bar X\setminus\mathbb A^2\), with its normal-crossing stratification. A finite value outside the affine critical values is regular for the restriction to every boundary stratum precisely when:

- no zero-dimensional boundary stratum maps to it;
- it is not the value of a constant finite map on a boundary curve;
- it is not a finite critical value of a nonconstant boundary-curve map.

By proper stratified triviality, this gives the source-valid containment
\[
 S_H\subseteq H(\operatorname{Crit}H)\ \cup\ \bar H(D^{(0)})_{\rm fin}\ \cup\
 \bigcup_{D_j\subset D}\bigl(\bar H(D_j)_{\rm fin,const}\cup
 \operatorname{CritVal}(\bar H|_{D_j})_{\rm fin}\bigr),
\]
where the point-stratum set includes boundary crossings and every resolved indeterminacy point. This criterion is independent of a chosen resolution: extra blowups only add strata whose images must also be checked. Components mapped identically to (\infty) add no finite values. Equality is not asserted: a candidate boundary value can be atypical only after the full stratified map is checked.

The finite-normalizer ledger classifies boundary pieces whose (F)-image is finite and lies in (A_F). It does **not** exhaust (D) for the scalar map (H): a source end can have (F\to\infty) while the leading terms in (g(P,Q)) cancel to a finite value, and its resolved (H)-map can be constant or horizontal. Those H-boundary components, their point strata, and their finite critical values are absent from the current prime ledger. Therefore the preceding containment cannot presently be evaluated to (S_H=\{0,\kappa\}).

## What follows for the Euler consumer

The critical-level child's Euler identity (E4) uses the full finite atypical set of (H). The source facts above establish only
\[
 H(\operatorname{Crit}H)\subseteq\{0,\kappa\},
 \qquad
 \{\text{constant finite maps over }A_F\}\subseteq\{0,\kappa\}.
\]
They do not remove horizontal active-image critical values, boundary-crossing values, or finite limits along source ends over target infinity. Thus replacing (S_H) by \(\{0,\kappa\}\) is unsupported, even when every known active image is retained. The identity-map control (F=\mathrm{id}), (H=g), has (S_H=\{0,\kappa\}) and satisfies Euler integration, so the special target pencil alone gives no contradiction either.

**First remaining obligation:** on a resolution of the actual source (H), classify every boundary component and zero-dimensional stratum, including components above target infinity, then calculate all horizontal boundary critical values. Alternatively prove an original-source theorem excluding such components or forcing all their finite values into \(\{0,\kappa\}\). The target curve classification and finite-normalizer prime ledger do not supply this bridge.

## Provenance and freeze

- Requested checkout base: `52d985dbccd3bfedf415b08da0ffc47306dfb8f0`; worktree HEAD matched.
- `d0_infinity/result.md`: SHA-256 `24cb85b45d7eb2ea074acfa19f6558baf2bf57e5c8a3e03c1fbd9c0ec24ef69d`.
- `d0_infinity/review.md`: SHA-256 `fd18045b4603bca51b2d5fb7cafb25ac15a6e354cf196be847f95530b638b648`.
- `critical-level-fibration/result.md`: SHA-256 `d468814a6534df398060ef4600ff5154a13ee56e7c6c7e7e880ce17e62c7aa1b`.
- `theorem-shortlist.md`: SHA-256 `2150ef5a216000b0d82027ccc07379163473be08a4ed47a475f5cc10ef79495a`.
- `evidence-index.md`: SHA-256 `80ea263689f416407710d96c7b478ee1fbb1718d0ed9d73aa03251d4952b7d9a`; `sources.json`: SHA-256 `e50eaf7b1023fbc6983a50b044195b33c4b26a64481a4e9092293954115801a7`.
- `git diff --binary HEAD` SHA-256 was the empty-patch digest `e3b0c442…b855`; status-manifest SHA-256 at inspection was `9133414a…3a15c`. This records the dirty shared checkout's tracked diff and status listing; all mathematical inputs above are separately content-hashed.
- `docs/repo-atlas.md` and `docs/results-registry.md` are absent from this checkout. The historical atlas lookup in `sources.json` was available at its pinned archive commit and did not provide an H-boundary classification. No external literature lookup was used; the rationality step uses the local adapter's checked Jelonek Theorem 15 hypothesis (dominant polynomial map).
