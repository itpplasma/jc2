# Repaired acquisition package: exact count, based CC+NS chain, and its instances

21 September 2026. AUTHOR-PROOF (Fable/Claude REPAIR worker); independent
review required before any promotion. Scratch only. Companion files:
01-target-and-bridge.md (objection -> repair table), acq_repair_finite.py,
acq_repair_free.g, acq_repair_geometry.py, receipt.txt, README.md.
This packet REPLACES `ACQ-no-stalling/02-result.md` as the candidate; the
author packet and its review are unchanged inputs.

## 1. Setting (reviewed inputs only)

`F:A2->A2` Keller, `mu=[L:K]`, `D=union_i C_i` its COMPLETE reduced
nonproper divisor, every `C_i` with normalization `A1`. C/201--202 give
the finite normalization `pi:Y->A2`, `X=Y\M` with no isolated omission,
the connected degree-`mu` cover of `V=A2\D`, the sheet carrier `Omega`
and the transitive action `rho:G=pi_1(V,b_0)->Sym(Omega)`. For a point
`y in D`, a "C/31-admissible ball" `B` is an open ball about `y` small
enough for C/31 (1) (the preimage of `B` in `Y` is a disjoint union of
neighbourhoods of the fibre points and each is a normal germ); every
sufficiently small ball is admissible. For a connector `tau: b_0 -> b'`,
`b' in B\D`, put `K^loc_B = im(pi_1(B\D,b') -> pi_1(V,b'))` and
`K = tau K^loc tau^-1 <= G`. The retained set of an analytic branch `b`
of `D` at `y`, transported to the local fibre at `b'` and then to `Omega`
through `tau`, is `R_b subset Omega`. Retained degree `d_i`, `e_i=mu-d_i
>= 1`, defect `Delta_y = mu - sum_i b_(i,y) e_i - n_y >= 0`, `n_y =
#F^-1(y)`, and the reviewed ledger (C/288 s1)

    sum_i e_i + sum_(y in S) Delta_y = mu-1,                       (B)

`S` any finite set containing `Sing(D)` (smooth points enter with
`Delta=0`). Group-theoretic convention: for a subgroup `K` and `h in G`,
`h^-1 K h` is the conjugate; `N_G(K)` the normalizer; `<...>` the
generated subgroup (never the normal closure).

Frames (exactly as reviewed): TUBE (C/284--285): irreducible `C`,
connectors in one normal circle bundle `P` over `C^o`, retained set `R`,
`|R|=d`. FOREST (C/300): component-simple selected points `T`, forest
incidence graph, one tube per component, rooted alignment giving one
`R_i` and one block `E_i=Omega\R_i` per component, and the exact
decomposition, with `I_y={i: b_(i,y)=1}`,

    Omega\A_y = (disjoint union_(i in I_y) E_i) disjoint_union V_y,
    |V_y| = Delta_y.                                                (1)

WEIGHTED (C/287 s4): arbitrary connectors, one per selected point,
`sum_(y in T)|Omega\A_y| = sum_i c_i e_i + sum_T Delta_y`, `c_i =
sum_T b_(i,y)`.

## 2. Falsification phase: every control fails a NAMED hypothesis

The hypotheses H1--H10 are defined in section 4. Replays: receipt.txt
(`acq_repair_finite.py`, `acq_repair_free.g`, `acq_repair_geometry.py`).

