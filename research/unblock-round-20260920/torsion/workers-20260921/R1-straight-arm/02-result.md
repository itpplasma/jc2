# R1 STRAIGHT-ARM: refutation by exact countercontrols, the chamber theorem, ten more closed types, and the far-arm residual

21 September 2026. Fable/Claude worker packet, AUTHOR level. Directory
`research/unblock-round-20260920/torsion/workers-20260921/R1-straight-arm/`.
Companion: `01-target-and-bridge.md` (target, bridge, falsification log),
`README.md` (provenance, handoff), `receipt.txt` (commands, outputs).
Consumed inputs: W1 (`../R1-nofold/02-result.md`) 1.1, 5.1--5.3 (1.1 and
5.2--5.3 PASS-WITH-SCOPE in the fresh review committed as `344af172`
during this session; W1 3.3 FAIL-WITH-SCOPE there and NOT used here);
W2 (`../R1-clean-chain/02-result.md`) 3.1 (L1, L2), 3.2 (n = 3 slopes),
4.1--4.3 (stratum `U_{n,s}`, Theorem T, corollary), section 5 (certified
types), `chain.py`/`freegrp.py`/`psl3.py`. Reviewed consumers: C/284
Theorem 4.1, C/285, C/201--202, C/31, C/126.

Summary (exact unless marked evidence):

* (R) The EXACT TARGET, STRAIGHT-ARM ("every straight-arm basis of every
  generic no-fold curve is clean"), is FALSE. Exact countercontrols: the
  certified `U_{3,7}` member `N37` from `x_0 = -2031/500 +- i/50`, the
  certified `U_{4,9}` member `N49` from `x_0 = -1001/500 - 31i/1000`, the
  certified `U_{4,11}` member `N411s2` from `869677/1000 +- i/500` and the
  certified `U_{4,13}` member `N413s8` from `-3059/1000 + i/500` have
  DIRTY straight-arm bases (chain configuration of infinite index in `F_n`
  for every base sheet; sirocco braids + W2's Stallings folding,
  independently replayed by GAP's FGA package; for `N37` the `SL(2,Z)`
  slope determinant is `-3`). Section 2.
* (C) THEOREM C (chambers and walls, author proof): for any curve with a
  finite `x`-projection the straight-arm basis is constant (up to the
  transport conjugation) on the chambers of the arrangement of wall rays
  `R_{a,b} = {c_a + l(c_a - c_b) : l > 0}`, and crossing a wall applies
  the block-reversal Hurwitz action in which every farther factor is
  conjugated by the nearer ones. Validated exactly against independent
  sirocco transport braids at eight walls with blocks of 2, 3, 4, 5
  collinear values. Consequences: STRAIGHT-ARM(C) is a finite
  computation per curve; conjugate chambers of a real curve agree.
  Section 3.
* (E) Complete chamber enumerations (`chambers.py`): `T34` 2/2, `N38s1`
  22/22, `A1` 45/45, `A2` 32/32, `A3` 49/49, `c295` 49/49, `N57` 604/604,
  `N58` 1176/1176, `N67` 1850/1850 chambers clean; `N37` 41/43 and `N49` 632/676 clean,
  their dirty chambers all bounded; every unbounded chamber of the eleven
  enumerated curves is clean (482). But the far-chamber weakening is
  ALSO refuted: `N411s2` from `x_0 = 2000 + 5i` (an unbounded chamber
  along the positive real axis, margin `0.025 x` spacing) is dirty.
  Section 4, section 6.
* (T) Nine further generic types closed at author level through W2's
  Theorem T: certified members of `U_{n,s}` with a clean basis for
  `(n,s) in {(3,8), (3,10), (4,11), (4,13), (5,9), (5,11), (6,11),
  (7,8), (7,10)}`; the certified `(8,9)` member's run did not finish in
  the session (`receipt.txt`), so `(8,9)` is not closed. Section 5.
* (F) Every universal-over-base-values weakening tested is dead
  (all chambers; far chambers). What survives is the EXISTENTIAL
  statement EXISTS-CHAMBER (every generic no-fold curve has a clean
  straight-arm chamber; true for all 31 curves with a straight-arm basis
  computed here or in W2, and most chambers are clean) and, as a canonical candidate, CUSP-ARM (chambers adjacent
  to a cusp value: clean in every enumeration so far, section 6). The
  first open implication is therefore W2's ONE-PER-TYPE (one clean
  member per remaining type), for which straight-arm bases from far or
  cusp-adjacent base values are a reliable but unproved source.
  Section 6.
