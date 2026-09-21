# ACQ-repair: exact target and first unsupported bridge

Worker: Fable/Claude (REPAIR of `ACQ-no-stalling/`, user Priority 2).
21 September 2026. Live `refs/heads/main` at start:
`f08caaf84a996abe37684d92c5462ccab5109f7c` (read-only `git rev-parse`; no
other git command was run). Written only inside `ACQ-repair/`. The author
packet `ACQ-no-stalling/` and its review `review-luna-de0d5e6d/review.md`
(blob `b11dd2a9dc5c`) are untouched inputs.

## EXACT TARGET

The repaired acquisition package, stated so that every hypothesis is
literally a datum the passed constructions supply:

**Theorem A0 (core consumer).** Let `F:A2->A2` be a polynomial Keller map,
`mu=[L:K]`, `D` its COMPLETE reduced nonproper divisor with all component
normalizations `A1`, `Omega` the actual sheet carrier (`|Omega|=mu`),
`rho:G=pi_1(A2\D,b_0)->Sym(Omega)` the actual connected source action
(C/201--202). Let `T` be a finite index set and for `j in T` let
`(y_j,B_j,tau_j)` be a point of `D`, a C/31-admissible ball, and a connector
`b_0->b_j' in B_j\D`; put `K_j=tau_j.im pi_1(B_j\D,b_j').tau_j^-1` and let
`A_j subset Omega` be C/31's exact source set for `(B_j,tau_j)`, i.e.
`A_j = Fix(rho(K_j)) cap bigcap_b R_(j,b)` over ALL analytic branches `b`
of `D` at `y_j`. If `rho(<K_j: j in T>)` is transitive on `Omega` (in
particular if `<K_j>=G`) and

    |bigcap_(j in T) A_j| = mu - sum_j |Omega\A_j| + Ovl(T) >= 1,

then `mu=1`. Frame-forced lower bounds for `Ovl` are Lemma 2 (forest,
cycle, shared meridian); each carries C/300's or RED-two-point-cycle's
exact hypotheses.

**Theorem A (disk-chain acquisition).** Under hypotheses H1--H9 of
02-result.md section 4 (proper monic frame; open disks in one regular
affine fibre with punctures off their boundaries, covering all punctures,
with connected consecutive overlaps; based stems in the acquired disk;
for charged steps a core-coverage certificate `F_j <= s_j K_j^loc s_j^-1`
and a no-stalling certificate `h_j = tau_j s_j^-1 in N_G(K_j) H'_(j-1)`;
for free steps `F_j <= H'_(j-1)`), the charged cores generate:
`<K_j: j in T> = G`. Combined with H10 (a count certificate for
`|bigcap A_j|>=1`) Theorem A0 gives `mu=1`.

Quantifiers: for EVERY Keller source as above and EVERY datum satisfying
the numbered hypotheses; the claim concerns the COMPLETE divisor; the
downstream reviewed consumers are C/284--285 (tube), C/300 (forest count),
C/287 (3) (weighted count), C/267 (`|T|=1`), C/273--274 (`c_i=1`, direct
certificate). The statement that becomes unnecessary: the per-packet
re-derivation of "based CC + NS chain implies generation of the tube-based
cores" performed separately in the A4 review, C/293 section 2 and
R1-nofold 5.2, and the per-packet fixed-set count.

