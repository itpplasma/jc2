# R1 CLEAN-CHAIN: exact controls, the n=3 Farey reduction, and the transport theorem

21 September 2026. Fable/Claude worker packet, AUTHOR level. Directory
`research/unblock-round-20260920/torsion/workers-20260921/R1-clean-chain/`.
Companion: `01-target-and-bridge.md` (target, bridge, falsification log),
`README.md` (provenance, handoff), `receipt.txt` (commands, outputs).
Consumed AUTHOR inputs: W1 (`../R1-nofold/02-result.md`) sections 1.1,
3.3, 5.2, 5.3. Reviewed consumers: C/284 Theorem 4.1, C/285, C/201--202,
C/31, C/126.

Summary of what is established here (exact unless marked evidence):

* (E1) The one dirty basis reported by W1 (A1, Hurwitz move 2 applied
  twice) is a GENUINE fibre-level failure: its chain configuration is a
  rank-4 subgroup of infinite index in `F_4`, for every base sheet
  (Stallings folding, exact); it is nevertheless contained in no proper
  subgroup of `G` of index `<= 8` (GAP). So CLEAN-CHAIN is a genuine
  basis-dependent fibre-level property, and its `G`-level weakening is not
  refuted by this basis (section 1).
* (E2) Orbit statistics (evidence): within bounded Hurwitz distance of
  Sage's basis, 84% (A1, 3 moves), 72% (A2, 3 moves), 96% (E5, 2 moves),
  50% (T34, 4 moves) of the distinct factorizations are clean;
  cleanliness never depended on the base sheet (section 2).
* (E3) n = 3 reduction: `B_3 -> SL(2,Z)` turns every factor into a
  parabolic `P_v^k` (slope `v`, `k = 3` cusp, `k = 2` node); the two
  cusp disks are clean iff their slopes are Farey neighbours
  (`|det| = 1`), verified against the fibre-level test on 47/47 orbit
  elements. Two exact lemmas: (L1) Hurwitz moves between the two cusp
  factors preserve `det`; (L2) a node factor passing BOTH cusps preserves
  `det`; only a node passing exactly one cusp changes it, by
  `d -> d + k det(beta, alpha') det(alpha, beta)`, `k = +-2`. All
  abstract factorizations of `(S1 S2)^s`, `s = 4, 5`, of type `(3,3,2^N)`
  within the enumerated height bounds have a clean element in their
  Hurwitz orbit (section 3). The naive abstract adversary (two cusps,
  no node, crossing arcs) is never a factorization of any `Delta_s`.
* (T) TRANSPORT THEOREM (author proof, section 4): on the generic no-fold
  stratum `U_{n,s}` (explicit Zariski-open conditions U1--U4 in the
  irreducible parameter space of pairs `(p, A)`, `q' = A p'`), which is
  connected, the truth value of CLEAN-CHAIN is constant. One certified
  clean member therefore closes the whole stratum. Certified clean
  members exist for the ten types
  `(n,s) in {(3,4),(3,5),(3,7),(4,5),(4,7),(4,9),(5,6),(5,7),(5,8),(6,7)}`
  (section 5). Composition: every `C in U_{n,s}` for these types
  satisfies (EXISTS-BAD) (W1 5.2--5.3) and is excluded as the complete
  nonproper divisor of a Keller map with `mu > 1` (C/284--285 + C/201--202,
  C/31, C/126).
* (E4) Straight-arm bases (evidence for the uniform mechanism): for 15
  straight-arm geometric bases (A1 from six base points, inside and
  outside the convex hull of the critical values; T35b, E5, N47 from three
  each), computed with Sage's certified `braid_in_segment`, the chain
  configuration generates `F_n` for every base sheet (section 6).
* (R) Residual (section 7): the strictly smaller bridge is
  ONE clean member per remaining coprime type `(n, s)`, `s > n >= 2`, or
  the uniform statement STRAIGHT-ARM (every straight-arm basis of a
  generic no-fold curve is clean); non-generic strata (several singular
  points in one fibre, higher unibranch bad points) need one clean member
  per connected component of their equisingular-equicritical stratum.

## 1. Falsification (i): the twice-moved basis of A1 is genuinely dirty

