# Independent review of BP21-01: the missing-degree-one gate

Reviewer: Fable (Claude Opus), fresh hostile reviewer with no prior context,
21 September 2026. Task: PLAN "BP priority 1". This file is the only review
output; the candidate, `checks.json`, PLAN and the proof graph were not
edited. Reviewer checker and receipt:
`check_review_bp21_01_fable.py`, `check_review_bp21_01_fable.receipt.txt`.

## Frozen inputs

HEAD at freeze: `33a8902282dc00f423fcc29098fcdb0e02bf5510`. During the
review the shared checkout advanced to
`39cd574886290c5233e85cfba3653ea4cbc2ea49` (one PLAN allocation commit,
24 added lines). A path-limited `git diff --stat 33a89022 HEAD` over every
file listed below is empty except `PLAN.md`; all mathematical inputs are
byte-identical at both revisions. Git blob ids (`git hash-object`):

```text
candidate meridian-support-and-defect.md   b6e9c78259a917120b95c80307554899db695649
  sha256 564c6214273780bdb8cc2ac20281fb38c56fc8a4e09ebc66455d9bb42b0d2883
candidate check_support.py                 aa3614f341da0f0528a38f4ce0b979920b6dae2c
  sha256 6270a1b1e9bda86d1ae2b374f3f1e20688914696f296891409c266357a2bb6c1
candidate checks.json                      2883ef78ec7e2b1371de96deaba33205315ac1b1
C/31  local retention / source Euler       63a86c532c783ea0722164d5e3111b27cf0403f5
C/126 luna review branch separation (L)    ee7313cd1d7a4da094d91d0278128519ec0edad7
C/201 actual Keller source interface       6b172e8fac3217a752b022708681d8a88e5a352f
C/202 luna review of C/201                 e6c763738a67c59bb47d75887cf32fa24b9e2dea
C/267 luna review one-fibre R2 (sect. 1)   721a66a19e4136996b14c0d12f7315cc60c3e074
C/284 heavy-R1 tube frame repair           5b6ef6cfd829196cf6b0be27109cab67eb2967c1
C/285 luna review of C/284                 3a7fc90f2db6bde6ed054361d7d7de2bfe991e02
C/287 intersecting-union source budget     0cdd83ccdd375743d361b5ec4d14ff4182b9513d
C/288 luna review of C/287                 db6f86eafde5aef79f1e3ad05f3a415339578f3e
C/299 luna review immersed extension       24c463620b20a35b297c4cc26b86df91350c8a13
unblock 02-luna-review-abelian-complement  6b1b64618ebacb83cd597119a70a49196b320cd9
INFINITY-CORE rational-exceptions proof.md e8537b8222bad2ee59caff8de0e7b38c8b7433be
INFINITY-CORE review-rational-exceptions-a6faf3ea/review.md
                                           887dab03a416ff0da97e8e27766c448a895b0997
  its checker check_rational_review.py     bf93f790f2fb241e8c337d4264c593c6a9ab9eda
reviewer checker check_review_bp21_01_fable.py
                                           11033222da8885267675627309b43f903df38cd8
```

Also read: `docs/target.md`, `docs/agent/research-workflow.md` section 6,
`PLAN.md` lines 1-48, `docs/proof-graph.yaml` nodes
`C_20260921_SIX_SHEET_RATIONAL_EXCEPTIONS` (INDEPENDENT-PASS-WITH-SCOPE),
`C_20260921_ARBITRARY_SINGULARITY_CORE_BUDGET`,
`C_20260921_MISSING_BRANCH_SEPARATION`, `C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE`,
`C_20260921_IMMERSED_SOURCE_EXTENSION`, `C_20260920_LOCAL_RETENTION_EULER`
(all INDEPENDENT-PASS-WITH-SCOPE). No web fetch was performed; the two
literature citations in the candidate's section 2 were not verified and are
not load-bearing in this review (section 5 gives a self-contained proof).

## VERDICT

**PASS-WITH-SCOPE.**

