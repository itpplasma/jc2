# The generic-fiber identity evaluated on the two-line sector

10 September 2026. Worker report for the SETUP.md question, restricted to the
identity `rank Pic^0(Xbar_eta) = N + n_inf - nu_P - 1` of
`docs/generic-fiber-mordell-weil.md` and its quoted caps.
Base commit: `4c43e0b804a498f80313bef7dbe145d41860b2b0`.

Every statement below carries one of four marks.

- **PROVED HERE** — complete author argument in this file. No independent
  review, no formal verification, no historical-priority claim.
- **COMPUTED** — output of a script in this directory, with the exact scan
  range recorded in `evidence.json`. A bounded computation, not a proof.
- **QUOTED** — taken from a repository document or an external paper at the
  status that document itself records. Not re-proved here.
- **CONJECTURAL** — proposed, not proved, and not used to support any verdict.

**VERDICT (stated up front). The route is REFUTED as a sector exclusion.** No
admissible `(alpha,beta,p,q)` is excluded by the identity together with the
quoted caps, and more is true: **no lattice polygon whatsoever can force a
violation of the caps** (Theorem F below). Unrestricted JC2 remains open; the
two-line sector is untouched by this comparison. This is the same kind of
outcome as the refuted resultant squeeze, and it is reported as such.

---

## 0. Setting and the coordinate caveat

QUOTED (`PLAN.md`, `research/pole-local-resonance-20260910/boundary-and-ramification.md`
Sections 1-2, `research/two-line-compatibility-20260910/outer-face-elimination.md`
Section 2). The retained residual sector is a plane Keller pair `(P,Q)`,
`[P,Q]=c in C^*`, with

    P_top = (x^alpha y^beta)^p,   Q_top = (x^alpha y^beta)^q,
    0 < alpha < beta,  gcd(alpha,beta)=1,  p,q nondividing,

with rectangle supports `supp P ⊆ [0,alpha p] x [0,beta p]`,
`supp Q ⊆ [0,alpha q] x [0,beta q]` and, after a source translation in `x`,
the aligned leading rows

    [y^{beta p}] P = x^{alpha p},        [y^{beta q}] Q = x^{alpha q}.       (AL)

When `alpha > 1` the symmetric source translation in `y` gives simultaneously
`[x^{alpha p}]P = y^{beta p}` and `[x^{alpha q}]Q = y^{beta q}` (QUOTED, same
source, Section 1; the compatibility of the two translations is asserted there).

### 0.1 The genericity caveat is real and is handled, not ignored

The identity (MW) is proved in `docs/generic-fiber-mordell-weil.md` only for
**generic target coordinates**: no boundary image curve `D_i` may lie in a
fiber `r = const` of `P`. The two-line normal form **fixes** target
coordinates, so (MW) may not be applied to the normal-form `P` as it stands.

PROVED HERE (Lemma 0.1). The sector shape survives the linear target change
needed for genericity. Let `q > p` and `b in C^*`, and put `P' = P + bQ`. Then

- `deg P' = (alpha+beta) q` and `P'_top = b (x^alpha y^beta)^q`;
- `supp P' ⊆ [0,alpha q] x [0,beta q]`, since
  `supp P ⊆ [0,alpha p] x [0,beta p] ⊆ [0,alpha q] x [0,beta q]`;
- `[y^{beta q}] P' = b x^{alpha q}`, and when `alpha>1` also
  `[x^{alpha q}] P' = b y^{beta q}`, both from `Q` alone, since
  `deg_y P = beta p < beta q` and `deg_x P = alpha p < alpha q`.

Proof: immediate from (AL) and the rectangle bounds. QED

QUOTED (`docs/irreducible-fiber-genus.md`, "Kaliman's coordinate choice"): for
any fixed nonconstant target curve at most one `b` makes `u + b v` constant on
it, and there are finitely many boundary images, so all but finitely many `b`
give generic coordinates. A target linear change preserves `C[P,Q]`, its
normalization, `U = A^2`, `N` and `mu`.