Setup. `A1: t -> (t^4+t^2+t, 24t^5+20t^3+15t^2)`, Sage braid monodromy
(`bm_words.sage`, six factors, total braid `(s_1 s_2 s_3)^5` exactly),
cusp factors `0, 2, 5` (`s^3`), node factors `1, 3, 4` (`s^2`), local
free factors `X_t = F(D_t) . gamma_t^{-1}` from `conjugate_positive_form`.
Each `X_t` is `beta_t`-invariant and has cluster `{1,4}`, `{1,2}`, `{2,3}`
(hypertree `4-1-2-3`). Hurwitz move convention (W1's `hurwitz_data.sage`):
`(a, b) -> (b, b^-1 a b)`; the local factor of the moved factor `a` is
transported to `X_a . b` (exact: if `a = gamma alpha gamma^-1` then
`b^-1 a b = (b^-1 gamma) alpha (b^-1 gamma)^-1`, so
`F(D) . (gamma^-1 b) = X_a . b`); the other move `(a,b) -> (a b a^-1, a)`
transports `X_b` to `X_b . a^-1`.

Result (`falsify_i.log`, `chain.py` + `freegrp.py` Stallings folding):
after move 2 twice, the chain configuration `H^{ch}(B, j_0)` has, for
EVERY `j_0 in {1,2,3,4}`, a folded core graph with 5 vertices and 8
edges, rank 4, not complete, hence INFINITE index in `F_4` (a proper
4-generated subgroup of `F_4` has infinite index by Schreier's formula).
For `j_0 = 1` the six generators are

    g_1 g_2 g_3 g_4 g_3^-1 g_2^-1 g_1^-1,
    g_1 g_2 g_3 g_4^-1 g_3^-1 g_2^-1 g_1 g_2 g_3 g_4 g_3^-1 g_2^-1 g_1^-1,
    g_1,  g_3 g_4^-1 g_3^-1 g_2 g_3 g_4 g_3^-1 (twice),  g_3 g_4^-1 g_3 g_4 g_3^-1.

The transported factors agree with W1's frozen `A1hw2p2_data.g` (each
cusp `X` equal as a subgroup, or conjugate through the same canonical
conjugate containing the cluster meridian); W1's frozen pieces give the
same verdict (index infinite for all `j_0`). W1's six other Hurwitz-moved
bases (`hw1..hw5`, `hw1p2p3p4p5`) recompute to index 1 for all `j_0`.
So W1's F7 "did not enumerate" is a proof of non-generation, not a
timeout artefact. Independent replay: GAP's FGA package (a second
Stallings-folding implementation, `fga_replay.g`) returns rank 4, index
`infinity` for the twice-moved basis and rank 4, index 1 for Sage's basis
(`j_0 = 1, 3`).

