# Compact per-job dependency audit

All six sibling result.md files are frozen by exact SHA256 in
`evidence-freeze.json`. These are independently reconstructed author-level
checks; fresh independent Luna admission remains pending for every row.

| Job | Checked result and oracle | Exact retained scope / first gap |
| --- | --- | --- |
| normalization-basechange-proof | Finiteness; normalize full étale pullback before selecting component; rational completion; one omitted point; polynomial derivative. Degree-two and characteristic-p failed-hypothesis controls agree. | Normalization degree one at every step. Étaleness on the complete source curve suffices. No singular quotient injectivity. |
| conductor-cocycle-proof | Actual nested rings, finite-length exact sequence; full branch partition and two-block contact sequence; intrinsic cusp contribution retained. | Increment is the sum of NEW cross-source contacts, zero iff curve isomorphism. Contact weights, not derivative gcd. No positivity producer. |
| rational-control-adapter | Authoritative T has J=11 and (t,t^10) maps to (1,t^11), losing t=0. H7 has degree-five punctured cover and genuine pole. | Dense-open étaleness cannot replace whole-curve admission. Curvewise cancellation supplies no ambient extension. No Keller counterexample. |
| periodic-source-curve | Monotone lengths close to equality around cycle. Affine finite-set action, Vandermonde monomial algebra, cotangent dimension two and determinant identity checked. | Periodic singular curve has finite return if κ is a root of unity. No periodicity producer or inverse from a singular fixed curve. |
| escaping-orbit-collision-producer | G=(x,xy²+y): quadratic degree, explicit escaping family, S_G=x=0, fixed orbit, J=1 on orbit, exact off-diagonal equation. | Refutes local-orbit repaired producer. Whole-plane Keller fails at off-orbit critical locus. Proper saturation uses full source-equivalence ideal. |
| infinity-compensation-control | Hénon polynomial inverse gives fixed C[t²,t³]; uniform degree recurrence; complete one-point infinity support and genus exact sequence. | D_n=3d^n, finite δ=1, infinity δ=D_n(D_n−3)/2. Refutes growth⇒collisions, not arbitrary affine-δ boundedness. μ=1, no nonproper source. |

Terminal contribution of this job: bounded δ iff eventual equality of the
actual A_n iff an eventually collision-free/isomorphic tail. Thus bounded
δ plus collisions arbitrarily late excludes the same admitted source class.
Periodic, eventually periodic and wandering cases remain distinct.

Primary theorem: `literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf`,
arXiv:alg-geom/9305008v1, pages 1–2, Theorem 1.1 and proof. Exact affine-line
hypothesis retained; no theorem is transferred to a singular normalization.

Archived comparison: commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`,
`research/keller-iteration-discrepancy-20260909.md`, final section only.
Its eventual r=1 conclusion is sharpened to every-step r=1; its warning
against coordinate-degree forcing remains valid.