Therefore **all genus, place-count and `nu` data below refer to `P' = P + bQ`,
i.e. to the sector parameter `s = q`**, and `N` and `mu` are the same numbers as
for the original pair. Data for `s = p` is also tabulated, but it is the
non-generic component and (MW) does not apply to it verbatim.

NON-CLAIM. Kaliman's *full* reduction (a polynomial target automorphism, then
the linear choice) also delivers irreducible fibers, hence `nu_{P'} = 0`. That
polynomial automorphism does **not** preserve the two-line normal form, so the
`nu_P = 0` simplification of `docs/irreducible-fiber-genus.md` is **not**
available inside this sector, and is not used below.

---

## 1. The identity re-read: `N` is one half of a place count

PROVED HERE (Lemma G1). With the notation of
`docs/generic-fiber-mordell-weil.md` (Definition 1.2, Lemma 1.3, Lemma 3.3),

    Xbar_eta \ U_eta  =  {E_1,...,E_N}  ⊔  B_inf ,

so the number `n_aff` of places at infinity of the generic fiber
`U_eta = Spec k[x,y]/(P-r)` of `P`, counted as closed points over `k = C(r)`,
equals `N + n_inf`. Consequently (MW) reads

    rank Pic^0(Xbar_eta)  =  n_aff - nu_P - 1.                          (MW')

Proof. `U_eta ⊆ X_eta ⊆ Xbar_eta`; Lemma 1.3 identifies `X_eta \ U_eta` with
the `N` generic points of the boundary lines `E_j` (all horizontal in generic
coordinates); Definition 1.2 identifies `Xbar_eta \ X_eta` with `B_inf`, the
closed points where `s = Q` has a pole. The two sets are disjoint and their
union is `Xbar_eta \ U_eta`. QED

INTERPRETATION (PROVED HERE, Corollary G2). At a place at infinity of the
generic fiber of `P`, either `Q` has a pole (these are the `n_inf` places of
`B_inf`) or `Q` is bounded (these are the `N` boundary lines). Hence

    N  =  # { places at infinity of {P=r} on which Q stays finite },      (N-split)

and the terminal statement `N = 0` is exactly: **`Q` has a pole at every place
at infinity of the generic fiber of `P`.**

This already answers, in one direction, the "first missing implication" of
`docs/generic-fiber-mordell-weil.md` Section 8. An `N`-free upper bound on
`rank Pic^0` does exist: by (MW') and Proposition N3 below,
`rank Pic^0 <= L(Delta) - 1`, computed from the Newton polygon of `P` alone.
It is useless for the target, because (MW') then only bounds `N` by the same
quantity. The bound that is actually needed is a lower bound on `n_inf`, or
equivalently the pole statement (N-split).

---

## 2. Newton-polygon dictionary for the places at infinity

Fix `s in {p,q}`, put `A = alpha s`, `B = beta s`, `V = (A,B)`, and let

    Delta  =  conv( supp(P) ∪ {(0,0)} )

be the Newton polygon of `P - c` for generic `c` (the constant term of `P - c`
is nonzero for all but at most one `c`).

**Definition.** For a primitive `u = (u_1,u_2) in Z^2` write
`h(u) = max_{(i,j) in Delta} (u_1 i + u_2 j)` and let `F(u)` be the face where
the max is attained. Call `u` an *infinity normal* if `u_1 > 0` or `u_2 > 0`.
Let `E(Delta)` be the number of edges of `Delta` with an infinity normal and
`L(Delta)` the sum of their lattice lengths. Let `I(Delta)` be the number of
interior lattice points.

**Proposition N1 (PROVED HERE).** The places at infinity of the affine curve
`{P = c} ⊂ A^2` are in bijection with pairs (infinity-normal edge `F` of
`Delta`, place of the curve with valuation direction normal to `F`), and

    E(Delta)  <=  n_aff  <=  L(Delta).

Proof. Let `v` be the valuation of a place of the smooth model and put
`u = (-v(x), -v(y))`, primitive after scaling. "At infinity of `A^2`" means
`v(x) < 0` or `v(y) < 0`, i.e. `u_1 > 0` or `u_2 > 0`. For each monomial,
`v(x^i y^j) = -(u_1 i + u_2 j)`, so the terms of `P - c` of smallest valuation
are exactly those on `F(u)`, with common valuation `-h(u)`. Since
`v(P - c) = +infinity` on the curve, at least two terms must attain the minimum:
`F(u)` is an edge, and `u` is its outer normal (the max is attained there, so
`Delta` lies in `{ <.,u> <= h(u) }`). Conversely, for an edge `F` with outer
normal `u`, both endpoints of `F` are points of `supp(P) ∪ {(0,0)}`, so the
facial polynomial `P_F` has at least two terms; after dividing by a monomial it
is a one-variable polynomial of degree `l(F) >= 1` with nonzero constant term,
hence has between `1` and `l(F)` distinct roots in `C^*`. Newton-Puiseux in the
direction `u` produces at least one place per distinct root and at most `l(F)`
places in total over `F` (the total ramification over `F` is `l(F)`). Summing
over edges gives the two bounds, over `C(r)-bar`. Finally, `Gal(k-bar/k)` fixes
`x` and `y`, so it preserves `(v(x),v(y))`: places with distinct normal
directions lie in distinct Galois orbits, hence in distinct closed points of
`Xbar_eta`, so the lower bound survives the passage to closed points, and the
upper bound only improves. QED

**Proposition N2 (PROVED HERE).** In the two-line sector, `Delta` is
two-dimensional, `V = (A,B)` is a vertex, `V` is the unique lattice point of
`Delta` with `j = B` (and, when `alpha>1`, the unique one with `i = A`), and

    E(Delta) >= 2,   hence   n_aff >= 2,   hence   N + n_inf >= 2.

Proof. `V in supp P` with coefficient `1`, and `supp P ⊆ [0,A] x [0,B]`, so `V`
is a vertex. By (AL) the only support point with `j = B` is `V`; a lattice point
of `Delta` with `j = B` would have to be a convex combination of support points
of `y`-degree `B`, hence equal `V`. Same for `i = A` when `alpha > 1`. If
`Delta` were one-dimensional it would be the segment `[(0,0),V]`, forcing every
monomial of `P` to be a power of `x^alpha y^beta`, i.e. `P` composite,
contradicting Lemma 1.1 of `docs/generic-fiber-mordell-weil.md`. The normal cone
of `Delta` at the vertex `V` contains the closed first quadrant (as `V`
maximizes both coordinates on `Delta`, uniquely in `j`); its two bounding rays
`u^+, u^-` are therefore infinity normals (`u^+` has `u_1 > 0`; `u^-` has
`u_2 > 0`), and they are the outer normals of the two distinct edges of `Delta`
adjacent to `V`. QED

**Proposition N3 (PROVED HERE; COMPUTED cross-check, sharp).**

    L(Delta) <= 2 alpha s        if alpha > 1,
    L(Delta) <= (alpha+beta) s   in general.

Proof. Order the boundary of `Delta` counterclockwise. The infinity-normal
edges form one connected chain, from the last vertex on the `x`-axis to the
first vertex on the `y`-axis, passing through `V`: the edges excluded are
precisely those with outer normal `(0,-1)` (the `x`-axis edge) and `(-1,0)` (the
`y`-axis edge), and by convexity these are the only two possible edges whose
normal lies in the closed third quadrant, since `(0,0) in Delta ⊆ [0,A]x[0,B]`.
Split the chain at `V`. An edge with outer normal `u`, traversed
counterclockwise, has direction `(u_2, -u_1)` times its lattice length. On the
counterclockwise sub-chain from `V` (normals with `u_1 < 0 < u_2`) each edge has
`dx = u_2 >= 1` per lattice step in the *leftward* direction, and the sub-chain's
total leftward displacement is at most `A`; so its lattice length is at most `A`.
On the clockwise sub-chain from `V` (normals with `u_1 > 0`) each edge has
`|dy| = u_1 >= 1` per lattice step downward, total downward displacement at most
`B`, so lattice length at most `B`; and when `alpha > 1` the normal `(1,0)` is
excluded by Proposition N2, so every edge there also has `|dx| = |u_2| >= 1` and
the sub-chain's lattice length is at most `A`. Adding gives the two bounds. QED

COMPUTED (`sector_polygon_scan.py`): over every admissible `Delta` for
`(alpha,beta,s)` with `alpha s <= 5`, `beta s <= 6` (12 parameter triples, 2 328
admissible polygons), the bound of Proposition N3 holds and is **attained** in
9 of the 12 cases. Test A2 in the script.

**Proposition N4 (genus; QUOTED classical + PROVED HERE reduction).**

    g  <=  I(Delta).

QUOTED: Baker's inequality — the geometric genus of a curve with Newton polygon
`Delta` is at most the number of interior lattice points of `Delta`
(H. F. Baker 1893; Khovanskii 1978). Standard sketch: the closure of the curve
in the toric surface `X_Delta` has arithmetic genus `I(Delta)` by adjunction,
and geometric genus never exceeds arithmetic genus. NOT re-proved here.

PROVED HERE: `Delta ⊆ R := [0,A] x [0,B]` and `Delta` is convex, so
`int(Delta) ⊆ int(R)` and `I(Delta) <= (A-1)(B-1)`. Under (AL), and under the
symmetric alignment when `alpha > 1`, `supp(P) \ {V} ⊆ [0,A-1] x [0,B-1]`
(resp. `[0,A] x [0,B-1]`), so the largest admissible polygon is

    Delta_max = conv{ (0,0), (A-1,0), (A,B), (0,B-1) }   for alpha > 1,
    Delta_max = conv{ (0,0), (A,0),   (A,B), (0,B-1) }   for alpha = 1,

and `g <= I(Delta_max)`, computed exactly by Pick's formula in
`sector_scan.py`.

**Answer to task item 1.** The genus is obtained **only as an upper bound**, not
exactly. This is not a defect of the method: `g` is genuinely not a function of
`(alpha,beta,p,q)`. The normal form constrains `supp(P)` only by the rectangle
and the aligned rows, and different admissible supports inside that rectangle
give different `Delta` with different `I(Delta)`, and even for a fixed `Delta`
the actual genus drops below `I(Delta)` exactly when `P - c` is degenerate with
respect to `Delta`. The interior-lattice-point count is the correction-free
upper bound; the "corrections for the actual singularities" the task mentions
are exactly the drops `I(Delta) - g >= 0`, which the normal form does not fix.

**Answer to task item 2.** Likewise `n_inf` and `nu_P` are obtained only as
bounds:

    2 <= n_aff = N + n_inf <= L(Delta) <= 2 alpha q  (alpha>1) or (alpha+beta) q,
    1 <= n_inf <= n_aff - N,                                   [n_inf>=1 QUOTED:
        Proposition 6.1 of docs/generic-fiber-mordell-weil.md gives
        sum_{b in B_inf} e_b deg(b) = mu >= 1, so B_inf is nonempty]
    0 <= nu_P <= n_aff - 1.                       [the last is (4.2), i.e. MW >= 0]

No lower bound on `n_inf` beyond `1`, and no lower bound on `nu_P` beyond `0`
(beyond `1` when `g = 1`, QUOTED `docs/irreducible-fiber-genus.md`), follows
from the normal form.

---

## 3. Where a boundary line can sit: the chart direction reappears

**Proposition N6 (PROVED HERE; COMPUTED cross-check).** Let `u` be the outer
normal of an infinity edge of `Delta_{P}` and let `z` be a place at infinity of
`{P = r}` in the direction `u`. Write `w(u) = alpha u_1 + beta u_2`. Then

  (a) `h_{Delta_Q}(u) >= q * w(u)`;
  (b) if `v(Q) >= 0` at `z` and the facial polynomial `Q_{F_Q(u)}` does not
      vanish at the corresponding root, then `h_{Delta_Q}(u) = 0`, hence
      `w(u) <= 0`;
  (c) if `V_P = (alpha p, beta p)` lies on the face `F_P(u)`, then
      `p * h_{Delta_Q}(u) >= q * h_{Delta_P}(u)`.

Proof. (a) `V_Q = (alpha q, beta q) in Delta_Q`, and `<V_Q,u> = q w(u)`.
(b) `v(Q) >= -h_{Delta_Q}(u)` always, with equality unless the facial polynomial
of `Q` vanishes at the root of `P_{F(u)}` selected by `z`. Absent that
cancellation, `v(Q) = -h_{Delta_Q}(u) >= 0` forces `h_{Delta_Q}(u) = 0`, i.e.
`Delta_Q ⊆ { <.,u> <= 0 }`; applying this to `V_Q` gives `q w(u) <= 0`.
(c) `h_{Delta_P}(u) = <V_P,u> = p w(u)` and `h_{Delta_Q}(u) >= <V_Q,u> = q w(u)`.
QED

The boundary case `w(u) = 0` is `u = ±(beta,-alpha)`: **exactly the weight
direction of the ramified chart of SETUP.md**, along which `x^alpha y^beta`
stays finite. So the cancellation-free boundary lines `E_j` of (N-split) can
only sit over valuation directions in the closed half-plane
`alpha u_1 + beta u_2 <= 0` bounded by that direction, i.e. over the two ends
`±(beta,-alpha)` and the cone below them. This is the first genuine contact
found between Description A and Description B of SETUP.md, and it is
consistent with SETUP.md Section 1 rather than in tension with it.

CORRECTION RECORD. The stronger form "`w(u) > 0` implies
`h_{Delta_Q}(u) >= (q/p) h_{Delta_P}(u)`" is **FALSE**: the first run of
`check_localization.py` found 8 691 counterexamples out of 212 760 triples. It
needs the hypothesis of (c). The corrected (a)-(c) pass 386 160 triples with
zero violations.

NON-CLAIM. Proposition N6 does **not** exclude the cancellation branch, and
therefore does not give `N = 0`, nor even `N <= 1`.

---

## 4. The comparison with the caps: no exclusion is possible

QUOTED (`docs/generic-fiber-mordell-weil.md` Propositions 6.2 and 6.3, both
marked QUOTED-AND-ADAPTED there, resting on Shioda's rational-elliptic-surface
Theorem 1.3 / Section 10 and on Xiao's slope inequality, neither re-proved in
this repository):

    g = 1  =>  rank Pic^0 <= 8,          g >= 2  =>  rank Pic^0 <= 4g + 4.

For a **forced** contradiction with `N >= 1` one must exhibit a lower bound on
the left side of (MW') that exceeds the cap for **every** admissible
configuration. The available lower bound is Proposition N1 with `nu_P >= 0`:

    rank Pic^0 = n_aff - nu_P - 1 >= E(Delta) - 1 - nu_P,

and the available upper bound on the cap is Proposition N4: `4g+4 <= 4 I(Delta)+4`.
A forced contradiction therefore requires

    E(Delta)  >=  4 I(Delta) + 6.                                         (X)

**Theorem F (PROVED HERE modulo one quoted lattice fact; COMPUTED
verification).** (X) is impossible. Hence neither the elliptic cap nor the Xiao
cap can exclude any admissible sector `(alpha,beta,p,q)`.

Proof. `E(Delta)` counts edges of `Delta`, so `E(Delta) <= v(Delta)`, the number
of vertices. It therefore suffices that every convex lattice polygon satisfies

    v  <=  4 I + 5.                                                      (V)

For `I = 0` the classification of lattice polygons without interior points
(up to unimodular equivalence, either `conv{(0,0),(2,0),(0,2)}` or a polygon
lying between two parallel lattice lines at distance one) gives
`v <= 4 = 4I + 4` (QUOTED classical). For `I >= 1`, Scott's inequality
`b <= 2I + 7` on the number `b` of boundary lattice points (QUOTED; P. R. Scott,
*On convex lattice polygons*, Bull. Austral. Math. Soc. 15 (1976) 395-399) with
`v <= b` gives `v <= 2I + 7 <= 4I + 5`, the last step because `I >= 1`. In both
cases `E <= v <= 4I + 5 < 4I + 6`, contradicting (X). QED

COMPUTED verification of (V) and of the sharper `v <= 2I+7` (`polygon_scan.py`):
exhaustive over **every** convex lattice polygon whose bounding box fits in
`[0,N]^2`, `N = 3,4,5,6` — 1 633 / 17 978 / 177 967 / 1 588 952 polygons up to
translation. Maximum of `v - (4I+5)` is `-1` in every run; maximum of
`v - (2I+7)` (with the `I=0` bound `4`) is `0`. No violation.

COMPUTED sector-restricted verification (`sector_polygon_scan.py`): over the
2 328 Newton polygons admissible for the twelve sector shapes with
`alpha s <= 5`, `beta s <= 6`, the maximum of `E - (4I+5)` is `-1`, and `E >= 2`
always (Proposition N2).

**Positive feasibility (COMPUTED, `check_localization.py` test L3).** For each
of the eight admissible sectors of smallest degree, the polygon
`Delta = conv{(0,0),(1,0),(A,B),(0,B-1)}` with `A = alpha q`, `B = beta q` is
admissible, has exactly `E = L = 2` infinity edges, and `I(Delta) >= 441`. The
configuration

    n_aff = 2,   N = 1,   n_inf = 1,   nu_P = 0,   g = I(Delta) >= 441

satisfies (MW') with `rank Pic^0 = 1`, satisfies `1 <= 4g+4`, satisfies (4.2),
and has `N >= 1`. Every numerical constraint derived above is met. (This is
numerical feasibility only; it is **not** a claim that such a Keller map exists.)

---

## 5. Cross-check against the recorded arithmetic constraints

COMPUTED (`sector_scan.py`). Constraints imposed, all QUOTED:

- `0 < alpha < beta`, `gcd(alpha,beta) = 1`, `p < q`, `p ∤ q`, `q ∤ p` (PLAN.md);
- `gcd(p,q) >= 3` and `p,q ∉ {1,4} ∪ primes`
  (`research/scalar-tail-descent-20260910/arithmetic-intake.md`, adapter to
  Moskowicz arXiv:1810.08202v2 Theorems 2.6/2.7);
- `max(deg P, deg Q) >= 125`, or `{deg P, deg Q} = {72,108}`
  (Guccione-Guccione-Horruitiner-Valqui arXiv:2204.14178, via `notes/literature.md`);
- `gcd(deg P, deg Q) >= 16` and not twice a prime
  (Heitmann; Guccione-Guccione-Valqui arXiv:1401.1784, via `notes/literature.md`),
  with `deg P = (alpha+beta)p`, `deg Q = (alpha+beta)q`.

Scan range `alpha+beta <= 24`, `6 <= p < q <= 60`: **24 162 admissible sectors**.
The eight of smallest maximal degree are exactly the `{72,108}` cases, which the
scan reproduces independently of the hand derivation:

| alpha | beta | p | q | deg P | deg Q | gcd | `g <= I(Delta_max)` | `n_aff <=` |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 24 | 36 | 72 | 108 | 36 | 2485 | 108 |
| 1 | 3 | 18 | 27 | 72 | 108 | 36 | 2080 | 108 |
| 1 | 5 | 12 | 18 | 72 | 108 | 36 | 1513 | 108 |
| 1 | 8 | 8 | 12 | 72 | 108 | 36 | 1045 | 108 |
| 1 | 11 | 6 | 9 | 72 | 108 | 36 | 784 | 108 |
| 2 | 7 | 8 | 12 | 72 | 108 | 36 | 1909 | 48 |
| 4 | 5 | 8 | 12 | 72 | 108 | 36 | 2773 | 96 |
| 5 | 7 | 6 | 9 | 72 | 108 | 36 | 2728 | 90 |

(`g` and `n_aff` columns are for the generic-coordinate component
`P' = P + bQ`, i.e. `s = q`.)

**Sectors excluded by the genus/rank comparison: none — 0 out of 24 162.** The
comparison is not merely unhelpful in the scanned range; Theorem F shows it can
never bite, at any degree.

---

## 6. Explicit non-claims

1. No proof of JC2, of `N = 0`, or of any new exclusion of a sector, a degree
   pair, or a Newton polygon.
2. No independent review. Sections 1-4 are author proofs written in this run.
3. The caps of Propositions 6.2 and 6.3 are QUOTED-AND-ADAPTED in their own
   source and are not re-derived here; **the refutation in Theorem F does not
   depend on their correctness** — it shows the caps cannot bite even if
   correct, which is the honest direction of dependence.
4. `g`, `n_inf`, `nu_P` are **not** computed exactly for any sector. Only the
   bounds of Section 2 are claimed. Any statement that the sector "has genus
   `I(Delta_max)`" would be false.
5. The feasibility configuration of Section 4 is a numerical witness. It is not
   a Keller map, not a counterexample, and no polynomial realizing it is
   exhibited.
6. Baker's genus inequality, Scott's lattice inequality and the `I = 0`
   classification are QUOTED classical facts, checked here only computationally
   in a bounded box.
7. The alignment `[x^{alpha s}]P = y^{beta s}` for `alpha > 1` is QUOTED from
   `research/pole-local-resonance-20260910/boundary-and-ramification.md`
   Section 1 at that file's own status (author proof, review pending). Where it
   is used, only the weaker `alpha = 1` bound would survive its withdrawal, and
   Theorem F does not use it at all.
8. Nothing here is claimed about characteristic `p`, about non-plane sources, or
   about Description A's `e_j, f_j, k_j, ell_j, b_j` data, which this report does
   not compute.

---

## 7. The first gap, stated precisely

By (N-split) the terminal statement in this language is:

> **Gap.** Show that `Q` has a pole at every place at infinity of the generic
> fiber of `P` (equivalently `P' = P + bQ`).

What is now known about that statement inside the sector:

- the places at infinity are the infinity edges of the Newton polygon of `P`
  with their facial roots (Proposition N1, PROVED HERE);
- a pole-free place must sit over a direction `u` with
  `alpha u_1 + beta u_2 <= 0`, i.e. at or below the chart direction
  `(beta,-alpha)` of SETUP.md, **unless** the facial polynomial of `Q` cancels
  exactly (Proposition N6, PROVED HERE);
- the identity (MW) and the caps contribute nothing further (Theorem F).

CONJECTURAL, not used above and offered only as the next concrete step: on the
places at infinity that lie in the domain of the ramified chart, the Magnus
expansion `B = sum_i nu_i C^{m-i} + F` with `deg_t F <= 1-n`
(`research/pole-local-resonance-20260910/boundary-and-ramification.md` Section
3) has `C = A^{1/n}` constant along `{P = r}`, which would make `Q` *bounded*
there and so would force those places into the `N` side of (N-split), not the
`n_inf` side. Since `n_inf >= 1` is forced by Proposition 6.1 of
`docs/generic-fiber-mordell-weil.md`, this cannot hold at *all* places, and
determining exactly which places at infinity of `{P = r}` lie in the chart's
domain of validity is the concrete unresolved computation. It is stated here as
a target, not as a result; the naive version of it contradicts a proved fact and
therefore certainly needs the domain analysis.
