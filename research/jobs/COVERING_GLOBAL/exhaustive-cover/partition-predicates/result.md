# Exhaustive geometry-level predicate split

**Disposition: proved as a census of the complete divisor; not an exclusion theorem.** This formalizes the exhaustive split in pinned FA/01 §§1–3. G0 is now independently reviewed at the literal actual-source scope in `research/coord-20260922/g0-closure-review/review.md`.

Fix one actual Keller pair `F=(P,Q)`, `J_F=κ≠0`, `μ>1`. Put `R=C[P,Q]⊂S=C[x,y]`, let `A` be the integral closure of `R` in `Frac(S)`, `Y=Spec(A)`, and `π:Y→Spec(R)` the finite map. Let `j:X=Spec(S)→Y` be the Zariski Main open embedding, `M=Y\j(X)`, and `D=(π(M))_red`. G0 gives nonempty complete reduced `D` with A1-normalized irreducible components. Let `h` be the number of components.

The disjunction is exhaustive and its top-level branches are disjoint:

1. `h=1`. Choose a finite birational polynomial parametrization with degree pair `(m r,m s)`, `gcd(r,s)=1`, and `r≤s`. The cases are `(r=1,m=1)`, `(r=1,m≥2)`, `(r≥2,m=1)`, or `(r≥2,m≥2)`. For `r≥2,m=1`, split by finite singularities: only nodes/cusps; exact first-E6 graph-dual stratum with all other singularities ordinary; remaining non-node singularities all unibranch; or at least one non-node multibranch singularity. The last two are further split by the literal canonical conductor-space predicate `W⊆C[p]` versus `W⊄C[p]` where the reviewed member-transfer scope applies.
2. `h≥2`. Either components are pairwise disjoint, or some pair meets in `A^2`. In the latter case, either every component is an ordinary graph dual or exact first-E6 graph dual with nonzero leading coefficient, or at least one component fails that predicate.

These predicates partition divisor geometry under G0. They do **not** partition the modern R1–R7 source labels into disjoint classes: the live graph explicitly allows R4/R6/R7 overlap, and Row8c is a gate rather than a separate R8 class. Nor does a divisor tuple prove the corresponding actual Keller source exists or meet a consumer’s source/interface hypotheses.

The extra data needed for source-level assembly are the same `F,π,M`, actual residue maps, complete prime markings and support, infinity data, and a common source-derived based action wherever a covering consumer uses one. The closest controls treat divisor or abstract action data without proving this joint source adapter.

**Consumer:** `COVERING_SOURCE_COVERAGE`. **Decisive checkpoint:** prove that each current source predicate bundle is derived from this one carrier, then attach its reviewed exclusion or preserve it as an open residual. References: pinned archive `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`, FA/01 §3; current `docs/proof-graph.yaml` boundaries for `COVERING_SOURCE_COVERAGE`, `COVERING_R4_RESIDUAL`, `COVERING_R6_RESIDUAL`, `COVERING_R7_RESIDUAL`.