The repaired package is deliberately WEAKER than `ACQ-no-stalling/`
Theorem A: no tube equality `Fix(rho(H)) cap R = bigcap A_j` at
multibranch points (only C/31's exact set and the inclusion
`bigcap A_j subset Fix(rho(H))`); no `W=A^1` specialization of the
collared-bundle lemma (the affine surjection is C/267's direct monic
lemma, proved separately); (AC') requires BOTH connector paths in the
acquired bundle; (CC-bundle)/(OC') require the own-bundle fibre to be the
chain disk and a puncture-complete sub-disk inside the ball; every disk-
chain hypothesis is numbered and verified per instance; direct `H=G`
certificates (C/297) are instances of A0 only.

## Point-by-point: review objection -> repair

| # | review objection (review-luna-de0d5e6d) | repair in 02-result.md | verified by |
|---|---|---|---|
| 1 | Lemma 2(F) adds credits from distinct `E_i` without the disjoint-incident-block step | Lemma 2(F) proof now derives `k(omega) >= sum_(i in J(omega)) c_i` from the DISJOINT union in C/300 (1) (one block of `J(omega)` per selected point), then sums | `L2F` pointwise + bound (400 data); mutation `L2Fm` (overlapping blocks break the bound, exact 2-sheet model) |
| 2 | Theorem A(i) asserts `Fix(rho(H)) cap R = bigcap A_j` for arbitrary charged points; C/31 gives `Fix(K_q) cap bigcap_b R_b` with one retained set per branch | Lemma 3 states exactly C/31 (1) and only the inclusion `bigcap_T A_j subset Fix(rho(H))`; the unibranch tube equality (C/284 (3.1)) and the ordinary-node set `R_(b1) cap R_(b2)` (C/284 s4 + C/126 (L)) are listed as reviewed specializations, not used elsewhere | `L3` node model (dropped equality gives `{0,1}` vs C/31 `{1}`); general multibranch model |
| 3 | Lemma 5's `W=A^1` sentence is unproved (no uniform radius, no proper stratified pair over an unbounded base) | Lemma 6 is stated for a relatively compact simply connected base with an explicit trivialized closed-disk bundle, D-free collar annulus, monic equation; the affine surjection is the separate Lemma 6A = C/267 section 2's direct monic Zariski--van Kampen lemma, proved with the varying Cauchy-bound section, never via `W=A^1` | `M9` (`H=v-x` has no constant-radius D-free collar over `A^1`) |
| 4a | AC omits the stem condition; `h_j in im pi_1(E_(j-1)\D)` needs `s_j` in the same based bundle | (AC') requires `tau_j` AND `s_j` to be paths in `E'\D` from the same `b_0` to the same `b_j'`, with `E'` a Lemma 6 bundle whose `x_*`-fibre is inside `U_(<j)`, and proves `im pi_1(E'\D,b_0) <= <F_1..F_(j-1)>` by Lemma 6 + Lemma 5 | GAP `M5`: tau-part in `H`, stem through the unacquired puncture: `h notin N(K)H`, index infinity; positive control index 1 |
| 4b | OC's CC is not proved by "a fibre inside `B_j`" alone; needs the based fibre-to-`K_j^loc` inclusion | (CC-slice): `U_j subset B_j`, `s_j=sigma_j` (tautological inclusion). (CC-bundle): own bundle with `x_*`-fibre `= U_j`, a regular `x_1` and a puncture-complete open sub-disk `U' subset Delta_(x_1) cap B_j`; proof via Lemma 6 twice and the exterior Lemma 5'. (OC') then gives `h_j in K_j` | GAP `M4` (fibre carrying fewer punctures than `U_j`: `F_j` not inside the local image) |
| 5 | fibre stalling defined too narrowly; every Lemma 4 hypothesis must be certified | Lemma 5 lists H2 (disks, punctures off boundaries), H3 (coverage), H4 (nonempty connected overlaps), H5 (basepoints in overlaps, stems in the acquired punctured disk, common `b_0`), and its proof uses each; "fibre stalling" = failure of any of H2--H5 | GAP `M3` (dirty basis, index infinity), `M2` (star vs disjoint arcs) |
| 6 | rows (e) C/307 and (f) C/297 are not disk-chain instances; (b) needs its CC data explicit; (c),(d),(g) count-only | Section 5 rebuilt: (a) A4 and (b) C/293 verified against H1--H10 hypothesis by hypothesis; (f) C/297 = instance of A0 only; (c),(d) = count-only, NOT instances of A; (e) C/307 and (g) R1-nofold = NOT instances here | `acq_repair_geometry.py` sample-fibre replays of (a),(b) displayed data |
| 7 | fresh review of the revised packet required | this packet is AUTHOR-PROOF; review requested in README handoff | -- |

## FIRST UNSUPPORTED BRIDGE

Inside the repaired package, no bridge is new mathematics beyond standard
topology: Lemma 1 (finite sets), Lemma 2 (from C/300 (1)/C/126 (L)),
Lemma 3 (C/31 (1) verbatim), Lemma 4 (group algebra), Lemma 5/5' (van
Kampen and Schoenflies in the plane), Lemma 6/6A (locally trivial
punctured-disk bundles over a punctured base, section, general position;
6A is the C/267 section 2 reading). The author-level items that a
reviewer must reconstruct are: the Lemma 6 fibre-bundle step (Fadell--
Neuwirth local triviality of the punctured-disk family over the regular
base), the general-position surjection across the finitely many
exceptional fibres, and the Lemma 6A null-homotopy of section loops in
`{|v| >= M(x)}`. The FIRST OPEN IMPLICATION after the package is the
producer per head: existence of data satisfying H1--H10 for every member
of H_A, H_B, H_C (section 6 RESIDUAL). Nothing here claims that.

## Falsification plan (executed; receipt.txt)

Each control below must fail a NAMED numbered hypothesis of the repaired
theorem (section 2 of 02-result.md): review point 1 (`L2Fm`), point 2
(`L3`), point 3 (`M9`), point 4a (`M5`), point 4b (`M4`), point 5 (`M3`,
`M2`); known controls C/295--296 (`M11`), C/285 S3 (`M1`), R1-clean-chain
dirty basis (`M3`), pure braid (`M10`), C/302 (`M8`), C/300 s5
rewhiskering (`M7`), two-point cycle `eps>0` (`L2Cy`), W7 (`W7`).
