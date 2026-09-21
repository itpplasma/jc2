# Acquisition / no-stalling theorem for based local cores

21 September 2026. AUTHOR-PROOF (Fable/Claude worker); independent review
required before any promotion. Scratch only. Companion: 01-target-and-
bridge.md, acq_finite_models.py, acq_free_group.g, receipt.txt, README.md.

## 1. Setting and frames (all reviewed inputs, none new)

`F:A2->A2` Keller, `mu=[L:K]`, `D=union_i C_i` its COMPLETE reduced
nonproper divisor, every `C_i` with normalization `A1`. C/201--202 give the
finite normalization `pi:Y->A2`, `X=Y\M`, the connected degree-`mu` cover
of `V=A2\D`, and the actual sheet carrier `Omega`; `rho:G=pi_1(V,b_0)->
Sym(Omega)` is transitive. C/31 gives, for a point `y in D`, a small ball
`B_y` and a connector `tau`, the local image `K_y=tau.im pi_1(B_y\D).tau^-1`
and the actual source set `A_y subset Omega` over `y`, transported by the
SAME `tau`, with `|A_y|=n_y=#F^-1(y)` and `K_y` fixing `A_y` pointwise
(C/284 (3.1); C/287 §4; C/300 §4). Put `d_i` the generic retained degree
of `C_i`, `e_i=mu-d_i>=1`, `Delta_y=mu-sum_i b_(i,y)e_i-n_y>=0`, and the
reviewed ledger (C/288 §1)

    sum_i e_i + sum_(y in S) Delta_y = mu-1.                        (B)

Frames used below (exactly as reviewed):

* TUBE frame (C/284--285): irreducible `C`, all connectors `tau_j` paths
  in one normal circle bundle `P` over `C^o`; retained set `R`, `|R|=d`,
  `E=Omega\R`, and `A_j = R intersect Fix(rho(K_j))` for unibranch `y_j`.
* FOREST frame (C/300 §3): component-simple charged points `T`, forest
  incidence graph, connectors `eta_i,gamma_iy,lambda_iy,tau_y`; every
  occurrence of `C_i` pulls back one block `E_i`, `|E_i|=e_i`, and

      Omega\A_y = (disjoint union_(i in I_y) E_i) disjoint_union V_y,
      |V_y| = Delta_y.                                             (1)

* WEIGHTED frame (C/287 §4): arbitrary connectors, one per charged point,
  `sum_(y in T)|Omega\A_y| = sum_i c_i e_i + sum_(y in T) Delta_y`.   (2)

The affine fibre surjection used by C/267, C/293 §2, C/307 §5 and the A4
review: for a proper projection (monic equation in `y`) and a regular
fibre `L`, `pi_1(L\D,b)->G` is onto. It is the case `W=A^1` of Lemma 5.

## 2. Falsification phase: what the theorem must NOT say

Candidate strengthenings, the control that kills each, and the theorem
hypothesis that the control violates. Finite replays: receipt.txt.

| # | tempting formulation | exact control | hypothesis violated |
|---|---|---|---|
| W1 | "K_j shares a based meridian with H_(j-1) => no generation loss" | C/295 `S_5` root cover: all six tube cores contain `(12)`, joint image `S_{1234}`; R1-nofold §4 star: same `g_{j0}`, `H` of infinite index in `F_3` (GAP: rank 3, index infinity, `S_3`-image of order 2); R1-clean-chain dirty basis | NS-fibre (connected overlap) is not implied by a shared based element; NS-frame is not implied either |
| W2 | "tube-compatible connectors always generate" ((ALL)) | C/295--296 | the theorem never concludes generation from tube compatibility; (B)-certificate is a hypothesis |
| W3 | "generate with arbitrary connectors, then re-whisker into the tube" | C/285 §5 `S_3`: `<(12)>,<(23)>` generate, `h=(13)` gives `<(12)>`; `(13) notin N(L_2).L_1` (4 elements) | NS-frame `h_j in N_G(K_j)H_(j-1)` fails; the credit identity then reads `3-2-2+1=0` (unaligned) vs `3-2-2+2=1` (aligned) |
| W4 | "normal generation / abelianization / commutator closure suffices" | C/302 (`G_n`, `H_n=Stab(n)` intransitive, normally generating); C/306 stable-letter model | (B) requires subgroup generation `H_m=G`; `rho(H_m)` transitive is what is used |
| W5 | "labels/profile identify the continued based subgroup" | braid-growth review FAIL bridge; `F_3` model: `F_U=<g_0,g_1>` vs `w^-1F_Uw`, `w=g_1g_2`, unequal | (AC)/(OC) require an actual collared disk bundle (Lemma 5), never a label continuation |
| W6 | "a repeated component always credits `e_i`" | RED-two-point-cycle: `|A_1 cap A_2'| = 1+r-eps_1`, `eps_1>0` data exist | the credit is the exact `|E_i cap E_i'| = e_i-eps`; only the forest frame forces `eps=0` |
| W7 | "a whisker through a not-yet-acquired puncture is harmless" | `F_3`: `H=<g_0,g_1>`, `K=<g_2>`, `h=g_2g_0g_2^-1`: `<H,h^-1Kh>` has infinite index while `<H,K>=F_3` | NS-frame fails (`h notin N(K)H`) and generation is lost |

