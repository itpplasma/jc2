# Result: the two-writings lemma (large circle = product of line meridians = pole partition)

21 September 2026. Fable/Claude worker (Opus 5). **AUTHOR/EVIDENCE level;
not independently reviewed; no promotion.** Scripts:
`passport_two_writings.py`, `controls_exact.sage`, `monodromy_numeric.py`;
runs in `receipt.txt`. Base `6a051b8d`.

Status in one line: the lemma is proved at author level for every Keller
pair (sections 1--3); it is a NECESSARY condition that excludes no member by
itself; on the frozen `mu = 7` counterpassport it is NOT decidable because
the passport carries no line word, and every decidable shadow of it passes
(section 5); `b_p >= 2` is NOT known for every counterexample --
`CHAU99-THMA` gives only `max(b_p, b_q) >= 2` after a tame target
normalization (section 4); Theorem E's content appears in Chau 1999
(section 6, novelty note for CI-04).

## 0. Setting, notation, standing facts

`(P,Q)` Keller, `F = (P,Q): A^2 -> A^2_{U,V}`, `dP ^ dQ = kappa dx ^ dy`,
`kappa != 0`, `mu = [L:K] >= 1`. `D subset A^2_{U,V}` the complete nonproper
divisor (Jelonek: `(u,v) in D` iff `F(z_k) -> (u,v)` for some `z_k -> oo`).

Standing facts used (all reviewed registry/graph inputs, as in CI-04 sec. 0
and its review sec. 1):

    (S1) F is etale; F is proper over A^2 \ D; hence F^{-1}(A^2 \ D) -> A^2 \ D
         is a finite etale covering of constant degree mu (A^2 \ D connected).
    (S2) every point of D has fewer than mu preimages (JEL93-T15).
    (S3) no vertical line {U = a} and no horizontal line {V = c} is a
         component of D: every component of D is the image of xi ->
         (p(xi), q(xi)) with deg p, deg q >= 1 (CHAU04-T1/C2; D is unchanged
         by the lawful source frame change used there).  Hence D cap L_a is
         finite for EVERY a.
    (S4) Theorem E (CI-04 02-result sec. 4; review PASS for Theorem E and
         PASS-WITH-SCOPE for (E.1)): the pole-type P-dicriticals are sections
         of the P-pencil; every fibre G_a, a in C (atypical a included), has
         exactly b_p pole ends with the same Q-pole orders (n_1,...,n_{b_p}),
         sum n_i = mu.

Notation for one fibre. `G_a = {P = a}`: a smooth affine curve (`dP != 0`),
nonempty for every `a`, possibly disconnected. `q_a := Q|_{G_a}: G_a -> C`.
`Gbar_a` its smooth projective model (disjoint union of the completions of
the components), `qbar_a: Gbar_a -> P^1` the extension. Places at infinity
`xi in Gbar_a \ G_a`: **pole end** if `qbar_a(xi) = oo`, with
`n_xi := -ord_xi Q >= 1`; **nonproper place over `v`** if `qbar_a(xi) = v in C`,
with `e_xi := ord_xi (Q - v) >= 1`. `S_a := {v : (a,v) in D}`, `m_v :=
mu - #F^{-1}(a,v)` for `v in S_a`.

**Lemma 0 (fibre dictionary; elementary, = CI-04 (B.1) and CI-03 Thm 1(c)
in the P/Q-swapped frame).** (a) `q_a` is etale: `dQ|_{G_a} != 0` since
`dP ^ dQ != 0`. (b) `q_a` restricted over `C \ S_a` is the base change of
(S1) along `L_a \ D -> A^2 \ D`, hence a finite etale covering of degree `mu`.
(c) A nonproper place lies over a point of `S_a`: if `xi` is nonproper over
`v`, points of `G_a` converging to `xi` leave every compact of `A^2` while
`F -> (a,v)`, so `(a,v) in D`. (d) `deg qbar_a = sum_{pole xi} n_xi = mu`
(the fibre of `qbar_a` over a generic `v notin S_a` consists of the `mu`
affine points, all simple by (a)); and for `v in S_a`:
`mu = #F^{-1}(a,v) + sum_{xi over v} e_xi`, i.e. `m_v = sum_{xi over v} e_xi`
(affine points over `v` are simple zeros of `Q - v` by (a)). (e) `1 <= m_v`
by (S2), and `m_v <= mu`. QED.

