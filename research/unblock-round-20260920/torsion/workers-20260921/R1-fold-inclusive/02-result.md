# R1 fold-inclusive tube generation: folds are invisible in G, decisive at fibre level

21 September 2026. Fable/Claude worker packet, AUTHOR level. Directory
`research/unblock-round-20260920/torsion/workers-20260921/R1-fold-inclusive/`.
Companion: `01-target-and-bridge.md` (target, bridge, falsification log),
`README.md` (provenance, handoff), `receipt.txt` (commands, outputs).
Consumed AUTHOR inputs: W1 = `../R1-nofold/02-result.md` (1.1--1.4, 3.1--3.3,
5.2--5.3), W2 = `../R1-clean-chain/02-result.md` (Theorem T, section 4).
Reviewed consumers: C/284 Theorem 4.1 + C/285 (scoped PASS), C/201--202,
C/31, C/126; C/295 section 5 (node objection).

Summary (exact unless marked evidence):

* (L) Lemma F: a smooth-point (fold) local group whiskered along ANY path in
  the normal tube `P` is exactly the base-meridian group `< g_0 >` of `G`.
  Hence it fixes the retained set `R` pointwise, the C/284 union bound is
  unchanged (the C/295 s.5 node objection does not apply), and, since
  `g_0` lies in every tube-whiskered bad group, the fold-inclusive
  generation target is LITERALLY W1's `(EXISTS-BAD)` for the same tube
  system (section 1). The target's consumer question is answered
  positively and its producer question collapses to the bad-only one.
* (T2) Theorem 2 (fold-inclusive tube realization): with fold black
  vertices in the cactus hypertree, the tube paths of W1 5.2 (standard
  loops around bad AND fold values along the hypertree, then the arm)
  realize `< K_t(tube) : t bad > = u . im(H^{ch}_all) . u^{-1}` in `G`,
  where `H^{ch}_all` is the FOLD-INCLUSIVE chain configuration in `F_n`
  (section 2). So `H^{ch}_all(B, j_0) = F_n` for one basis `B` implies
  `(EXISTS-BAD)` and the C/284--285 exclusion. Folds are exactly what
  connect the bad hyperforest at fibre level (`sum_bad (m_t-1) = n-1-m`),
  and exactly what disappears in `G`.
* (T3) Theorem 3 (transport on generic fold strata): for each `(n, s, k)`
  (`n = deg p`, `s = deg q`, `k` ordinary cusps among the `n-1` simple
  roots of `p'`, the other `n-1-k` simple folds, ordinary nodes, distinct
  critical values) the generic stratum `U^f_{n,s,k}` is connected and the
  truth of FOLD-CLEAN-CHAIN is constant on it (W2 Theorem T verbatim;
  coprimality of `(n,s)` is not used, but for non-coprime types the
  node count is not constant on the naive stratum). Certified members
  close the eleven coprime strata `(3,4,1), (3,5,1), (3,7,1), (4,5,1),
  (4,5,2), (4,7,2), (5,6,2), (5,6,3), (5,3,2), (5,4,3), (6,5,4)`; the
  same transport along W2's special-infinity `s = 5` family gives `G = Z`
  for every `lam` outside an explicit set `S'` of 25 values (4.4),
  removing the equisingularity import flagged in `../SI-crossed-corridor/`.
  Three of the eleven (`k = s-1`) are W2's strata in swapped coordinates;
  the eight new ones all have `G = Z`, so their closure is by the
  abelian-complement node, not by fold generation.
* (E) Exact instances: the straight-arm bases of 15 of the 16 curves
  computed (all base sheets; base points `-4+3i`, `1/3+i/5`, `50-37i`)
  are fold-clean, while those of the special-infinity `lam = 3` member
  are dirty from five base points (fold-inclusive STRAIGHT-ARM refuted;
  one Hurwitz move repairs it); for the curves with nonabelian `G` (rotated c295, A1, E5: `S_5`, `S_5`,
  `S_6` quotients) coset enumeration proves that the tube-whiskered cusp
  groups alone generate `G` (index 1); the explicit cocycle tube words
  (W1 (1.1) with fold passes) generate `G` and satisfy (T1)/(T2) in every
  transitive action of degree `<= 6` (section 3). The two-critical `A6`
  curve and the eight small-type fold curves have `G = Z` (Tietze), so the
  abelian-complement node already excludes them; the target is moot there.
* (C) Controls: wrong-frame (non-tube whisker of a fold group destroys the
  common fixed sheet, `S_3`), dirty Hurwitz-moved bases (fibre-level
  failure of fold-inclusive cleanliness; two of them `G`-level dirty on
  the rotated c295 curve: intransitive `S_4` image in the `S_5` action,
  the first actual-curve `G`-level chain failure), bad-only chains never
  generate `F_n` on fold curves.
* (R) Residual: FOLD-CLEAN-CHAIN for one basis per generic fold stratum
  `(n, s, k)` not in the list (no longer the straight-arm basis),
  plus non-generic strata (section 6).

## 1. Lemma F: tube-whiskered fold groups are the base meridian group