No formulation below applies to any of these controls: in each case a
named hypothesis fails. The theorem is therefore stated with (B) as an
explicit certificate and with the exact credit identity rather than a
generic bound.

## 3. Lemmas

**Lemma 1 (exact overlap identity).** For a finite set `Omega` and subsets
`A_1,...,A_m`, with `k(omega)=#{j: omega notin A_j}`,

    |intersection_j A_j| = |Omega| - sum_j |Omega\A_j| + Ovl,
    Ovl = sum_omega max(k(omega)-1,0)
        = sum_(j>=2) |(Omega\A_j) intersect union_(i<j)(Omega\A_i)|.

Proof. `|Omega \ intersection A_j| = #{omega: k(omega)>=1} = sum_omega
(k(omega) - max(k(omega)-1,0))`. The sequential form counts, for each
`omega`, the indices `j` with `omega notin A_j` other than the first one,
which is `max(k(omega)-1,0)`. QED. (Exact replay on 300 random systems.)

**Lemma 2 (frame credits).** (F) In the forest frame, (1) gives for every
`omega in E_i` that `k(omega) >= c_i := #{y in T: i in I_y}`, hence
`Ovl >= sum_i (c_i-1)e_i`; with (2) and (B),
`|intersection_T A_y| >= mu - sum_i e_i - sum_T Delta_y = 1 + sum_(S\T)
Delta_z`. This is C/300 (F), now as a corollary of the exact identity.
(Cy) If a component `C_i` is attached a second time at `y'` through a
connector whose comparison with the first attachment is a based loop
`gamma`, then in the first frame the block at `y'` is `E_i'=rho(gamma)E_i`
and the exact credit of that pair is `|E_i cap E_i'| = e_i - eps`,
`eps := |E_i \ E_i'|`. For two components meeting at two ordinary nodes
`y_1,y_2` in the `C_1`-tube frame this gives `|A_(y_1) cap A_(y_2)'| =
mu-(e_1+e_2)-(e_1+e_2)+e_1+(e_2-eps) = 1+r-eps`, the W3 identity
(replayed with `eps>0` data). (Sm) A shared based meridian `m in K_j cap
K_(j')` of `C_i` gives only `Ovl >= |supp rho(m)| <= e_i`: unramified
missing sheets are fixed by `m`, so shared meridians credit LESS than a
shared tube block. Proofs: immediate from Lemma 1 and (1). QED.

**Lemma 3 (NS-frame).** `H,K <= G`, `h in N_G(K).H`. Then
`<H, h^-1Kh> = <H,K>`. If `K = tau K^loc tau^-1` and `s` is another
connector with the same endpoints, then `s K^loc s^-1 = h^-1 K h` with
`h = tau s^-1`. Proof. Write `h=nh'` with `n in N_G(K)`, `h' in H`. Then
`h^-1Kh = h'^-1 n^-1 K n h' = h'^-1Kh' <= <H,K>`, and conversely
`K = h'(h^-1Kh)h'^-1 <= <H,h^-1Kh>`. The second claim is
`s K^loc s^-1 = s tau^-1 (tau K^loc tau^-1) tau s^-1 = h^-1 K h`. QED. (60 random
`S_5` replays; the converse fails, and `h=g_2g_0g_2^-1` in `F_3` shows
generation loss when `h notin N(K)H`.)

