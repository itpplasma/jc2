# ACQ-no-stalling: exact target and first unsupported bridge

Worker: Fable/Claude (cross-head lane, user priority 2). 21 September 2026.
Live `refs/heads/main` at start: `33a8902282dc00f423fcc29098fcdb0e02bf5510`
(see README.md for the exact SHA and blob ids of every consumed file).
Scratch only: no authoritative file was edited; only read-only git inspection (rev-parse, log, diff) was used.

## EXACT TARGET

**Acquisition theorem (universal, source-faithful).** Let `F:A2->A2` be a
polynomial Keller map of field degree `mu`, `D` its COMPLETE reduced
nonproper divisor with all component normalizations `A1`, `Omega` the
actual sheet carrier (`|Omega|=mu`), `rho:G=pi_1(A2\D,b_0)->Sym(Omega)` the
actual connected source action (C/201--202, C/31, C/126). Suppose

* (A) a finite ordered family of CHARGED based local cores `K_1,...,K_m`
  is given: `K_j = tau_j . im pi_1(B_j\D,b_j) . tau_j^{-1}` with `B_j` a
  small ball at a point `y_j in D` (singular or smooth) and `tau_j` a
  connector from `b_0` to `b_j` chosen in the C/300 forest frame (all
  occurrences of a component in one normal tube `P_i`, forest incidence
  graph, component-simple points) or, when that frame is unavailable, any
  connector with C/287's weighted count; `A_j subset Omega` is the actual
  set of source points over `y_j` transported by the SAME `tau_j`;
* (B) a GENERATION certificate: a proof that `H_m := <K_1,...,K_m> = G`
  (equivalently: `H_m` contains a based generating set of `G`). The
  theorem supplies one uniform mechanism for (B): a regular fibre `L`
  of a proper affine projection, fibre disks `U_1,...,U_m subset L` with
  `U_j intersect (U_1 u ... u U_{j-1})` nonempty and connected (after
  isotopy rel punctures), stems `sigma_j`, and the NO-STALLING condition
  `h_j := tau_j sigma_j^{-1} in N_G(K_j) . H_{j-1}` for every `j>=2`,
  plus the affine Lefschetz surjection `pi_1(L\D) ->> G`.

Then

    (i)  Fix(rho(H_m)) contains  A_* := intersection_j A_j,  and EXACTLY
         |A_*| = mu - sum_j |Omega\A_j| + Ovl,
         Ovl = sum_{omega in Omega} max(#{j : omega notin A_j} - 1, 0)
             = sum_{j>=2} |(Omega\A_j) intersect union_{i<j}(Omega\A_i)|,
         with the frame-forced lower bounds (forest credit and cycle
         credit `e_i - eps`) listed in 02-result.md;
    (ii) if |A_*| >= 1 (in particular whenever the charged weighted cost
         sum_j |Omega\A_j| - Ovl <= mu-1, which the forest frame and the
         ledger (B) of C/287 guarantee) and (B) holds, then rho(H_m) is
         transitive and fixes a sheet, so mu = 1.

Quantifiers: for EVERY such `F,D` and EVERY acquisition datum (A),(B);
the theorem concerns the COMPLETE divisor, in the frames of C/284--285 and
C/300; the downstream reviewed consumers are C/284--285 (same tube),
C/287--288 (weighted budget), C/300 (forest credit), C/267 (`m=1`),
C/273--274 (one smooth meridian per component). The statement that would
become unnecessary if this theorem is accepted: the per-construction
re-derivation of "fixed set of the generated group = intersection of the
local fixed sets with such-and-such credit" and of "stem-based generation
transfers to the tube frame" that each of C/293, C/307, the A4 review,
R1-nofold 5.2 and SI-deepest-residual 3.1 currently performs separately.

Sharpening adopted below: (i) is an EXACT set/cardinality identity (not an
inequality); the credit lower bounds are the only frame-dependent part.
"No stalling" is defined at three separate levels (fibre, frame and credit
level), and the geometric EXISTENCE of the data (corridor bundles, tube
paths, forest frame) is explicitly the producer, not part of the theorem.

## FIRST UNSUPPORTED BRIDGE

Every ingredient of (i) is reviewed or elementary: C/31 gives `|A_j|` and
`K_j` fixes `A_j` pointwise; C/300 §3--4 gives the forest frame and the
set identity `Omega\A_y = (disjoint union_i E_i) u V_y`; the ledger (B)
is reviewed in C/288 §1; the cardinality identity for `Ovl` is
inclusion--exclusion. The two bridges that are NOT yet stated anywhere at
theorem level (they occur inside individual passed constructions) are:

* (NS-frame lemma) `h in N_G(K).H  =>  <H, h^{-1} K h> = <H,K>`, and its
  two geometric sufficient conditions: `h` lies in the acquired collared
  disk bundle (A4 review, "h_j in H=K0") or in the core's own corridor
  bundle (C/307 §5, C/293 §2, R1-nofold 5.2). Elementary algebra plus the
  collared disk-bundle Lefschetz lemma used and accepted in the A4 review.
* (NS-fibre lemma) van Kampen for punctured disks with connected overlap,
  with the isotopy-rel-punctures relaxation of SI-deepest-residual 3.3.

Neither is a source-forcing bridge. The FIRST OPEN IMPLICATION after the
theorem is therefore the producer, per head: the existence of fibre disks,
corridor bundles and tube paths satisfying (A)+(B) for every member of
H_A, H_B, H_C. That existence is NOT claimed here.

## Falsification plan (executed in 02-result.md §2 and receipt.txt)

Candidate formulations that MUST fail on the listed controls:

* W1 "shared based meridian suffices for generation": C/295 (all cores
  contain `(12)`, joint image `S_{1234}`), R1-nofold §4 star (same
  `g_{j0}`, proper subgroup of `F_3`), R1-clean-chain dirty basis.
* W2 "tube-compatible connectors generate": C/295--296 (ALL) refutation.
* W3 "generate with any connectors, then re-whisker": C/285 §5 (`S_3`),
  C/300 §5.
* W4 "normal generation / abelianization suffices": C/302, C/306.
* W5 "labels/profile determine the based subgroup across a base path":
  braid-growth review (pure-braid conjugation), finite model in `F_3`.
* W6 "repeated component always credits `e_i`": W3/W4 two-point cycle
  (`eps > 0` datum), reproduced by the exact `Ovl` identity.

For each, the theorem's hypothesis that fails on the control is named.