`G`-level. With `G = F_4 / << g_j^-1 (g_j . beta_i) >>` from the moved
factorization (`hw2p2_G.g`), `LowIndexSubgroupsFpGroup(G, 8)` returns 10
subgroups (indices `1,5,2,3,4,5,6,7,8,6`); none of index `> 1` contains
the image of `H^{ch}`. `AbelianInvariants(G) = [0]`. Hence the dirty
basis does NOT refute the `G`-level weakening ("`H^{ch}` in no proper
finite-index subgroup") up to index 8. Interpretation: CLEAN-CHAIN is a
property of the basis; the target must select the basis (as W1 5.3
already required), and the fibre-level and `G`-level versions differ.

## 2. Falsification (ii): Hurwitz-orbit statistics (evidence)

`orbit.py NAME DEPTH` performs BFS over Hurwitz moves `(pos, +-1)` from
Sage's factorization, identifies factorizations by their (faithful)
Artin images, and evaluates the chain configuration for every base
sheet. Word growth limits the depth (each level multiplies word length).

    curve  moves  distinct factorizations  clean (all j_0)  dirty (all j_0)  mixed
    A1     <= 3   359                      301              58               0
    A2     <= 3   294                      213              81               0
    E5     <= 2   173                      166              7                0
    T34    <= 4   115                       57              58               0
    T35b   <= 5   (SL(2,Z) model, height <= 60: 17186 elements, 8096 clean)

"mixed" (clean for some but not all base sheets) never occurred, as
expected geometrically: a tree of disks is clean from every root. The
A1 depth-4 and T35b braid-word runs hit the 580 s limit and are not
reported. Dirty bases are common, so CLEAN-CHAIN is an existence
statement over bases with a large but proper set of witnesses.

## 3. Falsification (iii): abstract adversaries and the n = 3 Farey model

3.1 Two exact lemmas (any `n`, any local types). Let `a, a'` be the
standard disks (or vanishing stars) of two bad factors with local braids
`beta_a = H_a`, `beta_{a'}` supported in the disks.
(L1) A Hurwitz move between the factors `a` and `a'` replaces `a'` by
`beta_a^{+-1}(a')` (or `a` by `beta_{a'}^{+-1}(a)`); since `beta_a` is
supported in `a`, `i(a, beta_a^{+-1}(a')) = i(beta_a^{-+1}(a), a') = i(a, a')`:
the geometric intersection of the two disks is invariant.
(L2) A third factor `b` moved past both `a` and `a'` (in either
direction) transforms both by the same mapping class `beta_b^{+-1}`, so
`i(a, a')` is again invariant. Only moves in which a third factor passes
exactly one of `a, a'` can change `i(a, a')`.

Consequence: the naive abstract adversary -- two `s^3` factors on
crossing arcs `a, a'` sharing a puncture (`i(a,a') = 1`, W1's `S_3`
control) and NO node factor -- has a Hurwitz orbit without any clean
element (L1). It is never algebraic: with `n = 3` punctures its total braid has
exponent sum 6, so `s(n-1) = 6` forces `s = 3` (not coprime to `n`; the
class needs `gcd = 1`), and in `SL(2,Z)` (3.2) `P_a^3 P_{a'}^3 = (S_1
S_2)^3 = -I` is impossible for parabolics (their product has trace
`2 - 9 det(a,a')^2 != -2` for every integer `det`). The adversary the parent asked for
exists abstractly and is excluded exactly by the algebraic total braid.

3.2 n = 3 reduction (exact). `B_3 -> SL(2,Z)`, `s_1 -> S_1 = [[1,1],[0,1]]`,
`s_2 -> S_2 = [[1,0],[-1,1]]`, kernel `<Delta^4>`; `(S_1 S_2)^3 = -I`.
Every conjugate of `s_1^k` maps to `P_v^k = I + k N_v`,
`N_v = [[-ab, a^2],[-b^2, ab]]`, `v = (a,b)` primitive (the slope of the
disk's boundary curve on the 4-punctured sphere), and `P_v^k w = w + k
det(v,w) v`. A `B_3`-factorization of `Delta_s` of type `(3,3,2^N)` is the
same as an `SL(2,Z)`-factorization of `(S_1 S_2)^s` into `P_a^3 P_{a'}^3
prod P_{b}^2` (lifts are unique by exponent sum). Hurwitz moves act on
slope tuples by `(v_i, v_{i+1}) -> (v_{i+1}, P_{v_{i+1}}^{-k_{i+1}} v_i)`
and `(P_{v_i}^{k_i} v_{i+1}, v_i)`. The two cusp disks are clean iff
`|det(a, a')| = 1` (Farey neighbours: boundary curves meeting in 2
points). Checked against the fibre-level chain test on all 47 elements of
the depth-3 orbit of T34: `(index 1, |det| 1): 33`, `(infinite, 3): 12`,
`(infinite, 19): 2`, agreement 47/47 (`psl3.log`). `det` is always odd
(mod 2 the two cusp transpositions must generate `S_3`).

3.3 Abstract enumeration (`abstract3.py`). All `SL(2,Z)`-factorizations
`(S_1S_2)^s = P_a^3 P_{a'}^3 P_b^2 [P_{b'}^2]` with slopes of height
`<= B`: `s = 4, B = 25`: 55 factorizations in 5 bounded orbit classes
(height `<= 200`), every class contains a clean element; `s = 5, B = 10`:
407 factorizations in 15 bounded classes (height `<= 150`), every class
contains a clean element. No abstract adversary of algebraic total-braid
type exists at these bounds; the n = 3 Farey model suggests a Euclidean
descent on `d = |det|` through node passages (L2 formula), which is NOT
proved here.

## 4. Transport theorem: CLEAN-CHAIN is constant on the generic no-fold stratum

4.1 The stratum. Fix coprime integers `s > n >= 2`. Let
`V_{n,s} = {(p, A) : p, A in C[t], deg p = n, deg A = s - n}` (leading
coefficients nonzero): a nonempty Zariski-open subset of
`C^{n+1} x C^{s-n+1}`, hence an irreducible quasi-affine variety. Put
`q = q_{p,A} := int A p' dt` (`q(0) = 0`; the constant is a `y`-translation
and irrelevant), so `deg q = s`, `q' = A p'`. Define `U_{n,s} subset
V_{n,s}` by

    (U1) disc(p') != 0                       (n-1 simple critical points r_i);
    (U2) Res_t(p', p'' q''' - q'' p''') != 0  (every r_i an ordinary cusp);
    (U3) R := Res_u(Dp, Dq) = p'^2 R~ with R~ squarefree of degree (n-1)(s-3)
         and coprime to p', where Dp = (p(t)-p(u))/(t-u), Dq likewise;
    (U4) the n-1+N critical values are distinct, N := (n-1)(s-3)/2:
         disc_X Res_t(p', p-X) != 0, Res_X(Res_t(p',p-X), Res_t(R~,p-X)) != 0,
         and Res_t(R~, p-X) has exactly N distinct roots.

Lemma A. `U_{n,s}` is Zariski-open in `V_{n,s}`; if nonempty it is dense
and connected in the classical topology.
Proof. (U1), (U2) are nonvanishing of polynomials in the coefficients.
For (U3): at a simple root `r` of `p'` the curves `Dp = 0`, `Dq = 0` in
the `(t,u)`-plane pass through `(r,r)` with the common tangent
`t + u = 2r` (the linear parts are `p''(r)/2 (t+u-2r)` and
`A(r) p''(r)/2 (t+u-2r)`), so `(r,r)` is an intersection point of
multiplicity `>= 2`, `R` vanishes to order `>= 2` at `t = r`, and on the
open set where the order is exactly 2 at every `r_i` and no other
intersection point lies over `t = r_i`, `R~ = R/p'^2` is a polynomial
whose coefficients are polynomial in the parameters (exact division by
the monic-up-to-unit `p'^2`); its squarefreeness, degree and coprimality
with `p'` are again nonvanishing conditions. On (U3) the `2N` roots of
`R~` pair into `N` collision pairs with equal `p`-values, so
`Res_t(R~, p-X)` has at most `N` distinct roots, and "exactly `N`" is
open (the number of distinct roots of a polynomial in a family drops
only on a closed subset); the other two conditions of (U4) are
nonvanishing conditions. A nonempty Zariski-open subset of an irreducible
complex variety is dense and connected in the classical topology. QED

Lemma B (members are no-fold curves of the R1 class). For `(p,A) in
U_{n,s}`, `C = image of t -> (p(t), q(t))` is a complete irreducible
`A^1`-normalized curve, finitely birationally parametrized (`gcd(n,s)=1`
forces field degree 1 at the place at infinity), no-fold (`p' | q'`),
with exactly `n-1` ordinary cusps (at the `r_i`), exactly `N` ordinary
nodes at distinct points, no other singularities, and exactly `n-1+N`
distinct critical values of the `x`-projection, each fibre containing one
singular point.
Proof. Singularities of the image are the cusps (unibranch, since a
second branch through the cusp point would give a root of `R~` at `r_i`,
excluded by coprimality) and the collision pairs. The finite
delta-invariant of a rational curve with one place at infinity of type
`(n,s)` is `(n-1)(s-1)/2` (arithmetic genus `(s-1)(s-2)/2` of the
projective closure minus the delta `(s-n-1)(s-1)/2` of the unibranch
point at infinity of semigroup `<s-n, s>`). The `n-1` ordinary cusps
contribute `n-1`; the remaining `N` must be shared by the double points,
of which there are at most `N` (each uses two roots of the squarefree
`R~`; a triple point would use three roots each twice), so there are
exactly `N` double points with delta 1, i.e. ordinary nodes. A smooth
point with vertical tangent needs `p' = 0 != q'`, impossible. (U4) gives
the critical-value statement. QED

4.2 Theorem T (transport). For `(p_0,q_0), (p_1,q_1) in U_{n,s}`:
CLEAN-CHAIN holds for `C_0` iff it holds for `C_1`. More precisely, for
every path `lambda -> (p_lambda, A_lambda)` in `U_{n,s}` and every
geometric basis `B_0` of `C_0` there is a geometric basis `B_1` of `C_1`
with `H^{ch}(B_1, j_0) = F_n` iff `H^{ch}(B_0, j_0) = F_n` (under the
canonical identification of the fibre groups along the path, for the
continuously followed base sheet).
Proof. Let `r = n-1+N` and `c_1(lambda), ..., c_r(lambda)` the critical
values, distinct for all `lambda` (U4) and continuous in `lambda` (roots
of the polynomial `Res_t(p',p-X) . sqrt(Res_t(R~,p-X))` whose degree is
constant), hence continuously labelled. Choose `x_0` with `|x_0| >
max_lambda max_i |c_i(lambda)|` (compactness). By isotopy extension there
is an isotopy `Theta_lambda` of `A^1_x`, supported in `|x| < |x_0|`, with
`Theta_lambda(c_i(0)) = c_i(lambda)`; `B_lambda := Theta_lambda(B_0)` is
a geometric basis of `C_lambda` (disjoint arms from `x_0` to the critical
values in the same cyclic order). The fibre `L_{x_0}` meets `C_lambda`
in `n` distinct points depending continuously on `lambda`, so the
punctured planes `L_{x_0} \ C_lambda` form a locally trivial family
over `[0,1]`, giving a canonical identification `pi_1(L_{x_0} \
C_lambda) = F_n` (unique up to isotopy) and a continuous labelling of
the sheets. The braid `beta_i(lambda)` of the loop "arm `i`, small circle
around `c_i(lambda)`, arm back" is the monodromy of a loop moving
continuously in the complement of the (continuously moving) discriminant;
it takes values in the discrete group `B_n`, hence is constant. The
standard bad disk `D_t(B_lambda) subset L_{x_0}` -- the transport along the
arm of a small disk around the bad point of the fibre over
`c_t(lambda)`, whose local type is constant (ordinary cusp) -- is an
isotopy class of disks in a punctured plane with continuously moving
punctures, hence constant under the identification. Therefore the local
free factors `X_t(B_lambda) <= F_n` (up to the conjugation ambiguity
that the chain basing removes) and the chain configuration
`H^{ch}(B_lambda, j_0)`, which is determined by the `X_t` and the
hypertree (W1 5.1: unique conjugates containing acquired meridians), are
constant in `lambda`. Path-connectedness of `U_{n,s}` (Lemma A) gives the
first statement. QED

4.3 Corollary. If ONE member of `U_{n,s}` has a geometric basis whose
chain configuration generates `F_n`, then every `C in U_{n,s}` satisfies
CLEAN-CHAIN, hence (W1 5.3, author level) (EXISTS-BAD): there are tube
paths in one common normal tube (W1 5.2, the re-rooting loops followed by
the standard arms) whose bad local groups generate `G` modulo every
proper finite-index subgroup; hence (C/284 Theorem 4.1 + C/285 with
C/201--202, C/31, C/126, reviewed) `C` is not the complete nonproper
divisor of a polynomial Keller map with `mu > 1`.

Remark (why the transport must carry a specific basis). Section 1 shows
that chain generation is not Hurwitz-invariant; Theorem T transports the
clean basis itself, not the Hurwitz class. The far-based image
`< X_t >` in `G` IS Hurwitz-invariant (W1 5.3) but can fail to generate
(W1 5.4, A3), so no Hurwitz-invariant shortcut is available.

## 5. Certified clean members: ten generic types closed

For each curve below, `check_generic.py` certifies (U1)--(U4), `gcd(n,s)
= 1` and no-fold exactly (SymPy resultants/discriminants; `profiles.log`);
`bm_words.sage` (Sage 10.9, sirocco) computes the braid monodromy of the
`x`-projection and finds exactly `n-1+N` factors, each a single piece of
type `s^3` (cusp, `n-1` of them) or `s^2` (node, `N` of them) -- an
independent numerical confirmation of Lemma B's profile; `chain.py`
folds the chain configuration of Sage's basis and finds index 1 in `F_n`
for EVERY base sheet `j_0` (`chain_more.log`, `bm_words.log`).

    name  (n,s)  p                    q                                            N   clean j_0
    T34   (3,4)  t^3+t^2              9t^4+11t^3+3t^2                              1   all 3
    T35b  (3,5)  t^3-3t               3t^5+3t^4-3t^3-6t^2-6t                       2   all 3
    N37   (3,7)  t^3+t^2+t            45t^7+35t^6+21t^5+45t^3+45t^2+45t            4   all 3
    A1    (4,5)  t^4+t^2+t            24t^5+20t^3+15t^2                            3   all 4
    A2    (4,5)  t^4+2t^2+t           24t^5+40t^3+15t^2                            3   all 4
    N47   (4,7)  t^4+t^3+t^2+t        80t^7+70t^6+56t^5+115t^4+80t^3+80t^2+80t     6   all 4
    N49   (4,9)  t^4+t^3+t^2+t        224t^9+189t^8+144t^7+84t^6+224t^4+...+224t   9   all 4
    E5    (5,6)  t^5+t^2+t            5t^6+4t^3+3t^2                               6   all 5
    N57   (5,7)  t^5+t^3+t^2+t        150t^7+276t^5+105t^4+220t^3+150t^2+150t      8   all 5
    N58   (5,8)  t^5+t^3+t^2+t        25t^8+20t^6+41t^5+10t^4+25t^3+25t^2+25t     10   all 5
    N67   (6,7)  t^6+t^3+t^2+t        72t^7+72t^6+63t^4+128t^3+114t^2+72t         10   all 6

(The `N*` curves are `q = int A p'` with `A = (s/n) t^{s-n} + 1`, scaled
by an integer to clear denominators, a `y`-scaling.) By Theorem T and
Corollary 4.3, CLEAN-CHAIN, (EXISTS-BAD) and the C/284--285 exclusion hold
for EVERY member of `U_{3,4}, U_{3,5}, U_{3,7}, U_{4,5}, U_{4,7}, U_{4,9},
U_{5,6}, U_{5,7}, U_{5,8}, U_{6,7}` (author level; W1's A3 and c295 are
members of `U_{4,5}` and were already closed individually by W1).

Negative controls of the certificate (`profiles.log`): `F4 = (t^4-t^2,
12t^5-10t^3)` passes (U1)--(U3) and fails (U4) (its two cusps lie in one
fibre; it is a member of a special stratum, closed by W1 directly);
`G_fold` fails no-fold and (U2); the non-coprime `(3,6)` pair
`(t^3+t^2, 2t^6+3t^5+t^4+t^3+t^2)` fails `gcd` and no-fold.

## 6. Straight-arm bases (evidence for the uniform mechanism)

`straight_basis.sage NAME p q x0re x0im` builds the geometric basis whose
arm to the critical value `c_i` is the straight segment from `x_0` to the
nearest vertex of a small square around `c_i` (side chosen from the
minimal distance between critical values and from critical values to the
other segments), followed by the square counterclockwise; the factors
are ordered by the argument of `c_i - x_0`; every segment braid is
Sage's certified `braid_in_segment` (sirocco); the total braid is checked
to be conjugate to `(s_1...s_{n-1})^s` (`is_conjugated`) with the right
exponent sum, and every factor is a single piece of the expected type.
Results (`straight.log`): for A1 from `x_0 = -4+3i, 7+2i, 1/3+i/5,
-1/4-i/7, 50-37i, -1/2+5i` (the third and fourth lie inside the convex
hull of the critical values), and for T35b, E5, N47 from
`x_0 = -4+3i, 1/3+i/5, 50-37i`: all 15 straight-arm bases have chain
index 1 in `F_n` for every base sheet. (`x_0 = -5` is not admissible for
A1: two real critical values are collinear with it.)

This supports the uniform statement

> (STRAIGHT-ARM) for every `C in U_{n,s}` and every base point `x_0` in
> general position (no critical value on a segment from `x_0` to another),
> the straight-arm geometric basis is clean,

which would supply the one clean member per type that Theorem T needs
(and more: a canonical clean basis). It is evidence only.

## 7. SCOPE, CONSUMER, MUTATION CONTROLS, RESIDUAL, NON-CLAIMS

SCOPE. Theorem T + section 5 close an infinite structural subclass: all
generic no-fold curves (conditions U1--U4) of the ten types
`(n,s) in {(3,4),(3,5),(3,7),(4,5),(4,7),(4,9),(5,6),(5,7),(5,8),(6,7)}`
-- ten Zariski-open dense subsets of the corresponding no-fold parameter
spaces (each of complex dimension `s + 2` before normalization). Theorem
T itself holds for every coprime `(n,s)`: it reduces the universal
generic no-fold producer to ONE clean member per type. Not closed: types
outside the list; non-generic no-fold members (several singular points
in one fibre; bad points of type `(m,b) != (2,3)`, e.g. W1's `H3`), for
which the same transport argument applies on each connected component of
the equisingular-equicritical stratum (one clean member per component;
F4 and H3 are W1's evidence for two such components) but connectivity
of those strata is not proved; the FOLD class (outside R1's no-fold
target).

CONSUMER. For `C in U_{n,s}` of a closed type: clean basis `B` (Theorem
T) => `H^{ch}(B, j_0) = F_n` => (W1 5.2, tube realization; W1 5.3)
(EXISTS-BAD): tube paths `tau_t` in one normal tube `P` with
`< K_t(tau_t) >` of full finite-quotient image => C/284 Theorem 4.1 +
C/285 (common retained set for every tube connector system; source
Euler forces a common fixed retained sheet) composed with C/201--202,
C/31, C/126 => `C` is not the complete nonproper divisor of a Keller map
with `mu > 1`. The tube paths are W1's (products of standard loops
around bad values followed by standard arms), i.e. literally C/284's
`tau_i` through no node. W1 5.2/5.3 are AUTHOR level; the consumer
chain above C/284 is reviewed.

MUTATION CONTROLS.
(M1) Basis (load-bearing: Theorem T transports a specific basis): the
twice-moved basis of A1 is dirty at fibre level (section 1, exact); 58 of
359 A1 factorizations within 3 moves are dirty (section 2).
(M2) Basing (chain vs far): W1 5.4 -- the far-based factors of A3 do not
enumerate to index 1 in `G`, the chain-based ones have index 1 in `F_4`.
(M3) Critical-value collision (load-bearing hypothesis U4): F4 fails U4
(two cusps in one fibre), so Theorem T does not apply to it; its clean
basis (W1) is separate evidence for a special stratum.
(M4) Algebraic total braid (load-bearing in 3.1): the crossing two-cusp
factorization is dirty in its whole orbit and is not a factorization of
any `Delta_s` (`SL(2,Z)` trace obstruction).
(M5) No-fold/coprimality: `G_fold` and the `(3,6)` pair fail the
certificate (`profiles.log`); Theorem T says nothing about them.
(M6) `G`-level vs fibre level: the dirty A1 basis lies in no proper
subgroup of `G` of index `<= 8` (section 1); fibre-level failure does not
refute the `G`-level target.

RESIDUAL (first open implication after this packet). Universal no-fold
(EXISTS-BAD) is reduced to:

> (ONE-PER-TYPE) for every coprime pair `s > n >= 2` not in the closed
> list, some member of `U_{n,s}` admits a geometric basis whose chain
> configuration generates `F_n`;

together with the non-generic strata (one clean member per connected
component of each equisingular-equicritical no-fold stratum; the
components are not enumerated). The strongest surviving class inside the
no-fold target is therefore: generic no-fold curves of the types
`(n,s)`, `s > n >= 2`, `gcd(n,s) = 1`, `(n,s)` not among the ten closed
types, plus non-generic no-fold members of all types. The natural
uniform attack is STRAIGHT-ARM (section 6), a statement about the
braid of `n` polynomial strands over a straight segment; a second is an
`(n,s) -> (n,s')` stabilization (`q -> q + eps Q`, new nodes escaping
to infinity while the cusp disks converge), not attempted here.

NON-CLAIMS. No universal no-fold theorem; no claim for types outside
the list or for non-generic members; STRAIGHT-ARM is evidence, not a
theorem; the n = 3 Farey descent is not proved for all `s`; no claim
that dirty bases are dirty at `G`-level (M6 is the opposite evidence
for one basis, not a theorem); no fold-class statement; no Keller-source
construction; no JC2 statement; the `G`-level weakening of CLEAN-CHAIN
is neither proved nor refuted for any dirty basis.
