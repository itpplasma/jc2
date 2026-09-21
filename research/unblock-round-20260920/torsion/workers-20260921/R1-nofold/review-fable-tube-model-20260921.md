# Independent review: R1-nofold tube model (formula (1.1), re-rooting lemma, tube realization, c295 instance)

2026-09-21. Fresh hostile reviewer (no prior context, Opus). Reviewed
candidate: `02-result.md` of this directory (author packet, Fable/Claude),
with `01-target-and-bridge.md`, `README.md`, `nofold_words.g`,
`nofold_test.g`, `nofold_bm.sage`, `hurwitz_data.sage`, frozen `*_data.g`.
Consumers named by the coordinator: R1-clean-chain, R1-no-fixed-sheet
(whose `(3,8)` exclusion failed review exactly at this bridge),
R1-straight-arm, R1-fold-inclusive. JC2 is OPEN; nothing below is a JC2
statement. Reviewer files: this note, `check_review_tube_model_fable.py`,
`review-fable-tube-model-20260921-receipt.txt`. No packet file was edited.

## Frozen inputs

HEAD at review start `37e23a38e83f21f4c302f2c9d589a3ea1e486f56`; the
shared checkout advanced to `819645a547331b29abbce8d1a1e19b996af2d704`
during the review; every blob below was re-hashed unchanged at receipt
time. `git hash-object` (blob SHA-1) of every file relied on:

    41b3549d 02-result.md            0b31b021 01-target-and-bridge.md
    be4fdace README.md               8e809482 nofold_words.g
    b00aca84 nofold_test.g           90e3ed95 nofold_bm.sage
    a232bb86 hurwitz_data.sage       cfaf7c5c c295_data.g
    199461b1 F4_data.g               d4c2cbf6 E5_data.g
    c951e7d8 A1_data.g               5e0d7614 H3_data.g
    131c5da5 chain_std_prove.log     31b111c1 c295_gap.log
    1ce79654 receipt.txt             c9c82e35 profile.py
    5b6ef6cf C/284-heavy-r1-tube-frame-repair.md
    3a7fc90f C/285-luna-review-heavy-r1-tube-frame-repair.md
    acd82cf0 R1-no-fixed-sheet/review-luna-51b82ecf/review.md
    e352bebd check_review_tube_model_fable.py (this review's checker)

Full 40-character hashes, tool versions (Sage 10.9 with sirocco, GAP
4.16dev, Python 3.14), commands and verbatim outputs are in the receipt.
Scratch: `/mnt/storage/claude-scratch/jc2/review-tube-model/`.

## VERDICTS

| Claim | Verdict | Justification |
| --- | --- | --- |
| (a) Exact model, formula (1.1) (section 1) | **PASS-WITH-SCOPE** | Reconstructed with a complete proof (section 2 below): rigid bundle trivialisation, triviality of the far lift (finite `x`-projection), malnormality for the unique conjugate, and the cocycle composition in `G`. Scope: base paths are products of geometric-basis loops (every tube path is homotopic in `P` to such a lift), the tube is the vertical-circle bundle over the compact neighbourhood of the projected paths (a normal bundle over all of `C^o` exactly in the no-fold case), and "the braid of the base loop" is read in Sage's right-action convention (the opposite orientation/ordering convention changes only which base loop a word names, never the validity). The node-detour countercontrol requested by the coordinator does not exist: the two detours differ by the tube loop around the node point, whose cocycle is the other node meridian, and the model already contains it (verified on c295). |
| (b) Hypertree re-rooting lemma 3.3 | **FAIL-WITH-SCOPE** | The written proof is invalid: it applies the un-conjugated standard-loop cycle `sigma = pi_{lambda_c}` to an already re-rooted hyperedge `T_1 = pi_{t_1}(S^{std})`, on which `sigma` is not the local cycle; the packet's own curve F4 with `j0 = 1` breaks the procedure at its second step (section 3). The statement itself survives as CONDITIONAL/empirical: the 5.2 tube system realises the star on all seven frozen curves and every base sheet, and on 19981 random abstract configurations (up to 7 sheets, several bad points per critical value) with zero failures; 3.1's connectivity step also needs a one-line Alexander-duality repair. Nothing downstream (5.2, 5.3, section 6) uses 3.3. |
| (c) Tube-realization theorem 5.2--5.3 | **PASS-WITH-SCOPE** | The telescoping is exact in `G` (it only uses `w.beta = w` in `G` and the disk-based rebasing), verified by hand and on c295 in seven finite quotients; the theorem needs neither 3.3 nor the no-fold hypothesis for its algebra and holds for every geometric basis. Corrections: with 5.1's definition the identity is `<K_t(tube)> = H^ch` (the displayed `u`-conjugation is a slip, harmless for generation); "generate `G`" is not needed, a jointly fixed-point-free image in the actual source action suffices, which "not in a proper finite-index subgroup" implies; section 4's "star of embedded disks" control is misdescribed (its arcs cross; a genuine embedded star always generates by van Kampen), so 3.3 is insufficient for the right reason but the stated counter-example is not a star. |
| (d) c295 instance | **PASS** | The frozen `c295_data.g` is regenerated field-for-field from `(-5t^4-2t, 4t^5+t^2)`; the packet's `NoFoldProve` replays verbatim (index 1 for all 8 tuples); my own words `c v^{-1} X_t v c^{-1}` for the packet tuple `[[1],[1],[1,3]]` and for the 5.2 chain tuple `[[],[1],[1,3]]` enumerate to index 1, and each word is the cocycle of an explicit product of geometric-basis loops carrying sheet 1 into the cluster (Artin action reconstructed from `rels`, agreement mod relators in all nine transitive actions of index `<= 8`). Scope: same Sage/sirocco library as the author (not an independent braid-monodromy validation); the singularity profile is doubly certified (SymPy profile plus braid piece types `s^3`, `s^2`). |

Bonus (evidence, reviewer-run): the 5.2 tube systems built from the frozen
data give index 1 in `G` for all seven curves and all base sheets, including
H3 for all five base sheets (the packet left four H3 tuples undetermined).

## 1. The model in the reviewer's words

`C = {F = 0}`, `F = Res_t(p - x, q - y)` monic of degree `n` in `y`, so the
`x`-projection is finite and the affine Zariski--van Kampen presentation
`G = F_n / << g_j^{-1}(g_j . beta) : beta in M_B >>` is based at `far`
(`|y|` large in `L_{x0}`). For a loop `lambda` in `A^1_x \ Disc` with braid
`beta`, `g_j . beta = c_{beta,j} g_{pi(j)} c_{beta,j}^{-1}` in `F_n` with
`c` unique modulo right powers of `g_{pi(j)}`. A bad point `t` over `x_t`
has a positive local braid `alpha` on consecutive strands `D`, `beta_t =
gamma alpha gamma^{-1}`, local free factor `X_t = F(D) . gamma^{-1}`,
cluster `S_t`, and `K_t^{(j)} = v_j^{-1} X_t v_j` the unique conjugate
containing `g_j` (`j in S_t`). The claim (1.1): the C/284 local group of
`t` whiskered by the tube path lying over the base path `lambda .
delta_t^{std}` (sheet `j0` continued along `lambda` to `j' = pi_beta(j0)
in S_t`) equals `c_{beta,j0} K_t^{(j')} c_{beta,j0}^{-1}` in `G`.

## 2. Claim (a): reconstruction of (1.1)

2.1 Local group. `B_t` a polydisc neighbourhood of `y_t`, `x'` near `x_t`,
`D'` the local vertical disk in `L_{x'}` containing the `m_t` strands of the
branch, `b_t` on the small vertical circle around the strand `j'` inside
`D'`. `pi_1(B_t \ C)` is generated by the fibre meridians `F(D')` because
the horizontal lift of the loop around `x_t` at `partial D'` bounds the
disk `partial D' x Delta` in `B_t \ C` (choose the polydisc with the branch
inside `|y - y_t| < r` over `Delta`). So the C/284 group `K_t` is the image
of `F(D', b_t)` under the whisker. This uses only that `y_t` is unibranch
of arbitrary type (E6 in H3 included).

2.2 Tube path = horizontal lift. Over a base path avoiding `Disc`, the
punctured fibres form a locally trivial bundle; choose a trivialisation
that translates a small disk around each puncture rigidly along its strand
and fixes `far`. The tube path over the continued sheet is, up to a rotation
on its normal circle (a power of the meridian, absorbed by the "mod right
powers" ambiguity and by `g_{j'} in K_t^{(j')}`), the horizontal lift of the
base path at `b_0`. The vertical circles form an honest normal circle
bundle wherever `C` is transverse to the vertical direction: everywhere on
`C^o` in the no-fold case, and over the compact neighbourhood of the
projected paths in general (C/284 section 2 asks for no more).

2.3 Proof of (1.1). (i) `lambda` trivial: transport of `F(D', b_t)` back
along `delta^{std}` in this trivialisation is `F(D_t, b'_0)`, the group of
the transported vanishing disk based on the small circle of `j'`; whiskered
through the standard spoke of `g_{j'}` it is a conjugate of `X_t` containing
`g_{j'}`, hence `K_t^{(j')}` by uniqueness. Uniqueness: a free factor `X` is
malnormal in `F_n`, so if `X ∋ v g v^{-1}` and `X ∋ u g u^{-1}` then
`u^{-1} v in v^{-1} X v` and the two conjugates coincide (packet 1.2 is
correct; it also shows `X^{(j)}` is independent of the factorisation
`gamma`, since the centraliser of `alpha` preserves the disk `D` up to
isotopy). (ii) `lambda` nontrivial: with `h_lambda` the monodromy
homeomorphism and `L_{b_0}` the horizontal lift at `b_0`, the standard
homotopy in `V` gives `delta = L_{b_0} . h_lambda(delta) . L_{b_0}^{-1}` for
every fibre loop `delta` at `b_0`; the horizontal lift at `far` is
null-homotopic in `V` (no vertical asymptote: `F` monic in `y`, so
`{|y| = R} x lambda` avoids `C`). Hence the loop `alpha_0 . L_{b_0} .
alpha'^{-1}_0` (spoke of `j0`, tube over `lambda`, inverse spoke of `j'`)
equals `(alpha_0 . beta) alpha'^{-1}_0 =: c'` in `G`, and `g_{j0} . beta =
c' g_{j'} c'^{-1}` in `F_n`, so `c' = c_{beta,j0}` modulo right powers of
`g_{j'}`. Composition: `c_{beta beta', j} = (c_{beta,j} . beta')
c_{beta', pi_beta j}` in `F_n`, `= c_{beta,j} c_{beta', pi_beta j}` in `G`
because every `w . beta' = w` in `G` (the relator set for a generating set
of `M_B` already contains `w^{-1}(w . beta)` for all `w`, `beta in M_B`, by
induction on word length); the inverse rule follows. The direction
convention was checked against Sage: `g_1 . s_1 = g_1 g_2 g_1^{-1}`,
`g_2 . s_1 = g_1`, `(x . a) . b = x . (ab)` on 50 random pairs. The
packet's `Cocycle` reproduces the true `F_n` cocycle of nine braid words,
all four sheets, modulo right meridian powers in all nine transitive actions
of `G(c295)` of index `<= 8` (receipt B, `[core]`). Fibre-level check: the
unique conjugate of `X_t . beta^{-1}` containing `g_{j0}` (the honest
transported-disk group) has the same image as `c K_t^{(j')} c^{-1}` in all
nine quotients.

2.4 Tube loops. Every path in `P` from `b_0` projects to a path in `C^o`,
which can be pushed off the finite set of points of `C^o` over `Disc`;
so every tube path is homotopic in `P`, up to normal rotation, to the lift
of a base path in `A^1_x \ Disc`, and the tube loop group modulo the base
meridian is exactly `Gamma = {c_{beta,j0} : pi_beta(j0) = j0} <= C_G(g_{j0})`
(the inclusion is the relator `g_{j0} = g_{j0} . beta`). Consistency checks
(receipt B): for a fixed sheet `j`, `c_{beta_i,j}` is trivial mod `g_j` in
every quotient iff `j` lies outside every local disk over that critical
value (geometrically, the tube loop is a small loop around a smooth point of
`C^o`), and for a node sheet the node-loop cocycle is the other node
meridian mod `g_j` (the boundary torus of the node: the loop along branch
`a` around the node point is the meridian of branch `b`).

2.5 Passing near critical values and nodes; countercontrol attempt.
Singular points of `C` lie over `Disc`; a base path in `A^1_x \ Disc` (the
last segment stops at `x' != x_t`) therefore lifts on any sheet to a path in
`C^o`; a tube path never has to detour. The coordinator's suggested
countercontrol (base sheet passing over a node, forced detour, node meridian
entering) is exactly the situation of 2.4: a detour left or right of `x_N`
is itself a base path, the two detours differ by the tube loop around the
node point, and that loop's class is the other node meridian, which (1.1)
already produces through `c_{beta_N, j}`. I could not construct a tube path
whose induced conjugation differs from the `x`-plane cocycle; the only
freedom outside the model is the normal rotation, absorbed by `g_{j'} in
K_t^{(j')}`. Hidden assumptions made explicit: `alpha_0` is the standard
spoke of `g_{j0}` (any other descent is a global conjugation), the
geometric basis of `L_{x0}` is a system of spokes from `far`, and the piece
decomposition (`conjugate_positive_form`) matches the vanishing disks up
to isotopy (the canonical reduction system of `beta_t` contains
`partial D_t`, so the cluster and the conjugacy class of `X_t` are
determined by the braid).

## 3. Claim (b): hypertree and re-rooting (section 3 of the packet)

3.1 Hypertree (3.1). The count `chi(p^{-1}(S)) = n + sum_c |p^{-1}(c)| -
rn = n - deg p' = 1` is right. The stated connectivity argument ("the
complement is a connected annulus") does not prove connectivity of
`K = p^{-1}(S)`: two disjoint arcs also have connected complement. Repair:
`C \ K = p^{-1}(A^1 \ S)` is a connected unbounded `n`-sheeted cover of an
annulus (monodromy at infinity an `n`-cycle), so by Alexander duality
`b_1(K) = #(bounded components of the complement) = 0`; `K` is a forest with
`chi = 1`, hence a tree. The hypertree conclusions (hyperedges = standard
clusters, pairwise intersections of size `<= 1`, every sheet covered) then
follow as stated, for every geometric basis (a star up to a plane
homeomorphism).

3.2 Re-rooting (3.3): the written proof is wrong. It takes `sigma =
pi_{lambda_c}` for the black vertex `t_1` of the hyperedge `T_1 ∋ j0` and
asserts that `sigma` restricts to the `m_1`-cycle on `T_1`. After an
earlier step has replaced `pi_{t_1}` by a nontrivial permutation, `T_1 =
pi_{t_1}(S_{t_1}^{std})` is no longer the standard cluster and `sigma`
cycles `S_{t_1}^{std}`, not `T_1`. Explicit failure on the packet's own
curve F4 (`braid_perm[1] = (1 3)(2 4)` with cusps `{1,3}`, `{2,4}` over one
critical value, `braid_perm[4] = (2 3)` with cusp `{2,3}`), `j0 = 1`:
step one moves `{2,3}` and `{2,4}` by `(13)(24)` to `{1,4}`, `{2,4}`; step
two must re-root `{2,4}` through `{1,4}` at `j_1 = 4` using the loop of the
cusp `{2,3}`, whose standard monodromy `(2 3)` fixes 4 forever ("no
power"). The smallest abstract instance is the same shape (4 sheets,
hyperedges `{1,0},{0,2},{3,2}`, the outer two over one value, `j0 = 1`),
and the failure also occurs with one bad point per critical value (7
sheets, hyperedges `{2,0,1},{3,4,1,5},{6,5}` with cyclic orders as listed,
three distinct values, `j0 = 0`: 1453 of the 14070 single-point trials
fail), so it is not a multiple-point artefact. Exact repair of the step: use the conjugated loop `pi_{t_1}
lambda_c pi_{t_1}^{-1}` (still a product of standard loops around bad
critical values, hence still a tube loop); with this change the procedure
terminated with a star in all 19981 root/configuration trials (receipt B,
`[3.3]`), but a proof that the "phantom" sets `pi_{t_1}(S_{t'}^{std})` of
other bad points over `c` never break the hypertree is still missing.

3.3 Status of the statement. The 5.2 tube system (loops along the standard
hypertree path, each raised to the power carrying entry to exit sheet)
produces transported clusters `pi^{-1}(S_t^{std})` that form a star at
`j0` on all seven frozen curves for every base sheet (receipt B, `[5.2]
... star true`) and on all 19981 abstract trials (0 failures). So the
re-rooting statement is very likely true with 5.2's construction as the
proof, but no proof is on record: (S3) "removes the combinatorial half" is
downgraded from exact to CONDITIONAL. The counting remark after 3.3 (a star
partition is forced by `sum(m_t - 1) = n - 1`) is correct.

## 4. Claim (c): tube realization 5.2 and corollary 5.3

4.1 Telescoping. With `g_j = u_j^{(t)} m_j^{(t)} u_j^{(t)-1}`, `m_j^{(t)} in
X_t` the disk-based meridian, the local braid maps `m_j^{(t)}` to an
`X_t`-conjugate of `m_{sigma j}^{(t)}` (Artin action of `alpha` on `F(D)`
transported by `gamma`; when several pieces sit over `c` the other pieces
contribute conjugators that are trivial in `G`, which is all that is
needed), so `c_{lambda_c^r, j} = u_j^{(t)} w u_{sigma^r j}^{(t)-1}` in `G`
with `w` in the image of `X_t`; the concatenation along the hypertree path
telescopes exactly as displayed, and the induction (each `w_i` lies in the
previously generated chain factor, `tau_1 ... tau_i` conjugates
`X_{t_{i+1}}` to the chain-based factor by uniqueness of the conjugate
containing the acquired meridian) is valid. Verified on c295, `j0 = 1`, in
the seven transitive actions of index `<= 6`: each `K_t(tube)` is
conjugate to `X_t^{ch}` by an element of the image of the previously
generated chain group (receipt B, `[5.2] telescoping`).

4.2 Slip. 5.1 defines `X_{t_1}^{ch} := X_{t_1}^{(j0)}`, which already
contains `g_{j0}`; with that definition the identity is `<K_t(tube)> =
H^{ch}` and the displayed `u H^{ch} u^{-1}` (`u` the far-to-disk access
word) is a double conjugation. `ChainFibre` in `nofold_words.g` implements
5.1 (`mer[j0] := g_{j0}`), so the computed objects are the right ones;
generation is unaffected.

4.3 Bases and hypotheses. 5.2 does not use 3.3 (it constructs its own
loops) and does not use the no-fold hypothesis in its algebra; it holds
for every geometric basis, and the tube paths are lifts of products of that
basis' loops, so 5.3's "for SOME geometric basis" is legitimate. The
`H^{ch}` -> every-finite-quotient variant of 5.3 is also right (if `H` lies
in a proper finite-index `U`, it lies in `U/core` of the finite quotient
`G/core(U)`). The claimed non-invariance of the chain image under Hurwitz
moves (A1hw2p2) rests on a coset-enumeration limit, not a proof; it is
evidence only.

4.4 Is "generate `G`" needed? No. C/284 Theorem 4.1 gives a point of `R`
fixed by every `rho(K_i)`; the contradiction with `mu > 1` needs only that
the tube-whiskered bad groups have no common fixed point in the actual
source action `rho` (degree `mu`, transitive). "Not contained in any proper
finite-index subgroup" implies this and moreover transitivity of `H` in
every transitive finite action (an `H`-orbit's set-stabiliser has finite
index). Index-one coset enumeration is a clean sufficient certificate; a
weaker certificate would be `H` not inside any subgroup of index exactly
`mu`, which needs `mu` and is not what the packet uses.

4.5 Section 4 control is misdescribed. `<g_{j0}, s_1, delta^{-1} s_2
delta>` is indeed proper in `F_3` (image `<(12)>` in `S_3`), but the arcs
`e_1` and `T^{-1}(e_2)` are not disjoint: `T^{-1}(e_2)` winds once around
the twist annulus and crosses the radial segment `e_1 ∩ A`, and the
intersection is essential (if the disks formed a genuine star at `j0`, van
Kampen on the union, a regular neighbourhood of an embedded tree containing
all three punctures, would force generation of `F_3`). Correct statement:
a COMBINATORIAL star (clusters through `j0` with disjoint complements) need
not generate; a GEOMETRIC star (transported vanishing trees forming an
embedded tree, C/293's clean attachments) always does. The packet's
residual (CLEAN-CHAIN) is worded with the geometric notion and is therefore
the right one; the `A1_fibre.log` "4558 star tuples" are combinatorial
stars.

## 5. Claim (d): c295 instance

Regeneration: `braid_monodromy` of `Res_t(p - x, q - y)` for
`(-5t^4-2t, 4t^5+t^2)` reproduces `rels`, `braid_perm`, `braid_conj` and
all six `pieces` of the frozen file exactly (three `s^3` pieces, clusters
`{3,1},{3,4},{4,2}`, three `s^2` pieces); the product of the six braids
has permutation a 4-cycle and exponent sum 15 = 3 x 3 + 3 x 2 (receipt B,
part 1). Replay of `NoFoldProve("c295_data.g", 1, 0, 30000, fail)`:
transversal `[[],[1,3,6],[1],[1,3]]`, 8 tuples, all index 1, `H = G` for
`[[1],[1],[1,3]]`; `ChainFibre` index 1 in `F_4` and `G`; `StdGen` index 1
(receipt A, identical to `chain_std_prove.log`). Independent words: for
each bad piece, `K = c v^{-1} X_t v c^{-1}` with `c = Cocycle(word, 1)`
where `word` is a product of geometric-basis loops; sheet 1 is carried to
3, 3, 4 by `[1],[1],[1,3]` and to 1, 3, 4 by `[],[1],[1,3]`; both tuples
enumerate to index 1 (`CosetTableFromGensAndRels`, limit `2 x 10^5`).
The words are therefore tube-whiskered local groups by (1.1), and the
C/284--285 consumer applies to the literal curve at C/285's scope. Not
independently validated: Sage/sirocco's braid monodromy (same library as
the author; the regeneration is a replay with independent field extraction).

## 6. Where the no-fold hypothesis enters

Formula (1.1) does NOT need it. Its proof uses only: finite `x`-projection
(no vertical asymptote), base paths in `A^1_x \ Disc` (fold values are in
`Disc` and are avoided like any critical value), and a normal circle bundle
over a compact neighbourhood of the projected paths (vertical circles are
normal wherever `C` is transverse to the vertical direction, which holds
away from fold points). So for a curve WITH folds, the tube-whiskered group
of a bad point along a lift of `lambda . delta_t^{std}` is still
`c K_t^{(j')} c^{-1}`, with fold values contributing half-twist factors to
`beta` (permutation a transposition, local group a single meridian, relator
`g_a ~ g_b`). The hypothesis enters in three places: (i) the vertical-circle
tube is a normal bundle over ALL of `C^o` only without folds (C/284 does not
require this); (ii) 3.1/3.3 and the fibre-level route 5.3/CLEAN-CHAIN: the
hypertree has a black vertex for every root of `p'`, so the bad clusters
cover all sheets iff there are no folds; with folds the bad disks can never
generate `F_n` and only the `G`-level statement (fold relators identify
meridians) remains; (iii) code scope: the bad-piece filter `not (m = 2 and
expsum = 2)` classifies a fold piece (`m = 2`, `expsum = 1`) as bad, so
`nofold_test.g`/`nofold_words.g` must not be run on fold curves as they
stand (`G_fold` is harmless only because `G = Z`).

## 7. Consequences for the named consumers

* R1-clean-chain: may consume (1.1) and 5.2/5.3 as INDEPENDENT-PASS at the
  scope of section 2 (curves with finite `x`-projection, tube paths over
  products of geometric-basis loops, local factors from a full braid
  factorisation). The residual is exactly CLEAN-CHAIN, correctly worded as
  the geometric (embedded-tree) property; 3.3 is not available as a proved
  input, only as empirical support for the combinatorial half.
* R1-no-fixed-sheet `(3,8)`: the part of its first bad bridge that reads
  "identification of chain words with C/284 tube groups" is now covered IF
  the K38 words are literally `c v^{-1} X_t v c^{-1}` with `X_t`, `v`, `S`
  taken from a full braid-monodromy factorisation and `c` a cocycle of an
  actual product of basis loops. The other half of that bridge, the
  pieces-relator/pure-braid adapter that avoided the full Artin action of
  the `s^9` braid, is NOT covered here: this review certifies the model
  only for presentations with the full relator set `g_j^{-1}(g_j . beta)`
  (or any set with the same normal closure). "Trivial base loops" require
  `j0` in every bad cluster, which must be checked on the K38 record.
* R1-straight-arm / R1-fold-inclusive: (1.1) is fold-safe (section 6); the
  fibre-level sufficiency 5.3 is not, and the packet's bad-piece filter is
  not.

## First bad bridge and exact repair

First bad bridge: **lemma 3.3 (re-rooting), proof step "sigma restricted
to T_1 is the m_1-cycle"**. Repair: replace `sigma` by the conjugate
`pi_{t_1} pi_{lambda_c} pi_{t_1}^{-1}` (a product of standard loops, hence a
tube loop) and prove that the transported sets `pi_{t_1}(S_{t'}^{std})` of
the other bad points over `c` never meet the branch `V_Br \ {j_1}` without
lying in it; or, better, discard the iterative proof and prove directly
that the 5.2 tube system has the star property (both are true on all
frozen curves and on 19981 abstract trials). Second, lower bridge: 3.1's
connectivity sentence, repaired by Alexander duality (section 3.1 above).
Neither bridge is on the path from (1.1) through 5.2/5.3 to the seven
closed instances or to CLEAN-CHAIN; the dependency graph should record 3.3
as CONDITIONAL and everything else in the packet's chain as reviewed.

Editorial repairs that need no new mathematics: 5.2's `u`-conjugation
(4.2); section 4's "star of embedded disks" wording (4.5); a note that
`c_{beta,j}` is an element of `G` only modulo right powers of `g_{pi j}`
(the packet says so in 1.3 and uses it correctly).

## Exact scope boundary and non-claims

Reviewed: the model (1.1) for complete irreducible curves with finite
`x`-projection, ZvK presentation with the full relator set, tube paths
that are lifts of products of geometric-basis loops (every tube path is
one up to homotopy in `P` and normal rotation); the chain reduction
5.2/5.3; the c295 instance and, as reviewer-run evidence, the 5.2 systems of
all seven curves. Not reviewed or not certified: Sage/sirocco braid
monodromy as an independent computation; the author-level claims about
Hurwitz-moved bases (coset limits only); the novelty claim "C/295 left (BAD)
open for this curve"; the `H1` curve (not run by the author); any fold
member; any multibranch bad point; the C/284--285 consumer itself (reused
at its reviewed scope, C/285 PASS, hashes above); JC2. The exclusion of the
seven curves is a statement about the literal curves as complete nonproper
divisors (nodes plus unibranch points certified by `profile.py` and by the
braid piece types); it is not a source construction.

## Reopening condition

Reopen (b) when a proof of the star property of the 5.2 tube system (or of
the conjugated re-rooting iteration) is supplied; it can then be promoted
without touching (a), (c), (d). Reopen (a)/(c) only if a tube path is
exhibited that is not homotopic in `P`, up to normal rotation, to a lift of
a base path in `A^1_x \ Disc` (this review argues none exists), or if a
presentation used by a consumer does not have the normal closure of the
full ZvK relator set (the K38 adapter must be checked against this). Reopen
(d) if an independent braid-monodromy computation of c295 disagrees with
the frozen `c295_data.g` fields regenerated here.
