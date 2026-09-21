# R1 no-fold same-tube generation: exact target, first bridge, falsification log

21 September 2026. Worker: Fable/Claude (R1 lane, 40% slot), directory
`research/unblock-round-20260920/torsion/workers-20260921/R1-nofold/`.
Live SHA at start: `98a8b9aee4ba111ef9db91611924581aa077020b`. AUTHOR
packet; no authoritative status is edited. Every command and output is in
`receipt.txt`.

## EXACT TARGET

Let `C` be a complete irreducible `A1`-normalized nonproper divisor with
finite birational parametrization `t -> (p(t), q(t))`, `deg p = n >= 2`,
`deg q = s`, `gcd(n,s) = 1` (only finite birationality is used below), such
that every critical point of the `p`-projection (root of `p'`) is a
unibranch singular point of `C` (NO-FOLD: no smooth vertical tangency of the
`x = p` projection) and every other finite singularity is an ordinary node.
Let `G = pi_1(A^2 \ C, b_0)` with `b_0` on a normal circle of the oriented
normal tube `P` over `C^o` (C/284 section 2), and for each bad point `y_i`
(`i = 1..k`) let `K_i(tau_i) = tau_i . im pi_1(B_i \ C, b_i) . tau_i^{-1}`
be its local group whiskered by a tube path `tau_i` in `P`.

Claim attacked, in the quantifier form the consumer needs (cross-model
review section 4; C/295 `(BAD)`):

> (EXISTS-BAD) There EXIST tube paths `tau_1, ..., tau_k` in ONE common
> normal tube `P` such that `H = < K_1(tau_1), ..., K_k(tau_k) >` is not
> contained in any proper finite-index subgroup of `G`; in particular `H`
> acts transitively in every transitive finite action of `G`. Only the
> unibranch (bad) local groups are used; node groups are not.

The universal form (ALL: every tube system generates) is NOT the target: it
is already refuted for a no-fold curve (section 3, item F1).

Statement concerns the complete irreducible nonproper divisor `C` (not a
component). Downstream reviewed consumer: C/284 Theorem 4.1 + C/285 (common
retained set for every tube connector system, source Euler forces a common
fixed retained sheet), composed with C/201--202, C/31, C/126 and
C/251--252: `H` transitive on the retained sheets contradicts `mu > 1`.
If the target holds for every no-fold member, the statement that becomes
unnecessary is the open PLAN A producer "prove joint generation in the
C/284 frame" restricted to the no-fold class; the remaining R1 residual is
then the FOLD class (some root of `p'` is a smooth point of `C`), where
C/303 shows simple tangency edges are not universally available.

## FIRST UNSUPPORTED BRIDGE

