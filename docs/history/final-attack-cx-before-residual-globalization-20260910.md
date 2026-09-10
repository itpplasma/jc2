# Final attack: counterexample-guided rank-two mechanism (CX)

Authorized 10 September 2026. Research programme, not a proof. Terminal
target unchanged: docs/target.md. Use the math-frontier workflow; AGENTS.md
rules apply. One controller integrates; workers return evidence.

## Why this and not another reduction

The reformulation note proves the remaining producer is the residual sector
(SECTOR) itself (research/resonance-regularity-reformulation-20260910/).
More normalizations restate it. The DC2 and HC4 embeddings add no invariant
(dc2 docs/keller-lift-seed-specialization-20260910.md, hc4
docs/doubled-net-rank-seven-no-escape-20260910.md). The one object that
separates n=2 from n>=3 is the explicit three-variable Keller counterexample
F (docs/control-normalization.md; dc2 obstruction O3). The existing rule
"reject any argument that works unchanged for F" is a filter. This programme
turns it into a producer: derive the dimension-three ingredients from F,
prove which are necessary for every counterexample, and prove which are
impossible in the plane.

## Frozen packet

TERMINAL: (SECTOR) is empty; equivalently all four inverse identities.

ESTABLISHED (verified symbolically this session, SymPy 1.14.0):
- F_1=(1+xy)^3 z+y^2(1+xy)(4+3xy), F_2=y+3x(1+xy)^2 z+3xy^2(4+3xy),
  F_3=2x-3x^2y-x^3z; det JF=-2; generic fiber size 3; the points
  (0,0,-1/4), (1,-3/2,13/2), (-1,3/2,13/2) all map to (-1/4,0,0).
- With w=1+xy: F_1=w.(z w^2+y^2(1+3w)), F_3=-x(x^2 z+3xy-2).
- On V(w) (x=-1/y): F=(0,-2y,-5/y+z/y^3). For fixed y!=0 this is a
  bijection in z, so F restricted to V(w) is an open immersion of
  V(w) = C^* x C onto {F_1=0, F_2!=0}; the other two sheets over {F_1=0}
  come from z w^2+y^2(1+3w)=0.
- From docs/control-normalization.md: the finite normalization of F is
  smooth and free over the target ring, its boundary is a surface, and the
  fiber-multiplicity jump lies on a C^*-stratum of Euler characteristic 0.

FIRST GAP: a property T(n) of Keller maps C^n->C^n, provable for all n,
nontrivially satisfied by F, whose n=2 instance contradicts an independently
proved plane theorem.

FALSIFIERS: (a) an argument that works unchanged for F: reject. (b) a
proposed plane-impossible ingredient realized by an explicit plane object,
Keller or not: reject the impossibility claim. (c) a proposed universal
ingredient absent from F, or present in some plane automorphism: reject the
universality claim.

FORBIDDEN INFERENCES: local cyclic torsion => global torsion; finite
normalization => no poles; Orevkov's nodal reduction; any restatement
equivalent to mu=1 counted as an ingredient; bounded-degree evidence
counted as universal.

CHECK: exact computation on F for Phase 1 (SymPy/Singular, recorded with
hashes); paper proofs with a named dimension-two step for Phases 2 and 3.

## Phase 1 — extraction (one wave)

1. Jelonek set. Compute the non-properness set S_F in the target C^3: its
   components, and the fiber cardinality over each stratum (generic 3).
   Determine how the collision point (-1/4,0,0) sits relative to S_F.
2. The divisor V(w). Record the open-immersion statement above as a theorem;
   describe the two other sheets over {F_1=0} and their branching. Determine
   whether some localization of C[x,y,z] (at w, at x, or at a resultant, per
   Tao's 21 July 2026 exposition and Gao arXiv:2608.00222 Section 3.4, both
   to be read for the intended mechanism) makes F an isomorphism onto its
   image. Record the intended mechanism as ingredient I_0.
3. Boundary. From the finite normalization already computed, list the
   boundary strata carrying the fiber-count jump, with their Euler
   characteristics, and the monodromy of the three-sheeted cover along the
   boundary.
4. Output: a list I_0,...,I_k of ingredients, each stated as a property of a
   Keller map in n variables, each verified on F.

## Phase 2 — universal necessity

For each I_j, prove or refute: every Keller counterexample in every
dimension has I_j. Controls: F must have it; no automorphism may. Known
inputs: Jelonek's theorem that S_F is empty or a hypersurface whose
components are C-uniruled; fibers over S_F have fewer than mu points.
Distinct workers take distinct I_j; do not assign the same I_j twice.

## Phase 3 — plane impossibility

For each universally necessary I_j, prove: no plane Keller map has I_j.
Plane-only inputs allowed: Abhyankar-Moh-Suzuki and Lin-Zaidenberg (Palka's
form, notes/literature.md), Suzuki's Euler-characteristic formula, QS (every
boundary component is a smooth A^1), the positive point budget, unique
factorization and trivial units of C[x,y], and the generic-fiber
Mordell-Weil identity. The proof must name the step that fails for F.

## Stopping rule

One wave through Phases 1-3 with the extracted list. Stop the programme if
every extracted ingredient is either not universal or plane-realizable by a
control, and no new universal statement emerged. Then JC2 work here pauses
with an honest handoff; do not restart the recurrence, boundary, or
generic-fiber producers without a new input.

## Sanctioned computation

- Hilbert-function experiment (report only, no exclusion claims): for
  (alpha,beta,p,q) in {(1,2,4,6),(2,3,2,3),(1,3,2,3)}, in the centered chart
  of research/signed-weight-resonance-20260910/README.md with the descent
  divisibilities built in, compute the Hilbert function and initial ideal of
  the FULL coefficient ideal under several weight orders. Question: is the
  full system a complete intersection under any grading? That is the one
  mechanism that produced a uniform certificate (coprime case).
- Not sanctioned: kappa-saturation sweeps; further normalizations; fixed-
  degree exclusions counted as progress (all reachable degrees are below the
  published bounds).
