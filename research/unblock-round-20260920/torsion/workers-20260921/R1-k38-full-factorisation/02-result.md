# R1-k38-full-factorisation: result

Fable/Claude (Opus), 2026-09-21, HEAD at start `7c0e54c0`. Author packet
(AUTHOR level; computational evidence + one exact free-group theorem with
replayable certificates). No git operations. All commands, outputs and
hashes: `receipt.txt`; replay: `./run_all.sh` (about 3 minutes).

## 0. Summary

The bridge that failed Luna `51b82ecf` for the `(3,8)` `A_2 + A_8` member
is closed at the level the fresh tube-model review certifies:

* The FULL affine ZvK presentation of the `x`-projection (3 generators, 12
  relators `g_j^{-1}(g_j . beta_i)`, one per fibre generator per critical
  value) was computed from the sirocco braid factorisation with an
  independent Artin-action implementation (`artin.py`, pure Python,
  instantaneous: Sage's `FreeGroup` action was the bottleneck, not the
  braid). `data/K38n_data.g` (c295_data.g format, with `braid_perm` and
  `braid_conj`).
* Theorem 2.1 + exact certificates: the frozen 4-relator pieces
  presentation `R1-no-fixed-sheet/K38n_data.g` (blob `dc2d85ff`) has the
  SAME normal closure as the full relator set; the frozen pieces `X, S, v`
  are identical to those of the full factorisation. So the reviewer's
  condition "full relator set or the same normal closure" is met, and
  "j0 in every bad cluster" holds for `j0 = 3` (clusters `[2,3]`, `[3,1]`).
* The tube-whiskered bad local groups in the reviewed form
  `c v^{-1} X_t v c^{-1}` with trivial base loops (`c = 1`) are

      K_{A_8} = <g_2, g_3>,   K_{A_2} = <g_3, (g_2 g_3 g_2)^{-1} g_1 (g_2 g_3 g_2)>,

  exactly the words of R1-no-fixed-sheet 4.3. They generate `F_3` already
  (Stallings folding; `g_1 = (g_2 g_3 g_2) w (g_2 g_3 g_2)^{-1}`), hence
  `G`; GAP coset enumeration on the full presentation returns index 1 at
  limit `4*10^6` in under a second (also on the pieces presentation).
* Cross-checks: the reviewer's own `CoreChecks` pass on `K38n_data.g`
  (46 transitive quotients of index `<= 8`); the 5.2 chain systems for all
  three base sheets give index 1 with the star property; the
  `y`-projection (`B_8`, 9 critical values, 72 relators) gives the same
  low-index fingerprint `[1,1,2,5,2,12,7]` as the `x`-projection full and
  pieces presentations and as torsion/37's `B_4` fingerprint.