Theorem 3.2 (complete irreducible nonproper divisor of an actual Keller map
with `mu>1` forces `e=mu-d>=2`, and a reducible complete divisor cannot have
`e_i<=1` for every component) is correct with exactly its stated hypotheses,
with the meaning of `e` fixed in section 1 below, and I reproved it a second
way (purity of the branch locus, section 7) without normal generation.
Corollary 3.3 (the `delta=31/1728` member cannot be the complete irreducible
nonproper divisor of an actual Keller map of degree `mu>1`) is a valid
composition, PASS at exactly the dependency scope of the Track B review
`review-rational-exceptions-a6faf3ea` (C/126 (L), C/299 local cyclic lemma,
C/287--288 ledger, C/31, C/201--202), and at no wider scope: it does not
touch the complex exceptional pair, reducible divisors containing this curve,
or special-infinity coverage.

Evidence class proposed for the coordinator: Theorem 3.2 `INDEPENDENT-PASS`
(classical rederivation, no new geometry); Corollary 3.3
`INDEPENDENT-PASS-WITH-SCOPE` inheriting the Track B dependency set.
Sections 4--7 of the candidate (Lemma 4.1, the (A)--(D) adapter, Lemma 6.1,
the overlap identity) are OUT OF SCOPE of this review and receive no status.

## 1. Exact meaning of `e` (checked against C/31, C/287 section 2, C/267 section 1, the 31/1728 packet)

Setup (C/201--202, both reviewed): `F:X=A2 -> A2` Keller of generic field
degree `mu`; `pi:Y -> A2` the finite normalization of `A2` in `C(x,y)`;
`X=Y\M` with `M` a union of prime divisors (no isolated omissions);
`D=pi(M)` the complete reduced nonproper set; over `V=A2\D`,
`pi^{-1}(V)=F^{-1}(V) -> V` is a connected finite etale cover of degree `mu`.

For a component `C_i` of `D`, the prime divisors of `Y` lying over `C_i`
split into retained primes (not contained in `M`, hence generically in `X`)
and missing primes (contained in `M`). Choose `p` in `C_i` outside the
finite set consisting of: `Sing(D)`, other components, images of `Sing(Y)`,
images of pairwise intersections of primes over `C_i`, and branch points of
the finite maps `P -> C_i` for each prime `P` over `C_i`. Then each
`y` in `pi^{-1}(p)` lies on exactly one prime `P_y`, `(Y,y)` is a smooth germ,
and in local coordinates `(u,v)=(g, pi^*t)` (`g` a reduced equation of
`P_y`, `t` a coordinate on `C_i` at `p`) the map is `(u,v) -> (u^{e_y},v)`
with `e_y=e_{P_y}` the ramification index (the unit in
`pi^*f_i=unit.g^{e}` is absorbed by an `e`-th root). The `mu` sheets over a
nearby point of a transverse disc `Delta` distribute as `e_y` sheets per
germ, so `sum_y e_y=mu`.

Retained `y` (in `X`): `F` is etale at `y`, so the germ is an isomorphism and
`e_y=1`. Hence

```text
d_i := #F^{-1}(p) = #{retained y} = sum_{retained primes P} f_P,
e_i := mu-d_i = sum_{missing y} e_y = sum_{missing primes Q} e_Q f_Q.
```

This is C/31's `d_i` ("finite covering of degree `d_i`" over `D_reg`),
C/287's "generic retained degree", and the definition on lines 33--34 and
219 of the 31/1728 packet. All three name the same quantity; the candidate's
description "total missing SHEET degree, not the number of missing primes,
not a single ramification index, not `N`" is exact. `e_i>=1` because each
`C_i` is the image of some missing prime (C/267 section 1, C/287 section 2);
this needs `D` COMPLETE. `e_i` is independent of the transport path.

## 2. Retained-fixed-sheet inclusion (1), same base point and lift

Let `gamma_i` be the positive meridian at `p`, i.e. the boundary of the
transverse disc `Delta`, based at `b'` in `Delta^*` and joined to the global
base point `b` by a path `alpha`. The monodromy of the etale cover restricted
over `Delta^*` is computed germ by germ from section 1: on the `e_y` sheets
of the germ at `y` it is an `e_y`-cycle. So, on the fibre over `b'`,

```text
rho(gamma_i) = product over y in pi^{-1}(p) of an e_y-cycle,
Fix  contains every retained sheet (e_y=1 there),
supp(rho(gamma_i)) = sum over missing y with e_y>=2 of e_y  <=  e_i.
```

