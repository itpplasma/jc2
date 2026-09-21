# BP21-02 on the hard R1 survivors: pure-counting residual, path-independent tube count, and the two instances

21 September 2026. Fable/Claude worker, AUTHOR level. Live main `834f1b8d`.
Target and falsification log: `01-target-and-bridge.md`. Commands and
outputs: `receipt.txt`. Provenance: `README.md`, `deps_blobs.txt`.

Summary.

* (T1) Pure counting (C/31, C/284 (4.2), C/126 (L) at a node, BP21-01
  gate) plus the local `T(2,2h+1)` relation force, for ONE `A_{2h}` bad
  point and `N >= 1` nodes: `d = e`, `mu = 2e`, one missing prime of index
  `e` and residue degree one, `K` with orbits `{omega_0}` and a `(2e-1)`-orbit
  carrying two `e`-cycles sharing one sheet, and `2e-1 | 2h+1`. This is an
  independent reconstruction of Astra `source-equality-04b870fa` (5.1)/(6.3)
  (commit `91c947be`, read after the derivation was made; credited, not
  reviewed here), with a different divisibility argument (central element)
  and an exhaustive `mu <= 8` cross-check. The BRANCH hypothesis (one missing
  analytic branch per missing point) is NOT load-bearing for (T1).
* (L2) The tube fixed-sheet count `|R ∩ Fix rho(K)|` is path-independent
  and equals `|Fix rho(K^{(j')})|` whenever the missing divisor has residue
  degree one; so for `k = 1` the source count `n_y` is a finite invariant of
  the representation. This converts BP21-02 for instance (I) into the finite
  statement (B1) of `01-target-and-bridge.md`.
* (I) The two-critical `A_6` curve has complement group `Z` (two independent
  projections, exact Tietze isomorphism in GAP on sirocco presentations,
  negative control C/295 nonabelian). Therefore it is EXCLUDED as the
  complete nonproper divisor of a Keller map with `mu > 1` by the reviewed
  abelian-complement consumer `UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM`
  (INDEPENDENT-PASS-WITH-SCOPE), and independently by C/284--285 since then
  `K = G` is transitive. (B1) holds vacuously. Evidence level for `G = Z`:
  computation (sirocco braid monodromy); the group-theoretic step is exact.
* (II) The `(3,8)` `A_2+A_8` member: see section 4 (pure counting gives no
  finite `mu`; the degree-independent test is joint generation of the two
  chain-based tube-whiskered groups, plus a low-index no-fixed-sheet ledger
  test).

## 1. Theorem 1.1 (pure counting, one `A_{2h}` point and `N >= 1` nodes)

Hypotheses. `C` complete irreducible nonproper divisor of a Keller map with
`mu > 1`, normalization `A1`, finite singularities `N >= 1` ordinary nodes
and exactly one unibranch point `y` of type `A_{2h}` (`h >= 1`). C/284
frame; `K = rho(K_y)` the tube-whiskered local group, `s_1 = rho(gamma_1)`
its tube meridian (fixes `R` pointwise, `supp s_1 ⊂ M := Omega \ R`,
`|M| = e`). Inputs: (i) C/31 + C/284 (4.2) with `k = 1`: `n_y = |R ∩ Fix K|
= 1`; (ii) C/126 (L) at one node: the two branch missing sets are disjoint,
so `2e <= mu`; (iii) BP21-01: `e >= 2`; (iv) local topology: `K_y ≅
T(2,2h+1) = <A, B | (AB)^h A (AB)^{-h} = B>` with `A, B` meridians; the tube
basepoint `b_1` lies on the normal circle of a smooth branch point `z_1`, so
with the vertical fibre through `z_1` the ZvK generator `A` IS `gamma_1`;
hence `K = <s_1, s_2>`, `s_2 = w^h s_1 w^{-h}`, `w = s_1 s_2`.