Setting (C/284 section 2). `C` complete irreducible `A1`-normalized,
`C^o = C \ Sing C`, `V = A^2 \ C`, `P -> C^o` an oriented normal circle
bundle embedded in `V` (radius small and possibly varying; only a tube over
a compact neighbourhood of the finitely many projected paths is used),
`b_0 in P` over `c_0 in C^o`, `G = pi_1(V, b_0)`, `g_0 = [fibre circle of
P at b_0] in G` (the base meridian). For a bad point `y_i` C/284 defines
`K_i = tau_i . im(pi_1(B_i \ C, b_i)) . tau_i^{-1}` with `tau_i` a path in
`P`. For a fold `z_f` (a smooth point of `C` at which `p` is critical; it
lies in `C^o`) define likewise `K_f = sigma_f . im(pi_1(B_f \ C, b_f)) .
sigma_f^{-1}`, `B_f` a small ball at `z_f`, `b_f in P` over a point `z'_f`
of `B_f ∩ C`, `sigma_f` a path in `P` from `b_0` to `b_f`.

**Lemma F.** (i) `K_f = < g_0 >` for every fold `z_f` and every tube path
`sigma_f`. (ii) `g_0 in K_i` for every bad point and every tube path
`tau_i`. (iii) In the source action `rho` of C/284, `rho(K_f)` fixes the
retained set `R` pointwise.

Proof. (i) `C` is smooth at `z_f`, so for a small ball `B_f ∩ C` is a
smooth analytic disk and `B_f \ C` is homotopy equivalent to a circle:
`pi_1(B_f \ C, b_f) = Z`, generated by a positively oriented small loop
around `C` through `b_f`, which may be taken to be the fibre circle `m_f`
of `P` at `z'_f` (it lies in `B_f` for small radius and links `C` once
positively). Let `sigma-bar` be the projection of `sigma_f` to `C^o`. The
pullback of the circle bundle `P` to `[0,1]` along `sigma-bar` is a
trivial bundle, an annulus `A = S^1 x [0,1]` mapping to `P`, containing
`sigma_f` as a path from the fibre at `0` to the fibre at `1`. In
`pi_1(A, b_0) = Z` the loop `sigma_f . m_f . sigma_f^{-1}` equals the
fibre class at `b_0` (both are generators with the same orientation, and
`pi_1(A)` is abelian, so the conjugation is invisible). Mapping to `P`
and then to `V` gives `sigma_f m_f sigma_f^{-1} = g_0` in `G`. Hence
`K_f = < g_0 >`. (ii) The same annulus argument applied to `tau_i` and to
the fibre circle `m_i` of `P` at the smooth branch point `z_i in B_i ∩ C`
(a positive meridian of the branch, hence an element of
`im(pi_1(B_i \ C, b_i))`) gives `tau_i m_i tau_i^{-1} = g_0 in K_i`.
(iii) C/284 Lemma 3: at a retained point over `C^o` the map `F` is a local
isomorphism and the normal meridian fixes its sheet; at `b_0` the retained
set is `R`, so `rho(g_0)` fixes `R` pointwise. QED

Consumer corollary. For every tube connector system (bad `tau_i`, fold
`sigma_f`),

    R ∩ ⋂_i Fix rho(K_i) ∩ ⋂_f Fix rho(K_f) = R ∩ ⋂_i Fix rho(K_i),

nonempty by C/284 Theorem 4.1 (the union bound is unchanged: each fold
term has `|T_f| = |R| = d`, deficit `0`). Contrast with C/295 section 5:
a node group is generated by the meridians of TWO branches, and only the
meridian of the branch carrying the whisker is `g_0`; the other branch's
meridian is a different conjugate whose retained fixed set (transported)
is another `d`-subset, so the node group's retained fixed set has size
`2d - mu < d` for `mu > d` and the bound degrades by `mu - d` per node
(`1 - N(mu - d)`). A fold has one branch; the objection does not apply.
Exact permutation control: `wrong_frame_control.py` (section 5, (C1)).

Producer corollary. By (i) and (ii), `< K_i, K_f : i bad, f fold > = < K_i
: i bad >` whenever `k >= 1`. Therefore the fold-inclusive producer of
`01-target-and-bridge.md` is EQUIVALENT to W1's `(EXISTS-BAD)` for the same
tube system; nothing is gained in `G` by adding fold groups. (For `k = 0`
C/284 (4.2) reads `0 = 1 - d`, so `d = 1`, and the producer would need
`G = < g_0 >`, i.e. `G = Z`: the abelian-complement node.)

ZvK model check (exact, in `F_n`). In W1's model a fold factor is
`beta_f = gamma sigma_a gamma^{-1}` with local free factor
`X_f = F({a, a+1}) . gamma^{-1} = < x, y >`, `x = g_a . gamma^{-1}`,
`y = g_{a+1} . gamma^{-1}`. Then `x . beta_f = (g_a . sigma_a) . gamma^{-1}
= x y x^{-1}` and `y . beta_f = x`, so the ZvK relation `x . beta_f = x`
forces `y = x` in `G`: the fold factor's image is cyclic, generated by
either transported meridian. `fold_chain.py` verifies both identities on
every fold piece of every computed basis ("(F1)"), and that every fold
chain factor contains the acquired meridian of its attaching sheet, which
lies in the earlier chain factor that acquired it ("(F2)"); with (F1) this
is the statement `im(X_f^{ch}) = < m_{j(f)} > <= im(X_{owner}^{ch})`.

## 2. Theorem 2: fold-inclusive tube realization

Setting of W1 section 1: `t -> (p(t), q(t))` finite birational, `n = deg
p`, `pi_x` finite, `F(x,y) = Res_t(p-x, q-y)` monic in `y` up to a
constant (leading coefficient `+-lc(p)^{deg q}`; NO coprimality of the
degrees is needed), affine Zariski--van Kampen presentation
`G = F_n / << g^{-1}(g . beta) >>` for a geometric basis `B`. The critical
values of `p` are the images of the roots of `p'`: bad points (`q' = 0`,
unibranch singular points of `C`) and folds (`q' != 0`, simple roots of
`p'` by hypothesis, smooth points of `C` with vertical tangent); node
values are not critical values of `p` on the normalization.