* Controls: c295 reproduces R1-nofold's frozen `c295_data.g` field for
  field and the reviewer's index-1 results; far-basing, single-group and
  wrong-frame mutations give proper subgroups certified by intransitive
  finite actions; the fold curve R295 has bad-only fibre group of
  infinite index in `F_5` (its `G`-image is nevertheless index 1 for
  Sage's basis: not a `G`-level negative control).

Consequence (through reviewed inputs only): with (1.1) at review scope
(a) and C/284 Theorem 4.1 / C/285, the joint image of the two
tube-whiskered bad groups in every transitive degree-`mu` action of `G`
is transitive, so no point of the source fibre is fixed by both; the
normalized `(3,8)` `A_2 + A_8` member is excluded as the complete
irreducible nonproper divisor of a Keller map with `mu > 1`, in every
degree. Target automorphisms transport this to the original member
(R1-no-fixed-sheet 4.1). Sage/sirocco remains the only braid-monodromy
implementation used (as for every closed R1 instance).

## 1. Pipeline and data (what was computed)

1.1 `bm_sirocco.sage` (Sage 10.9, sirocco): `F = Res_t(p - x, q - y)`,
degree 8, irreducible, squarefree, monic of degree 3 in `y`; `p' =
12(t-1/2)(t+1/2)`, `gcd(p',q') = (t-1/2)(t+1/2)`: no fold.
`braid_monodromy(F)`: 3 strands, 4 braids (2.7 s), total exponent sum
`16 = 8*(3-1)`, total permutation a 3-cycle. `conjugate_positive_form`
of each braid, with `beta_i = gamma_i alpha_i gamma_i^{-1}` verified
EXACTLY in `B_3` (`exact_conjugation: True` for all four):

    braid 1: |beta|=27  alpha = s_2^9  strands [2,3]  gamma = 1        (A_8)
    braid 2: |beta|=24  alpha = s_1^2  strands [1,2]  |gamma| = 8      (node)
    braid 3: |beta|=19  alpha = s_2^3  strands [2,3]  |gamma| = 6      (A_2)
    braid 4: |beta|=12  alpha = s_2^2  strands [2,3]  |gamma| = 2      (node)

Piece types `s^9, s^2, s^3, s^2` agree with the certified profile
`A_8 + A_2 + 2` nodes (`k38_profile.sage`, replayed by Luna `51b82ecf`).
Only braid-group data leaves Sage (`data/K38n_bm.json`).

1.2 `artin.py` + `make_data.py`: right Artin action in Sage's convention
(`g_i . s_i = g_i g_{i+1} g_i^{-1}`, `g_{i+1} . s_i = g_i`, letter by
letter with free reduction). On the literal 27-letter `s^9` braid word
the action on the three generators takes 0.00 s (images of length 1, 19,
17); it agrees with the action of the short form `gamma alpha
gamma^{-1}` for every braid. Output `data/K38n_data.g`: `rels` (12 full
relators, lengths `[0,18,18, 20,60,80, 24,48,72, 8,0,8]`), `braid_perm =
[[1,3,2],[1,2,3],[3,2,1],[1,2,3]]`, `braid_conj` (cocycles `c_{beta_i,j}`),
`pieces` with `X_k = g_k . gamma^{-1}`, cluster `S`, conjugators `v`:

    A_8: X = [g_2, g_3], S = [2,3], v = [1, 1]
    A_2: X = [[-3,-2,-1,2,3,-2,1,2,3], [-3,-2,-1,-3,-2,1,2,3,1,2,3]], S = [3,1], v = [[-3,-2,-1,2], [-3,-2,-1,-3,-2]]

Field-for-field comparison with the frozen `R1-no-fixed-sheet/K38n_data.g`:
`pieces(braid,m,expsum,X,S,v)` identical; its `rels` identical to my
pieces relator set (`data/K38n_pieces_data.g`).

1.3 Independent validation of `artin.py`: run on c295
(`-5t^4-2t, 4t^5+t^2`) it regenerates R1-nofold's frozen `c295_data.g`
(computed by the author with Sage's own action and regenerated by the
reviewer) EXACTLY: `rels` (24), `braid_perm`, `braid_conj`, `pieces` all
identical (`logs/make_c295.log`). The reviewer's `CoreChecks` then passes
on my regenerated file (`logs/gap_c295_core.log`).

## 2. Theorem 2.1 (normal closure of the pieces relator set) and certificates

Setting: `beta = gamma alpha gamma^{-1}` in `B_n`, `alpha = s_i^m` on
strands `(i, i+1)`, right Artin action on `F_n`. For a braid `b` let
`N_b = << g_j^{-1}(g_j . b) : j >>`, the smallest normal subgroup on whose
quotient `b` acts trivially (the set `{y : y . b ≡ y mod N}` is a
subgroup, so triviality on generators is triviality on `F_n`).

Theorem 2.1. `N_beta = N_alpha . gamma^{-1}`, and `N_alpha` is the normal
closure of the single local relator `r_alpha` (torus-knot relator
`g_{i+1}^{-1} W^h g_i W^{-h}` for `m = 2h+1`, commutator
`g_i^{-1} W^{-h} g_i W^h` for `m = 2h`, `W = g_i g_{i+1}`). Hence the
pieces relator set `{ r_{alpha_t} . gamma_t^{-1} }_t` (one relator per
piece in the transported generators `X_k`, which is exactly what
`bm_k38_direct.sage` wrote) has the same normal closure as the full ZvK
relator set of the same factorisation.

Proof. `y . beta = ((y . gamma) . alpha) . gamma^{-1}`. `beta` acts
trivially on `F_n/N` iff for all `z`: `(z . alpha) . gamma^{-1} ≡ z .
gamma^{-1} (mod N)` iff `z . alpha ≡ z (mod N . gamma)` for all `z`, i.e.
iff `alpha` acts trivially on `F_n/(N . gamma)`; minimality gives
`N_beta . gamma = N_alpha`. For `N_alpha`: `alpha` fixes `g_k`, `k ∉
{i,i+1}`; with `D(y) := y^{-1}(y . alpha)` one checks by free reduction
(`make_data.py`, asserted on every run) `D(g_{i+1}) = r_alpha`,
`D(g_i) = g_{i+1} r_alpha^{-1} g_{i+1}^{-1}` for odd `m`, and `D(g_i) =
W^h r_alpha^{-1} W^{-h}`, `D(g_{i+1}) = g_{i+1}^{-1} D(g_i)^{-1} g_{i+1}`
for even `m`. QED.

Certificates (exact, replayable, `data/K38n_cert.json`, verified by free
reduction in `make_data.py`): (->) every full relator `g_j^{-1}(g_j .
beta_t)` is written as an explicit product of conjugates of the piece
relator (using `D(ya) = a^{-1} D(y) a . D(a)`, `D(a^{-1}) = a D(a)^{-1}
a^{-1}` on `h_j = g_j . gamma`, then transport by `gamma^{-1}`); (<-) each
piece relator is an explicit product of conjugates of full relators
(`r_alpha . gamma^{-1}` is a conjugate of `D_beta(X_{k_0})^{±1}`, itself a
product of conjugates of the `D_beta(g_j)`). Term counts for K38n:
`[0,1,1], [9,7,8], [7,6,7], [3,0,1]` forward, `1, 11, 11, 1` backward;
`NORMAL CLOSURE EQUALITY ... True`. The same certificates pass for c295,
R295 and the `y`-projection. Finite-quotient evidence in addition: each
set's relators are trivial in all 30 quotients of index `<= 7` of the
other (`logs/gap_profiles.log`).

## 3. The tube-whiskered words, (1.1), and the index

3.1 `j0 = 3` lies in `S_{A_8} = [2,3]` and `S_{A_2} = [3,1]` (the only
such sheet: 1 misses `A_8`, 2 misses `A_2`). With trivial base loops
`lambda`, (1.1) at review scope (a) gives `K_t(tube) = K_t^{(3)} =
v_3^{-1} X_t v_3`, the unique conjugate of `X_t` containing `g_3`:

    K_{A_8}^{(3)} = <[2], [3]>,     K_{A_2}^{(3)} = <[3], [-2,-3,-2,1,2,3,2]>

(`logs/gap_k38_direct.log`, `logs/fold_controls.log`, `data/K38n_words.json`);
both contain `g_3` as a member of the local group (checked in `F_3`).
These are the words of R1-no-fixed-sheet 4.3 / Luna's independent
reconstruction, now derived from the full factorisation with the full
relator set.

3.2 Index. Stallings folding: `<K_{A_8}^{(3)}, K_{A_2}^{(3)}> = F_3`
(one-vertex complete core graph), the elementary reason being `g_1 =
(g_2 g_3 g_2) w (g_2 g_3 g_2)^{-1}` with `w` the fourth word and `g_2,
g_3` in the subgroup. So the image in ANY quotient of `F_3`, in particular
`G`, is everything, independently of the presentation. GAP confirms:
`CosetTableFromGensAndRels` with explicit `max := 4*10^6` returns index 1
on the full presentation and on the pieces presentation (both < 1 s;
the author's earlier `Index()` needed `> 4,096,000` cosets only because
GAP's default strategy on that call was unlucky). Transitivity in all 22
nontrivial transitive actions of index `<= 6` also holds
(`logs/gap_k38_mut.log`, first line).

3.3 Reviewer's model checks on the K38n record (`logs/gap_k38_core.log`,
`CoreChecks` copied verbatim from `check_review_tube_model_fable.py`):
`braid_perm`/`braid_conj` agree with the Artin action reconstructed from
`rels`; every `X_t` is `beta_t`-invariant and `g_j ∈ v_j^{-1} X_t v_j`;
the packet cocycle equals the true `F_3` cocycle mod right meridian
powers in all 46 transitive quotients of index `<= 8` (12 base loops x 3
sheets); the fibre-level transported disk group equals `c K^{(j')}
c^{-1}`; fixed-sheet and node-loop cocycle identities hold. 5.2 chain
systems (`Check52`): `j0 = 1`: words `[[3],[]]`, clusters `[1,2],[1,3]`,
star, index 1; `j0 = 2`: `[[],[1]]`, star, index 1; `j0 = 3`: `[[],[]]`,
star, index 1; telescoping identity verified in 22 quotients. So the
generation statement holds for every base sheet, with nontrivial base
loops and cocycles where needed (`j0 = 1, 2`).

## 4. Projection cross-check and fingerprint

`y`-projection (`p <-> q` swapped; fibre variable `x`, `B_8`; not
no-fold: five fold values from the quintic factor of `q'`): sirocco 46 s,
9 braids, exponent sum `21 = 3*7`, pieces `s, s, s^3, s, s, s^9, s^2, s,
s^2` (five folds, `A_2`, `A_8`, two nodes), all conjugations exact; 72
full relators, normal-closure certificates pass; `SimplifiedFpGroup`: 3
generators, 9 relators. Low-index subgroup counts (conjugacy classes,
index 1..7): `[1,1,2,5,2,12,7]`, abelianization `Z`, identical to the
`x`-projection full presentation, to the pieces presentation and to
torsion/37 section 9's `B_4` fingerprint quoted by R1-no-fixed-sheet 4.2.
(A fingerprint match is evidence of the same group, not an isomorphism
proof; both presentations present `pi_1(A^2 \ C)` by ZvK, so the match is
a consistency check of the two braid computations.)

## 5. Controls

Positive: c295 through the identical pipeline reproduces the frozen
`c295_data.g` exactly, the reviewer's `CoreChecks`, and the 5.2 systems
(index 1 for `j0 = 1..4`); c295 has no sheet common to all three bad
clusters, so the trivial-base-loop form does not apply there (the chain
form does).

Mutations on K38n (`logs/gap_k38_mut.log`, `logs/fold_controls.log`):
* far-based factors `<X_{A_8}, X_{A_2}>` (ZvK far basing instead of the
  tube basing, `v` dropped): infinite index in `F_3`; in `G` intransitive
  in the degree-4 and degree-6 transitive actions (proper subgroup) --
  C/285's basing control on this curve;
* each local group alone: proper (intransitive in degrees 4 and 6);
* wrong-frame conjugation of `K_{A_2}^{(3)}` by `g_1 g_2` (not a tube
  loop): proper (intransitive in degrees 4, 6); conjugation by `g_1`
  alone does not break generation (recorded, not load-bearing);
* mixed frames `K_{A_8}^{(3)} + K_{A_2}^{(1)}` still generate `F_3`: this
  mutation is NOT discriminating here (an illegitimate configuration that
  happens to generate; it certifies nothing).

Negative (fibre level): R295 (rotated c295, fold at `t = 1`): `j0 = 3`
is common to its three cusp clusters; the bad-only trivial-base-loop
words have INFINITE index in `F_5` (Stallings), as R1-fold-inclusive
(C3) states; their `G`-image is index 1 for Sage's basis (R1-fold-inclusive
reports the same `H_badthru = 1` for its straight-arm basis, and a chain
failure only for dirty Hurwitz-moved bases). So R295 controls the fibre
certificate, not the `G`-level statement; a `G`-level negative control
of the same pipeline is the far-based mutation above.