Conclusion. `d = e >= 2`, `mu = 2e`; the missing divisor is ONE prime of
normal index `e` and residue degree one (no missing unramified sheet); `K`
has exactly two orbits, `{omega_0}` (`omega_0` the unique source point over
`y`) and `O = Omega \ {omega_0}` of size `2e-1`; on `O` the two generators
are `e`-cycles whose supports meet in exactly one sheet; `z = w^{2h+1}` acts
trivially; and `2e-1` divides `2h+1`. Conversely every `e >= 2` with
`2e-1 | 2h+1` admits such a local model (`a = (1..e)`, `b = (e..2e-1)`).

Proof. Let `O` be a `K`-orbit with `r_O := |O ∩ R| >= 1` and `O ≠
{omega_0}`; then `|O| >= 2`. Put `a_O = |supp s_1 ∩ O| <= |O ∩ M|`; `a_O
>= 1`, else `K` is trivial on `O`. Since `s_2 = h s_1 h^{-1}` with `h ∈ K`
preserving `O`, `ind(s_2|_O) = ind(s_1|_O) <= a_O - 1`. BP21 Lemma 4.1 on
the transitive `K`-set `O` with the two generators gives `|O| - 1 <= 2
ind(s_1|_O) <= 2(a_O - 1)`, hence

    r_O = |O| - |O ∩ M| <= |O| - a_O <= a_O - 1 <= |O ∩ M| - 1.        (1.1)

Summing (1.1) over the `t` orbits with `r_O >= 1` and using `sum_O |O ∩ M|
<= e`, `sum_O r_O = d - 1` (every retained sheet other than `omega_0` lies
in such an orbit): `d - 1 <= e - t`. If `d = 1` then (ii) gives `e <= 1`,
against (iii); so `d >= 2`, `t >= 1`, `d <= e`. With (ii), `e <= d`. Hence
`d = e`, `t = 1`, and every inequality is an equality: all of `M` lies in the
single orbit `O`; `a_O = |O ∩ M| = e` (no missing sheet fixed by `s_1`);
`|O| = 2e - 1`; `ind(s_1|_O) = e - 1` with support `e`, i.e. `s_1|_O` is
one `e`-cycle; and `|O| - 1 = ind s_1 + ind s_2` makes the Lemma-4.1
multigraph a tree, so `|supp s_1 ∩ supp s_2| = 1`. Thus the `K`-orbits are
`{omega_0}` and `O`, `mu = 2e`. The meridian has exactly one nontrivial
cycle on `M` and no missing fixed sheet; since a missing prime of index `a_j`
and residue degree `f_j` contributes `f_j` cycles of length `a_j`, `sum f_j
= 1`: one prime, `f = 1`, `a = e`.

Divisibility. Two cycles sharing exactly one point multiply to a cycle on the
union, so `c := w|_O` is a `(2e-1)`-cycle. `z = w^{2h+1}` is central in `K`,
so it commutes with `s_1` and preserves `Fix(s_1|_O) = O ∩ R`, of size
`e - 1 >= 1`. Every cycle of a power of a `(2e-1)`-cycle has the same length
`L | 2e - 1`; an invariant set of size `e - 1` forces `L | e - 1`; hence
`L | gcd(2e-1, e-1) = 1`, `z|_O = 1`, and `c^{2h+1} = 1` gives `2e-1 |
2h+1`. Existence: with `a, b, c_0 = ab = (1..2e-1)` one has `b = c_0^{e-1}
a c_0^{-(e-1)}`, and `2h+1 = (2e-1)v` (`v` odd) gives `h ≡ e-1 (mod 2e-1)`,
so `(ab)^h a (ab)^{-h} = b`. QED.

Exhaustive cross-check (`local_model_enum.py single`, all `K`-actions on
`mu <= 8` sheets with constraints LEDGER, NODE, BRANCH, GATE): surviving
`(mu,d,e)` for `h = 1,2,3,4` are exactly `(4,2,2)`, `(6,3,3)`, `(8,4,4)`,
`(4,2,2)` = the prediction `mu = 2e`, `2e-1 | 2h+1`, `e <= 4`. Mutations
(`local_model_enum.py mut`, `h = 3`): drop LEDGER -> 9 triples; drop NODE ->
9 triples including `d = 1`; drop GATE -> adds `(2,1,1)`; drop BRANCH ->
unchanged `(8,4,4)` (BRANCH not load-bearing).