2.1 Fold-inclusive cactus. W1 3.1 applies verbatim with ALL roots of `p'`
as black vertices (its Euler count `n - deg p' = 1` already counts every
root of `p'`): `p^{-1}(S)` is a tree, and the hypergraph `H_p` on `[n]`
with hyperedges the standard clusters `S_t^{std}` (`|S_t| = m_t`; `m_f =
2` for a fold) is a hypertree. Deleting the fold hyperedges leaves a
hyperforest with `m + 1` components (`m` = number of folds), because
`sum_bad (m_t - 1) = n - 1 - m`. Hence NO configuration of bad disks
alone can generate `F_n` on a fold curve (a puncture outside all bad
clusters has zero winding for every generated loop): the bad-only fibre
criterion is always false on fold curves, and `H_badonly` has infinite
index in every run below.

2.2 Chain configuration. Fix `j_0`. BFS-order the black vertices as in
W1 5.1 (each later `t` attaches to the union of the earlier clusters at
exactly one sheet `j(t)`, guaranteed by the hypertree property) and put
`X_{t_1}^{ch} = X_{t_1}^{(j_0)}` (the unique conjugate containing `g_{j_0}`
literally), `X_t^{ch}` = the unique conjugate of `X_t` containing the
already acquired disk-based meridian `m_{j(t)}`, acquiring its other
disk-based meridians; `H^{ch}_all(B, j_0) = < X_t^{ch} : t bad or fold >`.
For a fold, `X_f^{ch} = < m_{j(f)}, m' >` with `m'` the disk-based
meridian of the new sheet; by (F1) `im(X_f^{ch}) = < m_{j(f)} >` in `G`.

2.3 Tube paths. For a black vertex `t` with hypertree path `j_0 -> t_1
-> j_1 -> t_2 -> ... -> t_r = t`, let `beta_t = lambda_{t_1}^{e_1} ...
lambda_{t_{r-1}}^{e_{r-1}}` where `lambda_{t_i}` is the geometric-basis
loop of the arm of `t_i` and `e_i >= 1` is a power whose sheet monodromy
carries `j_{i-1}` to `j_i` (it exists: the local monodromy on a bad
cluster is an `m_t`-cycle, on a fold cluster the transposition). The tube
path of `t` is the lift of `beta_t` followed by the arm of `t`, starting
on sheet `j_0`.

**Theorem 2.** In `G`, with `u = 1` for the basing of 2.2,

    < K_t(tube) : t bad or fold > = H^{ch}_all(B, j_0)   (images in G),
    < K_t(tube) : t bad >         = im(H^{ch}_all(B, j_0))   (if k >= 1).

Hence FOLD-CLEAN-CHAIN for one geometric basis `B` and one base sheet
`j_0` (`H^{ch}_all(B, j_0) = F_n`) implies W1's `(EXISTS-BAD)`, and then
(C/284 Theorem 4.1 + C/285 with C/201--202, C/31, C/126) `C` is not the
complete irreducible nonproper divisor of a polynomial Keller map with
`mu > 1`. The `G`-level weakening (`im(H^{ch}_all)` in no proper
finite-index subgroup) suffices for the same conclusion.

Proof. The second line follows from the first by Lemma F (ii): every
`K_f(tube)` is `< g_0 >`, contained in each `K_t(tube)`, `t` bad. For the
first line, W1 5.2's proof applies with the following checks at fold
black vertices.

(a) The lift of `beta_t` is a tube path. Over the arms and the small
circles all `x` are non-critical, so the `n` fibre points are distinct
SMOOTH points of `C` (every singular point of `C` lies over a critical
value) with `p' != 0` (a fibre point with `p' = 0` lies over a critical
value); at such points the vertical line is transverse to `C`, and the
vertical circles of sufficiently small radius form a normal circle bundle
`P_vert` over the compact union `K` of all projected paths (which avoids
the fold points and the bad points). C/284 section 2 and C/285 section 1
explicitly allow a tube over a compact neighbourhood of the projections;
`P_vert|_K` is such a tube (the pair `(A^2, C)` near a point of `K` is a
product with the vertical disks as transverse fibres, which is all
C/284 Lemma 3 uses). The C/284 transport description then gives W1 (1.1),
`K_t(tube) = c K_t^{(j')} c^{-1}`, `c = c_{beta_t, j_0}`, `j' = pi_{beta_t}(j_0)`,
for every black vertex `t`, exactly as in W1 1.4.

(b) Cocycle algebra at a fold. The half twist acts on the fold disk
group `X_f = < x, y >` as a mapping class of the twice-punctured disk
fixing its boundary: `x . sigma = x y x^{-1}`, `y . sigma = x`. So W1's
identity `m_j^{(f)} . lambda_f = w m_{sigma(j)}^{(f)} w^{-1}` holds with
`w in X_f` (`w = x` or `w = 1`), and in `G` the cocycle of `lambda_f^e`
from `j` is `u_j^{(f)} w u_{sigma^e j}^{(f)-1}` with `w in X_f`, as for a
bad point.

(c) Telescoping along the hypertree path, the induction of W1 5.2 and
the transition elements `tau_i` are unchanged, because each `w_i` lies in
the chain factor `X_{t_i}^{ch}` already generated and each `tau_i`
conjugates `X_{t_{i+1}}` to its chain-based version. The first chain
factor contains `g_{j_0}` literally (2.2), so `u = 1`. QED