* (M) The mechanism that the assignment proposed ("linear transport
  along a straight arm makes the transported cluster disk standard") is
  refuted at the level of arcs by the exact `T34` wall computation, and
  the naive Dehn-twist intersection count fails for arcs ending inside
  the node circle (over/under flip); the `N37` trace shows a node--cusp
  wall at which the geometric twist direction turns a Farey pair
  (`det = -1`) into `det = -3`. Section 7.

## 1. Setting and notation

`C` is the image of `t -> (p(t), q(t))`, `n = deg p < s = deg q`,
`gcd(n,s) = 1`, no-fold (`q' = A p'`), generic (W2 (U1)--(U4)) unless
said otherwise. `c_1, ..., c_r` are the critical values of the
`x`-projection (`r = n-1+N`, `N = (n-1)(s-3)/2`: `n-1` cusp values, `N`
node values). For a base value `x_0`, the straight-arm basis
`B_str(x_0)` is the geometric basis whose arm to `c_i` is the segment
`[x_0, c_i]`, factors in increasing argument of `c_i - x_0`
(`sa_basis.sage`: segment to the nearest vertex of a small square around
`c_i`, square counterclockwise, back; every segment braid from Sage's
certified `braid_in_segment`, sirocco). `x_0` is in general position iff
`x_0` is not critical and no `c_a` lies on a segment `[x_0, c_b]`,
`b != a`. Cleanliness, chain configuration `H^{ch}(B, j_0)`, local free
factors `X_t` and clusters are W1 5.1 / W2 section 1; the fibre-level
test is W2's `chain.py` (Stallings folding; index 1 = clean, `None` =
infinite index = dirty). All frozen braid data are JSON files
`data/<tag>_words.py` (braid words, pieces `(alpha, gamma, X)`, critical
values in argument order, base value, general-position margin).

## 2. Refutation of STRAIGHT-ARM: exact countercontrols

2.1 `N37`: `p = t^3 + t^2 + t`, `q = 45t^7 + 35t^6 + 21t^5 + 45t^3 + 45t^2
+ 45t` (W2's certified member of `U_{3,7}`; certificate re-run in
`logs/gen_curves.log`/W2 `profiles.log`). Critical values: nodes
`-1.6457`, `-0.2747` (real), `-1.5028 +- 0.1676i`; cusps `-0.2593 +-
0.2095i`. Base value `x_0 = -2031/500 + i/50` (general position: arm
margin `0.0345 x` spacing, `sa_basis.sage` output
`data/N37_dirtyA_words.py`): factors in argument order of types
`(2,3,2,2,3,2)` (`s^2` node, `s^3` cusp), total braid conjugate to
`(s_1 s_2)^7`, cusp clusters `{1,2}`, `{1,3}`; the chain configuration has
rank 3 and infinite index in `F_3` for `j_0 = 1, 2, 3`
(`sa_chain.py`: `chain index per j0 = [None, None, None]`). In W2's
`SL(2,Z)` model (`slopes3.py`) the cusp slopes are `(1,-2)` and `(1,1)`,
`det = 3`; by W2 3.2 (`|det| = 1` iff clean, verified 47/47 there) this
is a genuinely dirty basis. The conjugate base value `-2031/500 - i/50`
gives the conjugate dirty basis (`N37_dirtyB`, slopes `(1,-1)`, `(1,2)`,
`det = 3`).

2.2 `N49`: `p = t^4 + t^3 + t^2 + t`, `q = 224t^9 + 189t^8 + 144t^7 +
84t^6 + 224t^4 + 224t^3 + 224t^2 + 224t` (W2's certified member of
`U_{4,9}`). Base value `x_0 = -1001/500 - 31i/1000` (margin `0.0170 x`
spacing, `data/N49_dirtyA_words.py`): twelve single-piece factors
`(2,2,3,2,2,3,2,2,2,3,2,2)`, total braid conjugate to `(s_1 s_2 s_3)^9`,
cusp clusters `{2,4}, {1,2}, {1,3}` (a tree), chain rank 4, infinite
index for every `j_0`.

2.3 `N411s2` (type `(4,11)`, certified, `curves.txt`): the two base values
`869677/1000 +- i/500` (F1's `colA/colB`, on either side of the positive
real axis far to the right of all seven real critical values; margin
`2.6e-5 x` spacing, `eps = 8e-7 > 10 x` the `10^-8` Gaussian rounding of
the critical values, so the arms are certified to pass the tiny squares)
give dirty bases: 15 factors `(2,2,3,2,...,3)`, clusters
`{3,4},{1,4},{2,4}`, rank 4, infinite index for every `j_0`. These base
values lie in the wedge `{Re x > 496.24, 0 < |Im x| < 0.00483 (Re x -
496.24)}` between the real axis and the shallowest wall ray from the
rightmost real node `496.2408` (away from the cusp `4.719 - 2.376i`);
this wedge is a chamber that is UNBOUNDED (no wall ray enters it), so
it is a far chamber: see section 6 for the far-wedge test.
`N413s8` (type `(4,13)`, certified): `x_0 = -3059/1000 + i/500` (the
picker's `in` point, margin `0.014 x` spacing) gives a dirty basis
(18 factors, clusters `{2,3},{1,2},{1,4}`, rank 4, infinite index).

2.4 Independent replay. GAP's FGA package (a second Stallings-folding
implementation) returns rank `n` and index `infinity` for the chain
generators (base sheets 1 and `n`) of `N37_dirtyA`, `N49_dirtyA`,
`N411s2_colA`, `N413s8_lean_in`, and rank `n`, index 1 for the clean
controls `N37_far`, `N49_far`, `A1_m4_3` (`fga_replay.py`,
`logs/fga_replay.log`).