**Lemma 4 (NS-fibre; van Kampen chain).** `L` a plane, `Pi subset L`
finite, `U_1,...,U_m` open disks with `Pi cap boundary(U_j)=empty`,
`Pi subset U_1 u...u U_m`, and for `j>=2` the set `U_j cap U_(<j)`
nonempty and connected, where `U_(<j)=U_1 u...u U_(j-1)`. Let `b_0 in
U_1\Pi`, `b_j in (U_j cap U_(<j))\Pi`, `sigma_j` a path in `U_(<j)\Pi`
from `b_0` to `b_j` (`sigma_1` trivial), and
`F_j := sigma_j . im(pi_1(U_j\Pi,b_j)) . sigma_j^-1 <= pi_1(L\Pi,b_0)`.
Then `pi_1(L\Pi,b_0) = <F_1,...,F_m>`.
Proof. Induction: `U_(<j)` is an open disk. `U_j cap U_(<j)` is connected
by hypothesis and simply connected, because its complement in `S^2` is
the union of the two connected sets `S^2\U_j`, `S^2\U_(<j)`, which share
the point at infinity (a connected open planar set is simply connected iff
its `S^2`-complement is connected). Van Kampen with this connected
intersection makes `U_(<=j)` simply connected, hence an open disk.
Removing finitely many points keeps a connected planar open set
connected, so van Kampen applies to `U_(<j)\Pi`, `U_j\Pi` at `b_j`;
transport along `sigma_j` inside `U_(<j)\Pi` gives
`pi_1(U_(<=j)\Pi,b_0) = <pi_1(U_(<j)\Pi,b_0), F_j>`. Finally `U_(<=m)`
is an open disk containing `Pi`; take a closed disk `Kc subset U_(<=m)`
with `Pi` in its interior. Van Kampen for `U_(<=m)\Pi` and `L\Kc`
(connected intersection `U_(<=m)\Kc`) shows `pi_1(U_(<=m)\Pi) ->
pi_1(L\Pi)` onto, since `pi_1(L\Kc)=Z` is carried by a loop parallel to
`boundary Kc` inside `U_(<=m)\Kc` (Schoenflies). QED. Remark: the hypotheses depend only on the isotopy
classes rel `Pi cup {b_0}` of the disks and stems; SI-deepest-residual
Theorem 3.3 (puncture-free cut-off components) is such an isotopy.

**Lemma 5 (collared disk-bundle Lefschetz).** Let `W subset A^1_x` be a
relatively compact simply connected open set, `E subset A2` a locally
trivial family of closed disks `Delta_x subset A^1_y`, `x in W`, with a
collar `E^c` (a neighbourhood of `boundary Delta_x` for all `x`) disjoint
from `D`, no fibre contained in `D`, and finitely many critical values
of `D cap E -> W`. Then for every regular `x_* in W` and `b` in the
collar, `pi_1(Delta_(x_*)\D, b) -> pi_1(E\D, b)` is onto.
Proof (standard; this is the relative affine Zariski--van Kampen
surjection, the "hub" argument independently reconstructed and PASSED in
the A4 review, and the fibre-surjection lemma of C/267). The critical
values of `D cap E -> W` are among the finitely many critical values of
the proper projection `D -> A^1`. Over `W'=W\{critical values}`, `E\D`
is a locally trivial punctured-disk bundle (Ehresmann for the proper pair
`(E, D cap E)` over `W'`) with the collar section `s`; the homotopy
sequence gives `pi_1(E|_(W')\D) = pi_1(fibre) x| s_*pi_1(W')`. Each
exceptional fibre `Delta_c\D` is a closed real-codimension-two
submanifold of `E\D`, so by general position `pi_1(E|_(W')\D) ->
pi_1(E\D)` is onto. `pi_1(W')` is generated by loops around the `c`'s;
each section loop `s(loop)` lies in the `D`-free collar over a disk of
`W` and is null-homotopic there. Hence `pi_1(E\D)` is generated by the
regular fibre. With `W=A^1` and `Delta_x` a disk of radius exceeding all
roots of the monic equation, this is the affine fibre surjection. QED.

## 4. The acquisition theorem

**Acquisition datum.** Fix a proper projection `x:A2->A1` (monic reduced
equation of `D` in `y`), a regular value `x_*`, `L=L_(x_*)`, `Pi=L cap D`,
and a chain `(U_j,b_j,sigma_j)_(j=1..m)` satisfying Lemma 4. Each step `j`
is one of:

* CHARGED: a point `y_j in D`, ball `B_j`, tube/forest connector `tau_j:
  b_0 -> b_j' in B_j\D` (C/284 or C/300 frame), core `K_j=tau_j K_j^loc
  tau_j^-1`, source set `A_j` (same `tau_j`); a STEM connector `s_j: b_0
  -> b_j'` through the acquired disk (a fibre stem in `U_(<j)\Pi` followed
  by a corridor path); the CORE-COVERAGE certificate (CC_j)
  `F_j <= s_j K_j^loc s_j^-1 = h_j^-1 K_j h_j`, `h_j:=tau_j s_j^-1`; and the
  NO-STALLING certificate (NS_j) `h_j in N_G(K_j).H_(j-1)`, where
  `H_0=1`, `H_j=<K_1,...,K_j>` over charged indices.
* FREE: an explicit relation certificate `F_j <= H_(j-1)` (typically a
  simple smooth tangency: `F_j=<alpha,beta>` with `alpha in F_(<j)` and
  `alpha=beta` in `G` by the vanishing-arc relation, C/293 §2).

Write `T` for the charged indices, `H:=H_m=<K_j: j in T>`.

**Theorem A (acquisition).** For every Keller source as in §1 and every
acquisition datum:

(i) `Fix(rho(H)) = intersection_(j in T) Fix(rho(K_j))`, and in the tube
frame `Fix(rho(H)) cap R = intersection_T A_j` exactly (C/284 (3.1)); in
every frame `Fix(rho(H)) >= A_* := intersection_T A_j` with the EXACT count

    |A_*| = mu - sum_(j in T)|Omega\A_j| + Ovl(T)

of Lemma 1, whose frame-forced lower bounds are Lemma 2 (F), (Cy), (Sm).

(ii) `H = G`. Hence `rho(H)` is transitive; if `|A_*|>=1` then `mu=1`.
In particular `mu=1` whenever the charged weighted cost satisfies

    sum_(j in T)|Omega\A_j| - Ovl(T) <= mu-1,

which holds in the forest frame (Lemma 2 (F)), in C/287's weighted frame
under its inequality (3), and for `|T|=1` by (B) alone (C/267).

Proof. (i) A permutation group fixes a point iff each generator does; the
tube-frame equality is (3.1) of C/284; `K_j` fixes `A_j` pointwise by C/31
in every frame; the count is Lemma 1. (ii) Induction on `j`: claim
`<F_1,...,F_j> <= H_j'`, where `H_j'` is the group generated by the charged
cores with index `<= j`. Charged step: by (CC_j) and Lemma 3 with (NS_j),
`F_j <= h_j^-1K_jh_j <= <H_(j-1)', h_j^-1K_jh_j> = <H_(j-1)',K_j> = H_j'`.
Free step: `F_j <= H_(j-1)' = H_j'` by the certificate. So
`<F_1,...,F_m> <= H`. Lemma 4 gives `pi_1(L\Pi,b_0)=<F_1,...,F_m>` and
Lemma 5 (`W=A^1`) gives `pi_1(L\Pi,b_0) ->> G`, so `H=G`. Transitivity of
`rho(G)` is the connectedness of the actual cover (C/201--202). A transitive
group of degree `mu>1` fixes no point, contradicting `A_* != empty`. QED.

**Definition (stalling).** Step `j` STALLS at
* fibre level if `U_j cap U_(<j)` is empty or disconnected up to isotopy
  rel `Pi u {b_0}` (Lemma 4 fails; R1-nofold §4, dirty bases);
* frame level if (NS_j) fails, i.e. `h_j notin N_G(K_j)H_(j-1)` (Lemma 3
  fails; C/285 §5, C/295, W7 model);
* credit level if `tau_j` leaves the forest frame, so a repeated component
  credits only `e_i-eps` (Lemma 2 (Cy); W3/W4).
"No stalling" means none of the three. Fibre and frame stalling concern
generation (B); credit stalling concerns the count (i). They are
independent: C/295 is frame-stalled with full credit, a dirty basis is
fibre-stalled, a two-point cycle with `eps>0` is credit-stalled.