Remark (what the fold contributes and where). At fibre level the fold
disk `X_f` (rank 2) is a genuine new free factor which connects two
components of the bad hyperforest; in `G` its image is the cyclic group
of the attaching meridian, already inside the previous chain factor.
This is C/303's weighted disk absorption with `e = 2`, `a = 1`, made
exact in the tube frame: a fold disk overlapping the acquired disk in a
disk about one known puncture absorbs the new puncture. The two theorems
therefore say: to prove `(EXISTS-BAD)` on a fold curve one may (and at
fibre level must) route the chain through the folds; the fold groups
themselves never need to be whiskered or consumed.

Exact consistency check of Theorem 2 (evidence for the mechanics, not a
proof): `fold_tube_words.py` builds the literal words `beta_t` of 2.3,
their cocycles `c` and the groups `c X_t^{(j')} c^{-1}` (W1 (1.1)), and
`fold_tube_test.g` checks in every transitive action of degree `<= 6`
that `g_{j_0}` lies in each `K_t(tube)` (T1) and that each fold
`K_f(tube)` equals `< g_{j_0} >` (T2), and by coset enumeration that
`< K_t(tube) : t bad >`, `< K_t(tube) : all >` and `H^{ch}_all` all have
index 1 in `G` (T3, T4). Results in section 3.

## 3. Exact instances (falsification phase F2--F3, and closed examples)