## 6. SCOPE, CONSUMER, MUTATION CONTROLS, RESIDUAL, NON-CLAIMS

SCOPE. One example: the normalized `(3,8)` `A_2 + A_8` member (and its
target-automorphism transport, the literal torsion/47 residual-1 member),
excluded in every degree `mu > 1` as the complete irreducible nonproper
divisor. No family, no codimension condition, no universal producer.

CONSUMER. C/284 Theorem 4.1 (reviewed C/285) applied to the two
tube-whiskered bad groups over base sheet `j0 = 3` with trivial base
loops, identified by the tube model (1.1) at the fresh review's scope (a)
(full factorisation + full relator set, satisfied by Theorem 2.1 and
section 1); the index-1 certificate (section 3.2) gives transitivity of
the joint image in every transitive action, hence no common fixed sheet,
hence `mu = 1` for this divisor. This replaces R1-no-fixed-sheet Instance
(II)'s failed bridge; it feeds torsion/47 residual 1 and PLAN section 3
"R1" (`(3,8)` template).

MUTATION CONTROLS. Far basing (breaks the tube-basing hypothesis of
C/284: proper subgroup); single local group (breaks "two bad points":
proper); wrong-frame conjugation (breaks "same normal tube": proper for
`g_1 g_2`); pieces-vs-full presentation (breaks nothing: same normal
closure, certified). Fibre-level fold control R295 (infinite index).

RESIDUAL. Unchanged for the R1 programme: heavy R1 members with two or
more bad points remain per-curve GEN/ledger questions (R1-no-fixed-sheet
section 5); the next named survivors are the `(4,7)` vertical-tangent
templates and higher `r` of torsion/47 residual 1. For this member
nothing remains except the standing non-independence of the sirocco
braid monodromy.

NON-CLAIMS. No second braid-monodromy implementation (Sage/sirocco only;
`conjugate_positive_form` and the braid word problem are Sage's, the
Artin action and all group theory are independent); no isomorphism
proof `G_x ≅ G_y` (fingerprint only); no claim about Hurwitz-moved
bases beyond scope (a); no universal R1 statement; no statement about
special infinity, unions, folds at the `G` level, or `mu = 1` identities;
the pieces-relator adapter is certified only for two-strand positive
pieces `s^m` (all pieces here), not for multi-strand local braids;
the fresh tube-model review is a PASS-WITH-SCOPE author-independent
review, not a coordinator promotion.