## 1. The lemma

**Two-writings lemma.** Let `(P,Q)` be a Keller pair, `a in C`, and let
`rho_a: pi_1(C \ S_a, v_0) -> Sym(q_a^{-1}(v_0))` be the monodromy of the
covering of Lemma 0(b), with path-lifting convention `rho(gamma)(s) =`
endpoint of the lift of `gamma` starting at the sheet `s`, so that
`rho(gamma . delta) = rho(delta) o rho(gamma)`.

(i) (**Large circle = pole partition.**) For `R > max_j |v_j|` and the loop
`C_R: t -> R e^{2 pi i t}` (transported to `v_0` along any path in
`C \ S_a`), `rho_a(C_R)` has cycle type `(n_xi)_{xi pole end of G_a}`:
one cycle per pole end, of length the `Q`-pole order.

(**Large circle = product of line meridians.**) Let `Delta_R := {|v| <= R}`,
choose `r > 0` smaller than half the minimal distance between the `v_j` and
than `R - max|v_j|`, and a *geometric basis*: simple arcs `delta_j` in
`Delta_R \ union_l B(v_l, r)` from `v_0 in partial Delta_R` to a point
`c_j in partial B(v_j, r)`, pairwise disjoint except at `v_0`;
`gamma_j := delta_j . partial B(v_j, r) . delta_j^{-1}` (circle
counterclockwise). Then `pi_1(C \ S_a, v_0)` is free on `gamma_1,...,gamma_k`
and

    [C_R] = gamma_{j_1} gamma_{j_2} ... gamma_{j_k}

where `(j_1,...,j_k)` is the cyclic order in which the arcs `delta_j` leave
`v_0` (one fixed orientation convention). Consequently

    rho_a(gamma_{j_k}) o ... o rho_a(gamma_{j_1})  has cycle type  (n_xi)_xi,

and this cycle type is independent of the cyclic rotation, of the orientation
convention and of the choice of geometric basis.

(ii) (**Constancy in `a`; both directions.**) By (S4) the pole ends of `G_a`
have orders `(n_1,...,n_{b_p})` for every `a`. Hence for EVERY `a in C` the
cyclically ordered product of the local escape permutations
`rho_a(gamma_j)`, `j = 1..k(a)`, at the points of `D cap L_a` has cycle type
exactly `(n_1,...,n_{b_p})`: it has exactly `b_p` cycles, of lengths the
constant `Q`-pole orders, and it is a `mu`-cycle iff `b_p = 1`. Applying
(S4) and (i) to the Keller pair `(Q,P)` (Jacobian `-kappa`, same `D`, same
`mu`), for every `c in C` the cyclically ordered product of the local escape
permutations of `P|_{{Q = c}}` at the points of `D cap {V = c}` has cycle
type the `P`-pole partition `(m_1,...,m_{b_q})`, `sum m_j = mu`. If
`S_a = empty` for one `a` the product is empty, so all `n_i = 1`, `b_p = mu`
(and then `mu = 1` by CI-03 Thm 1(d)).

(iii) (**Local monodromy at a point of `D` on the line.**) Fix `j`,
`p := (a, v_j) in D`, and let `pi: Y -> A^2` be the finite normalization,
`X = Y \ M` (affine-open lemma, C/03, used by C/31), `M` the union of the
missing primes, `B` a small ball around `p` with the analytic branches
`beta_1,...,beta_b` of `D` at `p`, `L_p` the local group, `O_y subset Omega`
the `L_p`-orbit of the sheets of the germ `Y_y`, `y in pi^{-1}(p)`
(C/126: orbits are indexed by the points `y` over `p`). Then the cycle
decomposition of `rho_a(gamma_j)` (transported into `B` along `delta_j`) is:

  (a) `mu - m_j` fixed points: the sheets through the affine points of
      `F^{-1}(p)`; these are exactly the sheets fixed by the whole `L_p` and
      retained by every branch (C/31 formula (1));
  (b) for each missing point `y in M cap pi^{-1}(p)`: the cycles of
      `rho_a(gamma_j)` inside `O_y`, which are in bijection with the analytic
      branches in the normalization of the reduced curve `pi^{-1}(L_a)_red`
      at `y`, a branch of local
      `V`-degree `e` giving an `e`-cycle; these branches are the nonproper
      places `xi` of `G_a` at `y`, `e = e_xi`, and `sum_{xi at y} e_xi = |O_y|`;
  (c) on `O_y` the action of `gamma_j` factors through
      `L_p / <<meridians of beta_l, l != j(y)>>`: it is the action of the
      `beta_{j(y)}`-part of the word `gamma_j`, where `beta_{j(y)}` is the
      unique branch of `D` at `p` carrying the missing branch through `y`
      (C/126 (L)).

