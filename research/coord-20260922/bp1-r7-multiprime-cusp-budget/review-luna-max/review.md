# Fresh Luna Max audit of the multi-prime cusp budget

Read-only one-shot Codex review, session `01a0d129-0e80-7553-9477-9829922bc9dc`, model `gpt-6-luna`, reasoning effort `max`. The text below is the reviewer's final output; the controller added this provenance header.

**VERDICT: PASS-WITH-SCOPE**

**REVIEWED SCOPE:** The MP and RH bounds and listed cycle-profile consequences for the sole-active \(r=3\) plane Keller carrier. The supplied base commit, proof hash, patch hash, and cited input hashes match the freeze.

**FIRST BAD BRIDGE:** None found.

**EVIDENCE:**

- At each cusp, every ramified missing prime maps finitely and surjectively from its \(\mathbb A^1\) normalization to \(W^\nu\simeq\mathbb A^1\). Theorem A’s disjointness and unibranchness make the resulting points distinct on the normalizer; each gives a nontrivial local orbit. Thus \(k_i\ge H\), with no residue-one assumption.
- The local \(\langle a,b\rangle\)-orbits number \(\mu-U_i+k_i\). The third meridian \(g\), with \(s-c\) total transpositions, merges at most \(s-c\) orbits. Transitivity gives \(U_i\ge\mu-s+c+k_i-1\). Combining both cusp bounds with the total \(\Delta\)-budget yields \(\mu\le3s-2c-(k_++k_-)+1-u\), hence MP.
- For each prime, the degree-\(f_j\) polynomial \(M_j^\nu\to W^\nu\) has total finite ramification \(f_j-1\). At the two distinct cusp parameters, this gives \(N_{j,+}+N_{j,-}\ge f_j+1\). Distinct fiber points supply distinct nontrivial local orbits, so \(k_++k_-\ge c+H\), proving RH. This uses no full-SNC premise.
- The arithmetic checks: \([3,2]\) gives \(\mu\le8-u\) versus MG’s \(\mu\ge10\); \([4,2]\) gives \(\mu\le11-u\) versus \(\mu\ge12\). For \([4,3]\), equality forces \(\mu=14,u=0,k_+=k_-=2,U_+=U_-=10\), with no other excess. For \([3,3]\), RH gives \(\mu\le13-H-u\le12\), excluding \(\mu=13\).
- Theorem A’s review notes that its general statement needs the original \(\mathbb A^2\) to be dense. That condition holds for this actual finite normalizer, which is an integral closure in the source function field. The fold-cusp control fails MG’s Keller meridian bound; \(\mathbb C^*\times\mathbb C\) lacks the saturated Euler budget; the 3D control lacks the plane cusp-and-line basis and boundary-curve theorem.

Fresh independent Luna Max review also returned **PASS-WITH-SCOPE**. The result is scoped to this carrier; it does not close general R7 or JC2. No files or status were changed.

Reviewed sources: [candidate proof](</home/ert/proj/jc2/research/coord-20260922/bp1-r7-multiprime-cusp-budget/proof.md:1>), [CB review](</home/ert/proj/jc2/research/coord-20260922/bm2-r7v-sole-active-r3-mu7/review-opus/review.md:1>), [saturated-support review](</home/ert/proj/jc2/research/connector-20260923/multi-active-saturation/review-luna/review.md:1>), [Theorem A review](</home/ert/proj/jc2/research/coord-20260922/genus-drop-attack/review-theoremA-sonnet/review.md:1>), and [orbit-1806 audit](</home/ert/proj/jc2/research/coord-20260922/bp1-r7-1806-prime-homogeneity/review-luna-max/review.md:1>).