2.5 The `N37` and `N49` base values were PREDICTED by the chamber enumeration of
section 4 (which uses only one sirocco basis per curve and the
combinatorial wall rule of Theorem C) and then CONFIRMED by an
independent direct sirocco computation from that base value. The two
methods share only W2's `chain.py` test. The base values are Gaussian
rationals; the runs are replayable (`receipt.txt`).

2.6 What the countercontrols refute. The universal quantifier over base
values in STRAIGHT-ARM (and a fortiori the (TREE) bridge for every
straight-arm basis). They do NOT refute W2's CLEAN-CHAIN for these curves
(`N37`, `N49`, `N411s2`, `N413s8` have clean bases: W2 section 5, 41 resp.
632 clean chambers here, and the `lean` runs of section 5), nor Theorem T, nor the consumer composition; they refute
the proposed uniform MECHANISM (section 7).

## 3. Theorem C: chambers, walls and the block-reversal rule

3.1 Walls and chambers. Let `c_1, ..., c_r` be the distinct critical
values of a finite `x`-projection (any curve; no no-fold or genericity
hypothesis). For `a != b` put `R_{a,b} = {c_a + l (c_a - c_b) : l > 0}`
(the open ray from `c_a` pointing away from `c_b`); `x_0 in R_{a,b}` iff
`c_a` lies on the open segment `(x_0, c_b)`. Let `W` be the union of the
rays and `Omega = C \ ({c_i} cup W)`: exactly the base values in general
position. A CHAMBER is a connected component of `Omega`. Chambers are
open; there are finitely many (`Omega` is the complement of finitely many
closed rays and points); a chamber is UNBOUNDED iff it contains base
values of arbitrarily large modulus.

3.2 Theorem C. (i) (constancy) For `x_0, x_0'` in the same chamber and any
path `gamma` between them inside the chamber, let `tau` be the braid of
the fibre bundle along `gamma` (for a segment, Sage's
`braid_in_segment(x_0, x_0')`). Then the straight-arm factorization at
`x_0'` is the factorization at `x_0` conjugated factorwise by `tau`
(`beta_i' = tau^{-1} beta_i tau` in the convention validated below), up
to a cyclic rotation of the linear order. Hence the far-based local
factors are transported by the automorphism `tau` of `F_n`, the clusters
by its sheet permutation, and `H^{ch}(B_str(x_0'), pi_tau(j_0)) =
H^{ch}(B_str(x_0), j_0) . tau`: cleanliness is constant on chambers.
(ii) (walls) Let `gamma: [-1, 1] -> C` cross `W` exactly at `gamma(0) = m`
(not a critical value), transversally to the line `L` through `m`
containing the rays through `m`. On each side of `m` on `L` list the
critical values on `L` by increasing distance from `m`:
`c_{a_1}, ..., c_{a_k}` (`k >= 2` on at least one side; a side with
`k <= 1` contributes nothing; the line `L` is unique for `m` on a single
ray, and if several non-collinear rays pass through `m` perturb `gamma`
to cross them one at a time). In the argument order at `gamma(-eps)` the
block `{a_1, ..., a_k}` is contiguous (cyclically), in the order of
increasing or decreasing distance; at `gamma(+eps)` it is reversed. The
factorization at `gamma(+eps)` (transported along the short path, which
has trivial braid up to the fibre normalization) is obtained from the one
at `gamma(-eps)` by the REVERSAL of each block, realized by any sequence
of adjacent Hurwitz moves in which, at each swap of two block factors,
the factor of the FARTHER critical value is conjugated by the factor of
the nearer one: in W2's `chain.Basis.move` convention, if the nearer
factor stands first, `(a, b) -> (a b a^{-1}, a)` (`sign -1`, local
factor `X_b -> X_b . a^{-1}`); if the farther stands first, `(a, b) ->
(b, b^{-1} a b)` (`sign +1`, `X_a -> X_a . b`). Factors outside the
blocks are unchanged.

