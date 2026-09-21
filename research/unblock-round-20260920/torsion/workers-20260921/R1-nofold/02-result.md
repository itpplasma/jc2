# R1 no-fold same-tube generation: exact reduction, closed examples, and the residual bridge

21 September 2026. Fable/Claude worker packet, AUTHOR level. Directory
`research/unblock-round-20260920/torsion/workers-20260921/R1-nofold/`.
Companion: `01-target-and-bridge.md` (target, falsification log),
`README.md` (provenance), `receipt.txt` (every command and output).

Summary of what is proved here (author level, exact):

* (S1) An exact combinatorial model of the tube-whiskered bad local groups
  inside the affine Zariski--van Kampen presentation (section 1).
* (S2) The universal (ALL) reading of the target is false for a no-fold
  curve (C/295's curve is no-fold); the target is the existential (BAD)
  reading (section 2).
* (S3) For EVERY finite polynomial `p` the cluster hypergraph of a geometric
  basis is a hypertree, and a monodromy re-rooting makes all clusters pass
  through the base sheet with pairwise disjoint complements (section 3).
  This removes the combinatorial half of the producer for all no-fold
  curves.
* (S4) The fibre-level "star of disks generates" lemma is FALSE in general
  (exact free-group control); so (S3) alone does not close the target
  (section 4).
* (S5) Reduction: with the hypertree tube paths, the tube-whiskered bad
  groups generate, in `G`, the conjugate of the CHAIN-BASED standard
  local factors. Hence (BAD) follows from fibre-level generation of the
  standard chain configuration for ONE system of base paths (section 5).
* (S6) Exact closed instances: for seven explicit no-fold curves (n=4,5;
  including the C/295 discriminant curve and a decomposable `p`), coset
  enumeration proves `H = G` for explicit tube paths; C/284--285 then
  excludes each as a complete irreducible Keller nonproper divisor with
  `mu>1` (section 6). The `E6`-point curve `H3` is included; the `A4`-cusp curve
  `H1` (`p = t^4+4t`, `q' = (21/2)(t-3)(t+1)^2 p'`) timed out in Sage's
  braid monodromy (900 s) and is reported as not run.
* (S7) The residual bridge is a single fibre-level geometric statement
  (section 7).

## 1. Exact model of tube-whiskered local groups

Setting. `C` complete irreducible, `t -> (p(t), q(t))` finite birational,
`n = deg p`. The `x`-projection `pi_x: C -> A^1` is finite (p monic up to a
constant), so `F(x,y) = Res_t(p-x, q-y)` is monic of degree `n` in `y`
and the affine Zariski--van Kampen theorem applies with no vertical
asymptote and no relation at infinity:

    G = pi_1(A^2 \ C, far) = F_n / << g^{-1} (g . beta) : beta in M_B >>,

`F_n = pi_1(L_{x0} \ C, far)` free on the fibre meridians `g_1..g_n`,
`M_B < B_n` the braid monodromy group of a geometric basis, acting on `F_n`
by the (right) Artin action. (Sage convention: `g_1 . s_1 = g_1 g_2 g_1^-1`,
`g_2 . s_1 = g_1`.) The critical values are the images of the bad points
(roots of `p'`, no-fold) and of the nodes.

1.1 Local factors. Each geometric-basis braid decomposes (Sage
`conjugate_positive_form`) as a product of commuting conjugates
`gamma alpha gamma^-1` of positive local braids `alpha` supported on
consecutive strands `D`; `alpha = s^2` for a node, `s^3` for an `A2` cusp,
`(s_a s_{a+1})^4`-type for `E6`, etc. Define the LOCAL FREE FACTOR

    X = F(D) . gamma^-1  (image of the standard free factor of D),

the fibre group of the transported local disk, far-based. It is
`beta`-invariant. Its `G`-image is the local group of that singular point
with the geometric-basis (ZvK) connector. The cluster `S subset [n]` is the
set of sheets `j` such that `X` contains a conjugate of `g_j`.

1.2 Canonical rebasing. For `j in S` there is a UNIQUE conjugate of `X`
containing `g_j`; call it `X^{(j)} = v_j^-1 X v_j` (`X` contains
`v_j g_j v_j^-1`). Uniqueness: `X` is a free factor and a conjugate of a
basis element of a free factor lying in that factor is conjugate inside
it. Consequently `X^{(j)}` depends only on the braid piece and `j`, not
on the factorization `gamma`.

1.3 Monodromy cocycle. For `beta in M_B` and each `j`,
`g_j . beta = c_{beta,j} g_{pi_beta(j)} c_{beta,j}^-1` with
`c_{beta,j} in F_n` unique modulo right powers of `g_{pi(j)}`. In `G`:
`c_{beta beta', j} = c_{beta,j} c_{beta', pi_beta(j)}` and
`c_{beta^-1, pi_beta(j)} = c_{beta,j}^-1` (use `y . beta = y` in `G`).
The permutation `pi_beta` is the sheet monodromy of `p`.

1.4 Tube frame. Fix a base sheet `j0`, the normal circle around it in
`L_{x0}`, `b_0` on it, and the descent `alpha_0` from `far` to `b_0`
(C/284 section 2). A tube path from `b_0` to a bad point `y_t` projects to
a path in `A^1_x` from `x_0` to near `x_t` along which sheet `j0`
continues into the cluster of `y_t`; conversely every base path `lambda .
delta_t^{std}` with that property lifts to a tube path. Transporting the
local vertical disk back along it and using the C/284 tube description
(the tube path is homotopic rel endpoints in `V` to the transport of the
small circle point along the strand), one obtains in `G`:

    K_t(tube path) = c K_t^{(j')} c^{-1},   c = c_{beta, j0},
    beta the braid word of the base loop, pi_beta(j0) = j' in S_t.  (1.1)

In particular `K_t(tube) contains g_{j0}` (since `c g_{j'} c^-1 = g_{j0}`
in `G`), rewhiskering by a tube loop conjugates by
`Gamma = { c_{beta,j0} : pi_beta(j0) = j0 }`, a subgroup of `C_G(g_{j0})`
(this is C/284's peripheral group modulo the base meridian), and the
achievable tube images at `y_t` are exactly `c_0 Gamma`-conjugates of the
finitely many `K_t^{(j')}`, `j' in S_t`.

Checker consistency (exact, GAP): in every low-index transitive action
`rho` of every curve below, `rho(Gamma)` centralizes `rho(g_{j0})`,
`rho(g_{j'}) in rho(K_t^{(j')})`, and the transported groups contain
`rho(g_{j0})`; the C/295 (ALL)-failure is reproduced verbatim: in the
`S_5` root action `|rho(Gamma)| = 12 = |S_2 x S_3|`, three achievable
images per cusp, exactly `6/27` simultaneous choices transitive.

## 2. The (ALL) reading is dead; the target is (BAD)

C/295's curve `t -> (-5t^4-2t, 4t^5+t^2)` has `p' = -2(10t^3+1)` and
`q' = -t p'`, so every `p`-critical point is a cusp: it is a no-fold curve
in the sense of the target, with `k=3` ordinary cusps and `N=3` ordinary
nodes. C/295--296 (reviewed) exhibit a tube connector system whose bad
images generate only `S_{{1,2,3}} < S_5`. Reproduced in
`c295_gap.log`. Hence the universal reading is refuted for the no-fold
class, and the live target is (EXISTS-BAD) of `01-target-and-bridge.md`.

## 3. Hypertree re-rooting: the combinatorial star always exists

3.1 Cactus/hypertree. Let `S` be the closed star of the geometric basis
(arms from `x_0` to the critical values). `p^{-1}(S) subset A^1_t` is a
connected graph with Euler characteristic
`n + sum_c |p^{-1}(x_c)| - r n = n - sum_{t}(m_t - 1) = n - deg p' = 1`,
hence a tree (connectivity: `p^{-1}(A^1 \ S)` is a connected annulus
because the monodromy at infinity of a polynomial is an `n`-cycle). Its
white vertices are the `n` sheets, its black vertices the critical
points `t` (after deleting the leaves at non-critical preimages), and `t`
is adjacent exactly to its standard cluster `S_t^{std}` (`|S_t| = m_t`).
Therefore the hypergraph `H_p = ([n], {S_t^{std}})` is a hypertree: its
incidence graph is a tree, two hyperedges share at most one vertex, and
every sheet lies in some hyperedge. In the no-fold case every black
vertex is a bad point.

3.2 Achievable clusters. Along a tube path (equivalently a base path
`lambda . delta_t^{std}` whose sheet monodromy carries `j0` into the
cluster) the transported cluster is `pi^{-1}(S_t^{std})` for
`pi = pi_lambda in M`, `M < S_n` the monodromy group of `p`. Thus the
achievable clusters of `y_t` are the `M`-orbit of `S_t^{std}`,
intersected with the sets containing `j0`.

3.3 Lemma (re-rooting). For every finite polynomial `p`, every geometric
basis and every base sheet `j0`, there are `pi_t in M` with
`j0 in pi_t(S_t^{std})` for all bad `t` and
`pi_t(S_t^{std}) \ {j0}` pairwise disjoint, covering `[n] \ {j0}`.

Proof. Maintain a family `T_t = pi_t(S_t^{std})` which is a hypertree on
`[n]` (initially `pi_t = 1`). While some `T_i` misses `j0`, pick one whose
unique hypertree path to `j0` has length one: `T_i` meets a hyperedge
`T_1 ∋ j0` in exactly one vertex `j_1 ≠ j0`. Let `c` be the critical value
of the black vertex `t_1` of `T_1` and `sigma = pi_{lambda_c}` the
monodromy of the standard loop around `c`; its restriction to `T_1` is the
`m_1`-cycle of the local monodromy, so `sigma^r(j_1) = j0` for some `r`.
Let `Br` be the branch of the hypertree beyond `j_1` through `T_i` (all
hyperedges whose path to `j0` passes through `j_1` and then `T_1`); its
vertex set `V_Br` meets `T_1` only in `j_1`, and every hyperedge over `c`
that contains a vertex of `V_Br \ {j_1}` lies in `Br`. Replace `pi_t` by
`sigma^r pi_t` for `t in Br` only. Then `sigma^r` fixes the vertices of
`V_Br` outside the clusters over `c`, permutes each cluster over `c` that
lies in `Br` within itself, and sends `j_1` to `j0`; so the new family is
the old hypertree with the branch `Br` re-attached to `T_1` at `j0`
instead of `j_1`, again a hypertree, all vertices still covered, the
number of hyperedges containing `j0` increased by one, and every new
`pi_t` still in `M`. Iterate. When all hyperedges contain `j0`, the
hypertree property forces pairwise intersections `{j0}` and the covering
property gives the partition. QED.

Because `Sigma_t (m_t - 1) = n - 1`, the star partition is the only
combinatorics compatible with fibre-level generation (a puncture outside
all disks has zero winding for every generated loop), so 3.3 removes the
entire combinatorial obstruction for every no-fold member, including
decomposable `p` (imprimitive `M`) and multiple critical points over one
critical value. The re-rooting loops are products of standard loops
around bad critical values, hence actual tube loops.

## 4. Control: a fibre-level star of embedded disks need not generate

Let `j0, j1, j2` be three punctures, `e_1, e_2` disjoint arcs from `j0`,
`s_1, s_2` the meridians along them, `T` the Dehn twist about a curve
enclosing `j1, j2` only. Then `a_2 := T^{-1}(e_2)` is an embedded arc from
`j0` to `j2`, the disks `nbhd(e_1)`, `nbhd(a_2)` form a star at `j0`, and

    H = < g_{j0}, s_1, delta^{-1} s_2 delta >,  delta = s_1 s_2,

is a PROPER subgroup of `F_3`: under `s_1 -> (12)`, `s_2 -> (23)` in `S_3`
its image is `<(12)>`. (Exact permutation check in `receipt.txt`; the
other handedness `T(e_2)` gives `s_1 s_2 s_1^-1` and does generate.) The
same phenomenon occurs in the actual curve `A1` below: with tube paths
`[], [], [3,4]` the three transported cusp disks have sheets
`{1,4},{1,2},{1,3}` (a star) and the free-group index is not 1
(`A1_fibre.log`, 4558 such star tuples found before the run was stopped),
while other star tuples do generate `F_4`. So fibre-level generation is a
GEOMETRIC property of the arcs (their relative winding), not of the
cluster combinatorics, and 3.3 alone does not close the target. Twists
by node monodromies (`s^2`) and by cusp monodromies (`s^3`) are trivial
in `G`, which is why such fibre-level failures can disappear in `G`; a
twist that is not a product of monodromies would not.

## 5. Reduction of (BAD) to the standard chain configuration

5.1 Chain-based standard factors. Order the bad points BFS along the
hypertree from `j0`: `t_1 ∋ j0`, and each later `t` attaches to the union
of the earlier clusters at exactly one sheet `j(t)`. Define recursively
`X_{t_1}^{ch} := X_{t_1}^{(j0)}`; for the sheets `j in S_{t_1}` let `m_j`
be the generator of `X_{t_1}^{ch}` conjugate to `g_j` (the disk-based
meridian); for a later `t` let `X_t^{ch}` be the unique conjugate of `X_t`
containing the already acquired `m_{j(t)}`, and acquire its other
disk-based meridians. `H^{ch} := < X_t^{ch} : t bad > <= F_n`.

5.2 Theorem (tube realization of the chain). Let the tube path of `t` be
the concatenation of the standard loops around the critical values of
the bad points on the hypertree path from `j0` to `t`, each raised to the
power carrying the entry sheet to the exit sheet (these are the
re-rooting loops of 3.3), followed by the standard path to `t`. Then in
`G`

    < K_t(tube) : t bad > = u H^{ch} u^{-1},

where `g_{j0} = u m_{j0} u^{-1}` with `m_{j0} in X_{t_1}` (`u` is the
far-to-disk access word of the first disk).

Proof. For a bad `t` over `c` and `j in S_t` write `g_j = u_j^{(t)} m_j^{(t)}
u_j^{(t)-1}` with `m_j^{(t)} in X_t`. The local braid acts on `X_t` as a
mapping class of the disk fixing its boundary, so
`m_j^{(t)} . lambda_c = w m_{sigma(j)}^{(t)} w^{-1}` with `w in X_t`, and in
`G` (where `u . beta = u`) the cocycle is
`c_{lambda_c^r, j} = u_j^{(t)} w u_{sigma^r j}^{(t)-1}`, `w in X_t`. For the
hypertree path `j0 -> j_1 -> ... -> j(t)` through `t_1, t_2, ...`, the
cocycle telescopes to
`c = u_{j0}^{(t_1)} w_1 tau_1 w_2 tau_2 ... u_{j(t)}^{(t)-1}` with
`w_i in X_{t_i}` and transition elements
`tau_i = (u_{j_i}^{(t_i)})^{-1} u_{j_i}^{(t_{i+1})}`, which conjugate the
`X_{t_{i+1}}`-based meridian of `j_i` to the `X_{t_i}`-based one. By (1.1)
`K_t(tube) = c X_t^{(j(t))} c^{-1} = u (w_1 tau_1 w_2 tau_2 ...) X_t
(...)^{-1} u^{-1}`, and induction along the chain shows that
`< K_{t_1}(tube), ..., K_t(tube) > = u < X_{t_1}^{ch}, ..., X_t^{ch} > u^{-1}`:
each `w_i` lies in the previously generated chain factor, and
`tau_1 ... tau_{i}` conjugates `X_{t_{i+1}}` to its chain-based version.
QED.

5.3 Corollary and a correction. (EXISTS-BAD) holds for `C` as soon as
`H^{ch}` (for SOME geometric basis) maps onto `G`, or onto every finite
quotient; in particular fibre-level generation `H^{ch} = F_n` for one
basis suffices, because every geometric basis yields, through 5.2, a
legitimate tube system. Only the FAR-based image `< X_t : t bad >` is
invariant under Hurwitz moves (`image(X . beta) = image(X)` in `G`); the
chain-based image is NOT: for the basis of `A1` obtained by applying the
Hurwitz move at position 2 twice, `H^{ch}` did not enumerate to index 1
in `F_4` or in `G` within `4*10^5` cosets, while the far-based factors of
the same basis still enumerate to index 1 (`hurwitz_chain.log`). So the
choice of basis is part of the producer; 5.2 realizes each basis' chain
configuration in the tube frame, and the residual (section 7) asks for
one clean basis.

5.4 Control (basing matters). For the curve `A3` the FAR-based standard
factors `< X_t : t bad >` do not enumerate to index 1 in `G` within
`4*10^5` cosets, while the chain-based `H^{ch}` has index 1 already in
`F_4` (`receipt.txt`, `StdGen`/`ChainFibre`). This is the actual-curve
form of C/285's basing control: the same local groups with the ZvK
far basing instead of the tube/chain basing can fail.

## 6. Exact closed instances (coset enumeration = proof)

For each curve below, `nofold_bm.sage` computed the braid monodromy of
the `x`-projection (Sage/sirocco, exact rational input), the bad pieces
(all `s^3`, i.e. ordinary cusps; nodes `s^2`), clusters and cocycles;
`profile.py` independently certifies finite birationality, the no-fold
property `p' | q'`, ordinary cusps at the roots of `p'`
(`Res(p', p''q'''-q''p''') != 0`) and ordinary nodes (squarefree residual
of the collision resultant, coprime to `p'`). `NoFoldProve(file, j0=1,
maxgam=0, ...)` then formed, for every choice of entry sheet `j' in S_t`,
the tube-whiskered group `c K_t^{(j')} c^{-1}` with `c` the cocycle of the
BFS transversal braid word from sheet 1 to `j'` (a product of standard
loops around bad critical values, i.e. an actual tube path), and ran
Todd--Coxeter for `G` over `H = < K_t >`.

    curve  (p, q)                                   n  k  N  G ->> ?   tuples  index
    c295   (-5t^4-2t, 4t^5+t^2)                     4  3  3  S_5        8/8    1
    A1     (t^4+t^2+t, 24t^5+20t^3+15t^2)           4  3  3  S_5        8/8    1
    A2     (t^4+2t^2+t, 24t^5+40t^3+15t^2)          4  3  3  S_5        8/8    1
    A3     (t^4-t^2+t, 24t^5-20t^3+15t^2)           4  3  3  S_5        8/8    1
    F4     (t^4-t^2, 12t^5-10t^3)  decomposable p   4  3  3  S_5        8/8    1
    E5     (t^5+t^2+t, 5t^6+4t^3+3t^2)              5  4  6  S_6       16/16   1
    H3     (t^5+5t^3, 10t^6+45t^4)  E6 point + 2 A2  5  3  4  S_6        8/12   1 (4 at limit)

("tuples": simultaneous choices of entry sheets with the BFS words that
gave index 1; for `H3`, whose `p'` has the double root `t=0` (a `(3,4)`
unibranch point, local braid `(s0 s1 s0)^2 s1 s0` on three strands), four
of the twelve BFS tuples did not finish within `5*10^4` cosets and are
left undetermined -- the BFS words of `nofold_words.g` need not telescope
along the hypertree, cf. 5.2; the chain-based factors of `H3` generate
`F_5` for every base sheet.) A coset table of index 1 is a proof that the displayed
words generate `G`; the words are explicit tube paths by (1.1) and 5.2.
Hence for each of these seven complete irreducible `A1`-normalized curves,
(EXISTS-BAD) holds, and by C/284 Theorem 4.1 with C/285's scope
(C/201--202, C/31, C/126 for the actual Keller source) none of them is the
complete nonproper divisor of a polynomial Keller map with `mu > 1`.
This is AUTHOR-level for the seven curves; the exclusion of the C/295 curve
is new (C/295 left (BAD) open for it). The curves `D7`, `deep414`,
`G_fold` have `G = Z`, so any single meridian generates and the same
consumer excludes them trivially (for `deep414` this recovers C/307's
conclusion without the rotational hypotheses).

Also observed (evidence, not used): the chain-based standard factors
generate the FREE fibre group `F_n` for all seven curves and all four or
five base sheets (`ChainFibre`), i.e. Sage's geometric basis puts the
standard cusp disks in clean position; see section 7.

## 7. Residual bridge, scope and controls

RESIDUAL (first open implication, strictly smaller than the input
target). By 5.3 the no-fold target (EXISTS-BAD) follows from:

> (CLEAN-CHAIN) For every no-fold `C` there is one system of base paths
> (equivalently one geometric basis) for which the standard cusp disks,
> chain-based along the cluster hypertree of 3.1, generate the fibre
> group `F_n` -- e.g. because the transported vanishing trees form an
> embedded tree in `L_{x0}` (clean attachments in the sense of C/293
> section 2).

Everything else in the chain -- combinatorial star (3.3), tube
realization (5.2), basis-to-tube-system correspondence (5.3), the
source consumer (C/284--285) -- is now exact. (CLEAN-CHAIN) is a purely
geometric statement about the braid monodromy of a polynomial-
parametrized curve with finite `x`-projection; it holds for Sage's
geometric basis in every tested example (seven curves, all base sheets,
and five single Hurwitz moves plus one composite move of `A1`), and it
fails to enumerate for one twice-moved basis of `A1`. Its `G`-level
weakening (the image of `H^{ch}` in `G` is not in a proper finite-index
subgroup) is what is actually needed; it depends on the basis.

SCOPE. Removed: the combinatorial obstruction for the whole no-fold class
(all `n`, all cluster multiplicities, decomposable `p`, several critical
points per critical value); the seven explicit curves above and every
no-fold curve with `G = Z`. Not removed: the universal no-fold producer
(CLEAN-CHAIN).

CONSUMER. C/284 Theorem 4.1 + C/285 (common retained set for every tube
system; source Euler `sum n_i = (k-1)d+1` forces a common fixed retained
sheet) composed with C/201--202, C/31, C/126: a jointly transitive
tube-whiskered bad family is impossible for `mu > 1`. The tube paths of
5.2 are literally C/284's `tau_i` (paths in `P` over `C^o`, through no
node), so 5.2 feeds (4.1) directly.

MUTATION CONTROLS. (i) Frame: C/295's aligned tube system for `c295`
(reproduced) shows the universal (ALL) version fails. (ii) Basing: for
`A3` the far-based standard factors do not enumerate to index 1
(`4*10^5` cosets) while the chain-based ones do -- the ZvK far basing is
not the tube basing (C/285's control on an actual curve). (iii)
Fibre-level: the star-of-embedded-disks lemma is false (section 4,
`S_3` control), so 3.3 cannot be consumed at the fibre level without the
geometric input. (iv) Basis: the chain configuration of the twice-Hurwitz-moved basis of
`A1` does not enumerate (5.3), while its far-based image does; a proof of
(CLEAN-CHAIN) must pick the basis, not assume every basis works. (v)
No-fold hypothesis: for `G_fold` (`p` with a fold
at `t=2`, two cusps) the hypothesis fails but `G = Z`; the fold
obstruction is C/303's (no attachment edge at a fold is available in
general), and 3.3 uses that every black vertex of the cactus is bad.

NON-CLAIMS. No universal no-fold theorem; no statement for fold members;
no multibranch bad points; no claim that far-based standard factors
generate in general (they can fail, ii); no claim that every geometric
basis is clean; no claim beyond (EXISTS-BAD) for the seven curves (in
particular no `H = G` for arbitrary tube systems); no Keller-source
construction; no JC2 statement.