Instances: `A_2` (`h = 1`): `e = 2, mu = 4`. `A_4`: `e = 3, mu = 6`. `A_6`:
`e = 4, mu = 8`. `A_8`: `e ∈ {2, 5}`, `mu ∈ {4, 10}`. `A_{2h}` with `2h+1`
prime: `e = h+1`, `mu = 2h+2`.

## 2. Lemma 2.1 (path-independent tube fixed count)

In the R1-nofold model (02-result section 1, AUTHOR), every tube-whiskered
image of the bad local group is `K = c K^{(j')} c^{-1}` with `j'` in the
cusp cluster and `c g_{j'} c^{-1} = g_{j0}`. Then

    R ∩ Fix rho(K) = rho(c) ( Fix rho(K^{(j')}) ∩ rho(c)^{-1} R ).

If the missing divisor has residue degree one (Theorem 1.1, or any
representation whose meridian has no missing fixed sheet), `R = Fix
rho(g_{j0})`, so `rho(c)^{-1} R = Fix rho(g_{j'}) ⊇ Fix rho(K^{(j')})` and

    |R ∩ Fix rho(K)| = |Fix rho(K^{(j')})|,

independent of `c` and, since the `K^{(j')}` for `j'` in one cluster are
conjugate in `G`, of `j'`. Consequently, for `k = 1`, the source count
`n_y = #F^{-1}(y)` equals `|Fix rho(K^{(j')})|` for the standard rebased
factor, and BP21-02 for instance (I) is the finite statement (B1). With
missing unramified sheets `R ⊊ Fix rho(g_{j0})` and the count depends on
`rho(c)^{-1}R`; only the inequality `n_y <= |Fix rho(K^{(j')})|` survives.

## 3. Instance (I): the two-critical `A_6` curve has complement group `Z`

Curve: `p = t^4+t^3+t^2`, `q = t^5+t^4/2` (R1-TUBE two-critical control,
blob `4843216b`): one `A_6` at `t = 0`, three ordinary nodes, two smooth
`p`-folds, canonical-rigid; `x`-projection of degree 4 with no vertical
asymptote (`F = Res_t(p-x, q-y)` monic in `y`).

3.1 Braid monodromy (`bm_curve.sage`, sirocco): six pieces on four strands:
three nodes (`s^2`, clusters `[3,1],[2,1],[4,2]`), two folds (`s`,
clusters `[3,1],[4,2]`), one `A_6` (`s_2^7`, cluster `[3,4]`); exponent
sum 15 = `(4-1)*5`. Swapped projection (`y`-projection, five strands): three
nodes, one fold, one four-strand tangent `A_6` piece of exponent sum 9;
exponent sum 16 = `(5-1)*4`.

3.2 Group (`cyclic_test.g`, exact Tietze isomorphism
`IsomorphismSimplifiedFpGroup`): for BOTH projections the presentation
reduces to ONE generator and NO relator, with every fibre meridian mapping to
that generator. Hence `G = pi_1(A2 \ C) ≅ Z`, and every transitive action of
degree `mu > 1` is a regular cyclic action in which the meridian is a
`mu`-cycle (low-index profile up to 8: exactly one class per index;
`A6_gap8.log`). Negative control: the same pipeline on the C/295 curve
`(-5t^4-2t, 4t^5+t^2)` keeps four generators and six relators and shows two
index-5 classes (its `S_5` action), so the pipeline does not trivialize
nonabelian groups.

3.3 Consequences.

(a) By the reviewed node `UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM`
(INDEPENDENT-PASS-WITH-SCOPE: abelian complement of the complete nonproper
set forces `mu = 1`), the two-critical `A_6` curve is NOT the complete
nonproper divisor of any Keller map with `mu > 1`. The only computational
input is the sirocco braid monodromy; the algebra is exact.

(b) Independently within the C/284--285 frame: `K` contains `g_{j0}`, which
generates `G`; so `K = G` acts transitively, contradicting the forced fixed
sheet (4.1). Both the generation reading and the BP21-02 reading coincide
here, and (B1) holds vacuously: no transitive degree-8 action has a meridian
with any fixed sheet, so `d = 0` (already impossible by C/284 (4.2)).

(c) Theorem 1.1 is not needed for this curve, but it is exactly what the
BP21-02 machinery would have had to face for a nonabelian member: a single
finite representation problem at `mu = 8`, `e = 4`.

(d) Control value: this curve is canonical-rigid (R1) with two smooth folds
and abelian complement. It shows that the R1/rigid class contains abelian
members outside the torsion/38 list, consistent with the graph node
`R25_MONODROMY_NONABELIAN_NECESSITY`-type statements (rigidity is necessary,
not sufficient, for a nonabelian complement). The exclusion is per curve;
nothing is claimed for the `(p, Q_n)` all-degree class proposed in the
two-critical packet section 6.

## 4. Instance (II): the rigid `(3,8)` `A_2 + A_8` member

4.1 Curve. torsion/41 item 3 / torsion/47 residual 1, literal member from
`rigid_members_r3s11.log` (blob `f1b8fb92`): `p = xi^3/3 - xi^2/2`, `q =
xi^8 - 6xi^7 + 4/9 xi^6 + 71/3 xi^5 - 71/4 xi^4 - 2/3 xi^3 - 7xi^2 - 2`. It
is transported by the source reparametrization `t -> t + 1/2` and the
TARGET automorphism `(x, y) -> (12x + 1, 16(y - a - b x - c x^2))` (shear by
`C[p]_{<=7}`, which is the full rigid direction space) to

    p = 4t^3 - 3t,   q = 16t^8 - 32t^7 + 8t^5 + 14t^4 - 8t^2 + t

(`k38_normalize.log`). Target automorphisms preserve the complement group
and the complete-nonproper-divisor property, so every conclusion transfers.
Exact profile (`k38_profile.sage`, Jacobian ideal over `QQ`, `QQbar`
points): `deg F = 8`, irreducible, Tjurina total 12 = `A_8` at
`(-1, -9/16)` (`t = 1/2`) + `A_2` at `(1, -25/16)` (`t = -1/2`) + two
conjugate ordinary nodes. The `x`-projection is no-fold (`p' = 12(t^2-1/4)`),
so the R1-nofold model applies with `n = 3`.

4.2 Braid monodromy and group (`bm_k38_direct.sage`, sirocco): four pieces
on three strands: `A_8` (`s_1^9`, cluster `[2,3]`, trivial transport), node
(`s_0^2`, `[1,2]`), `A_2` (`s_1^3`, `[3,1]`), node (`s_1^2`, `[3,1]`);
exponent sum 16 = `(3-1)*8`. Relators are the local relations in the
transported meridians `X_k = g_k . gamma^{-1}` (Puiseux form; the Artin
action of the full `s^9` piece on the generators does not terminate in Sage,
`bis5`-type timing in `receipt.txt`). Cross-check of this relator
construction: applied to the `A_6` curve it again yields `Z` (`A6p`,
`gap_k38_a.log`). Low-index profile of `G` up to 7: `[1,1,2,5,2,12,7]`,
identical to torsion/37 section 9's `B_4` fingerprint for this member
(independent reproduction of that untracked computation).

4.3 Same-tube joint generation (GEN). The two bad clusters `[3,1]` and
`[2,3]` share sheet `3`; with base sheet `j0 = 3` and the straight arms of
the geometric basis, R1-nofold (1.1) gives the tube-whiskered images
`K_1 = K_{A_2}^{(3)}`, `K_2 = K_{A_8}^{(3)}` (trivial base loops). Their
generators in `G` are (`gen_test.g`)

    K_2 = < g_2, g_3 >,     K_1 = < g_3, (g_2 g_3 g_2)^{-1} g_1 (g_2 g_3 g_2) >.

Coset enumeration (GAP, limit raised to 4*10^7; the default 4,096,000
cosets were exceeded) returns

    Index(G, <K_1, K_2>) = 1.

Hence for EVERY transitive action `rho` of degree `mu > 1` the joint
tube-whiskered group is transitive and `R ∩ Fix rho(<K_1, K_2>) = ∅`,
contradicting C/284 Theorem (4.1). The `(3,8)` `A_2+A_8` member is therefore
excluded as the complete irreducible nonproper divisor of a Keller map with
`mu > 1`, in every degree, at evidence level (sirocco presentation, GAP
coset enumeration) under the AUTHOR tube model (1.1). This is the R1-nofold
S6 mechanism on an eighth curve, the first with `n = 3` and an `A_8` point.

4.4 Ledger control per representation (`pair_test.g`, the BP21-02 reading
without generation). For all 46 nontrivial transitive actions of degree
`<= 8`: `phi = |Fix rho(g_3)|`, `phi_i = |Fix rho(K_i)|` (path-independent
when the meridian has one nontrivial cycle, Lemma 2.1), node-disjointness
(L). The `k = 2` ledger `n_1 + n_2 = d + 1` (C/284 (4.2)) fails in every
representation; only two representations pass the weaker filter (node
supports disjoint, `2e <= mu`, `e >= 2`): the `S_4` action on 4 sheets
(meridian a transposition, `phi_1 = phi_2 = 1`, ledger needs 3) and the
192-element action on 8 sheets (meridian a 4-cycle, `phi_1 = phi_2 = 2`,
ledger needs 5). So the ledger alone excludes `mu <= 8`; GEN excludes all
`mu`. Abstract local pair models (no `G`, `local_model_enum.py pair`) exist
at `(mu,d,e) = (4,2,2), (5,3,2), (6,3,3), (8,4,4)`: the local counting is
not enough for `k = 2`; the global relations are.

## 5. SCOPE, CONSUMER, MUTATION CONTROLS, RESIDUAL, NON-CLAIMS

SCOPE. (T1): all complete irreducible Keller nonproper divisors with
normalization `A1`, `N >= 1` nodes and one `A_{2h}` point: an infinite
structural subclass reduced to the exact finite list `mu = 2e`, `2e-1 |
2h+1`, with a fully specified local model (equivalent to Astra (5.1)/(6.3);
not a closure). (I): one explicit curve excluded in every degree (reviewed
consumer, computational input). (II): one explicit curve excluded in every
degree (C/284--285 consumer, AUTHOR tube model, computational input).

CONSUMER. (I): `UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM` directly;
also C/284--285. (II): C/284--285 Theorem (4.1) with the R1-nofold model
(1.1); it feeds torsion/47 residual 1 and PLAN section 3 "R1" (the `(3,8)`
`A_2+A_8` template listed as outside the source-closed families).

MUTATION CONTROLS (all executed, `receipt.txt`). Theorem 1.1: drop LEDGER,
NODE, GATE each enlarge the list; wrong local type (`h`) changes it; BRANCH
is inert. (I): the C/295 curve through the same pipeline is NOT `Z`. (II):
the `A_6` curve through the pieces-relator pipeline is `Z`; per-rep ledger
mutation (drop ledger) leaves 2 reps, (drop node) leaves 0; the coset
enumeration needed more than 4,096,000 cosets, so a run with the default
limit reports failure, not index 1 (a false negative, never a false
positive).

RESIDUAL. For heavy R1 with one `A_{2h}` point and `N >= 1` nodes: exactly
the members with nonabelian `G` admitting a transitive degree-`2e`
representation, `2e-1 | 2h+1`, meridian one `e`-cycle, node supports
disjoint, and `|Fix rho(K^{(j')})| = 1`. For two bad points nothing finite
follows from counting; per curve the decisive test is GEN or the per-degree
ledger. Both hard survivors named in the task are gone; the next R1
survivors are the `(4,7)` vertical-tangent templates and higher `r` of
torsion/47 residual 1.

NON-CLAIMS. No universal R1 theorem; no claim that rigid members have
abelian complement (the `(3,8)` member is nonabelian); no independent review
of the R1-nofold tube model, of Astra `04b870fa`, or of the sirocco
presentations (their exactness is computational evidence: certified path
tracking, but no second independent braid-monodromy implementation);
Theorem 1.1's `N >= 1` is essential (no `N = 0` statement); Lemma 2.1 needs
residue degree one; nothing about special infinity, unions, or `mu = 1`
identities.