In particular, if `p` is a smooth point of `D` and `L_a` is transverse to `D`
at `p`, then `gamma_j` is a meridian of the component `D_i` through `p`, and
its escape cycles `(e_xi)` are the escape data of `D_i` (the passport's
`p_i`), `m_j = mu - d_i` with `d_i` the retained degree of `D_i` (C/31: the
retained sheets form a covering of degree `d_i` over `D_i^{reg}`). If `L_a`
is tangent to `D` at a smooth point with contact `i`, `gamma_j = m^i` in the
cyclic local group `<m>`, and an `e`-cycle of `m` splits into `gcd(e,i)`
cycles of length `e/gcd(e,i)`. At a node with `L_a` transverse to both
branches, `gamma_j = m_1 m_2` in `L_p = Z^2` (the passport's `a_i b_i`).

## 2. Proofs

**Proof of (i), first half (large circle).** Around each pole end `xi` choose
a coordinate disc `Delta_xi subset Gbar_a`, pairwise disjoint, on which
`qbar_a` has the local normal form `z -> z^{-n_xi}` (normal form of a
nonconstant holomorphic map at a point of a Riemann surface; the local degree
at `xi` is `-ord_xi Q = n_xi`). The compact set `Gbar_a \ union_xi Delta_xi`
contains no point over `oo`, so its `qbar_a`-image is a compact subset of `C`,
contained in `{|v| <= R_0}`. For `R > R_0` (and `R > max |v_j|`):
`q_a^{-1}(A_R) = union_xi (Delta_xi cap q_a^{-1}(A_R))`, `A_R := {|v| > R}`,
and in the coordinate `z` of `Delta_xi` the piece over `xi` is the punctured
disc `{0 < |z| < R^{-1/n_xi}}` mapped by `z -> z^{-n_xi}`: a connected
`n_xi`-sheeted cyclic covering of the annulus `A_R`. The covering
`q_a^{-1}(A_R) -> A_R` is therefore the disjoint union of these cyclic
coverings; the generator `[C_R]` of `pi_1(A_R) = Z` acts on the `n_xi` sheets
of the `xi`-piece as one `n_xi`-cycle (lifting `t -> R e^{2 pi i t}` from the
sheet `z_0` ends at `z_0 e^{-2 pi i / n_xi}`). Transporting the base point to
`v_0` conjugates `rho_a(C_R)` and preserves the cycle type. Since the pieces
are the connected components, no cycle joins two pieces. This proves the
claim for sufficiently large `R`. If merely `R > max_j |v_j|`, enlarge it
through concentric circles to such a radius. The swept annulus contains no
point of `S_a`, so the two circles are freely homotopic in `C \ S_a`;
transport to `v_0` changes monodromy only by conjugacy. Hence the cycle type
is the same throughout the stated range. QED.

**Proof of (i), second half (geometric basis).** `C \ S_a` deformation
retracts onto `Delta_R \ S_a` (radial retraction outside `Delta_R`), and
`Delta_R \ union_j B(v_j, r)^{open}` deformation retracts onto the bouquet
`union_j (delta_j cup partial B(v_j, r))` (a closed disc with `k` open discs
removed, cut along the arcs, is a union of `k` closed annular sectors glued
at `v_0`; each retracts onto its part of the bouquet). Under this retraction
the boundary circle `C_R`, based at `v_0` and traversed once, is carried to
the loop that runs along the bouquet reading, in the cyclic order in which
the arcs `delta_j` leave `v_0`, the words `delta_j . partial B(v_j,r) .
delta_j^{-1} = gamma_j`; hence `[C_R] = gamma_{j_1} ... gamma_{j_k}`
in `pi_1(Delta_R \ S_a, v_0) = pi_1(C \ S_a, v_0)`, which is free on the
`gamma_j` (van Kampen on the same decomposition). This is the standard
boundary relation of a geometric basis of a punctured disc (Moishezon--Teicher
braid-monodromy setting). Reversing the orientation convention replaces the
word by a cyclic rotation of its inverse; a different geometric basis changes
each `gamma_j` by conjugation and the product by a conjugation (both bases
present `[C_R]`). Cycle type is invariant under all of these. Numerical
confirmation of the exact convention (increasing argument of `v_j - v_0`,
composition `rho(delta) o rho(gamma)`): `monodromy_numeric.py`, two examples
with `k = 2` and `k = 7` branch points (all seven local permutations, product
equals the large-circle permutation exactly, `receipt.txt`). QED.

**Proof of (ii).** Immediate from (i) and (S4). For the `V`-direction:
`(Q,P)` is a Keller pair with the same nonproper set (properness of `F` does
not depend on the order of the coordinates), and its Theorem E gives the
`P`-pole partition `(m_j)` on every fibre `{Q = c}`; (i) applied to
`P|_{{Q = c}}` and the line `{V = c}` gives the claim. Empty `S_a`: the
covering `q_a` is finite etale over `C`, so `G_a` is a disjoint union of `mu`
copies of `C` on each of which `Q` is a coordinate: `b_p = mu`, all
`n_i = 1`; CI-03 Theorem 1(d) then gives `mu = 1`. QED.

**Proof of (iii).** Shrink `r` so that `B(v_j, r)` contains no other point
of `S_a` and, by the compactness argument of (i), so that
`q_a^{-1}(B(v_j,r)^*)` is the disjoint union of (1) one punctured disc around
each affine point `z in F^{-1}(p)` on which `Q - v_j` is a coordinate
(`q_a` etale, Lemma 0(a)), and (2) one punctured coordinate disc around each
nonproper place `xi` over `v_j`, on which `q_a - v_j = z^{e_xi}`. The loop
`partial B(v_j, r)` lifts on a piece of type (1) to a closed loop (fixed
sheet) and on a piece of type (2) to an `e_xi`-cycle. This gives the cycle
decomposition of `rho_a(gamma_j)` as `mu - m_j` fixed points and cycles
`(e_xi)_{xi over v_j}` (Lemma 0(d) gives `sum e_xi = m_j`).

Identification with the surface data. `pi: Y -> A^2` is finite, so
`pi^{-1}(L_a)` is a curve in `Y`, and `G_a = pi^{-1}(L_a) \ M` is open dense
in it (`M cap pi^{-1}(L_a) = pi^{-1}(D cap L_a) cap M` is finite by (S3)).
Hence the places of `G_a` over `v_j` are the analytic branches of
the normalization of `pi^{-1}(L_a)_red` at the points
`y in pi^{-1}(p) cap M`, and the affine points
`F^{-1}(p)` are the points `y in pi^{-1}(p) cap X` (at which `pi` is a local
isomorphism, so `pi^{-1}(L_a)` is smooth there and `Q - v_j` is a
coordinate). For (a): a sheet through an affine point is fixed by the whole
local group (the germ `Y_y`, `y in X`, is a one-sheet component) and is
retained by every branch; conversely C/31 (1) says these are ALL the sheets
fixed by `L_p` and retained by every branch; the count is `mu - m_j`. For
(b): by C/126 (orbit statement) the sheets in `O_y` are the sheets of
`Y_y \ pi^{-1}(D)`; restricting the covering to `L_a cap B \ D` (a punctured
disc) the sheets of `O_y` are the sheets of the germ of the curve
`pi^{-1}(L_a)_red` at `y` over the punctured disc, i.e. the union of its
normalized branches at `y`, each branch of local `V`-degree `e` contributing one
`e`-cycle. `sum_{xi at y} e_xi = |O_y|`: `|O_y|` is the local degree `d_y`
of `pi` at `y`; `Y` is a normal surface, hence Cohen--Macaulay, and `pi` is
finite onto the smooth `A^2`, hence flat (miracle flatness), so the degree
`d_y` is preserved by the base change to the disc `L_a cap B`, where it is
the sum of the local map degrees of the normalized branches of the reduced
line preimage at `y`. For (c):
(L) states that the meridian of every branch `beta_l`, `l != j(y)`, fixes
`O_y` pointwise; `O_y` is `L_p`-invariant, so every `L_p`-conjugate of such a
meridian fixes `O_y` pointwise; hence the normal closure `N` of these
meridians in `L_p` acts trivially on `O_y` and the action of `L_p` on `O_y`
factors through `L_p / N`. The line loop `gamma_j` (transported into `B`) is
an element of `L_p`; its action on `O_y` is that of its class modulo `N`.
The special cases follow: at a smooth point `L_p = <m>`, `gamma_j` is
homologous to `i . m` in `B \ D`, and `pi_1(B \ beta) = Z` for a smooth branch,
so `gamma_j = m^i`; at a node `pi_1(B \ (beta_1 cup beta_2)) = Z^2` and a
transverse line loop is `m_1 m_2`. QED.

## 3. The exact necessary condition on a finite passport

**Definition (line passport).** For a Keller pair and a line `L_a`, the
*line passport* is the ordered tuple `(sigma_1,...,sigma_k; (n_i))`, where
`sigma_j = rho_a(gamma_j) in S_mu` for a geometric basis of `L_a \ D` in its
cyclic order and `(n_i)` is the pole partition of Theorem E.

**Necessary condition (two writings).** For every `a`,
`sigma_{j_k} o ... o sigma_{j_1}` has cycle type exactly `(n_1,...,n_{b_p})`,
a partition of `mu` into `b_p` parts, the same for all `a`; it has at least
two parts iff `b_p >= 2`. Equivalent reformulation (Coupled 12): adjoining the
pole permutation `sigma_oo := (sigma_{j_k} o ... o sigma_{j_1})^{-1}` gives a
tuple `(sigma_1,...,sigma_k, sigma_oo)` with product `1`; by Riemann's
existence theorem ANY such tuple with transitive group is realized by a
branched cover of `P^1`, so the condition restricts the CURVE `G_a` only
through the constancy in `a` and through the surface identification (iii).
Its degree/sign shadow is Riemann--Hurwitz: `sum_xi (e_xi - 1) = mu + 2g +
b_p - 2c` (CI-04 (B.2)), and `sign` of both writings agree automatically.

What the condition needs from a finite passport: (P1) the list of ALL points
of `D cap L_a` (for a generic vertical line, `sum_i deg p_i` points, `deg p_i`
the `U`-degree of the parametrization of the component `D_i`), (P2) the
escape permutations at these points in ONE geometric basis of the line
(same-frame node meridians in an unspecified basing do not suffice: a change
of basing conjugates each factor separately and changes the product's cycle
type), (P3) the pole partition `(n_i)` or at least `b_p`, and (P4) the same
data for a horizontal line with `(m_j)`.

## 4. When is `b_p >= 2` known? (`CHAU99-THMA` read at the theorem level)

Registry entry `CHAU99-THMA` (docs/literature-statements.yaml, blob
`9e73a6b2`): "JC2 is equivalent to: whenever `J(P,Q)` is a nonzero constant,
`Q|_{P=0}` has only one pole"; `our_notation` reads this as "a counterexample
forces `{P=0}` to have at least two branches at infinity along which
`Q -> oo`"; `R19_FIBRE_AT_INFINITY` and CI-04 (E.3) repeat this reading.
Primary text (literature/chau-1999.pdf, sha256 `febddbec...`, pp. 288 and
297--298, read with `helpy_pdf`):

* Theorem A: JC2 is equivalent to `(*)`: `J(P,Q) = const != 0 =>` `Q|_{P=0}`
  has only one pole. Proof (p. 298): with `(J1)` = JC2, `(J2)` = "every Keller
  pair has `#Pol(f,P) = #Pol(f,Q) = 1`", `(J3)` = "every Keller pair has
  `deg P | deg Q` or `deg Q | deg P`": `(J1) => (J2)` obvious, `(J2) => (J3)`
  by Lemma 3.9, `(J3) <=> (J1)` "well known" (Abhyankar--Moh/degree
  reduction). Corollary 3.7 (p. 297): for ALL `c`, the number of poles of `Q`
  on `P = c` equals `#Pol(f,P)`.
* Lemma 3.9 (Lemma on Divisibility, p. 297), the only per-pair statement:
  `#Pol(f,P) = #Pol(f,Q) = 1 => deg P | deg Q or deg Q | deg P`.

So the equivalence is between two UNIVERSAL statements; its "negative
direction" says only that SOME Keller pair has `>= 2` poles if JC2 fails. The
exact per-pair consequence, using the reviewed leading-form relation
(`CHAU04-LEAD`/`LANG91-SIM`: `P_top^{deg Q}` and `Q_top^{deg P}` are
proportional, so `deg P | deg Q` gives `Q_top = c P_top^k`):

**Proposition 4.1 (exact scope of `b_p >= 2`).** Let `(P,Q)` be a Keller
pair with `mu > 1` and let `b_p`, `b_q` be its pole counts (constant in the
fibre by (S4), equal to `#Pol(f,P)`, `#Pol(f,Q)` by Cor. 3.7 and the
dictionary "pole of `Q` on `{P=c}`" = "pole end of `G_c`"). If
`b_p = b_q = 1`, then `deg P | deg Q` or `deg Q | deg P`, and `(P,Q) = T o
(P',Q')` with `T` a target triangular shear `(U,V) -> (U, V + cU^k)` or
`(U + cV^k, V)` and `(P',Q')` a Keller pair with the same `mu`, strictly
smaller `deg P' + deg Q'`. Iterating, every Keller pair with `mu > 1` is
`T o (P',Q')` with `T` tame and `(P',Q')` Keller, same `mu`, and
`max(b_{p'}, b_{q'}) >= 2`. In particular a counterexample of minimal total
degree has `b_p >= 2` or `b_q >= 2`; WHICH of the two is not determined, and
`b_p >= 2` for a specific counterexample `(P,Q)` (with its given ordering of
coordinates) is NOT implied by Chau's Theorem A.

Proof. `b_p = b_q = 1` is `#Pol(f,P) = #Pol(f,Q) = 1`; Lemma 3.9 gives the
divisibility; say `deg P <= deg Q`, `deg Q = k deg P`; then `Q' = Q - cP^k`
has smaller degree, `(P,Q')` is Keller with Jacobian `kappa`, the fibres of
`P` and the pole ends of `Q'|_{G_a} = Q|_{G_a} - c a^k` are unchanged
(`b_{p'} = b_p = 1`); `mu` is unchanged since `T` is an automorphism. The
process terminates because the total degree decreases and a pair with
`deg <= 1` on one side is an automorphism (`mu = 1`). QED.

Consequence for the lemma: the "at least two parts" clause of the necessary
condition is available for the vertical direction only after choosing the
ordering/normalization in which the P-side pole count is `>= 2`; for a
minimal counterexample at least one of the two line directions has a
non-cyclic pole permutation. Scope correction proposed for CI-04 (E.3) and
for the `our_notation` of `CHAU99-THMA` / `R19_FIBRE_AT_INFINITY`: replace
"a counterexample has `b_p >= 2`" by Proposition 4.1 (coordinator decision).

## 5. Evaluation on the `mu = 7` counterpassport (no data invented)

Frozen input: `research/numerics-20260921/hc-cycle-joint/receipt.json` (blob
`a2e73f92`), `search.py` (blob `75bce2f5`). Reconstruction
(`passport_two_writings.py`, T1): `a1 = a2 = id`, `b1 = (2 3 4 5)`,
`b2 = (0 1 4 6)`; node 1 missing sets `E1 = {0}` (branch of `D_1`),
`E2 = {1,2,3,4,5}` (branch of `D_2`), retained by both `A1 = {6}`; node 2
`E1' = {2}`, `E2' = {0,1,3,4,6}`, `A2 = {5}`; `e_1 + e_2 + r = 1 + 5 + 0 = 6 =
mu - 1`. Read through (iii): `D_1` has one order-one missing prime (escape
type `(1)`, meridian trivial, retained degree `d_1 = 6`); `D_2` has two
missing primes with escape cycles `1` and `4` (`d_2^{ret} = 2`); the two nodes
are transverse, each with one sheet retained by both branches.

What "the line `U = a`" means for the passport: the passport is a finite
shadow of two transverse nodes of a two-component `D`; a vertical line
through a node `y_i` meets `D` at `y_i` (line meridian `a_i b_i = b_i` by
(iii), escape cycles `(1,1,4)` on `m = 6` missing sheets, T2) and at the
remaining `deg p_1 - 1` points of `D_1` and `deg p_2 - 1` points of `D_2`,
whose escape permutations are conjugates of `a_i` (trivial) and of `b_i` (a
4-cycle with three fixed points) in a basing the passport does not carry.
Hence (P1)--(P4) of section 3 are all missing: the two-writings identity is
**not decidable** on this passport. Decidable shadows and outcomes:

| Test | Decidable? | Outcome |
|---|---|---|
| T2 node line loops `a_i b_i` | yes | `(4,1,1,1)`, escape `(1,1,4)`, retained fixed: consistent with (iii) |
| T3 group `<a1,b1,a2,b2>` | yes | `= S_7` (order 5040, contains 7-cycles): primitive; Universal 1 (block system / Jones) imposes nothing |
| T4 moved-set graph (Coupled 4) | yes | connected; implied by joint transitivity, no new test |
| T5 sign shadow | yes | tautological (RH); no information |
| T6 completion ledger `3 d_2 = 5 + 2g + b_p` (RH for every completion, `d_2 := #(D_2 cap L_a)`, escape type `(1,4)` at each `D_2`-point, `(1)` at each `D_1`-point) | yes | `d_2 = 1` impossible; `d_2 = 2` forces `b_p = 1`, `g = 0`; `b_p >= 2` needs `d_2 >= 3` |
| T7 two-point words `b1^{+-1} b2^{+-1}` | yes | all eight are 7-cycles: consistent with the forced `d_2 = 2` completion `(7)`; no kill |
| T8 numerical semigroup (Coupled 7) | no | branches smooth and transverse: semigroup `N`; the cycle lengths are ramification data of missing primes, not Puiseux data |
| two-writings identity proper | **no** | needs (P1)--(P4) |

No test kills the passport. The passport plus the lemma leave the completion
family: `d_2 >= 2`, `b_p = 3 d_2 - 5 - 2g in [1,7]`, `b_p == d_2 + 1 (mod 2)`,
the vertical line word a product of `d_2` conjugate 4-cycles of type `(n_i)`
with `b_p` parts, the horizontal line word a product of `d_2' = d_2 deg Q /
deg P` conjugate 4-cycles of type `(m_j)` (`CHAU04-T1/C2` ratio), and by
Proposition 4.1 (for a minimal counterexample) `b_p >= 2` or `b_q >= 2`, i.e.
`d_2 >= 3` or `d_2' >= 3`. The smallest completion, `d_2 = 2`, has `b_p = 1`,
a rational generic fibre with `b_p + d_1 + 2 d_2 = 5 + d_1` punctures, and
requires `b_q >= 2` on the horizontal side.

## 6. Novelty note for Theorem E (reported, not my target)

Chau 1999 Lemma 3.2(d) (p. 294): for a `pi`-series with `a_phi = 0` (P
bounded along the family) under (3.4) (so `b_phi > 0`: `Q -> oo`), `deg
P_phi = 1` and `Q_phi = const != 0`; Theorem 3.6(iii) (p. 297): every polar
series in `Pol(f,P)` has `deg P_phi = 1`, `Q_phi = const`; Corollary 3.7:
the number of poles of `Q` on `P = c` is `#Pol(f,P)` for all `c`. Modulo the
dictionary between Newton--Puiseux types and dicritical components,
`deg P_phi = 1` IS the degree-one (section) statement of Theorem E and
Cor. 3.7 is the count part of (E.1). Theorem E's novelty is therefore
probably limited to the constancy of the ORDERS `n_i` and the resolution
language; the CI-04 owner/reviewer should verify the dictionary. The
registry's `CHAU99-THMA` `our_notation` over-reads the equivalence
(section 4).

## SCOPE

The lemma holds for every polynomial Keller pair on `A^2`, every `mu >= 1`,
every fibre `G_a` (typical or atypical), the complete nonproper divisor, in
the original coordinates (no frame change; (S3) is a property of `D`). It
removes NO member: it is a structural necessary condition on the entire
universal producer (an identity between the line word of every vertical
line, the line word of every horizontal line, and the two pole partitions of
Theorem E). Part (i) uses only fibrewise etaleness and finiteness of
`D cap L_a` (control A shows it holds for a non-Keller pair with these
properties); part (ii) uses Theorem E; part (iii) uses C/31 (1) and C/126 (L)
at their reviewed scopes (finite normalization, affine-open lemma, full-SNC
boundary, no isolated omitted points).

## CONSUMER

1. CC lane (`research/numerics-20260921/hc-cycle-joint/`, node
   `N_20260921_HC_CYCLE_FINITE_CONJUNCTION_CONTROL`): the lemma states
   exactly which infinity datum couples to the passport's permutation action
   (the pole partition `(n_i)` as the cycle type of the cyclically ordered
   line word) and what a passport must carry to be testable (P1)--(P4). It
   does not kill the `mu = 7` passport; T6 gives the completion ledger.
2. H_C frontier / PLAN "Astra Max / CC coupled-word discovery": the
   "complete based complement word" must be the geometric-basis line word of
   one line; its product is prescribed by Theorem E.
3. `R19_FIBRE_AT_INFINITY` (OPEN): the exact scope of the "two branches"
   input is Proposition 4.1 (minimal counterexample: `b_p >= 2` or
   `b_q >= 2`), not "every counterexample has `b_p >= 2`".
4. CI-04: novelty note (section 6) and the (E.3) scope correction.

## MUTATION CONTROLS (executed; `receipt.txt`)

* Fibrewise etaleness dropped (`F_2 = (g^2+y, g^3)`, `mu = 9`, fibre `P = 1`):
  exact Sage places: pole partition `(9)`, two D-points each with ONE
  escaping place of length 2, three affine points with `Q = g^3` of local
  degree 3, genus 2, four simple critical values off `D`; numerical
  monodromy: large circle `(9)` = product of ALL seven local permutations,
  D-only product `(2,2,1^5)`: the D-only identity FAILS.
* Keller dropped but fibrewise etale kept (`F_A = (xy(y-1), y^3/3 - y^2/2)`,
  `mu = 3`, `D = {V=0} u {V=-1/6}`): identity HOLDS on `P = 1, 2, -3`
  (partition `(3)`, transpositions at both D-points); dropping one local
  factor gives `(2,1) != (3)`.
* Plane dropped (localized Keller on `G_m x A^1`): `D = {U = 0}`; for
  `U = c != 0` no D-point, identity trivial `(1^a)`; for `U = 0` the
  finiteness hypothesis fails and `G_0` is empty.
* `mu = 1` automorphism `(x+y^2, y+(x+y^2)^2)`: partition `(1)`, `D` empty.
* Passport mutation (T6): `d_2 = 1` has no completion (RH), `d_2 = 2` forces
  `b_p = 1`.

## RESIDUAL

Strongest surviving class: every Keller pair with `mu >= 2` (no member is
removed). For the `mu = 7` passport the surviving completions are the
family of section 5 (`d_2 >= 2`, `b_p = 3 d_2 - 5 - 2g`, cyclically ordered
products of `d_2` conjugate 4-cycles of that cycle type in a geometric line
basis, plus the horizontal analogue with `d_2' = d_2 deg Q / deg P`, and
`d_2 >= 3` or `d_2' >= 3` for a minimal counterexample). The first open
implication toward a kill is the missing line word: one source-derived
geometric-basis word for one line, with the pole partition, or a proof that
no transitive tuple of `d_2` conjugate 4-cycles (and trivial `D_1` factors)
whose product has `b_p` cycles is compatible with the two nodes' same-frame
data AND with the horizontal identity simultaneously -- a finite but
basing-dependent question that this packet does not decide.

## NON-CLAIMS

* No Keller pair with `mu > 1` is excluded; JC2 remains OPEN.
* The `mu = 7` counterpassport is NOT killed; no line word for it is
  claimed or invented; T7's 7-cycles are consistent only under the
  hypothetical `d_2 = 2` completion.
* `b_p >= 2` is NOT claimed for every counterexample; only Proposition 4.1.
* No Zariski--Lefschetz surjectivity `pi_1(L_a \ D) -> pi_1(A^2 \ D)` is
  claimed for the vertical pencil (its base point may lie on the closure of
  `D`); the monodromy group of `q_a` may be a proper subgroup of the full
  monodromy group.
* Universal 1 is recorded, not proved: if the group of `q_a` is primitive
  and some `n_i` is coprime to all other `n_j` with `mu - n_i >= 3`, the
  group contains an `n_i`-cycle with `>= 3` fixed points and (Jones 2014, not
  in the local registry, NOT imported) would contain `A_mu`; imprimitivity of
  `q_a`'s group does not by itself factor the plane map `F`.
* No claim that the numerical semigroup idea (Coupled 7) has an exact
  formulation for transverse smooth branches.
* The identification in (iii)(b) uses flatness of the finite normalization
  over `A^2` (miracle flatness) and the affine-open lemma; both are cited,
  not re-proved.
* Theorem E's novelty is flagged (section 6), not resolved.
