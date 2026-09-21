# R1 CLEAN-CHAIN: exact target, first bridge, falsification log

21 September 2026. Worker: Fable/Claude (R1 lane, 40% slot), directory
`research/unblock-round-20260920/torsion/workers-20260921/R1-clean-chain/`.
Live SHA at start: `12444d69346a8a12d6fef9303cebfd412ac47248` (shared
checkout; uncommitted files of other workers present, not touched).
AUTHOR packet; no authoritative status is edited. Commands and decisive
outputs are in `receipt.txt`.

Predecessor: W1 = `../R1-nofold/` (`01-target-and-bridge.md`,
`02-result.md`, frozen `*_data.g`, `nofold_bm.sage`, `hurwitz_data.sage`).
W1 sections 1, 3, 5 are consumed as AUTHOR-level inputs: (1.1) the tube
model `K_t(tube) = c K_t^{(j')} c^{-1}`; (3.3) hypertree re-rooting; (5.2)
tube realization of the chain-based standard factors; (5.3) reduction of
(EXISTS-BAD) to fibre-level generation of the chain configuration for ONE
geometric basis.

## EXACT TARGET

Setting (W1). `C` complete irreducible, finite birational `t -> (p(t),
q(t))`, `n = deg p >= 2`, NO-FOLD: every root of `p'` is a unibranch
singular point of `C`, every other finite singularity an ordinary node.
`x_0` a regular value, `L = L_{x_0}` the fibre of the `x`-projection,
`F_n = pi_1(L \ C, far)` free on the ZvK fibre meridians `g_1..g_n`. A
GEOMETRIC BASIS `B` = ordered system of disjoint simple paths (arms) in
`A^1_x` from `x_0` to the critical values (bad values and node values),
equivalently one braid-monodromy factorization `beta_1 ... beta_r` of the
braid at infinity; two bases are Hurwitz-equivalent iff the factorizations
are. For a bad point `y_t` over the bad value `c_t` the STANDARD BAD DISK
`D_t(B) subset L` is the transport along the arm of a small disk around
`y_t` in `L_{c_t}`; `X_t(B) = F(D_t) . gamma_t^{-1} <= F_n` its far-based
local free factor (rank `m_t = |S_t|`, `S_t` the cluster). The CHAIN
configuration (W1 5.1) orders the bad points BFS along the cluster
hypertree from a base sheet `j_0` and conjugates each `X_t` to the unique
conjugate `X_t^{ch}` containing the already acquired meridian of its
attaching sheet; `H^{ch}(B, j_0) = < X_t^{ch} : t bad > <= F_n`.

> (CLEAN-CHAIN) For every no-fold `C` (all `n`, all cluster sizes) there
> EXIST a geometric basis `B` and a base sheet `j_0` such that
> `H^{ch}(B, j_0) = F_n`; or, weaker but sufficient for the consumer,
> such that the image of `H^{ch}(B, j_0)` in `G = pi_1(A^2 \ C)` lies in
> no proper finite-index subgroup of `G`.

Quantifiers: EXISTS over bases and base sheets, FOR ALL no-fold members.
The statement concerns the complete irreducible nonproper divisor (the
whole curve `C`, all its bad points), not a component. Frame: fibre-level
free group `F_n` with the ZvK far basing, chain rebasing along the
hypertree (W1 5.1); W1 5.2 realizes it by actual tube paths in C/284's
normal tube `P`. Consumer: W1 5.3 => (EXISTS-BAD) for `C` => C/284
Theorem 4.1 + C/285 (common retained set) composed with C/201--202, C/31,
C/126: `C` is not the complete nonproper divisor of a Keller map with
`mu > 1`. If CLEAN-CHAIN holds universally, the statement that becomes
unnecessary is PLAN A's open producer "prove joint generation in the
C/284 frame" for the entire no-fold class (leaving the FOLD class as the
R1 residual).

## FIRST UNSUPPORTED BRIDGE

Everything up to the choice of basis is exact (W1 1.1, 3.3, 5.2, 5.3).
The unsupported arrow is the EXISTENCE of a clean basis:

> (BRIDGE) the Hurwitz orbit of the braid-monodromy factorization of a
> no-fold curve contains a factorization whose bad factors' standard disks
> `D_t` form a tree of disks (pairwise intersections empty or a disk
> around one common puncture, in the hypertree pattern), or at least whose
> chain configuration generates `F_n`.

Two exact facts frame the attack: (a) a Hurwitz move of a bad factor past
a factor `beta` replaces `X_t` by `X_t . beta` (transport by the neighbor's
braid); (b) the half-twist along an arc fixes the arc, so moving a bad
factor past ANOTHER BAD factor of the same 2-cluster pair does not change
their geometric intersection number; only moves past third factors
(nodes or other bad points) can change relative positions.

## Falsification log (details in `02-result.md`, outputs in `receipt.txt`)

F1. (i) The twice-Hurwitz-moved basis of A1 (W1 F7): chain configuration
of infinite index in `F_4`, rank 4, for every base sheet -- exact
(Stallings folding), reproduced from W1's frozen `A1hw2p2_data.g` and
from an independent re-derivation (Sage braid words + Python transport).
GAP: contained in no proper subgroup of `G` of index `<= 8`. Verdict:
genuine fibre-level non-generation; `G`-level target not refuted.

F2. (ii) Orbit statistics: A1 (3 moves) 301/359 clean, A2 (3 moves)
213/294, E5 (2 moves) 166/173, T34 (4 moves) 57/115; never
base-sheet dependent. Dirty bases are common; CLEAN-CHAIN is a genuine
existence statement over bases.

F3. (iii) Abstract adversary: two crossing cusp disks without nodes have
a Hurwitz orbit with no clean element (exact lemma L1: moves between two
bad factors preserve their intersection number), but this factorization
is not a factorization of any polynomial-curve braid at infinity
`(s_1...s_{n-1})^s` (exponent count forces `(3,3)`; `SL(2,Z)` trace
obstruction). For n = 3 all abstract `(3,3,2^N)` factorizations of
`(S_1S_2)^s`, `s = 4, 5`, enumerated up to slope height 25 / 10, have
clean elements in their (height-bounded) Hurwitz orbits.

F4. Attempted universal mechanism "the vanishing stars are the
`q`-images of the cactus": refuted as a general mechanism by a stability
argument (double points of `q` on the cactus are transversal
intersections of a real surface with the complex double-point curve,
stable under deformation of the arms), so the stars are not the traces
in general; kept only as a sufficient condition (if `q` is injective on
`p^{-1}(star)` the basis is clean).

F5. Transport theorem (section 4 of `02-result.md`): CLEAN-CHAIN is
constant on the connected generic stratum `U_{n,s}`; ten types closed by
certified clean members; residual = one clean member per remaining type
(or STRAIGHT-ARM), plus non-generic strata.

F6. STRAIGHT-ARM evidence: 15/15 straight-arm bases (four curves, base
points inside and outside the convex hull of the critical values) clean.