**Proposition (geometric sufficient conditions for NS_j).** Let `s_j` be a
stem connector as above.
(AC) Acquired corridor: if `tau_j` is homotopic rel endpoints in `V` to a
path in `E_(j-1)\D`, where `E_(j-1)` is a collared disk bundle (Lemma 5)
over a simply connected base containing `x_*` whose fibre at `x_*` is
`U_(<j)`, and `b_j' in E_(j-1)`, then `h_j in im pi_1(E_(j-1)\D,b_0) =
<F_1,...,F_(j-1)> <= H_(j-1)`, so (NS_j) holds.
(OC) Own corridor: if `tau_j` and `s_j` are both homotopic rel endpoints
in `V` to paths in `E_j^own\D`, a collared disk bundle over a simply
connected base containing `x_*` and the critical value `x(y_j)`, with
fibre `U_j` at `x_*` and a fibre inside `B_j` near `x(y_j)`, then
`h_j in im pi_1(E_j^own\D,b_0) = F_j <= h_j^-1K_jh_j`, hence `h_j in K_j
<= N_G(K_j)`, so (NS_j) holds (and (CC_j) holds by Lemma 5 for the fibre
inside `B_j`).
Proof. (AC): Lemma 5 for `E_(j-1)` and Lemma 4 for its fibre. (OC): Lemma
5 twice (fibre `U_j` and fibre inside `B_j`); `x in h^-1Kh` with `x=h`
gives `h in K`. QED.

The theorem separates the EXISTENCE problem (find disks, corridor bundles,
tube paths, a forest frame) from the CONSUMPTION (Theorem A). Existence
is the producer and is not claimed here for any head; see §6.

## 5. The passed constructions are instances

| construction | chain `U_j` | charged `T` / frame | NS mechanism | credit / count | consumer |
|---|---|---|---|---|---|
| (a) A4 real ray, `delta>=45/64` (review-a4-real-ray-2438a849) | `U_1` = hub rectangle at `x_*` (fibre of the collared bundle `E->W`, 4 punctures); `U_2,U_3` = round cap slices at `+-a`, each meeting `U_1` in one cap disk with the inner puncture | `T={centre (smooth, Delta=0), y_+, y_-}`, one component, forest = star, one tube over the joined normalization arcs | step 1: (OC) with `E_1^own=E` gives `F_1=K_0` ("H=K0"); steps 2,3: (AC), `h_j=tau_j sigma_j^-1 in pi_1(E-C)=K_0=H_1` | `c=3`, `Ovl>=2e`; `|A_*| >= 1+sum_(S\T)Delta >= 1` | C/300 (F) + C/284--285 |
| (b) C/293 two smooth-tangency corridors, `(t^4+4t, t^6+6t^3+6t^2)` | `U_1=D_0` transported cusp disk; `U_j=E_(j-1)` thin disks about transported tangency arcs, each meeting `D_(j-1)` in a disk with the old puncture | `T={cusp}`; all other steps FREE (`alpha=beta`) | step 1: (OC) along the corridor; free steps need no `tau` | `|A_*|=n_cusp=mu-e-Delta_cusp = 1+sum_(S\T)Delta >= 1` by (B) | C/267 |
| (c) C/300 forest basing | any chain whose stems run in the acquired disk; (B) is NOT supplied by C/300 | component-simple forest `T`; connectors `eta_i,gamma_iy,lambda_iy,tau_y` | (NS_j) is the open producer (P3) of the union-budget review | exact (1) gives `Ovl >= sum(c_i-1)e_i` and `|A_*| >= 1+sum_(S\T)Delta` | C/287--288, C/300 |
| (d) two-point cycle (RED-two-point-cycle) | same as (c) with `C_2` attached twice | `T={y_1,y_2}` in the `C_1`-tube frame; second `C_2` attachment leaves the forest frame | not addressed there (count only) | `Ovl = e_1 + (e_2-eps_1)`; `|A_*| = 1+r-eps_1` exactly (Lemma 2 (Cy)) | C/287 (3) with cost `eps_1` in place of `e_2` |
| (e) C/307 rotational multicore `(4,14)` | star of `N-1` spoke disks about the central puncture (a smooth point, not charged), pairwise meeting in the common central disk | `T` = the `N-1` spoke endpoints (cusps; a smooth fold endpoint would cost `e` with `Delta=0`), one tube over the spoke arcs | (OC) for every spoke: vertical circles chosen inside the transported disk neighbourhoods | as (a) with `c=N-1` occurrences | C/284--285 |
| (f) C/297 root-unity `(3,5)` pair | not a disk chain: explicit ZvK words express all six fibre meridians in `<x_4,x_6>` | `T` = two smooth points, one per component, `c_i=1` | (B) certified directly; NS trivial (`c_i=1`, no repeated frame) | `|A_*| >= mu - e_A - e_B = 1` | C/273--274 |
| (g) R1-nofold 5.2 chain realization | transported local disks `D_t` along a geometric basis; clean basis = fibre-level generation | bad unibranch points, tube paths = re-rooting loops | 5.2 proves exactly `<K_t(tube)> = u H^ch u^-1`: an (NS_j)-type telescoping with `w_i` in the previous chain factor | C/284 count | C/284--285; open: CLEAN-CHAIN existence |