Proof. (i) For `x_0 in Omega` the star `S(x_0) = cup_i [x_0, c_i]` is
embedded (arms pairwise meeting only at `x_0`, no critical value in the
interior of an arm). Along a path in a chamber the family of stars is a
continuous family of embedded stars in `C` with fixed tips; by isotopy
extension there is an ambient isotopy of `C` fixing the critical values
and carrying `S(x_0)` to `S(x_0')`. The loops "arm, small circle, arm
back" are therefore carried to each other, i.e. the geometric bases
coincide up to the change of base value along the path. The braid
monodromy of a loop based at `x_0'` equals `tau^{-1}(...)tau` for the
braid `tau` of the base path (the fibre identification), and the cyclic
order of the arms by argument changes only when two arms have the same
direction, which happens only on `W`; so the linear order changes by
rotation only. The chain configuration is built from the local factors,
their clusters and a base sheet, all transported by `tau`, whence the
last statement; and the far-based local factor of an arm does not depend
on the position of the arm in the list.
(ii) First let a single ray `R_{a,b}` pass through `m` (so `c_a` is the
nearest critical value on `L` on its side and `c_b` the only other one).
As `x_0` crosses `m`, the arm `[x_0, c_a]` moves by an isotopy avoiding
critical values (`c_b` is beyond `c_a`), so the loop `lambda_a` is
unchanged; the arm `[x_0, c_b]` sweeps across `c_a` exactly once, so
`lambda_b` becomes `lambda_a^{e} lambda_b lambda_a^{-e}` with
`e = +-1`, and `a, b` swap their (adjacent) positions in the argument
order. The product of all factors in argument order is the loop around
a large disk containing all critical values, independent of the star;
with `lambda_a` fixed and the positions swapped this forces `e`:
`(a, b) -> (a b a^{-1}, a)` and `(b, a) -> (a, a^{-1} b a)` are the only
options preserving the product (`(a^{-1} b a) a != a b`). These are
exactly the two moves stated. For a block of `k >= 3` collinear values,
the factorization is locally constant under small perturbations of the
critical values that keep them distinct (the braid monodromy of a
geometric basis is determined by the isotopy class of the star relative
to the critical values, and the star at a fixed `x_0 in Omega` is
isotoped along with the perturbation), and a generic small perturbation
of `c_{a_2}, ..., c_{a_k}` off `L` separates the rays `R_{a_i, a_j}`, so
that the path crosses them one at a time; each crossing is the
two-element case and the composite is the reversal of the block. The
composite does not depend on the order in which the two-element
crossings occur (the Hurwitz action of the reversal is the action of the
Garside element `Delta_k` of `B_k`, independent of the chosen positive
word), which is why any bubble-sort sequence may be used. Blocks on the
two sides of `m` involve disjoint sets of factors and commute. QED

3.3 Exact validation (`logs/validate_walls.log`, `validate_transport.sage`).
For each pair of sirocco bases from `x_0 +- i delta` across a real wall,
the moves predicted by `chambers.py --wall` were applied to the `+` basis
and the result compared with the `-` basis conjugated by the sirocco
transport braid `tau = braid_in_segment(x_0 + i delta, x_0 - i delta)`
(exact braid equality, up to a rotation of the list):

    curve  x_0   collinear block(s)            moves (pos:sign)                 result
    T34    -1    [c0,c1,c2] (3)                 0:-1,1:-1,0:-1                  B = tau^-1 A tau
    A1     -5    [c0,c1] (2)                    2:-1                            B = tau^-1 A tau
    N67    -2    [c0,c1,c2] (3)                 6:-1,7:-1,6:-1                  B = tau^-1 A tau
    N49    -3    [c0,c1,c2,c3] (4)              4:-1,5:-1,4:-1,6:-1,5:-1,4:-1   B = tau^-1 A tau
    N38s1  -8    [c0..c4] (5)                   ten moves, all sign -1          B = tau^-1 A tau
    N38s1   8    [c4..c0] (5)                   ten moves, all sign +1          B = tau^-1 A tau (rotation 5)
    N38s1   0    [c2,c3,c4] and [c1,c0] (3 + 2) 3:-1,4:-1,3:-1,0:1              B = tau^-1 A tau (rotation 2)
    T34    0.111 [c1,c0] (2)                    0:1                             B = tau^-1 A tau (rotation 2)

and the same-chamber statement (i) for `T34_far -> T34_in -> T34_nearc ->
T34_nearn -> T34_colA` (`tau = s_1`, `s_2`, `1`). The convention
`B = tau^{-1} A tau` held in every case; the wrong direction at a wall
(`0:-1` for `T34` at `0.111`) gives no conjugation relation. Independent
of this, the chamber walk's chain-index verdicts agree with the sirocco
bases at all 5 or 6 sampled base values of every enumerated curve
(`logs/chambers*.log`, "validate" lines).