Combinatorial model (proved in `02-result.md` section 1 from the affine
Zariski--van Kampen theorem and C/284's tube description):

    G = F_n / << g_j^{-1} (g_j . beta) : beta in M_B >>,
    K_i(tau) = c^{-1} K_i^{(j')} c  in G,   c in Pi_{j'->j0} = c_0 Gamma,

where `K_i^{(j')}` is the unique conjugate of the local free factor `X_i`
of the bad braid `beta_i` containing the fibre meridian `g_{j'}`, `j'` runs
over the cluster sheets `S_i`, and `Gamma` is the group of monodromy
conjugators of the stabilizer of the base sheet `j0` (the image of the
tube loop group, modulo the base meridian). This bridge is exact
bookkeeping and is reproved in the packet.

The first UNSUPPORTED implication is the existence statement itself:

> for every no-fold `C` there is a simultaneous choice `(j'_i, c_i)` with
> `< c_i^{-1} K_i^{(j'_i)} c_i >` of full finite-quotient image.

The natural sufficient mechanism (C/293 section 2 ordered tree, C/deepest-
rotational star of transported cluster disks) requires that transported
cluster disks attach along disks containing exactly one already acquired
puncture, with the attaching meridian in the acquired group. In the tube
frame every transported disk must contain the base sheet `j0`. Whether the
required disk star/tree can always be realized by transports in the
monodromy orbit is precisely what is unsupported. The no-fold hypothesis
removes the C/303 obstruction (no smooth-tangency edges are needed because
every `p`-critical point is itself a bad cluster), but it does not by itself
supply the based attachments.

## Falsification log

Notation: `n` sheets, `k` bad points, `N` nodes; "index m action" means the
transitive action of `G` on cosets of a low-index subgroup found by GAP
`LowIndexSubgroupsFpGroup`; `|Gamma|` is the image of the tube loop group
in that action; "choices" is the number of distinct achievable tube images
per bad point; "tuples" counts simultaneous choices whose join is
transitive.

F1. (ALL) reading refuted for a no-fold curve. C/295's curve
`(-5t^4-2t, 4t^5+t^2)` is no-fold (`q' = -t p'`); the reviewed C/295--296
countercontrol (all cusp images aligned to `S_{123} < S_5`) is reproduced
by the pipeline: `c295_gap.log`, index-5 action, `|Gamma| = 12`, choices
`[3,3,3]`, `6/27` transitive tuples. Target restated as (EXISTS-BAD).

F2. Low-degree no-fold curves (all with ordinary cusps and ordinary nodes,
finite birational, checked by `profile.py` and by the braid types):
`A1: (t^4+t^2+t, 24t^5+20t^3+15t^2)`, `A2: (t^4+2t^2+t, ...)`,
`A3: (t^4-t^2+t, ...)` (non-symmetric, discriminant type `q' = 30 t p'`),
`F4: (t^4-t^2, 12t^5-10t^3)` (decomposable `p`, imprimitive `D_4`
sheet monodromy, two cusps on one vertical line), `E5: (t^5+t^2+t,
5t^6+4t^3+3t^2)` (`n=5`), `D7: (t^4+t, 80t^7+...)` (`A_0` cubic),
`deep414` (C/deepest-rotational), `G_fold` (fold control). Groups:
`D7`, `deep414`, `G_fold` have `G = Z` (simplified presentation empty on
one generator), so the target is vacuous for them; the discriminant-type
curves have `G ->> S_{n+1}` (root cover) and nonabelian `G`.

F3. Finite-quotient search for an (EXISTS-BAD) failure: for every
transitive action on cosets of a subgroup of index `<= 6` (A1, A2, A3,
F4, E5, c295) and `<= 8` (A1, F4, c295), and every base sheet `j0`, some
simultaneous tube choice is transitive with full image. No failure found
(`*_gap.log`, `*_gap_idx8.log`).

F4. Fibre-level falsification of the naive mechanism: the star-of-disks
lemma fails in the free group (section 4 of `02-result.md`, exact `S_3`
control; and 4558 star tuples of `A1` with free-group index `!= 1` in
`A1_fibre.log`).

F5. Basing control: far-based standard factors of `A3` do not enumerate
to index 1 (limit `4*10^5`), chain/tube-based ones do (index 1 in `F_4`).

F6. Wrong-frame control: rewhiskering ALL local groups by one non-tube
word is a global conjugation and cannot change generation; the meaningful
wrong-frame control is C/295's own (one group rewhiskered by a tube loop
in a different direction, images aligned), reproduced in F1. The
`nofold_words.g` option `wrongframe` applies a non-tube conjugation to
every group and is therefore NOT a valid control; it is kept only as a
consistency check (index unchanged).

F7. Basis dependence: Hurwitz-moved geometric bases of `A1` (moves 1..5,
1+2+3+4+5): chain-based standard factors generate `F_4` and `G` for every
base sheet; the twice-moved basis (move 2 twice) does not enumerate to
index 1 within `4*10^5` cosets in either group, although its far-based
factors do (`hurwitz_chain.log`). The residual (CLEAN-CHAIN) is therefore
an existence statement over bases, not a statement about all bases.

F8. `H3` (`p = t^5+5t^3`, `(3,4)` unibranch point at `t=0` plus two `A2`
cusps): no (EXISTS-BAD) failure up to index 6; `H = G` proved for tube
paths `[[1],[1],[1,-4]]` (`H3_gap.log`, receipt section 8).