In (a),(b),(e),(f) every hypothesis of Theorem A is supplied by the passed
packet and the theorem reproduces the packet's conclusion; in (c),(d),(g)
the count (i) is supplied and (B) is the open producer. The overlap credit
of (a) is the C/300 star credit `2e`; that of (d) is the W3 formula.

## 6. SCOPE / CONSUMER / MUTATION CONTROLS / RESIDUAL / NON-CLAIMS

SCOPE. Theorem A closes no new example, family or subclass by itself: it
is a single consumer with explicit hypotheses whose instances are the
already reviewed exclusions. Its gain is (1) one exact count replacing the
per-packet inequalities (Lemma 1--2, including the cycle credit), (2) one
proved transfer from stem-based to tube-based generation (Lemma 3 and the
Proposition), and (3) an exact definition of "no stalling" at three
separable levels, so that every future producer packet must supply
exactly: disks with connected overlaps, stem connectors, (CC_j), (NS_j)
via (AC)/(OC), and a forest (or exactly credited) frame.

CONSUMER. `Theorem A(ii)` composes into C/284--285 (tube frame, `|T|>=1`),
C/300 (forest frame), C/287 (3) (weighted frame, cost `sum_T|Omega\A|-Ovl`),
C/267 (`|T|=1`), C/273--274 (`c_i=1`). Nothing in it replaces those
reviews; it packages their input interface.

MUTATION CONTROLS (each breaks one load-bearing hypothesis; receipt.txt).
(M1) drop (NS_j): C/285 `S_3` (`h=(13)`), `F_3` model W7 (index infinity).
(M2) drop connected overlap: R1-nofold star (`F_3` index infinity,
`S_3`-image of order 2); disjoint arcs restore index 1.
(M3) replace (B) by normal generation: C/302 model (`Stab(n)`).
(M4) replace tube blocks by independently whiskered blocks: 17/300 random
forest data lose the common sheet (C/300 §5 control).
(M5) second attachment of a component outside the forest frame: 231/300
random cycle data have `eps>0`; the count is `1+r-eps`, not `1+r`.
(M6) label continuation instead of a collared bundle: `F_U != w^-1F_Uw`
for a pure braid `w` (braid-growth FAIL bridge).
(M7) shared meridian instead of shared block: credit `|supp rho(m)|`, which
is `< e_i` as soon as a missing sheet is unramified (Lemma 2 (Sm)).

RESIDUAL (the exact geometric existence statements, in the theorem's
language; these are the producers, unchanged in difficulty).
H_A (heavy coprime irreducible R1, C/284 frame): for every intended `C`
with `N` nodes and bad unibranch points `y_1..y_k`, produce a proper
projection, a regular fibre, disks `U_1..U_k` (transported local disks of
the bad points, possibly with FREE tangency/node steps between them) with
connected consecutive overlaps, and tube paths `tau_j` in ONE tube over
`C^o` satisfying (AC) or (OC). Equivalently (R1-nofold 5.2 + R1-clean-
chain): one CLEAN geometric basis per member outside the certified
no-fold types. Fold members and the dirty-basis phenomenon are exactly
fibre-level stalling.
H_B (special infinity, `N=m'r` cores): produce, for every deepest/special
member, a collision-free corridor bundle (Lemma 5 data) from a hub or
from each core's own local disk to a common regular fibre, so that (AC)
or (OC) holds; the real-ray, corridor and rotational members are the
instances (a),(b),(e). Off-ray complex parameters have no corridor bundle
yet; label continuation (W5) is not a substitute.
H_C (intersecting nongraph unions): produce component-simple charged
points with a forest frame (or a cycle frame with certified `eps`) AND a
chain with (NS_j); this is precisely (P1)--(P4) of the union-budget review
with (P3) made explicit as (CC_j)+(NS_j). Cycles enter through Lemma 2
(Cy) with cost `eps`; no bound `eps<=r` is proved here.

NON-CLAIMS. Not proved: that any acquisition datum exists for an
arbitrary member of H_A, H_B or H_C; that (NS_j) follows from any
combinatorial or label datum; that shared based meridians or normal
generation give (B); that `eps=0` for cycles; any bound on `eps`; any
parameter-continuation of acquisition data across a wall (BP21-06 is
untouched; Theorem T of R1-clean-chain is the only proved transport, on
its stratum); any statement for non-`A1` normalizations or for divisors
that are not complete; JC2.
