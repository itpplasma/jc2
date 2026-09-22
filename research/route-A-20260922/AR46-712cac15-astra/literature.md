# Primary-source comparison and dependency boundary

Author reading record, 22 September 2026. This is not a canonical registry
promotion and not a claim of worldwide novelty.

## Canonical registry and repository entry points

Read the registry instructions in `research/literature/README.md`, inspected
`docs/literature-statements.yaml`, and read
`research/literature/01-nonproper-value-set.md`. The canonical authorities remain
`docs/literature-statements.yaml`, `docs/literature.md`, and
`docs/literature-manifest.yaml`; this packet does not overwrite them.

The closest existing chart result is
`research/unblock-round-20260920/torsion/workers-20260921/CUBIC-cascade/02-result.md`:
constant-leading cubics and coprime (d,N), using coefficient bounds and a top
resultant. Its Magnus-style expansion is credited. Its coprime top-face proof
does not apply unchanged to the surviving square/cube top pair (4,6).

The literal integrality consumer is Section 3 of
`research/route-A-20260921/CI-37e70a97-astra/01-chart-integrality-and-retained-line.md`,
blob `8440220cc91ab131ff88349acad814d18cb38f63`. Read the corresponding
`review-ci-20260921/review.md`, blob
`a8d7c4a4fc06d6f6eb8332f089d30dcffb613e4d`. Its overall verdict records wording
repairs in the larger packet, while expressly passing the load-bearing CI/RL
algebra at its restricted scope. This new application depends only on the RL
normality argument, not the old affine-deformation input or its source producer.

## 1. Lee--Li: formal powers and exponent restrictions are prior art

Kyungyong Lee and Li Li, *On the two-dimensional Jacobian conjecture: Magnus'
formula revisited, IV*, arXiv:2408.01279v1, 2 August 2024.
Primary HTML: https://arxiv.org/html/2408.01279v1
Read depth: introduction; Section 8.1 hypothesis; Appendix B, Theorems
10.1, 10.3, and the premise of 10.4.

Theorem 10.1 already states constant-coefficient formal-power expansions and
restrictions on allowed exponents from the maximal root of the leading form.
Those ideas, including the parity selection, are not claimed as discoveries
of this packet. The printed premise is a constant Jacobian. Our chart has
J=rho(u), possibly nonconstant; Lemma 3 proves the needed univariate-Jacobian
adaptation directly by differentiation at fixed F. No rectangular Newton
polygon, nonzero constant source Jacobian, or paper conjecture is silently
imported. Section 8.1's additional setup is not an all-(4,6) chart theorem.

The proposed contribution here is the specific resultant/integrality and
polynomial-descent argument for the entire even quartic/sextic sector,
including arbitrary nonconstant h, followed by its literal RL handoff.
Comparison with all earlier Magnus-series papers remains unresolved.

## 2. Popescu-Pampu: the approximate root is classical; descent is separate

Patrick Popescu-Pampu, *Approximate Roots*, Fields Institute Communications
33 (2003), 285--321; archived as arXiv:2502.14408v1, 20 February 2025.
Primary HTML: https://arxiv.org/html/2502.14408v1
Read depth: Section 3, Proposition 3.1, Definition 3.2, Proposition 3.4;
introductory discussion of the epimorphism/embedding theorem.

These items define the unique monic approximate root and identify it with
the polynomial part of a formal root. They do not put a rationally normalized
chart root into the original polynomial source ring. Our W begins in C(u,c);
its membership in C[u,c] is proved only after the monic resultant equations.
No polynomial embedding theorem is applied to a residue-degree-one map.
The 2025 archive date is not the original publication date.

## 3. Gwozdziewicz--Ploski: local intersection hypotheses are not imported

Janusz Gwozdziewicz and Arkadiusz Ploski, *On approximate roots of polynomials*,
arXiv:alg-geom/9305009v1, 19 May 1993.
Primary PDF: https://arxiv.org/pdf/alg-geom/9305009
Read depth: first PDF page, definition and Theorem 1.1; page visually inspected.
Its local irreducibility/intersection premises were not supplied for the
present charts, and no theorem from it is a premise of proof.md.

## 4. Ordinary algebra versus the new claim

Normality of the polynomial ring, transitivity of integrality, and the
Sylvester resultant are standard algebraic ingredients. Lemma 4's leading
coefficient is derived explicitly, so it is not imported from an analogy with
an approximate-root or resultant theorem. The exact identities are replayed
by check_exact.py. The elementary polynomial-square argument in Theorem 5 is
also proved in full. Neither author algebra nor a symbolic replay counts as
independent mathematical review.

## Novelty verdict

Formal powers, centering, approximate roots, and the exponent-support principle
collide with classical material and are credited. Exact worldwide novelty of
the integrality theorem and the isolated-odd exclusion is **UNRESOLVED**.
Nothing here should receive a novel-theorem registry label without further
comparison. Correctness and novelty require separate reviews.