This is the candidate's (1): `R_i subset Fix(rho(gamma_i))`, `s_i<=e_i`.
The only source input is etaleness of `F` at retained points (the "Keller
inverse charts"); this is exactly the fact used in the reviewed
abelian-complement review (`02-luna-review-abelian-complement.md`: "a small
meridian through a retained affine point lifts to a closed local meridian
because `F` is etale") and in C/126 ("If `y` is in `X`, `pi|X` is etale, so
its orbit is a singleton"). Transport to `b` along `alpha` conjugates
`rho(gamma_i)` and moves `R_i` by the same bijection, so the inclusion,
`s_i`, and the property "is the identity" are all transport-independent.
Different generic `p` give conjugate meridians (section 5), so the choice of
`p` is immaterial as well. Nothing here uses C/126's orbitwise assertion (L);
see section 8.

## 3. `e=1` forces `rho(gamma)=1`; the unramified missing one-cycle pitfall

If `e_i=1`, section 1 gives exactly one missing point `y_0` over `p` with
`e_{y_0}=1` (its prime `Q` has `e_Q=f_Q=1`). Then every cycle in section 2
is a 1-cycle and `rho(gamma_i)=1` outright. Equivalently, `s_i<=1` and Lemma
3.1 (a permutation with support of size at most one is the identity). Both
routes are valid and the checker verifies them on every ramification
profile with `mu<=7` (`e_equals_1_forces_identity`: 28 profiles).

The pitfall named in PLAN does not bite: the single missing sheet is fixed
by the meridian but is NOT retained (`d=mu-1`, while `#Fix=mu`). The
argument uses only `R subset Fix` and never the converse `Fix subset R`,
which is false in general (checker control
`fixed_not_subset_retained_control`: 219 profiles with `e>=2` and all
missing points unramified, where the meridian is the identity although
`d<mu`). The candidate states explicitly that the converse is not used.

Sharper form, implied by the same local computation (reviewer remark, not a
promotion): `rho(gamma_i)=1` iff every missing prime over `C_i` is
unramified (`e_Q=1`), iff `pi` is etale over the generic point of `C_i`
(checker `identity_iff_all_missing_unramified`, 979 profiles). So the gate
actually yields, for an irreducible complete divisor with `mu>1`, a missing
prime with `e_Q>=2`; `e>=2` is the weaker numerical consequence.

## 4. Why the divisor must be COMPLETE and irreducible

The covering action exists only for `V=A2\D` with `D` the complete
nonproper set: `F` is proper over `V` and over no larger open set, and for a
proper subcurve `C` of `D` the restriction of `F` over `A2\C` is not a
covering, so `pi_1(A2\C)` acts on nothing. The group that acts is
`pi_1(A2\D)`, whose normal generators are the meridians of ALL components
(section 5). Killing the meridian of one component with `e_i=1` leaves the
other components' meridians and does not kill the action: checker mutation
(A)/(C), generators `{id,(0 1)}` on two sheets remain transitive.
Irreducibility of `D` makes the single meridian class the whole normal
generating set, so `rho(gamma)=1` kills `rho`. The reducible clause of
Theorem 3.2 ("not `e_i<=1` for EVERY `i`") is the case where every
generator is killed (mutation (B)); it is the only reducible statement
made, and it is correct. No claim that each component has `e_i>=2` in the
reducible case is made or valid.

## 5. Classical normal generation, exact statement and hypotheses

Fact. Let `Z` be a connected complex manifold and `D` a closed analytic
subset of pure complex codimension one with irreducible components `D_j`.
Then `pi_1(Z\D,b) -> pi_1(Z,b)` is surjective and its kernel is the normal
subgroup generated by the meridians of the `D_j` (a meridian of `D_j`:
`alpha.partial(Delta).alpha^{-1}` for a small disc `Delta` transverse to
`D_j` at a smooth point of `D_j` not on any other `D_k`, oriented by the
complex structure). All positive meridians of one `D_j` are conjugate in
`pi_1(Z\D)`: the smooth locus `D_j^reg` minus the other components is a
connected Riemann surface (irreducible curve minus a finite set), its unit
normal circle bundle is connected, and transporting `partial(Delta)` along a
path in that circle bundle carries a positive meridian to a positive
meridian (the normal bundle is a complex line bundle, so the positive
orientation is canonical).

Proof of the kernel statement (the candidate's argument, checked): a loop
`l` in `Z\D` that is null-homotopic in `Z` extends to `H:D^2 -> Z`; make `H`
smooth, disjoint from `Sing(D)` (real codimension >= 4 > 2) and transverse
to `D^reg` (real codimension 2), so `H^{-1}(D)` is a finite set of interior
points; removing small discs around them and joining them to the boundary
by disjoint arcs writes `l` as a product of conjugates of the boundary
circles, each a positive or negative meridian of some `D_j`. Surjectivity
is the general-position statement that a loop or homotopy in `Z` can be
pushed off a real-codimension-2 set. Reference form: Dimca, Singularities
and Topology of Hypersurfaces, chapter 4, section 1 (I did not fetch the
two 2026/2006 citations of the candidate; they are not needed).

Application: `Z=C^2` (contractible), `D` a reduced affine curve. Hence
`pi_1(C^2\D)` is normally generated by the component meridians, and by ONE
meridian when `D` is irreducible. If `rho(gamma)=1` then
`rho(g gamma g^{-1})=1` for all `g`, so `rho` is trivial on the normal closure,
i.e. on all of `pi_1(V)`. This is the inference "trivial meridian image =>
trivial action"; it is NOT the retired inference "normal generation =>
ordinary generation by chosen local subgroups", and the candidate keeps the
two apart (its transposition/`S_3` control is right). The same step is used
in the reviewed abelian-complement proof.

## 6. Connected actual cover and the final contradiction

C/201--202 (reviewed): over `V=A2\D` the map is proper, etale and
quasi-finite, hence finite etale; its source `F^{-1}(V)` is a nonempty
Zariski open of the irreducible plane, hence connected; the degree is the
generic field degree `mu`. Connectedness is equivalent to transitivity of
`rho`. A trivial transitive action has one orbit consisting of one point, so
`mu=1`. For `mu>1` this contradicts `rho=1` from sections 3 and 5. Note also
that `mu>1` forces `D` nonempty (an empty nonproper set makes `F` a finite
etale cover of the simply connected `A2`, hence `mu=1`), so `e>=1` in
section 1 is not vacuous. Theorem 3.2 is therefore proved, in both its
irreducible and its all-`e_i<=1` reducible form, with exactly the
hypotheses "actual polynomial Keller map, `mu>1`, `D` the COMPLETE reduced
nonproper divisor". No A1-normalization, unibranch, rigidity or infinity
hypothesis enters.

## 7. Independent cross-check by purity of the branch locus (no normal generation)

`pi:Y -> A2` is finite and dominant, `Y` normal, `A2` regular. By
Zariski--Nagata purity the non-etale locus of `pi` in `Y` is empty or of
pure codimension one. In characteristic zero, at the generic point of a
prime `P` over `D` (where `Y` is a DVR, so `pi` is flat there), `pi` is
etale iff `e_P=1`. Since `pi^{-1}(V)=F^{-1}(V)` is etale over `V`, every
non-etale prime lies over `D`. If `rho(gamma_i)=1` for every component
`C_i`, section 3 gives `e_P=1` for every prime over every `C_i`, so the
non-etale locus contains no divisor, hence is empty, so `pi` is finite
etale over `A2`, hence an isomorphism (`A2` is simply connected), so `mu=1`.
This reproves Theorem 3.2 (irreducible case: one component) and its
reducible clause with different classical machinery and confirms the
sharper statement in section 3: for `mu>1` and `D` irreducible, `pi` is
ramified along some missing prime over `D`. I record this as a reviewer
cross-check; it is not a new node and needs no promotion.

## 8. Elementary permutation fact; C/126 (L) is not needed

Lemma 3.1 is trivial (a moved point `a` with `sigma(a)=b != a` forces `b` to
be moved, else injectivity fails); verified exhaustively for `n<=7`
(`no_permutation_moves_exactly_one_point`: 5913). The gate needs from C/126
nothing: it works at a generic smooth point of one component where the
local group is cyclic, generated by the meridian, and the fibre structure
is section 1. Assertion (L), the pairwise disjointness of missing sets, and
the multibranch orbit accounting are used ONLY by the Track B derivation of
`e=1` (section 10), not by the gate. The candidate's citation of C/284--285
is likewise not load-bearing for Theorem 3.2; C/284's transport lemma is
consistent with section 2 but the inclusion (1) is proved directly above.

## 9. Checker replay and reviewer mutations

Author checker: copied `check_support.py` to the scratchpad (it rewrites
`checks.json` next to itself, so a replay in place would have edited the
packet) and ran `python3 check_support.py` under Python 3.14.7: exit 0,
`total_checks` 65051, every category count identical to the committed
`checks.json`; only the recorded `python` field differs (3.13.5). The
author checker tests Lemma 3.1, Lemma 4.1 (exhaustive for `m=2,n<=5` and
`m=3,n<=4`), the block bound, the overlap identity and five toy controls.
It does NOT model the local meridian structure (ramification profile ->
cycle type), so it never exercises the gate itself; its two labels
`rational_residual_arithmetic_regression` and
`overlap_credit_cannot_be_omitted_from_exact_identity` are tautological
arithmetic. This is a reporting defect, not a mathematical one; the packet
says truthfully that it verifies neither topology nor applicability.

Reviewer checker `check_review_bp21_01_fable.py` (receipt in
`check_review_bp21_01_fable.receipt.txt`, 11107 assertions, exit 0):
models every ramification profile with `mu<=7` (retained points forced to
`e_y=1`), builds the meridian as a product of `e_y`-cycles and verifies
`R subset Fix`, `supp = sum of ramified missing e_y <= e`, `e=1 =>
identity`, `identity <=> all missing unramified`; group-level triviality vs
transitivity; the 31/1728 ledger algebra; and mutations: (A) reducible with
one killed component stays transitive (no contradiction); (B) all
components `e_i=1` gives an intransitive action (contradiction); (C)
non-complete divisor: the surviving generator of the complete complement
keeps transitivity; (D) `e=2` with two unramified missing points gives an
identity meridian (gate contradiction also applies; `e>=2` is necessary,
not sufficient, for a nontrivial meridian); (E) `e=2` with one index-2
missing point gives a transposition, which the gate does not exclude.
Negative control: a scratchpad copy with the `retained => e_y=1` premise
removed fails at `retained_subset_of_fixed`, so the etaleness premise is
load-bearing in the model. Track B's independent checker
`check_rational_review.py` was also replayed in the scratchpad: 29 passed,
exit 0 (sympy 1.14.0).

## 10. Application to the `31/1728` residual

Hypothesis (H): the reduced irreducible image `C_31` of
`s -> (s^4-s^6, q_{31/1728}(s))` is the COMPLETE nonproper divisor of an
actual polynomial Keller map `F` of degree `mu>1` (the 31/1728 packet, lines
19--24 and 216--219, and the Track B review, "REVIEWED SCOPE"; `mu` is not
fixed at 6 or any other value). Under (H) the Track B review establishes,
with `d` the generic retained degree and `e=mu-d` (the same quantity as
section 1, packet lines 33--34), that the finite map is birational with
`A1` normalization, that `y*=(4/27,0)` is the only finite value with
nonimmersive branches and has `b_{y*}=2`, that `Delta_z=0` for every finite
`z != y*` (C/126 (L) plus the C/299 local cyclic lemma at each smooth
distinguished branch), and that the C/287--288 ledger
`e + sum_z Delta_z = mu-1` with `Delta_{y*}=mu-2e-n_{y*}` then forces
`n_{y*}=1-e`, hence `e=1, n_{y*}=0`. I re-derived the ledger from C/31's
Euler identity (`chi(X)=1`, `chi(C\S)=1-sum b_q`, `chi(A2\C)=sum(b_q-1)`)
and confirm `e + sum Delta = mu-1` and `n_{y*}=1-e+sum_{z!=y*}Delta_z`.

Theorem 3.2 gives, under the same (H), `e>=2`. Both are consequences of
(H); together they are contradictory, so (H) is false: **the `31/1728`
member is not the complete irreducible nonproper divisor of any polynomial
Keller map of degree `mu>1`** (for `mu=1` the nonproper set is empty, so the
statement holds for all Keller maps). Nothing is circular: the gate does
not use the ledger and the ledger does not use the gate. The Track B
reviewer's "first bad bridge" was exactly the absence of a consumer for
`e=1,n_{y*}=0`; the gate is that consumer, and it is a genuine composition,
not a relabelling of the residual as a contradiction.

Dependency set of the exclusion = Track B's dependency set: C/201--202,
C/31 (via C/62--67), C/126 (L), C/299 local cyclic-extension lemma,
C/287--288 ledger, plus the Track B exact algebra (independently checked,
29 assertions replayed). The gate adds only classical topology. Two
integration notes for the coordinator, not defects of the candidate:
(i) `docs/proof-graph.yaml` lists `C_20260921_SIX_SHEET_RATIONAL_EXCEPTIONS`
as depending on `ONE_FIBRE_R2` and `ARBITRARY_SINGULARITY_CORE_BUDGET`
but not on `C_20260921_IMMERSED_SOURCE_EXTENSION` (C/299), which the Track B
review uses pointwise; the promoted exclusion should list it.
(ii) The candidate's Corollary 3.3 correctly restricts to "COMPLETE
irreducible"; the exclusion does not cover the same curve as a component of
a reducible complete divisor, where `e_{C_31}=1` would be allowed if another
component carried a ramified missing prime.

## 11. The general irreducible `e>=2` consequence

Valid at exactly this scope: for every actual polynomial Keller map with
`mu>1` whose complete nonproper divisor `D` is irreducible, `e=mu-d>=2`;
more precisely some missing prime over `D` has ramification index `>=2`
(sections 3 and 7). For reducible complete `D`: not all `e_i<=1`;
equivalently some component carries a ramified missing prime. No
per-component bound follows in the reducible case. `e>=2` is a necessary
condition on the sheet count; it excludes nothing by itself beyond `e=1`,
and a component with `e=2` (transposition meridian, mutation (E)) is
untouched. The candidate's own labels "CLASSICAL-REDERIVATION /
NOVELTY-UNRESOLVED" are appropriate: section 7 shows the theorem is a
one-paragraph corollary of purity of the branch locus, and the same
meridian/normal-generation pattern already appears in the reviewed
abelian-complement proof.

## 12. Exact scope boundary and non-claims

- Reviewed: candidate sections 1--3 (definition of `e`, inclusion (1),
  Lemma 3.1, Theorem 3.2, Corollary 3.3) and the section-2 classical fact.
- Not reviewed, no status assigned: Lemma 4.1 and (2)--(3); the section-5
  adapter (A)--(D), inequality (4)--(6) and the `m_beta=mult` proposal;
  Lemma 6.1 and the `Sym(Omega)` remark; the section-7 overlap identity and
  producer discussion. (Elementary parts of these are exercised by the
  author checker but their geometric premises are unreviewed.)
- The exclusion covers one member (`delta=31/1728`) as a complete
  irreducible nonproper divisor. Not covered: the complex exceptional
  parameter pair, `delta=5/64` beyond the existing C/267 composition,
  reducible divisors containing `C_31`, AB4, universal special infinity,
  any local-core producer, or unrestricted JC2, which remains OPEN.
- No Lean, no `scripts/gate.py` run (Bash output became unavailable during
  the session after the checker runs; all recorded runs happened before
  that and their outputs are quoted from the actual terminal). No web
  fetch; the two literature citations are unverified and unused.
- Reviewer files written: this review, `check_review_bp21_01_fable.py`,
  `check_review_bp21_01_fable.receipt.txt`. No git command was run other
  than read-only `rev-parse`, `hash-object`, `log`, `diff --stat`, `status`.

## 13. Reopening condition

Reopen Theorem 3.2 only if one of its three inputs is retracted: etaleness
of the original source at retained points (the Keller condition), the
C/201--202 connected finite etale cover over the complement of the
COMPLETE nonproper set, or the classical normal generation of
`pi_1(C^2\D)` by component meridians (independently, purity of the branch
locus would also have to fail). Reopen Corollary 3.3 if the Track B review,
C/126 (L), the C/299 local lemma, or the C/287--288 ledger loses its
INDEPENDENT-PASS-WITH-SCOPE status, or if a consumer wants the exclusion
at a different hypothesis (reducible divisor, non-complete curve,
`mu=1`, or the complex pair), which this review does not provide.