| id | control (source) | what it refutes | hypothesis that fails |
|---|---|---|---|
| L2Fm | two sheets, two components with equal blocks `{0}`, two selected points incident to both: `Ovl=1 < sum(c_i-1)e_i=2` | credit addition without disjoint incident blocks (review point 1) | C/300 (1) disjointness used in Lemma 2(F) |
| L3 | node, `mu=3,d=2`, both meridians trivial, `R_1={0,1}`, `R_2={1,2}`: `Fix(K) cap R_1={0,1}`, C/31 set `={1}=2d-mu` | the dropped equality `Fix(rho(H)) cap R = bigcap A_j` at multibranch points (review point 2) | not a hypothesis: Lemma 3 uses C/31 (1) verbatim |
| M9 | `H=v-x`: the collar `|v|=R` meets `D` at `x=R` for every `R` | Lemma 6 with `W=A^1` (review point 3) | Lemma 6 (B1) relatively compact base; the affine surjection is Lemma 6A |
| M5 | `F_3`, `H=<g0,g1>`, `K=<g2>`, `h=a b`, `a=g1 in H`, `b=g2 g0 g2^-1 notin H`: `<H,h^-1Kh>` has infinite index | AC with the stem outside the acquired bundle (review point 4a) | H8 via (AC'): `s_j` must lie in `E'\D` |
| M4 | own-bundle fibre carrying `{0,1}` while `U_j` carries `{0,1,2}`: `<g0,g1,g2>` not inside `<g0,g1>` | "a fibre inside `B_j`" as CC (review point 4b) | H7 via (CC-bundle): `U_j = Delta_(x_*)` and a puncture-complete `U'` |
| M3 | R1-clean-chain dirty basis (A1, six words in `F_4`): rank 4, index infinity; Sage clean basis index 1 | fibre-level generation from transported local disks with unverified overlaps (review point 5) | some of H2--H5 (Lemma 5's conclusion fails, so its hypotheses cannot all hold) |
| M2 | R1-nofold s4 star: `<g0,g1,delta^-1 g2 delta>` index infinity, rank 3; disjoint arcs index 1 | disconnected overlap | H4 |
| M1 | C/285 S3: `<(12)>,<(23)>` generate `S3`; rewhiskering by `(13)` gives `<(12)>`; `(13) notin N(L_2)L_1` (4 elements) | "generate with arbitrary connectors, then align" | H8 |
| W7 | `F_3`: `h_3=g2 g0 g2^-1 notin N(K)H`; `<H,h_3^-1 K h_3>` index infinity while `<H,K>=F_3` | whisker through an unacquired puncture | H8 |
| M11 | C/295 `S5`: six tube cores all contain `(12)`, joint image `S_{1234}`; ledger (B) fails (`e+sum Delta=11`) | shared based meridian as NS; (ALL) tube compatibility | H8; also (B) (not a Keller source) |
| M8 | C/302: `Stab(n)` intransitive with transitive normal closure | normal generation as certificate | Theorem A0's certificate is the actual generated image |
| M7 | C/300 s5: independently rewhiskered blocks empty `bigcap A` (7/300) | count without frame alignment | H10 (forest frame hypotheses) |
| L2Cy | two-point cycle, `eps_1>0` (228/300), empty common set (74/300) | "a repeated component always credits `e_i`" | H10: credit is `e_i-eps` outside the forest frame |
| M10 | pure braid `w=g1g2`: `F_U != w^-1 F_U w` | label continuation as bundle (W5) | (AC')/(OC') need an actual Lemma 6 bundle |

## 3. Lemmas

**Lemma 1 (exact overlap identity).** `Omega` finite, `A_1..A_m subset
Omega`, `k(omega)=#{j: omega notin A_j}`. Then

    |bigcap_j A_j| = |Omega| - sum_j |Omega\A_j| + Ovl,
    Ovl = sum_omega max(k(omega)-1,0)
        = sum_(j>=2) |(Omega\A_j) cap union_(i<j)(Omega\A_i)|.

Proof. `|Omega\bigcap A_j| = #{omega: k>=1} = sum_omega (k(omega) -
max(k(omega)-1,0))` and `sum_omega k(omega) = sum_j |Omega\A_j|`. The
sequential form counts, per `omega`, the indices `j` with `omega notin
A_j` after the first, i.e. `max(k-1,0)`. QED. (Replay L1: 400 systems.)

**Lemma 2 (frame credits).**
(F) FOREST. Under C/300's hypotheses (component-simple `T`, forest
incidence graph, one tube per component, rooted alignment), with (1),

    Ovl >= sum_i (c_i-1) e_i,     c_i = #{y in T: i in I_y},
    |bigcap_(y in T) A_y| >= 1 + sum_(z in S\T) Delta_z >= 1.

Proof. Fix `omega` and let `J(omega)={i: omega in E_i}`. For `y in T`,
the union in (1) is DISJOINT, so at most one `i in I_y` has `omega in
E_i`. Hence the sets `Y_i := {y in T: i in I_y}`, `i in J(omega)`, are
pairwise disjoint, and `omega notin A_y` for every `y in union_(i in
J(omega)) Y_i`. Therefore `k(omega) >= sum_(i in J(omega)) c_i`, and
`max(k(omega)-1,0) >= sum_(i in J(omega)) (c_i-1)` (both sides vanish
when `J(omega)` is empty; otherwise subtract 1 once on the left and once
per index on the right). Summing over `omega` gives `Ovl >= sum_i
(c_i-1)|E_i|`. By (1), `|Omega\A_y| = sum_(i in I_y) e_i + Delta_y`, so
Lemma 1 gives `|bigcap A_y| >= mu - sum_i c_i e_i - sum_T Delta_y +
sum_i (c_i-1)e_i = mu - sum_i e_i - sum_T Delta_y = 1 + sum_(S\T) Delta_z`
by (B) (smooth selected points have `Delta=0`). QED. This is C/300 (F)
re-derived from the exact identity; the disjointness in (1) is the
load-bearing step (control L2Fm).
(Cy) CYCLE. Two components meeting at ordinary nodes `y_1,y_2`, both
selected, in the `C_1`-tube frame (RED-two-point-cycle s2): `Omega\A_(y_1)
= E_1 u E_2`, `Omega\A'_(y_2) = E_1 u E'_2` with `E'_2 = rho(gamma)E_2`
for the comparison loop `gamma`; Lemma 1 gives the exact credit `Ovl =
e_1 + (e_2 - eps_1)`, `eps_1 := |A_(y_1) cap E'_2| = |E_2 \ E'_2|` when
`E'_2 cap E_1 = empty`, hence `|A_(y_1) cap A'_(y_2)| = 1 + r - eps_1`,
`r = sum_(S\T) Delta_z`. No bound on `eps_1` is proved (replay L2Cy:
empty common sets occur).
(Sm) SHARED MERIDIAN. If a based meridian `m` of `C_i` lies in `K_j cap
K_(j')`, then `supp rho(m) subset (Omega\A_j) cap (Omega\A_(j'))`, so this
pair credits `>= |supp rho(m)|`; since `m` fixes the retained sheets of
its branch in its own frame, `|supp rho(m)| <= e_i`, with strict
inequality as soon as a missing sheet is unramified. A shared meridian
therefore credits at most a shared block and in general less.

**Lemma 3 (fixed sets; C/31 verbatim).** For `(y,B,tau)` as in section 1
and `K = tau K^loc tau^-1`,

    A := Fix(rho(K)) cap bigcap_b R_b,     |A| = n_y = #F^-1(y),      (C/31 (1))

the intersection over ALL analytic branches `b` of `D` at `y`, each `R_b`
transported through the SAME `tau`. Consequently, for any family
`(K_j,A_j)_(j in T)` and `H=<K_j: j in T>`:

    Fix(rho(H)) = bigcap_T Fix(rho(K_j)) supset bigcap_T A_j =: A_*.

Reviewed specializations (used only in the instance table): (U) at a
UNIBRANCH point in the tube frame, `A = R cap Fix(rho(K))` (C/284 (3.1));
(N) at an ORDINARY NODE of one component in the tube frame, the local
group is generated by the two branch meridians, each fixing its branch's
retained set, so `A = R_(b1) cap R_(b2)` and `|A| = 2d-mu` (C/284 s4 with
C/126 (L): the complements of the `R_b` are pairwise disjoint). No
equality `Fix(rho(K)) cap R = A` is asserted at any other point (control
L3). Nothing else in this packet uses more than the displayed inclusion.

**Lemma 4 (NS-frame).** `H,K <= G`, `h in N_G(K).H`. Then `<H,h^-1Kh> =
<H,K>`. If `K = tau K^loc tau^-1` and `s` is another connector with the
same endpoints, then `s K^loc s^-1 = h^-1 K h` with `h = tau s^-1`.
Proof. `h = n h'`, `n in N_G(K)`, `h' in H`: `h^-1Kh = h'^-1 n^-1 K n h' =
h'^-1 K h' <= <H,K>` and `K = h' (h^-1Kh) h'^-1 <= <H,h^-1Kh>`. Second
claim: `s K^loc s^-1 = (s tau^-1) K (tau s^-1) = h^-1 K h`. QED. The
converse is false (replay L4 mutation; controls M1, W7, M5).

**Lemma 5' (exterior lemma).** Let `U` be an open disk in a plane `L`
(open subset homeomorphic to `R^2`), `Pi subset U` finite, `U' subset U`
an open disk with `Pi subset U'`, `b in U'\Pi`. Then `pi_1(U'\Pi,b) ->
pi_1(U\Pi,b)` is onto. In particular (`U'=U`, `U=L`): for an open disk
`U subset L` containing `Pi`, `pi_1(U\Pi,b) -> pi_1(L\Pi,b)` is onto.
Proof. Let `phi: R^2 -> U'` be a homeomorphism; choose a closed round
disk `Kc_0` in `R^2` containing `phi^-1(Pi u {b})` in its interior and put
`Kc = phi(Kc_0)`, a closed Jordan disk in `U'` with `Pi u {b} subset int
Kc`. Van Kampen for the open cover `U\Pi = (U'\Pi) u (U\Kc)` with
intersection `U'\Kc = phi(R^2\Kc_0)`, which is connected (an annulus) and
contains a point `b'`: `pi_1(U\Pi,b')` is generated by the images of
`pi_1(U'\Pi,b')` and `pi_1(U\Kc,b')`. By the Schoenflies theorem applied
to the Jordan curve `boundary Kc` in `U ~= R^2`, `U\Kc` is an open annulus
whose `pi_1 = Z` is generated by a loop parallel to `boundary Kc` inside
`U'\Kc subset U'\Pi`. Hence `pi_1(U\Pi,b') = im pi_1(U'\Pi,b')`; conjugate
by a path in `U'\Pi` from `b` to `b'`. QED.

**Lemma 5 (disk chain; van Kampen).** Let `L` be a plane, `Pi subset L`
finite, and suppose

* H2 (disks): `U_1,...,U_m subset L` open disks with `Pi cap boundary(U_j)
  = empty` (frontier in `L`);
* H3 (coverage): `Pi subset U_1 u ... u U_m`;
* H4 (connected overlaps): for `j>=2`, `U_j cap U_(<j)` is nonempty and
  connected, `U_(<j) := U_1 u ... u U_(j-1)`;
* H5 (base and stems): `b_0 in U_1\Pi`; for `j>=2`, `b_j in (U_j cap
  U_(<j))\Pi` and a path `sigma_j` in `U_(<j)\Pi` from `b_0` to `b_j`;
  `sigma_1` constant, `b_1=b_0`.

Put `F_j^L := sigma_j . im(pi_1(U_j\Pi,b_j) -> pi_1(L\Pi,b_j)) .
sigma_j^-1 <= pi_1(L\Pi,b_0)`. Then `pi_1(L\Pi,b_0) = <F_1^L,...,F_m^L>`.
Proof. Claim: `U_(<=j)` is an open disk and `pi_1(U_(<=j)\Pi,b_0) =
<F_1^L,...,F_j^L>` (images in `pi_1(U_(<=j)\Pi,b_0)`, identified with
their images in `pi_1(L\Pi,b_0)` under the inclusion-induced map). `j=1`:
trivial. Step: `U_(<j)` and `U_j` are open, connected, simply connected,
and `U_j cap U_(<j)` is nonempty and connected (H4), so van Kampen makes
`U_(<=j)` simply connected; being open and connected in `L`, it is an
open disk. Deleting finitely many points keeps a connected open planar
set connected, so `(U_j cap U_(<j))\Pi` is connected and contains `b_j`
(H5); `(U_j\Pi) u (U_(<j)\Pi)` is an open cover of `U_(<=j)\Pi`. (The
boundary clause of H2 is not used by this lemma; it is used by the
certificates (B3)/(CC-transport) of section 4.) Van Kampen at `b_j`: `pi_1(U_(<=j)\Pi,
b_j)` is generated by the images of `pi_1(U_(<j)\Pi,b_j)` and
`pi_1(U_j\Pi,b_j)`. Transport along `sigma_j subset U_(<j)\Pi` (H5):
`sigma_j . im pi_1(U_(<j)\Pi,b_j) . sigma_j^-1 = im pi_1(U_(<j)\Pi,b_0)
= <F_1^L..F_(j-1)^L>` by induction, and `sigma_j . im pi_1(U_j\Pi,b_j) .
sigma_j^-1 = F_j^L`. Finally `U_(<=m)` is an open disk containing `Pi`
(H3), so Lemma 5' gives `pi_1(U_(<=m)\Pi,b_0) ->> pi_1(L\Pi,b_0)`. QED.
Remark. H2--H5 are invariant under isotopies of `L` rel `Pi u {b_0}`;
SI-deepest-residual 3.3's puncture-free cut-off is such an isotopy. All
four are hypotheses: "fibre stalling" is the failure of ANY of them
(controls M2, M3).

**Lemma 6 (corridor bundle; relative Lefschetz surjection).** Data:
(B1) `W subset A^1_x` open, connected, simply connected, relatively
compact; (B2) a closed round disk `Dbar subset C`, its interior `D^o`, a
closed collar annulus `An = {r <= |v| <= 1} subset Dbar` (`0<r<1`), and
a smooth map `Phi: W x Dbar -> W x A^1_v`, `Phi(x,v) = (x, phi_x(v))`,
each `phi_x` a smooth embedding depending smoothly on `x`; put `E :=
Phi(W x D^o)` (an open 4-manifold), `Delta_x := phi_x(D^o)`, `Dbar_x :=
phi_x(Dbar)`; (B3) `D cap Phi(W x An) = empty` (D-free collar); (B4) the
reduced equation `H` of `D` is monic in `v` (H1 below). Let `n` be the
constant number of zeros of `H(x,.)` in `Delta_x` counted with
multiplicity, `W_exc := {x in W: #(D cap Delta_x) < n}`, `W' := W\W_exc`.
Then `W_exc` is finite and for every `x_* in W'` and `b in Delta_(x_*)\D`,

    pi_1(Delta_(x_*)\D, b) -> pi_1(E\D, b)   is onto.

Proof. (i) `Sigma := D cap E = D cap Phi(W x Dbar)` (B3) is closed in
`Phi(W x Dbar)`, which is proper over `W`; each `Sigma_x = D cap
Dbar_x` is a compact analytic subset of the line `{x} x C` not equal to
it (B4), hence finite. (ii) `N(x) := (1/2 pi i) oint_(boundary Dbar_x)
H_v/H dv` counts zeros of `H(x,.)` in `Delta_x` with multiplicity; the
contour varies continuously with `x` and `H != 0` on it (B3), so `N` is
continuous, integer valued, hence constant `= n` on connected `W`.
`#Sigma_x < n` iff `H(x,.)` has a multiple zero in `Delta_x`, which
forces `Disc_v H(x) = 0`; `Disc_v H` is a nonzero polynomial (`H`
reduced and monic in `v`), so `W_exc` is finite. `W'` is connected (a
simply connected open planar set minus finitely many points). (iii) Over
`W'`, the `n` zeros are simple, so by the implicit function theorem they
are locally `n` distinct holomorphic functions of `x` staying in
`Delta_x` (they cannot enter the collar, (B3), and the count is `n`).
Hence `Phi^-1(Sigma) cap (W' x D^o)` is locally the graph of `n`
distinct continuous maps into `D^o`. The complement `E'\Sigma' :=
Phi((W' x D^o)\Phi^-1(Sigma)) -> W'` is a locally trivial fibre bundle
with fibre an open disk minus `n` points: this is the Fadell--Neuwirth
local triviality of the punctured-disk family over a configuration
(isotopy extension for finitely many points in the open disk, applied
fibrewise over a small disk in `W'`). (iv) Section: fix `p` with `r <
|p| < 1` and put `s(x) := Phi(x,p)`; by (B3) `s(W) subset E\Sigma`, and
`s(W) ~= W` is simply connected. Basepoint `b_* := s(x_*)`. (v) Homotopy
sequence of the bundle in (iii) with connected fibre: `pi_1(Delta_(x_*)
\Sigma, b_*) -> pi_1(E'\Sigma', b_*) -> pi_1(W',x_*) -> 1` is exact; with
the section, every `g in pi_1(E'\Sigma',b_*)` is `f . s_*(w)` with `w`
its projection and `f` in the fibre image (`g s_*(w)^-1` projects to 1).
(vi) `s_*(w)` is null-homotopic in `E\Sigma` because it lies in the simply
connected `s(W) subset E\Sigma`. (vii) `pi_1(E'\Sigma',b_*) ->
pi_1(E\Sigma,b_*)` is onto: `E\Sigma` is an open smooth 4-manifold and
the finitely many exceptional fibres `Z_c := Phi({c} x D^o)\Sigma`, `c in
W_exc`, are closed subsets and smoothly embedded 2-dimensional
submanifolds; a loop based at `b_* notin union Z_c` is homotopic rel
basepoint to a smooth loop transverse to every `Z_c`, i.e. disjoint from
them (`1+2<4`), hence to a loop in `E'\Sigma'`. (viii) Combining (v)--
(vii), `pi_1(E\Sigma,b_*)` is the image of `pi_1(Delta_(x_*)\Sigma,b_*)`.
For `b in Delta_(x_*)\D` conjugate by a path in the connected fibre. QED.
Remark. (B1) is essential (control M9); the lemma is never applied with
`W=A^1`.

**Lemma 6A (affine fibre surjection; C/267 section 2's direct monic
Zariski--van Kampen lemma).** Let `H in C[x,v]` be reduced and monic in
`v` of degree `n`, `D={H=0}`, `x_*` with `Disc_v H(x_*) != 0`, `L=L_(x_*)
= {x=x_*}`, `b in L\D`. Then `pi_1(L\D,b) -> pi_1(A2\D,b)` is onto.
Proof. Write `H = v^n + sum_(k<n) a_k(x) v^k` and put `M(x) := 1 +
sum_k |a_k(x)|`, continuous and positive; every zero of `H(x,.)` has
`|v| < M(x)` (Cauchy bound). Let `W_exc = Z(Disc_v H)` (finite), `W' =
A^1\W_exc` (connected). Over `W'` the zeros of `H(x,.)` are `n` distinct
holomorphic functions locally, so `(W' x C)\D -> W'` is a locally trivial
bundle with fibre `C` minus `n` points (Fadell--Neuwirth, as in Lemma 6
(iii)). The section `s(x) := (x, M(x))` avoids `D` everywhere; basepoint
`b_* := s(x_*) in L\D`. As in Lemma 6 (v): `pi_1((W' x C)\D, b_*) =
im pi_1(L\D,b_*) . s_*pi_1(W',x_*)`. As in Lemma 6 (vii), `pi_1((W' x
C)\D,b_*) -> pi_1(A2\D,b_*)` is onto (the exceptional fibres `{c} x
(C\D_c)` are closed 2-submanifolds of the open 4-manifold `A2\D`).
Section loops: `pi_1(W',x_*)` is generated by elements `w = p .
partial_c . p^-1` with `p` a path in `W'` and `partial_c` a small circle
`|x-c|=eps` around `c in W_exc`; `s(partial_c)` lies in `Q_c := {(x,v):
|x-c| <= eps, |v| >= M(x)} subset A2\D`, and `(x,v) -> (x, v/M(x))` is a
homeomorphism `Q_c ~= {|x-c|<=eps} x {|u|>=1}` carrying `s(partial_c)` to
`partial_c x {1}`, which is null-homotopic in `{|x-c|<=eps} x {1}`. So
`s_*(w) = s(p) . 1 . s(p)^-1 = 1` in `pi_1(A2\D,b_*)`, and `pi_1(A2\D,
b_*) = im pi_1(L\D,b_*)`. For `b in L\D` conjugate inside the connected
`L\D`. QED. This is the reading of C/267 fixed by its review ("the direct
one-polynomial Zariski--van Kampen lemma"); it is stated for the fixed
polynomial `H` only.

## 4. The repaired theorems

**Theorem A0 (core consumer).** Setting of section 1. Let `T` be finite
and, for `j in T`, `(y_j,B_j,tau_j)` a point of `D`, a C/31-admissible
ball and a connector `b_0 -> b_j' in B_j\D`; `K_j = tau_j K_j^loc
tau_j^-1`, `A_j` the C/31 set of Lemma 3 for `(B_j,tau_j)`, `H =
<K_j: j in T>`. Suppose
  (Cert) `rho(H)` is transitive on `Omega` (e.g. `H=G`), and
  (H10)  `|A_*| = mu - sum_(j in T)|Omega\A_j| + Ovl(T) >= 1`.
Then `mu=1`.
Proof. By Lemma 3, `A_* subset Fix(rho(H))`; by (H10) `rho(H)` fixes a
sheet; a transitive permutation group of degree `mu>1` fixes no point;
hence `mu=1`. The displayed count is Lemma 1. QED.
Certified sources of (H10): (F) forest frame, Lemma 2(F): `|A_*| >= 1 +
sum_(S\T) Delta_z`; (1pt) `|T|=1`, `y_1` unibranch (`b_(i,y_1)=1` for
its component, 0 otherwise): `|A_1| = n_(y_1) = mu - e_i - Delta_(y_1) =
1 + sum_i' e_i' + sum_(S\{y_1}) Delta >= 1` by (B) (this is C/267's
one-point count); (W) C/287 (3) under its inequality; (Cy) two-point
cycle with `eps_1 <= r`. Each carries its own reviewed frame hypotheses;
none is implied by the others (controls M7, L2Cy).

**Acquisition datum.** Hypotheses:
* H1 (proper monic frame): affine coordinates `(x,v)` on the target,
  obtained by a recorded affine change with its inverse, in which the
  reduced equation `H` of `D` is monic in `v`; a regular value `x_*`
  (`Disc_v H(x_*) != 0`); `L = {x=x_*}`, `Pi = L cap D`, `|Pi| = n =
  deg_v H`.
* H2--H5: as in Lemma 5 for `(L,Pi)`, with `b_0 in U_1\Pi` the basepoint
  of `G`. Put `F_j := iota(F_j^L) <= G`, `iota: pi_1(L\Pi,b_0) -> G`.
* H6 (charged data): a subset `T subset {1..m}` and for `j in T` the data
  `(y_j,B_j,tau_j)`, `K_j`, `A_j` of Theorem A0, plus a STEM connector
  `s_j: b_0 -> b_j'` (any path in `V`). `H'_j := <K_i: i in T, i<=j>`,
  `H'_0 = 1`, `h_j := tau_j s_j^-1 in G`.
* H7 (core coverage, `j in T`): `F_j <= s_j K_j^loc s_j^-1 = h_j^-1 K_j
  h_j`.
* H8 (no stalling, `j in T`): `h_j in N_G(K_j) . H'_(j-1)`. For the first
  charged index `j_1`, `H'_(j_1-1)=1`, so H8 reads `h_(j_1) in N_G(K_(j_1))`;
  when no frame is imposed on `tau_(j_1)` one may take `tau_(j_1) := s_(j_1)`.
* H9 (free steps, `j notin T`): `F_j <= H'_(j-1)`, by an explicit
  certificate (e.g. `F_j = <alpha,beta>` with `alpha in <F_1..F_(j-1)>`
  and `alpha = beta` in `G` by a vanishing-arc relation, C/293 s2).

**Theorem A (disk-chain acquisition).** Under H1--H9, `<K_j: j in T> = G`.
With H10, Theorem A0 gives `mu=1`.
Proof. Claim `<F_1,...,F_j> <= H'_j` for all `j`. Charged `j`: by H7 and
Lemma 4 with H8, `F_j <= h_j^-1 K_j h_j <= <H'_(j-1), h_j^-1 K_j h_j> =
<H'_(j-1), K_j> = H'_j`; free `j`: H9. So `<F_1..F_m> <= H'_m = <K_j:
j in T>`. Lemma 5 (H2--H5) gives `pi_1(L\Pi,b_0) = <F_1^L..F_m^L>`, so
`iota(pi_1(L\Pi,b_0)) = <F_1..F_m>`; Lemma 6A (H1) gives `iota` onto.
Hence `G = <F_1..F_m> <= <K_j: j in T> <= G`. QED.
Basepoint remark. If the packet's common basepoint `b_*` is not in
`U_1\Pi` (e.g. on a tube), fix a path `c` in `V` from `b_*` to some `b_0
in U_1\Pi` and replace every connector `tau_j` by `c^-1 tau_j` and `s_j`
by `c^-1 s_j`; `h_j`, the subgroups `K_j`, `H'_j` and the sets `A_j` are
all conjugated/transported by `c` simultaneously, so H7--H10 and the
conclusions are unchanged.

**Proposition (geometric certificates).** Let `E'` denote a Lemma 6 bundle
over `W' ni x_*` with `x_*` regular for it.
(CC-slice) If `U_j subset B_j` (e.g. `U_j = B_j cap L`), `b_j in U_j`,
and `s_j := sigma_j` (so `b_j' = b_j`), then H7 holds: `U_j\Pi subset
B_j\D` gives `im pi_1(U_j\Pi,b_j) <= K_j^loc` and conjugation by
`sigma_j` gives `F_j <= s_j K_j^loc s_j^-1`.
(CC-transport) If there is a continuous family of open disks `Delta_t
subset L_(x(t))`, `t in [0,1]`, along a path `x(t)` from `x_*` to `x_1`,
with `#(D cap Delta_t)` constant, `D cap boundary(Delta_t) = empty`,
`Delta_0 = U_j`, `Delta_1 subset B_j`, and `s_j := sigma_j . p` with `p`
a path in `union_t {x(t)} x Delta_t \ D` from `b_j` to `b_j' in Delta_1
\D`, then H7 holds: the family minus `D` is a trivial punctured-disk
bundle over `[0,1]` (Lemma 6 (iii) over a contractible base), so
`im pi_1(U_j\Pi,b_j) = p . im pi_1(Delta_1\D,b_j') . p^-1 <= p K_j^loc
p^-1`.
(CC-bundle) If `E'` has `Delta_(x_*) = U_j`, there is a regular `x_1 in
W'` and an open disk `U' subset Delta_(x_1) cap B_j` with `D cap
Delta_(x_1) subset U'`, and `s_j := sigma_j . p` with `p` a path in
`E'\D` from `b_j` to `b_j' in U'\D`, then H7 holds: `im pi_1(U_j\Pi,b_j)
= im pi_1(E'\D,b_j)` (Lemma 6 at `x_*`) `= p . im pi_1(Delta_(x_1)\D,
b_j') . p^-1` (Lemma 6 at `x_1`) `= p . im pi_1(U'\D,b_j') . p^-1`
(Lemma 5') `<= p K_j^loc p^-1` (`U'\D subset B_j\D`).
(AC') If `E'` has `Delta_(x_*) subset U_(<j)`, `b_0 in Delta_(x_*)`, and
BOTH `tau_j` and `s_j` are paths in `E'\D` from `b_0` to `b_j'`, then H8
holds: `h_j = tau_j s_j^-1 in im pi_1(E'\D,b_0) = im pi_1(Delta_(x_*)
\Pi,b_0)` (Lemma 6) `<= im pi_1(U_(<j)\Pi,b_0) = <F_1..F_(j-1)>` (Lemma 5
induction claim) `<= H'_(j-1)` (Theorem A's induction, valid for the
earlier steps). The stem condition is load-bearing (control M5).
(OC') If (CC-bundle) holds for `E'` and `tau_j = sigma_j . tau_j'` with
`tau_j'` a path in `E'\D` from `b_j` to `b_j'`, then H8 holds with `h_j
in K_j`: `h_j = sigma_j (tau_j' p^-1) sigma_j^-1 in sigma_j . im
pi_1(E'\D,b_j) . sigma_j^-1 = F_j <= h_j^-1 K_j h_j` (Lemma 6 and H7), and
`h in h^-1 K h` means `h = h^-1 k h`, i.e. `k = h`, so `h_j in K_j <=
N_G(K_j)`.
Proof: displayed. QED. Each certificate is a checkable geometric datum;
none is implied by combinatorial labels (control M10).

**Definition (stalling, complete).** Step `j` stalls at FIBRE level if any
of H2--H5 fails for the disks up to `j` (empty/disconnected overlap,
puncture on a boundary, uncovered puncture, stem leaving the acquired
punctured disk, basepoint outside the overlap); at FRAME level if H8
fails; at COVERAGE level if H7 fails; at CREDIT level if H10 is not
certified in the frame of the `tau_j` (a repeated component outside the
forest frame credits only `e_i - eps`). The four levels are independent:
M3/M2 (fibre), M1/W7/M5/M11 (frame), M4 (coverage), M7/L2Cy (credit).

## 5. Instance table (rebuilt; only hypothesis-verified instances)

Verification is against the FROZEN packets named in README.md; "review"
means the independent PASS review of that packet. The numeric replays in
`acq_repair_geometry.py` check the displayed fibre data at sample values
only and are evidence, not proof.

### (a) A4 real ray, `P=s^4-s^6`, `Q_d`, real `d>=45/64` -- INSTANCE of Theorem A + A0

Source: `review-a4-real-ray-2438a849/review.md` (PASS). Hypothesis check:
* H1: `x=P(s)` is a finite projection of the normalization, so the image
  equation is monic in `y` up to a constant; `x_*` regular and close to
  `c=4/27` (review, "Hub disk bundle"); `Pi = {+-A,+-iB,+-C}`, `0<A<C`,
  `B>0` (review; replay at `xi=0.05,0.02`).
* H2: `U_1` = hub rounded rectangle at `x_*` (half-width `(A+C)/2`,
  strict boundary margin); `U_2,U_3` = round cap slices centred at `+-q0`
  with radius just above `|y_u-q0|`, so `y_u,y_v` are interior and no
  puncture is on a boundary (review, "Literal A4 cap overlap"; replay).
* H3: `+-A,+-iB in U_1`, `+-C = y_v(+-) in U_2,U_3` (replay).
* H4: `U_2 cap U_1` = one circular cap containing `y_u` only; `U_3 cap
  U_2 = empty` (disjoint balls meeting opposite vertical sides), `U_3 cap
  U_1` = the opposite cap: both overlaps nonempty and connected (review;
  replay of the cap containment).
* H5: the review's basepoint `b_*` lies on the tube inside `E-C`; by the
  basepoint remark move it along a path in `E-C` to `b_0 in U_1\Pi`; the
  stems `sigma_+-` run in the hub rectangle to the cap points `v_+-` in
  the overlaps minus `Pi` (review, "One actual tube").
* H6: `T={centre, y_+, y_-}`; `B_0` a Milnor ball of the smooth central
  germ; `B_+-` Euclidean 4-balls centred at `(c,+-q0)` of radius `O(xi^2)`,
  C/31-admissible for `x_*` close enough to `c`; connectors `tau_0,
  tau_+-` = the actual normal-tube paths, all in ONE tube over the joined
  normalization arcs (review).
* H7: steps 2,3 by (CC-slice): `U_+- = B_+- cap L` (the ball is chosen
  with this slice radius), `s_+- = sigma_+-`. Step 1 by (CC-bundle): `E'`
  = the hub bundle `E -> W` (`W` a relatively compact simply connected
  neighbourhood of `[0,x_*]`, rounded rectangles extended by a small
  isotopy, curve-free collar; (B1)--(B4) as stated in the review), `Delta_
  (x_*) = U_1`; `x_1 in (0,x_*]` regular with the four hub punctures in
  `B_0`; `U' := Delta_(x_1) cap (B_0 cap L_(x_1))`, the intersection of a
  convex rounded rectangle with a round disk, hence a convex open disk
  containing `D cap Delta_(x_1)`; `p` a path in `E-C`. (This is the
  review's "H = image(pi_1(E-C)) = K0", with the convexity remark making
  the fibre-to-`K0` inclusion explicit.)
* H8: step 1 by (OC'): the central connector `tau_0` runs in the tube
  inside `E-C` to a point `b_1'` near the germ; take `x_1 := x(b_1')` and
  `p` as above, so `h_1 in K_0`. Steps 2,3 by (AC') with `E' = E`: `tau_+-`
  in the tube inside `E-C`, `s_+- = sigma_+-` in `U_1\Pi subset E-C`, same
  endpoints `v_+-`: `h_+- in im pi_1(E-C,b_0) = F_1 <= H'_1` (review:
  "`h_j in H=K0`").
* H9: no free steps.
* H10 by (F): `T` component-simple (endpoints unibranch, centre smooth),
  star incidence graph, one tube: `|A_*| >= 1 + sum_(S\T) Delta >= 1`
  (review invokes C/300 for exactly this).
Conclusion: Theorem A gives `<K_0,K_+,K_-> = G`; Theorem A0 gives `mu=1`,
i.e. the review's exclusion, with no new scope (real ray only).

### (b) C/293 deepest corridor, `(t^4+4t, t^6+6t^3+6t^2)` -- INSTANCE (`|T|=1`)

Source: C/293 (author) + C/294 (PASS). Hypothesis check:
* H1: `x=p(t)` finite, monic reduced image equation of degree 4 in `y`;
  `x_*=0` regular; `Pi = {0, Y_zeta = 6 rho^2 zeta^2 - 8}` (C/293 (5);
  replay).
* H2--H4: `U_1=D_0` thin disk about the real segment `[0,Y_1]`, `U_2=E_1`,
  `U_3=E_2` thin disks about the segments to `Y_zeta,Y_zeta^2`; the three
  segments leave 0 in pairwise distinct directions (replay), so the thin
  disks meet only in a small central disk about the puncture 0, which is
  each overlap `U_j cap U_(<j)` (nonempty, connected); all four punctures
  covered, none on a boundary (C/293 s6).
* H5: `b_0` in the central overlap minus 0, common to all three disks;
  `b_j = b_0`, `sigma_j` constant (C/293 s6).
* H6: `T={1}`, `y_1` = the cusp (`x=-3`), `B_1` a C/31-admissible ball;
  `tau_1 := s_1`.
* H7 by (CC-transport): `Delta_u` = thin disk about the chord between the
  two real punctures for `u in [-3+eta, 0]`; the real pair stays distinct
  and the chord avoids the two nonreal punctures (C/293 s5, `B(x)` has
  no root in `[-3,0]`; replay at 29 samples), `Delta_0 = D_0`,
  `Delta_(-3+eta) subset B_1` for small `eta`.
* H8: first charged index with `tau_1=s_1`: `h_1=1`.
* H9: steps 2,3 FREE: `F_j = <alpha,beta>` based at `b_0`, `alpha` the
  meridian of 0 (in `F_1`, literally the same based loop), `beta` the
  meridian of `Y_zeta`, and `alpha=beta` in `G` by the genuine smooth-
  tangency vanishing arcs along `x = zeta u` (C/293 s5, inequality (7);
  C/294 PASS).
* H10 by (1pt): `|A_1| = n_cusp = 1 + sum_(S\{cusp}) Delta >= 1` (B).
Conclusion: `K_1 = G` and `mu=1`: C/293 s6 / C/267, no new scope (one
affine-equivalence class).

### (c) C/300 forest basing -- NOT an instance of Theorem A (count only)

H10 (F) is certified by C/300 for any forest-framed component-simple `T`;
H2--H9 are not supplied by C/300 ("The theorem does not produce joint
generation"). It is the count input of Theorem A0; (Cert) is the open
producer (P3).

### (d) two-point cycle (RED-two-point-cycle) -- NOT an instance (count only)

Exact `|A_(y_1) cap A'_(y_2)| = 1 + r - eps_1` (Lemma 2(Cy)); no (Cert),
no chain; `eps_1` unbounded (empty common sets occur, replay L2Cy).

### (e) C/297 root-of-unity (3,5) pair -- INSTANCE of Theorem A0 ONLY

(Cert): `G = <x_4,x_6>` by the certified based ZvK words (C/297 PASS),
`x_6`, `x_4` based meridians at one smooth point of each component with
fibre-access connectors; `K_1=<x_6>`, `K_2=<x_4>`; `A_1 = R_A`, `A_2 = R_B`
(Lemma 3 at smooth points); H10 by (W) with `c_i=1`: `|R_A cap R_B| >=
mu - e_A - e_B = d_A + d_B - mu = 1` (C/273 ledger). Theorem A0 gives
`mu=1` = C/297's composition. NOT an instance of Theorem A: no disk chain,
no H2--H9 supplied, and none is needed for a direct certificate.

### (f) C/307 rotational multicore -- NOT an instance here

The source and review files exist at HEAD `f08caaf8` only as untracked
working-tree files (git status `??`); they are not in this task's frozen
list and were not verified. Reopen only from committed source + review.

### (g) R1-nofold 5.2 chain realization -- NOT an instance

The telescoping conjugacy is conditional on CLEAN-CHAIN existence; H2--H5
are unverified for any heavy-R1 member; the dirty basis (M3) shows the
fibre interface can fail.

## 6. SCOPE / CONSUMER / MUTATION CONTROLS / RESIDUAL / NON-CLAIMS

SCOPE. Theorem A0 and Theorem A close no new example, family or subclass:
their only verified instances are (a) and (b) (Theorem A + A0) and (e)
(A0), each reproducing an already reviewed exclusion at its scope. The
gain is the exact interface: one count (Lemma 1--3, in C/31's exact
frame), one proved transfer from stem-based to tube-based generation
(Lemma 4, Proposition), one complete fibre interface (H2--H5, Lemma 5),
one honest corridor-bundle lemma (Lemma 6, relatively compact base) and
the C/267 affine surjection (Lemma 6A) with proofs.

CONSUMER. Theorem A0 composes into C/284--285 (tube frame, (U)/(N)),
C/300 (F), C/287 (3) (W), C/267 ((1pt)), C/273--274 ((W) with `c_i=1`).
Theorem A supplies (Cert) from H1--H9; every future producer packet for
H_A/H_B/H_C must supply exactly H1--H10 (or a direct (Cert)).

MUTATION CONTROLS (section 2; each breaks one load-bearing hypothesis):
H4 (M2), H2--H5 jointly (M3), H7 (M4), H8 (M1, W7, M5, M11), (Cert) vs
normal generation (M8), H10 frame (M7, L2Cy), Lemma 2(F) disjointness
(L2Fm), Lemma 6 (B1) (M9), bundle vs labels (M10), dropped multibranch
equality (L3).

RESIDUAL (the exact existence problems, per head, in the language
H1--H10). H_A (heavy coprime irreducible R1, tube frame): for every
intended `C` with `N` nodes and bad unibranch points `y_1..y_k`, produce
H1 (a proper projection and regular fibre), H2--H5 (transported local
disks with FREE node/tangency steps and connected consecutive overlaps),
H6 (one tube, C/284 connectors), H7 by (CC-slice)/(CC-transport)/(CC-
bundle) and H8 by (AC')/(OC') for every bad point after the first; H10 is
then C/284 (4.1) via (U)/(N). Equivalently one CLEAN geometric basis per
member; fold members and dirty bases are fibre-level stalling (M3).
H_B (special infinity, `N=m'r` cores): for every deepest/special member
produce a Lemma 6 bundle (B1)--(B4) from a hub or from each core's own
disk to a common regular fibre, with H7/H8 by (CC-bundle)/(AC')/(OC');
the real-ray and corridor members are (a),(b). Off-ray complex
parameters have no Lemma 6 bundle yet; label continuation (M10) is not
one. H_C (intersecting nongraph unions): produce component-simple
forest-framed `T` (H10 (F)) AND a chain with H7/H8, i.e. (P3) of the
union-budget review made explicit; cycles enter only through Lemma 2(Cy)
with an uncontrolled `eps` (no bound `eps<=r` is proved).

NON-CLAIMS. Not proved: existence of H1--H10 data for any member of
H_A/H_B/H_C beyond (a),(b); that H8 follows from labels, profiles, shared
based meridians, tube compatibility or normal generation; `eps=0` or any
bound on `eps` for cycles; the multibranch equality `Fix(rho(K)) cap R =
A` at any point other than (U)/(N); a `W=A^1` version of Lemma 6; any
parameter continuation of acquisition data across a wall; any statement
for non-`A1` normalizations or incomplete divisors; C/307 as an instance;
JC2.