3.4 Corollaries. (a) STRAIGHT-ARM(C) for one curve is a finite
computation: one sirocco basis, the ray arrangement, one chain test per
chamber. (b) If `p, q in R[t]`, complex conjugation of `A^2` maps
`B_str(x_0)` to `B_str(conj x_0)` and induces an isomorphism of the
fibre free groups carrying local factors to local factors and the chain
configuration to a chain configuration, so conjugate chambers have the
same verdict (observed: `N37`'s two dirty chambers are conjugate; all
enumerations are conjugation-symmetric). (c) The cleanliness of a
straight-arm basis is NOT Hurwitz-invariant and not even invariant under
reversing one wall move: for `N49` from the base value `nearc`
(`x_0 = -161/500 + i/500`), at the wall where the cusp value `c_4` lies
on the segment to the node value `c_3` (factors at positions 3, 4), the
geometric move `3:+1` (the node's arm sweeps over the cusp value) is
clean and the reverse move `3:-1` (the cusp's arm swept over the node)
is DIRTY (`logs/batch_a.log`/`wall_move.py`; the reverse move is a
legitimate geometric basis of `N49` but not a straight-arm one). So the
direction of the twist at a node--cusp wall is load-bearing.

## 4. Complete chamber enumerations (exact, per curve)

`chambers.py CRIT SEED` enumerates the chambers of a curve through the
arrangement of the lines through pairs of critical values (faces =
sign vectors, sample points = offset edge midpoints with the edges cut
at the critical values on the line and at the intersections with the
other lines), merges faces across the open segments `(c_a, c_b)` (no
wall there), transports the seed sirocco basis through a BFS spanning
tree of wall crossings by the rule of Theorem C(ii), and runs W2's chain
test in every chamber for every base sheet. Redundant crossings (cycles
in the chamber graph) are checked for a consistent chain-index profile
(they may differ by the simultaneous conjugation induced by the loop of
base values, which does not change the profile). Sirocco bases at the
other sampled base values of the curve are compared with the walk
(chain indices and the degree sequence of the cluster tree; all agree).

    curve  (n,s)  r   lines  chambers  unbounded  clean/all   dirty (all bounded)   log
    T34    (3,4)   3    1        2         2         2/2        0                  chambers2.log
    N38s1  (3,8)   7   12       22        22        22/22       0
    N37    (3,7)   6   15       43        26        41/43       2  (x_0 = -4.06 +- 0.02i)
    A1     (4,5)   6   15       45        27        45/45       0
    A2     (4,5)   6   15       32        27        32/32       0
    A3     (4,5)   6   15       49        26        49/49       0
    c295   (4,5)   6   15       49        30        49/49       0
    N49    (4,9)  12   61      676        64       632/676     44  (e.g. x_0 = -2.00 - 0.03i)
    N57    (5,7)  12   66      604        86       604/604      0
    N58    (5,8)  14   86     1176       106      1176/1176     0
    N67    (6,7)  15  103     1850        86      1850/1850     0                  chambers3.log

Totals (eleven curves): 4548 chambers, 4502 clean, 46 dirty, all 46
bounded and node-adjacent; 482 unbounded chambers, all clean; all
cusp-adjacent chambers clean (`logs/chambers4.log`). For `N37` the BFS path from the far seed
chamber to the dirty chamber, with W2's `SL(2,Z)` slopes
(`logs/n37_trace.log`):

    x_0 = 2.31+2.71i  (seed, unbounded)  cusp slopes (1,0),(0,1)   det  1
    -> wall: node c_5 on [x_0, c_1]        (1,0),(0,1)   det  1
    -> wall: node c_5 on [x_0, c_4]        (3,1),(1,0)   det -1
    -> wall: node c_1 on [x_0, c_4]        (1,1),(1,0)   det -1
    -> wall: node c_0 on [x_0, c_2]        (1,1),(1,0)   det -1   (x_0 = -1.73+0.07i)
    -> wall: node c_0 = -1.6457 on [x_0, cusp c_4 = -0.2593-0.2095i]:
                                          (5,3),(1,0)   det -3   DIRTY (x_0 = -4.06+0.02i)

At the last wall the node slope `beta = (2,1)` is a Farey neighbour of
both cusp slopes (`det(beta, (1,1)) = 1`, `det(beta, (1,0)) = -1`) and
W2's formula `d -> d + k det(beta, alpha') det(alpha, beta)`, `k = +-2`,
gives `-1 -> -3` for the GEOMETRIC crossing direction (`-1 -> 1` would
have been the clean alternative). So the wall-crossing "sign
conspiracy" that would be needed for a universal statement fails at an
explicit node--cusp wall; this is the exact mechanism-level
countercontrol (section 7).

Interpretation of the chamber counts: `N38s1` and `T34` (few critical
values, several real) have only unbounded chambers; in the enumerated
curves the dirty chambers are bounded, small, and sit "behind" nearly
collinear pairs, which is why W2's 15 samples and most of F1--F3's
samples never hit one. `N411s2` (section 6.1, not enumerable here at
`r = 15` within the time bound) shows that an unbounded chamber can be
dirty as well.

## 5. Further generic types closed (author level, via W2 Theorem T)

For each new curve below, `gen_curves.py` certifies `(p, A) in U_{n,s}`
by W2's (U1)--(U4) exactly (SymPy resultants/discriminants over `Q`;
`logs/gen_curves.log`), `sa_basis.sage` computes the straight-arm basis
from at least one base value (`logs/batch_a.log`) with `r = (n-1)(s-1)/2`
single-piece factors of the expected types and total braid conjugate to
`(s_1...s_{n-1})^s`, and `sa_chain.py` finds chain index 1 for every base
sheet. By W2 Theorem T and Corollary 4.3 (author level), CLEAN-CHAIN
holds on the whole stratum `U_{n,s}`, hence (W1 5.2--5.3) (EXISTS-BAD)
and (C/284 Theorem 4.1 + C/285 with C/201--202, C/31, C/126) the exclusion
of every member of `U_{n,s}` as the complete irreducible nonproper
divisor of a Keller map with `mu > 1`.

    tag      (n,s)   p                                  q (denominators cleared)                                     N   clean bases (tags)
    N38s1    (3,8)   t^3+t^2-2t                         36t^8+12t^7-98t^6+36t^5+189t^4+108t^3-216t                 5   far,in,nearc,nearn,colA,colB, 6 col (b)   CLOSED
    N411s2   (4,11)  t^4-3t^3+3t^2+3t                   10080t^11-12852t^10-2800t^9+315t^8+73440t^7-...-90720t    12   in,nearc,nearn,lean_in,lean_nearc (colA/B DIRTY)  CLOSED
    N59s3    (5,9)   t^5-2t^4+t^3+t^2-2t                2100t^9-1155t^8-3180t^7+5110t^6-5292t^5+...+4200t         12   lean_in, lean_nearc            CLOSED
    N310s5   (3,10)  t^3-t^2+t                          540t^10-40t^9+360t^8+540t^7+...+1080t                      7   lean_in, lean_nearc            CLOSED
    N511s7   (5,11)  t^5-2t^4+t^3-3t^2+t                6300t^11-17388t^10+5320t^9+...-18900t                     16   lean_in, lean_nearc            CLOSED
    N611s6   (6,11)  t^6-3t^4+3t^3+t^2+3t               5040t^11-6048t^10-22400t^9+...+45360t                     20   lean_in, lean_nearc            CLOSED
    N413s8   (4,13)  t^4-t^2-2t                         1260t^13+420t^12+630t^11-...+5040t                        15   g2 = -3+7i (lean_in DIRTY)     CLOSED
    N78s4    (7,8)   t^7+2t^4-3t^3-t^2-2t               105t^8-210t^7+192t^5-690t^4+550t^3+90t^2+420t             15   lean_in, lean_nearc            CLOSED
    N710s10  (7,10)  t^7-3t^6+t^5-3t^2+t                21t^10-11t^9-123t^8+3t^7+126t^6-...-42t                   21   lean_nearc                     CLOSED
    N89s9    (8,9)   t^8+3t^7-2t^6-2t^5-t^4-t^3+t^2     2240t^9+11095t^8+9120t^7-...+4480t^2                      21   run unfinished (stopped)       NOT CLOSED

The full polynomials are in `curves.txt`; the exact list of types whose
straight-arm run finished with a clean verdict before the handoff is
recorded in `receipt.txt` section 5 (the machine was shared and the
larger curves are slow; a type is closed only if its line there says
CLEAN). The complex-coefficient members `Z35s11, Z45s12, Z37s13, Z47s14`
belong to types already closed by W2 and are additional evidence that
Theorem T's conclusion holds at non-real members.

## 6. Weakened statements: FAR-ARM refuted, EXISTS-CHAMBER and CUSP-ARM

6.1 FAR-ARM. Call `x_0` FAR if it lies in an unbounded chamber;
equivalently (Theorem C(i)) the arms are isotopic to parallel rays
`{c_i + l e^{i theta}}` in a direction `theta` not congruent mod `pi` to
any `arg(c_a - c_b)`, ordered by `Im(e^{-i theta} c_i)`; the far bases
are indexed by the arcs of the circle of directions cut by the critical
directions, consecutive ones differ by block reversals, and a full turn
conjugates by `(s_1...s_{n-1})^s`. The statement "every far straight-arm
basis of every generic member is clean" held for all 396 unbounded
chambers of the ten enumerated curves but is REFUTED by `N411s2`
(type `(4,11)`): the chamber containing `869677/1000 + i/500` is the
unbounded region `{Re x > 496.24, 0 < Im x < min(boundary rays)}` along
the positive real axis (`logs/n411_wedge_check.log`: the only wall rays
entering the wedge above the axis are the four rays from the upper
complex critical values away from the node `-1782.6`, which enter at
`Re >~ 1360` and stay inside, so the region beneath them is an unbounded
chamber containing both `869.677 + 0.002i` and `2000 + 5i`), and the
direct sirocco basis from `x_0 = 2000 + 5i` (margin `0.025 x` spacing,
`data/N411s2_wedgefar_words.py`) is DIRTY (chain index infinite for
every base sheet; FGA replay rank 4, index infinity). As `x_0 -> +infinity`
in this chamber the basis is the real-morsification basis "arms along
the positive real axis from the right, passing the real critical values
just above"; for `T34` and `N38s1` the analogous bases are clean, so the
real-axis far basis is clean for some real curves and dirty for others.

6.2 What survives (evidence). (EXISTS-CHAMBER): every generic no-fold
curve has at least one clean straight-arm chamber. True for all 31
curves of this packet and W2 (every curve has clean bases from most base
values: `N37` 41/43 chambers, `N49` 632/676, `N411s2` 5 of 8 sampled
base values, `N413s8` 2 of 3). (CUSP-ARM): the straight-arm basis from a
base value in a chamber ADJACENT TO A CUSP VALUE (a sector at `c_k`
between consecutive rays `R_{k,l}`, i.e. `x_0 -> c_k` in a generic
direction) is clean: in the enumerations with the adjacency
classification (`logs/chambers4.log`) all cusp-adjacent chambers are
clean (`T34` 2/2, `N37` 10/10, `A1` 13/13, `A2` 14/14, `A3` 13/13, `c295`
12/12, `N38s1` 8/8, `N49` 32/32, `N57` 44/44, `N58` 52/52: 200/200),
the dirty chambers of `N37` being node-adjacent; all 23 `nearc` samples
of F1 and the `nearc` samples of the lean runs are clean. CUSP-ARM has
a natural reason to be special: near the cusp value `c_k` the arm to
`c_k` is tiny, the cusp disk of `c_k` is the standard short arc, and the
other arms are the straight segments from `c_k` itself; but no proof or
mechanism is offered, and `N411s2`'s and `N413s8`'s adjacency structure
was not enumerated (`r = 15, 18`).

6.3 Consequence for the consumer. Neither surviving statement is needed
in universal form: W2's Theorem T needs ONE clean member per type, and
the practical source of clean members is any straight-arm basis from a
far or cusp-adjacent base value, checked by `chain.py`. The uniform
producer for all types remains open; the first open implication is W2's
ONE-PER-TYPE, now with the exact knowledge that no base-value-universal
version of the straight-arm construction can prove it.

## 7. Why no local mechanism proves wall-crossing invariance (exact controls)

7.1 The proposed mechanism ("along a straight arm the transported cluster
disk is standard / the transport is linear") is not even true for a
single wall crossing: in `T34` from `x_0 = 0.111 +- 0.001i` (both sides
of the wall where the real node value `0.0741` lies on the segment to
the cusp value `0`), the cusp free factor `X_0 = <g_1, g_3>` (the arc
from puncture 1 to puncture 3 passing puncture 2 on one side) becomes
`<g_3, (g_2 g_3)^{-1} g_1 (g_2 g_3)>`, a conjugate of `<g_1, g_2 g_3
g_2^{-1}>` (the arc passing puncture 2 on the OTHER side); the transported
cusp disk is not the same standard disk on both sides, and no straight-arm
disk is "standard" in a base-value-independent sense
(`wall_compare.py`, `wall_invariance.py`: at every node--cusp wall tested,
`X_j . beta_m != X_j`).

7.2 The naive Dehn-twist count fails for arcs ending at punctures. For
simple closed curves, `i(T_delta(a), b) = i(delta, a) i(delta, b)` when
`i(a, b) = 0`. Applied to the cusp arcs `a_0` (punctures 1--3, passing 2
above), `a_2` (1--2) and the node circle `delta` around `{2,3}` in `T34`
it would give `i(T_delta(a_0), a_2) = 1` (both arcs enter the node disk
once) and predict a DIRTY basis on the other side of the wall; the exact
computation gives `T_delta(a_0)` = the arc 1--3 passing 2 BELOW, disjoint
from `a_2` (the loop around `{2,3}` inserted before the endpoint 3 is
absorbed into the puncture 3: "over/under flip"), and the basis is
clean. Any wall-crossing argument must use the puncture endpoints; the
count is not a local invariant of the disks.

7.3 The Farey sign identity fails in general. For `n = 3` (W2 3.2) a
node--cusp wall with node slope `beta` adjacent to both cusp slopes
(`|det| = 1`) preserves cleanliness iff the geometric crossing direction
`k = +-2` satisfies `k det(beta, alpha') det(alpha, beta) = -2 det(alpha,
alpha')`. In `N37` (section 4 trace) the last wall has `beta = (2,1)`,
cusps `(1,1), (1,0)`, `det(alpha, alpha') = -1`, and the geometric
direction gives `-1 -> -3`: the identity fails at an explicit wall. So the
orientation of the `x`-plane crossing and the orientation of the
`y`-plane Farey triangle are NOT universally coupled; since far
chambers can be dirty too (6.1), no chamber class defined by the
`x`-plane geometry alone has yet been found on which such a local sign
rule could hold, except possibly the cusp-adjacent chambers (6.2).

7.4 What survives as exact structure: Theorem C (all chambers, all
curves), W2's L1/L2 (cusp--cusp walls and passages of a third factor
past both cusps preserve the pairwise cusp intersection), and the
finite-computation corollary. The `t`-plane thimble tree (W1 3.1) is
embedded for every basis but the `y`-fibre arcs are not its image.

## 8. SCOPE, CONSUMER, MUTATION CONTROLS, RESIDUAL, NON-CLAIMS

SCOPE. Removed: (i) the universal STRAIGHT-ARM statement and its far-chamber
weakening FAR-ARM (refuted by exact countercontrols in four resp. one
types; a clean falsification); (ii) nine further generic types `U_{n,s}` (section 5, those with a recorded CLEAN
line in `receipt.txt`), an infinite structural subclass each, at author
level through W2 Theorem T; (iii) for the eleven enumerated curves, the
complete straight-arm chamber verdicts (exact, per curve). Not removed:
the universal generic no-fold producer (ONE-PER-TYPE); non-generic
strata; the fold class.

CONSUMER. For a closed type: clean basis of one member (sections 4--5)
=> W2 Theorem T (CLEAN-CHAIN on `U_{n,s}`) => W1 5.2--5.3 ((EXISTS-BAD),
tube paths = W1 5.2's products of standard loops followed by straight arms) => C/284
Theorem 4.1 + C/285 (reviewed) with C/201--202, C/31, C/126: no member of
`U_{n,s}` is the complete irreducible nonproper divisor of a Keller map
with `mu > 1`. Theorem C makes every per-curve straight-arm verification finite and
supplies the exact wall rule for any future chamber-based argument. The refutation feeds PLAN: STRAIGHT-ARM
must not be assigned again as stated.

MUTATION CONTROLS.
(M1) Basis hypothesis: W2's dirty basis `hw2p2` of `A1` is not a
straight-arm basis: all 45 straight-arm chambers of `A1` are clean
(section 4), so `hw2p2` fails the hypothesis (it is a Hurwitz-moved,
non-straight basis).
(M2) Base value: the same curves `N37`, `N49`, `N411s2`, `N413s8` have
clean and dirty straight-arm bases; the base value is load-bearing (this
IS the refutation), and "far" does not help (`N411s2` from `2000 + 5i`).
(M3) No-fold: W1's `G_fold` (`p' = 12(t-1)(t+1)(t-2)`, `q'` not divisible by
`p'`; an `A_4` cusp at `t = -1`, an ordinary cusp at `t = 1`, a fold at
`t = 2`): the true bad disks (expsum 5 and 3) have clusters `{1,2},{2,3}`
which do not cover sheet 4, chain index infinite for every base sheet
from two base values; only the fold piece (`s^1`, not a bad point)
would complete the tree (`logs/batch_d.log`). The cusp disks cannot span
the sheets when a critical point of `p` is a fold (the cluster tree needs
every critical point bad, W1 3.1); the no-fold hypothesis is load-bearing.
(M4) Genericity (U1--U4): `F4`, `H3`, `H5`, `C25` (non-generic) have clean
straight-arm bases from every sampled base value; U1--U4 are not what
makes straight arms clean, they are needed for Theorem T.
(M5) Direction of the wall move: `N49_nearc` position 3: geometric move
clean, reverse move dirty (3.4(c)).
(M6) Wall rule: the wrong Hurwitz direction at the `T34` wall gives no
conjugation relation with the sirocco transport (3.3).

RESIDUAL (first open implication after this packet). Universal no-fold
(EXISTS-BAD) for generic members remains reduced to W2's

> (ONE-PER-TYPE) for every coprime `(n,s)`, `s > n >= 2`, outside the
> closed list (W2's ten plus section 5's nine), one member of `U_{n,s}` with a
> clean basis,

with the exact new information that no base-value-universal straight-arm
statement can supply it (STRAIGHT-ARM and FAR-ARM refuted). The
surviving uniform candidates are existential (EXISTS-CHAMBER) or
cusp-local (CUSP-ARM), both evidence only. Strongest surviving class:
generic no-fold curves of coprime type `(n,s)` outside the closed list
(every type with `n >= 8`, and the types with `n <= 7` not listed); all non-generic
no-fold members (several singular points in one fibre, higher unibranch
bad points -- straight-arm bases were clean in every test but no
transport theorem is available); the fold class.

NON-CLAIMS. EXISTS-CHAMBER and CUSP-ARM are not proved and no mechanism
is identified; dirty chambers are NOT always bounded (`N411s2`); Theorem
C is an author proof (the isotopy-extension and
perturbation steps are standard but unreviewed); the nine new closed
types rest on W2's Theorem T (author level) and on the runs recorded in
`receipt.txt`; no `G`-level statement about dirty straight-arm bases
(they may still generate `G` modulo finite-index subgroups: not tested);
no fold-class or non-generic transport statement; no Keller-source
construction; no JC2 statement.
