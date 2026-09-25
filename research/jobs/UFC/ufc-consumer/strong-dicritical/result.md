# Strong common dicritical: actual-source admission and boundary

**Disposition: source-level narrowing plus a scoped no-go.** For every actual non-automorphism Keller pair, the cited Le–Weber adapter requires a strongly non-equisingular common dicritical for each output pencil. The cited controls do not exclude or construct that configuration, and do not show that it forces a positive gradient order. The only exception is the automorphism/locally-trivial case, where the existence proposition is not applicable and no strong common dicritical is required.

## Actual-source admission

Let $F=(P,Q):\mathbb A^2\to\mathbb A^2$ be an actual polynomial Keller pair. If $P$ is a locally trivial fibration, the source adapter in G10b uses Abhyankar–Moh to make $P$ a coordinate; the Keller identity then makes $F$ triangular with a nonzero constant fiber derivative, hence an automorphism. Consequently, for a non-automorphism, neither output is locally trivial. Le–Weber's proposition therefore supplies at least one strongly non-equisingular dicritical for $P$. Its main theorem forces each such component to be $Q$-dicritical, and the degree-one clause forces

\[
 d_P(D)\ge2,\qquad d_Q(D)\ge2.
\]

By symmetry the same conclusion applies starting from $Q. Thus the strong common dicritical is a necessary feature of every relevant actual non-automorphism source; it is not an optional control profile. This is admission as a necessary profile, not a construction of any non-automorphism Keller pair.

The Le–Weber degree-one restriction applies to *strongly* non-equisingular components only. A positive-gradient target-polar divisor $E\in H_P$ that survives G10b is instead a one-component, noncritical $P$-dicritical with $Q(E)=\infty$. It is not strong and is not the strong common divisor $D$. G10d's reviewed correction confirms that no degree-one or unramifiedness conclusion for $P|_E$ follows from surface noncriticality. This distinction is essential: $D$ and $E$ are separate components in the surviving source profile.

## What the common divisor contributes

For the relative differential on a resolution of the $P$-pencil, $D$ is a finite-valued horizontal boundary component because $Q$ is finite at its generic point. The reviewed local adapter gives $k_D=\operatorname{ord}_D(dx\wedge dy)\ge0$, and every generic-fiber intersection point of $D$ contributes ramification excess $k_D$ for $Q$. Its complete contribution is $d_P(D)k_D$ in

\[
 \sum_{D'}d_P(D')k_{D'}
 =\sum_{E'}(q_{E'}+1)d_P(E')+2\sum_i(g_i-1).
\]

This includes the strong common $D$, all other finite-valued components, every polar component, and every geometric generic-fiber component. The identity is exact but yields no bound on $k_D$, since it is not determined by the two restriction degrees. On the total surface the relative-canonical identity also contains every vertical coefficient $c_V$; deleting them loses the source's special-fiber extension data.

## Scoped no-go and remaining gap

The reviewed rational full-J family has a strong common divisor with restriction degrees $(4,3)$, polar gap one, and unbounded $k_D$, but has affine poles and is not a polynomial Keller source. It falsifies bounds from those generic horizontal data alone; it is not an exception to the actual-source requirement. The reviewed cross-component valuation/scalar tuple likewise passes the cited numerical constraints with a strong common component, but is explicitly not a global surface or polynomial-source realization. The normalizer-intersection argument cannot add completion DVRs as source membership tests; the identity automorphism control refutes that bridge.

Therefore the cited evidence admits the strong common dicritical for every actual non-automorphism source at the level of necessary conditions, while leaving open whether any such source exists. It does not prove a source-level exclusion, a positive-gradient sign theorem, or JC2. A decisive next step must use actual polynomial extension/special-fiber data to constrain the full relative Picard class and all $c_V$ jointly with the distinct strong $D$ and the surviving polar $E$, retaining every boundary component. The closest reviewed identities and formal controls alone give a no-go for deriving that restriction.

## Evidence and scope

- `research/coord-20260924/strategy-execution/G10b-boundary-gradient-adapter/result.md` — actual-source Le–Weber profile and local survivor.
- `research/coord-20260924/strategy-execution/G10d-actual-source-boundary/result.md` and `review-luna/review.md` — reviewed correction separating surface criticality from restriction ramification.
- `research/coord-20260924/queue/ufc/strong-dicritical-budget/result.md` and `review-luna-max/review.md` — total and generic relative-canonical identities; rational strong-common control and its polynomiality limitation.
- `research/coord-20260924/queue/ufc/finite-ramification-adapter/result.md` — source-local ramification formula and complete RH-P budget.
- `research/coord-20260924/UFC-cross-component-gluing/result.md` and `review-luna-low/review.md` — formal norm/scalar no-go and the actual-prime membership boundary.

`docs/repo-atlas.md` is absent in this checkout. No shared state was changed.