Pipeline (all commands and outputs in `receipt.txt`): `fold_profile.py`
(SymPy, exact: birationality, bad/fold classification of the roots of
`p'` with local `p`-degree `m` and `delta`, ordinary nodes, distinct
critical values); `fold_straight.sage` (Sage 10.9 / sirocco certified
`braid_in_segment`, straight-arm geometric basis from `x_0`, ALL pieces
emitted; adapted from W2's `straight_basis.sage`); `fold_chain.py`
(fold-inclusive chain, Stallings folding, exact; (F1)/(F2) identities);
`fold_gap_test.g` (GAP 4.16.1: abelianization, coset enumeration of
`H_badthru` = chain-based bad factors = `< K_t(tube) : t bad >` up to
conjugation by Theorem 2, of `H_all`, and of `< g_1 >`; low-index
subgroups); `fold_tube_words.py` + `fold_tube_test.g` (explicit cocycle
tube words, (T1)--(T4)). "fibre" = index of `H^{ch}_all` in `F_n` for
every base sheet; "H_badonly" (bad clusters only) has infinite index in
every case, as 2.1 predicts.

    curve   (n,s)  bad points        folds N   G          fibre H_all      index H_badthru   base points x_0
    A6      (4,5)  A6 (m=2,delta=3)  2     3   Z (Tietze) 1 (all j0)       1                 -4+3i
    F34     (3,4)  A2                1     2   Z          1 (all)          1                 -4+3i
    F35     (3,5)  A2                1     3   Z          1 (all)          1                 -4+3i
    F37     (3,7)  A2                1     5   Z          1 (all)          1                 -4+3i
    F45     (4,5)  2 A2              1     4   Z          1 (all)          1                 -4+3i
    F45b    (4,5)  A2                2     5   Z          1 (all)          1                 -4+3i
    F47     (4,7)  2 A2              1     7   Z          1 (all)          1                 -4+3i
    F56     (5,6)  2 A2              2     8   Z          1 (all)          1                 -4+3i
    F56b    (5,6)  3 A2              1     7   Z          1 (all)          1                 -4+3i
    R295    (5,4)  3 A2              1     3   ->> S_5    1 (all)          1                 -4+3i, 1/3+i/5
    RA1     (5,4)  3 A2              1     3   ->> S_5    1 (all)          1                 -4+3i, 1/3+i/5
    RT35b   (5,3)  2 A2              2     2   Z          1 (all)          1                 -4+3i, 50-37i
    RE5     (6,5)  4 A2              1     6   ->> S_6    1 (all)          1                 -4+3i
    SIlam3  (4,10) A2                2     7   Z          INFINITE (all)   1                 -4+3i, 1/3+i/5, 50-37i, -4-3i, 7+2i
    SIlam1  (4,10) A2                2     7   Z          1 (all)          1                 -4+3i
    SIs7    (4,14) A4 (m=2,delta=2)  2    10   Z          1 (all)          1                 -4+3i

Curves: `A6`: `p = t^4+t^3+t^2, q = t^5+t^4/2` (two-critical A6 curve);
`F34`: `(t^3-3t, t^4-4t)`; `F35`: `(t^3-3t, 12t^5+15t^4-20t^3-60t)`;
`F37`: `(t^3-3t, 30t^7+35t^6-42t^5-210t)`; `F45`: `(3t^4-8t^3-6t^2+24t,
4t^5+5t^4-10t^2-20t)`; `F45b`: `(3t^4-8t^3-6t^2+24t, 12t^5+15t^4-20t^3-60t)`;
`F47`: `(3t^4-8t^3-6t^2+24t, 6t^7+7t^6-21t^2-42t)`; `F56`: `(3t^5-25t^3+60t,
5t^6+12t^5-10t^3-15t^2-30t)`; `F56b`: `(3t^5-25t^3+60t,
5t^6-6t^5-15t^4-10t^3+15t^2+60t)` (`gen_fold_curves.py`: cusps at
rational roots of `p'`, `q' = prod_{cusps}(t-r) . A(t)`). Rotated curves
(same curve as a W1/W2 no-fold curve after the affine change `(x, y) ->
(x + lam y, x)`, which creates the fold at `t = 1` since `q' = A p'`):
`R295`: `(4t^5-5t^4+t^2-2t, -5t^4-2t)` from C/295's curve; `RA1`:
`(-24t^5+30t^4-20t^3+15t^2+30t, t^4+t^2+t)` from A1; `RT35b`:
`(3t^5+3t^4-2t^3-6t^2-9t, t^3-3t)` from T35b; `RE5`:
`(-5t^6+6t^5-4t^3+3t^2+6t, t^5+t^2+t)` from E5. Special-infinity members
(coordinator addendum): `SIlam3`: `p = t^4+4t`, `q = t^10+10t^7+3t^6+30t^4+
18t^3-2t^2+20t` (W2 `lam = 3`); `SIlam1`: `p = t^4+4t`, `q = t^10+10t^7+t^6+30t^4+6t^3-14t^2+20t` (W2
`lam = 1`); `SIs7`: `p = t^4+4t`, `q = 3t^14+42t^11+
210t^8-140t^6+420t^5-840t^3-420t^2` (W2 `s = 7`, `y` scaled by 3).

Findings.

(1) `G = Z` for the A6 curve (Tietze: `< f1 | >`; all four meridians
equal in `G`), for the eight small-type fold curves, for `RT35b`, and for
both special-infinity members (`< g_1 >` has index 1). For all of these
the target is MOOT: the reviewed abelian-complement node excludes them
regardless of any generation statement (and `(EXISTS-BAD)` holds
trivially since `g_0 in K_t(tube)`). The two-critical A6 curve of
`session-astra-two-critical/proof.md` is therefore excluded as a complete
nonproper divisor with `mu > 1` without any fold-generation argument.
(Main moved during this work: `../R1-no-fixed-sheet/` (commit
`e734bbf1`) found `pi_1 = Z` for the A6 curve independently, and its
fresh Luna review replays the frozen A6 presentations as cyclic; the
straight-arm computation here is a second independent replay.)

(2) Nonabelian `G` with folds exists in the class (`R295`, `RA1`, `RE5`:
low-index subgroups `[1,5,2,3,4,5,6,6]` resp. `[1,6,2,3,4,5,6,6]`, the
degree-5/6 actions are `S_5`/`S_6`, exactly W1's groups since the curve
is the same). For these, every straight-arm basis tested is fold-clean
for every base sheet, and coset enumeration proves `index(H_badthru) = 1`:
the tube-whiskered cusp groups, based THROUGH the fold chain (Theorem 2),
generate `G`. For `R295` the explicit cocycle tube words of 2.3 were also
built (`R295_tube_j1.log`): (T1), (T2) hold in all seven transitive
actions of degree `<= 6`, and `H_tube`, `H_tube_all`, `H^{ch}_all` all
have index 1 (T3, T4). This gives a second, projection-independent
`(EXISTS-BAD)` certificate for C/295's curve, A1 and E5.

(3) The fold-inclusive STRAIGHT-ARM statement is FALSE in general: for the
`lam = 3` member the straight-arm bases from FIVE base points (`-4+3i`,
`1/3+i/5`, `50-37i`, `-4-3i`, `7+2i`) are dirty for EVERY base sheet
(the two fold arcs and the cusp arc are entangled; this is the
crossed-corridor phenomenon of `../SI-crossed-corridor/`), while the
`lam = 1` member of the same family is straight-arm clean from `-4+3i`
for every base sheet (`batch4.log`). A single Hurwitz move (position 4
or 8 of the `-4+3i` basis: a fold arm past its neighbouring node arm)
makes the `lam = 3` basis clean for all base sheets
(`SIlam3_hurwitz_clean.log`: 30 of the 190 factorizations within two
moves are clean), so FOLD-CLEAN-CHAIN holds for `lam = 3` with a
non-straight basis. Since `G = Z` there, nothing is lost for the
exclusion; the statement matters for the residual (section 6).

(4) `G`-level basis dependence on an actual fold curve (falsification
(c), the adversarial crossing). Within two Hurwitz moves of the
straight-arm basis of `R295`, 11 of 101 factorizations are dirty. For
the basis obtained by applying the move at position 3 twice
(`hw3p_3p`: the cusp factor at position 4 is passed twice by the node
factor at position 3, i.e. its disk is twisted by the node's full
twist), the chain configuration's image in the `S_5` root action is
`S_4` FIXING A POINT: orbits `[1], [2,3,4,5]`
(`R295_hw3p3p_action.log`), while the straight-arm basis gives `S_5`.
The dirty basis `hw1m_1m` (the fold factor at position 1 twisted twice
by the cusp factor at position 2, moves `(1,-1),(1,-1)`) likewise has
image `S_4` fixing the point 4 (orbits `[1,2,5,3], [4]`;
`R295_hw1m_1m_gap.log`; the `LowIndexSubgroupsFpGroup` containment test
misses it because GAP returns one subgroup per conjugacy class, so the
orbit test is the decisive one). By Theorem 2 these dirty bases are
realized by legitimate tube systems whose cusp groups are jointly
INTRANSITIVE: the fold-curve analogue of C/295--296's aligned control,
and the first actual-curve `G`-level failures of a chain configuration
(W2's dirty A1 basis had none up to index 8). So fold-inclusive
generation is a property of the basis at `G`-level, not only at fibre
level; the producer must choose the basis. The other four dirty bases
tested have `G`-level index 1 (`R295_hurwitz_gap.log`).

## 4. Theorem 3: transport on generic fold strata (W2 Theorem T with folds)

4.1 Strata. For integers `n >= 2`, `s >= 1`, `0 <= k <= n-1` let
`Lambda_{n,s,k}` be the set of `(p, q, Sigma)` with `deg p = n`, `deg q =
s`, `p'` squarefree, `Sigma` a `k`-subset of the roots of `p'` and
`q'|_Sigma = 0`. It is irreducible: the base `W` = {`(p, Sigma)`} is the
image of the irreducible open set `{(c, r_1..r_k, h, e)}` (`p' = c
prod(t - r_i) h`, `h` squarefree of degree `n-1-k` coprime to
`prod(t-r_i)`, `e` the constant of integration) under a finite map, and
the fibre over `(p, Sigma)` is the linear space `{q : q'(r_i) = 0, r_i in
Sigma}`, of constant codimension `k` in `Poly_s` (evaluation of `q' in
Poly_{s-1}` at `k <= s-1` distinct points is surjective). Define
`U^f_{n,s,k} subset Lambda_{n,s,k}` by the open conditions: (U1) `p'`
squarefree; (U2') every `r in Sigma` is an ordinary cusp (`(p''q''' -
q''p''')(r) != 0`) and every root `r notin Sigma` of `p'` is a simple fold
(`q'(r) != 0`); (U3) birational, and the residual `R~ = Res_u(A,B) /
prod_{r in Sigma}(t-r)^2` is squarefree, coprime to `p'`, of the generic
degree `2N`; (U4) the `n-1+N` critical values (cusp, fold and node
values) are distinct. `U^f_{n,s,k}` is a nonempty Zariski-open subset of
an irreducible variety, hence connected (W2 Lemma A's argument;
coprimality of `(n,s)` is NOT required, since only the finiteness of
`pi_x` and the monicity of `F` in `y` enter). Its members are complete
irreducible `A1`-normalized curves with exactly `k` ordinary cusps,
`m = n-1-k` simple folds, `N` ordinary nodes, no other singularities, and
distinct critical values (`fold_profile.py` certifies U1--U4 for the
members below). For COPRIME `(n,s)` the finite delta is constant
(`(n-1)(s-1)/2`, W2 Lemma B, valid for `n > s` with the semigroup
`<n-s, n>` at infinity as well), so `N = (n-1)(s-1)/2 - k` on all of
`U^f_{n,s,k}`. For non-coprime `(n,s)` the delta at infinity varies with
the Puiseux type at infinity, `N` is not constant on `Lambda_{n,s,k}`,
and the special-infinity members of section 3 lie in proper closed
subfamilies (W2's `s = 5` family has `N = 7`, while the collision
resultant of a general `(4,10)` pair has degree up to 54); for them
Theorem 3 is applied to an explicit connected subfamily with constant
profile (4.4), not to `U^f_{4,10,1}`. Non-generic strata (an `A_4`
point, several critical points in one fibre, ...) are separate connected
components of their own equisingular-equicritical loci; the `(4,14)`
`A_4` member of section 3 is closed only individually.

4.2 Theorem 3. Let `lambda -> (p_lambda, q_lambda)` be a path in
`U^f_{n,s,k}`, `B_0` a geometric basis of `C_0`, `B_lambda =
Theta_lambda(B_0)` its isotopy transport (W2 Theorem T: `x_0` outside a
disk containing all critical values along the path, `Theta_lambda` an
isotopy of `A^1_x` carrying `c_i(0)` to `c_i(lambda)`). Then: (i) the
braid monodromy factorization of `B_lambda` is constant (values in the
discrete group `B_n` under the canonical identification of the fibres,
whose `n` punctures move continuously); (ii) the standard local disks
(cusp disks, FOLD disks, node disks) are constant isotopy classes, so the
local free factors `X_t(B_lambda) <= F_n` and the fold-inclusive chain
configuration `H^{ch}_all(B_lambda, j_0)` are constant; (iii) the ZvK
presentation `G_lambda = F_n / << g^{-1}(g . beta_i) >>` is constant, so
`G_lambda = G_0` as a quotient of the same `F_n`, and `im(H^{ch}_all(B_lambda,
j_0))` is the same subgroup of the same group. Consequently, on a
connected stratum, each of the following is either true for all members
or for none: FOLD-CLEAN-CHAIN for the transported basis; `im(H^{ch}_all)
= G` (or of finite index `1` in every finite quotient); `G = Z`.

Proof. (i) and (ii) are W2 Theorem T's proof verbatim with fold values
treated like cusp values: the fold's local type (simple tangency, local
braid a half twist on the two coalescing strands) is constant along the
path, and the transported fold disk is the isotopy class of a small disk
around the coalescing pair, transported along the arm. (iii) is immediate
from (i): the relators are the same words. QED

4.3 Corollary (closed strata). Let `U^f_{n,s,k}` contain a certified
member for which EITHER (a) some geometric basis is fold-clean
(`H^{ch}_all = F_n`), OR (b) `G = Z`, OR (c) `im(H^{ch}_all(B, j_0))` has
index 1 in `G`. Then every member of `U^f_{n,s,k}` is excluded as the
complete irreducible nonproper divisor of a polynomial Keller map with
`mu > 1`: in case (a) by Theorem 2 and C/284--285 (with C/201--202, C/31,
C/126); in case (b) by the reviewed abelian-complement node
(`UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM`, cited in
`../SI-crossed-corridor/02-result.md` section 4: `pi_1(A^2 \ C)` abelian
for the complete nonproper set forces `mu = 1`); in case (c) by Theorem 2
directly (the `G`-level weakening). Cases (b) and (c) transport the
`G`-level statement without any equisingularity import: the constancy of
the presentation is proved in 4.2 (iii).

4.4 The `s = 5` special-infinity family. `si_lam_profile_set.py`
computes, for `p = t^4+4t`, `q_lam = t^10+10t^7+30t^4+20t+lam(t^6+6t^3)+
(6lam-20)t^2`, the polynomial conditions in `lam` for the constant
profile (ordinary cusp at `t = -1`; simple folds at `t^2-t+1 = 0`;
residual of degree 14, squarefree, coprime to `p'`; seven distinct node
values distinct from the three `p'`-values `-3, -3zeta, -3zeta^2`):
their roots form an explicit set `S'` of 25 values (`3 notin S'`;
`si_lam_profile_set.log`), containing `10/3`, `80/9`, `4`, `25/9`,
`(5 +- 5 sqrt(3) i)/3` and the roots of the residual discriminant.
`C \ S'` is connected, so by 4.2 (iii) `G_lam = G_3 = Z` for every
complex `lam notin S'`, and the abelian-complement node excludes every
such member as the complete nonproper divisor of a Keller map with
`mu > 1`. This is `../SI-crossed-corridor/02-result.md` (B2) without its
flagged equisingularity import (replaced by the constancy of the ZvK
presentation along the family, W2 Theorem T's isotopy argument); the
sirocco spot checks there at `lam = 1, 5, 0, 100, -7, 10/3, 80/9` are
consistent (`10/3`, `80/9` lie in `S'` and are covered only by those
direct computations). Birationality holds for every `lam`: the parametrization is
non-birational iff `Res_u(A, B)` vanishes identically in `t`, and the
leading coefficient `8(3lam-10)` and the constant coefficient
`32(23lam^3-252lam^2+840lam-998)` of `R(t, lam)` are coprime in `lam`
(`si_lam_birational_check.log`).

## 5. Controls

(C1) Wrong frame (falsification (d)), `wrong_frame_control.py`
(`wrong_frame_control.log`): `Omega = {1,2,3}`, `mu = 3`, `d = 1`, `R =
{3}`, `k = 1`, `N = 0`, one fold; source Euler gives `n_1 = 1`. Bad group
`K_1 = < (12) >`, tube-whiskered fold group `< g_0 > = < (12) >`: joint
group of order 2, common retained fixed sheet `{3}`. Rewhiskering the
fold group by the non-tube `w = (23)` (it does not preserve `R`) gives
`< (13) >`; the joint group is `S_3`, transitive, with no retained fixed
sheet. So Lemma F's conclusion needs the whisker to be a tube path; a
merely conjugate word is insufficient (cross-model review control B).

(C2) Node contrast (C/295 s.5): a tube-whiskered node group has retained
fixed set of size `2d - mu`; adding it degrades the union bound by
`mu - d`. A fold group has retained fixed set `R` (Lemma F (iii)); the
bound is unchanged. Exact, no computation needed.

(C3) Bad-only fibre criterion: `H_badonly` (chain of bad clusters
ignoring folds) has infinite index in `F_n` for every curve and base
sheet in section 3, and for base sheets not in any bad cluster nothing
attaches at all (2.1).

(C4) Dirty bases: `F45` (14/65 within two moves), `R295` (11/101),
`SIlam3` (160/190) have fibre-dirty fold-inclusive chains; for `R295`
two of them (`hw3p_3p`, `hw1m_1m`) are `G`-level dirty (intransitive
`S_4` images in the `S_5` action), section 3 (4). Positive control: the straight-arm
bases of the same curves are clean and generate.

(C5) Straight-arm failure: `SIlam3` from five base points (section 3
(3)), while `SIlam1` in the same family is straight-arm clean; the fold-inclusive STRAIGHT-ARM statement is refuted as a
universal statement (at least for non-coprime special-infinity members).

(C6) Exact identities: (F1) `x . beta_f = x y x^{-1}`, `y . beta_f = x`
verified on every fold piece of every basis (23 fold pieces over all
runs); (F2) verified for every fold chain factor; (T1)/(T2) verified for
`R295` in all seven low-degree actions. Mutation: replacing the tube
word `beta_t` by a non-tube word changes `K_t(tube)` (a non-tube whisker
of a fold group is `< w g_0 w^{-1} >`, and in the `S_5` action of `R295`
`w = g_2` moves the fixed point of the transposition `rho(g_1)`), which
is (C1) on the actual curve.

## 6. SCOPE, CONSUMER, MUTATION CONTROLS, RESIDUAL, NON-CLAIMS

SCOPE. (i) Lemma F and Theorem 2 are universal for the class (all `n`,
all unibranch bad types, any number of simple folds, no coprimality):
they reduce fold-inclusive tube generation to bad-only `(EXISTS-BAD)`
and give the fibre-level producer FOLD-CLEAN-CHAIN. (ii) Theorem 3 +
section 3 close the generic fold strata `U^f_{n,s,k}` for
`(n,s,k) in {(3,4,1), (3,5,1), (3,7,1), (4,5,1), (4,5,2), (4,7,2),
(5,6,2), (5,6,3), (5,3,2), (5,4,3), (6,5,4)}` (eleven Zariski-open
dense subsets of the corresponding coprime fold parameter spaces) under
the hypotheses (U1)--(U4), and W2's special-infinity `s = 5` family for
all `lam notin S'` (4.4). For the nine coprime strata with `G = Z` and
for the `s = 5` family the closure is by 4.3 (b); for `(5,4,3)`,
`(6,5,4)` (nonabelian `G`) by 4.3 (a)/(c). The `(4,14)` `A_4` member
`SIs7` is closed individually (`G = Z`).
Note that a stratum with `k = s - 1` (`Q'` of degree `s-1` vanishing
exactly at the `k` cusps) is W2's no-fold stratum `U_{s,n}` after
swapping the coordinates: `(5,4,3) = U_{4,5}`, `(5,3,2) = U_{3,5}`,
`(6,5,4) = U_{5,6}`, all already closed by W2. For these the new content
is only the fold-frame certificate (Theorem 2's mechanics on a
nonabelian `G`). The genuinely new closed strata are the eight with
`k < s - 1`: `(3,4,1), (3,5,1), (3,7,1), (4,5,1), (4,5,2), (4,7,2),
(5,6,2), (5,6,3)`, all with `G = Z` (closed by 4.3 (b)); `F34` is a fold
curve in both coordinate projections, so these are not W2 curves in
disguise.
(iii) Individual curves: the two-critical A6 curve and all other curves
of section 3.

CONSUMER. Theorem 2 => `(EXISTS-BAD)` (W1 5.3's tube system, now with
fold passes, literally C/284's `tau_i` in a vertical tube over a compact
set of `C^o` avoiding the folds) => C/284 Theorem 4.1 + C/285 => with
C/201--202, C/31, C/126: not a complete irreducible nonproper divisor
with `mu > 1`. Lemma F (iii) feeds C/284's union bound unchanged. For
`G = Z` members the consumer is the reviewed abelian-complement node.
Theorem 3 (iii) is a consumer-free transport of the `G`-level statement.

Coprimality (coordinator question). C/284--285 impose NO condition on the
coordinate degrees. C/284 section 2: "Let `F:X=A2 -> A2` be an actual
polynomial Keller map, let `D=S_F` be its complete reduced nonproper
divisor, and assume `D=C` is irreducible with normalization `A1`. Let
its finite singularities be `N` ordinary nodes and `k>=1` unibranch
points `y_1,...,y_k` of arbitrary analytic types." C/285 section 3: "For
a rational irreducible curve with `N` nodes and `k` unibranch finite
singularities, `chi(C^o) = 1 - 2N - k`, `chi(A^2 \ C) = N`", and its
verdict: "PASS, scoped to the stated tube-frame repair ... under its
explicit actual-source hypotheses" (C/201--202, C/31, C/126). The ZvK
side needs only a finite `x`-projection (`p` nonconstant) and
birationality. Hence Lemma F, Theorem 2 and Theorem 3 apply to
special-infinity members with folds (any degrees), unifying the fold
part of H_A with the one-bad-point part of H_B at the level of the
producer statement: for `k = 1` the whisker is irrelevant and
`(EXISTS-BAD)` reads "the single bad local group generates `G`", which
Theorem 2 supplies from a fold-clean chain.

MUTATION CONTROLS. (M1) whisker not in the tube: (C1); (M2) node instead
of fold: (C2); (M3) folds omitted from the chain: (C3); (M4) basis:
(C4), including a `G`-level failure; (M5) straight-arm basis assumed
clean: (C5); (M6) hypotheses U1--U4 (e.g. a critical-value collision, or
a non-simple fold) put a member outside the stratum: Theorem 3 says
nothing there (the exceptional `lam in S` of the `s = 5` family).

RESIDUAL (first open implication after this packet). For the fold class
of H_A the universal producer is now:

> (FOLD-CLEAN-CHAIN, one per stratum) for every generic fold stratum
> `U^f_{n,s,k}` not in the list, some member admits a geometric basis
> whose fold-inclusive chain configuration generates `F_n` (or has
> `G`-level index 1, or has `G = Z`);

plus the non-generic strata (higher unibranch bad types such as `A_4`,
`E_6`, several critical points in one fibre, non-simple folds), one
certified member per connected component. This is the same shape as
W2's `(ONE-PER-TYPE)`, with the strata indexed by `(n, s, k)` instead of
`(n, s)`, and it now also covers the one-bad-point special-infinity
members (no coprimality). The uniform candidate is NOT the straight-arm
basis (C5); a candidate that survives all tests here is "some
single-Hurwitz-move neighbour of a straight-arm basis is fold-clean",
which is evidence only. The `n = 3` Farey descent of W2 section 3
extends to fold factors (parabolic `P_v^1`) but is not developed here.

NON-CLAIMS. No universal fold-class theorem; no claim that fold groups
add generation in `G` (they never do, Lemma F); no fold-inclusive
STRAIGHT-ARM theorem (refuted); no claim for strata outside the list or
for non-generic members other than the `A_4` component containing
`SIs7`; no claim that `G`-level dirty bases are rare; the transport
Theorem 3 is author level and inherits W2 Theorem T's status; Theorem 2
inherits W1 5.2's author status and adds the vertical-tube remark (2.3
(a)), which a reviewer should check against C/284's tube definition --
this is precisely the adapter that the fresh Luna review of
`../R1-no-fixed-sheet/` (PLAN after `e734bbf1`) declares unproved for
the `(3,8)` closure ("the displayed words are not yet proved to be the
actual C/284 same-normal-tube local groups"); the same literal
braid/path certificate is required here for the `R295`, `RA1`, `RE5`
closures, and until it is reviewed those are `(EXISTS-BAD)` at the
ZvK-model scope of W1 (1.1) only; no
multibranch bad points; no Keller-source construction; no JC2 statement.
The `s = 5` family closure is conditional on the abelian-complement node's
reviewed scope (complete nonproper set) and on 4.2 (iii), which a
reviewer should read as the standard constancy of the ZvK presentation
in an equicritical family, proved here only for the transported basis.
