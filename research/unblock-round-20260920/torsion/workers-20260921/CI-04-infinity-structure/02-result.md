# Result: the full-infinity ledger of a Keller pair, pole sections, and the P-only limit

21 September 2026. Fable/Claude worker (Opus 5). **AUTHOR/EVIDENCE level;
not independently reviewed; no promotion.** Scripts:
`check_local_orders.py`, `check_graph_ledger.py`, `check_controls.py`;
runs in `receipt.txt`. Base `f7227922`, refreshed to `fdf2434e`.

Status in one line: the target (a prohibited configuration for all
`mu > 1`) is NOT reached. Proved at author level: the complete dictionary
between places at infinity of every fibre `G_a` and the resolution of `P`
(Theorem A), the global ledger and its identification with the reviewed
R30/Chau identities (Theorem B), the corner lemma (Lemma C), and a new
structural theorem: every dicritical of `P` along which `Q` has a pole is a
SECTION of `phi` (Theorem E), so the pole ends of every fibre form a trivial
family over all of `C` and all topology of `P` at infinity is carried by the
`Q`-bounded region. Refuted: any exclusion using the infinity structure of
`P` alone (Proposition D). The residual is a joint statement (RESIDUAL).

## 0. Setting and notation

`(P,Q)` Keller, `F = (P,Q): A^2 -> A^2`, `kappa != 0`, `mu = [L:K]`.
`D subset A^2_{U,V}` the complete nonproper divisor (Chau's `A_f`).
Standing facts used: `F` is etale and quasi-finite; `F` is proper over
`A^2 \ D`, hence `F: F^{-1}(A^2 \ D) -> A^2 \ D` is a finite covering of
degree `mu`; every point of `D` has fewer than `mu` preimages
(`JEL93-T15`, definition of `D`, `BCW82-T21`). If `deg P = 1` or `deg Q = 1`
the pair is an automorphism; below `deg P, deg Q >= 2`.

Chau frame. After a linear source change `(x,y) -> (x + t y, y)` (lawful,
both compositions polynomial, `D` unchanged, all divisorial valuations at
infinity and their dicritical degrees unchanged) `deg P = deg_y P`,
`deg Q = deg_y Q`, and `CHAU04-C2` gives: every branch at infinity of `D`
has Newton--Puiseux form `U = c V^{d/e} + ...`, `c != 0`, `d,e >= 1`. Two
consequences used everywhere:

    (D1) no component of D is a vertical line {U = a} or a horizontal line
         {V = v};
    (D2) for every bounded set B subset C_U, the set D cap (B x C_V) is bounded
         (a branch at infinity with bounded U would contradict CHAU04-C2).

Compactification. `Xbar` an SNC compactification of `A^2` with boundary
tree `Delta = Xbar \ A^2` (rational components), on which `Fbar = (phi,psi)
= (Pbar,Qbar): Xbar -> P^1 x P^1` is a morphism (a joint resolution; for
Theorems A-B a resolution of `P` alone suffices). For a component `E`:

    lambda_E := ord_E(dx ^ dy) + 1        (tree-determined, see (B.4));
    alpha_E  := ord_E(P - a0) if phi|_E = a0 finite (>= 1),
                -m_E = ord_E(P) if phi|_E = oo, 0 if phi|_E nonconstant;
    beta_E   := the same for Q;   rho_E := lambda_E - alpha_E - beta_E.

A component with `phi|_E` nonconstant is a `P`-dicritical, `d_E :=
deg(phi|_E)`. `Lambda_oo := phi^{-1}(oo)_red` (the `P`-polar subtree),
`P_oo := phi^*(oo) = sum m_E E`. CI-03's notation for cycle lengths at
punctures (`a_xi`, `b_xi`) is the pair (`k_beta`, `e_beta`) below; the
scripts print `lambda_E` as `a_E`.

## 1. Theorem A (local dictionary; author proof, `check_local_orders.py`)

Let `E subset Delta` and `p in E` a point on no other boundary component.

(A.1) `dP ^ dQ = kappa dx ^ dy` has divisor `K_Xbar = sum_E (lambda_E - 1) E`,
supported on `Delta` (Le--Weber 1994, Prop. p. 380, reproved: `dx ^ dy` has
no zero or pole on `A^2`). Hence for every `E`: `lambda_E = ord_E(dP ^ dQ) + 1`.

(A.2) With local coordinates `(s,t)`, `E = {t = 0}`, write the shifted
functions `P~ = t^{alpha_E} u_1`, `Q~ = t^{beta_E} u_2`. Then
`rho_E >= 0`, and for `(alpha_E, beta_E) != (0,0)`:
`rho_E = 0` iff `(u_1^{beta_E} / u_2^{alpha_E})|_E = (P~^{beta_E}/Q~^{alpha_E})|_E`
is nonconstant on `E`. Proof: the `ds ^ dt` coefficient of `dP~ ^ dQ~` is
`t^{alpha+beta-1} u_1 u_2 d_s log(u_1^beta/u_2^alpha) + t^{alpha+beta} (...)`.
Checked symbolically for seven `(alpha,beta)` types, resonant and not.
Special case `E = L` (line at infinity, `lambda_L = -2`, `alpha = -deg P`,
`beta = -deg Q`): `rho_L = deg P + deg Q - 2 > 0` forces resonance, i.e.
`P_top^{deg Q}/Q_top^{deg P}` constant: exactly `CHAU04-LEAD`/`LANG91-SIM`.
So the resonance ledger `(rho_E)` on the tree contains the classical
leading-form relation as its first entry (this is the CI-07 object).

(A.3) Dicritical dichotomy. Let `E` be a `P`-dicritical (`alpha_E = 0`).
Then `lambda_E != 0` and exactly one of:
  * pole type: `Q` has a pole of order `n_E >= 1` along `E`, `lambda_E = -n_E`;
  * D type: `Q` is regular and NONCONSTANT on `E`, `lambda_E = e_E >= 1`,
    `Fbar(E)` is the closure of a component of `D`, and `E` is the
    exceptional curve of a missing prime `M_E` of the finite normalization
    with index `e_E` (R1-embedding A.3, `ord_M(dP^dQ) = e-1`, reviewed).
`Q` constant on a `P`-dicritical is impossible: it would put a horizontal
line in `D`, against (D1).

(A.4) Fibre dictionary at every point. Let `p in E` be a smooth point of
`Delta` at which `phi|_E` is unramified and `phi(p) = a`. Then `(P - a, t)`
are local coordinates, `Gbar_a` is smooth and transverse to `E` at `p`, and:
pole type: `Q|_{G_a}` has a pole of order exactly `n_E = -lambda_E` at `p`;
D type: `Q|_{G_a} - Q(p)` vanishes to order exactly `e_E = lambda_E` at `p`
(the coefficient `f_t` of `dP ^ dQ` is `t^{lambda_E - 1}` times a unit at
EVERY such `p` by (A.1); integrate in `t`). At points where `phi|_E`
ramifies or several boundary components meet, the orders are the local
intersection numbers of `Gbar_a` with the polar divisor of `Q`,
respectively with `Qbar^{-1}(v)`, summed over the branches of `Gbar_a` at `p`.
Mutation: a local model whose `dP ^ dQ` coefficient vanishes on an interior
curve (non-Keller) has fibre order `j+1 != lambda_E = 1` (script, PASS).

## 2. Theorem B (global ledger; author proof; identical to reviewed identities)

(B.1) For EVERY `a in C`: `deg(Q|_{G_a}) = mu` (sum over the components of
`G_a`), because by (D1) the generic point of `{U = a}` is not on `D` and has
exactly `mu` preimages. For `v in C`: `mu = #F^{-1}(a,v) + sum_{beta over v}
e_beta`, the sum over D-places of `G_a` with limit `v`; hence the missing
sheets at `(a,v)` are `m_{(a,v)} = sum_{beta over v} e_beta`, the strict
budget `sum_{beta over v} e_beta <= mu - 1` holds whenever `(a,v)` is in
the image, and `sum_v m_{(a,v)} = mu - chi(G_a)`.

(B.2) Riemann--Hurwitz for `Qbar: Gbar_a -> P^1` (etale on `G_a`, `c`
components, total genus `g`, `b_p` pole places `k_beta`, D-places `e_beta`):
`sum_{D-places} (e_beta - 1) = mu + 2g + b_p - 2c`, `sum k_beta = mu`.
For `c = 1` this is R30 (5) with `nu = mu` (`R30_TIME_DEGREE_MISSING_SHEET_BUDGET`,
reviewed), and `mu - chi(G_a) = sum e_beta` is the Euler ledger behind
`CHAU99-THMC`. The generic fibre is connected (`c = 1`): otherwise `P = h(P')`
with `deg h >= 2` and `dP` vanishes on `{h'(P') = 0} != empty`.

(B.3) Generic fibre in dicritical terms: `b_p = sum_{pole type} d_E`,
`mu = sum_{pole type} d_E n_E`, `sum_{D type} d_E (e_E - 1) = mu + 2g + b_p - 2`.
This is `K_Xbar . Gbar_a = 2g - 2` (adjunction, `Gbar_a^2 = 0`) written with
(A.1); equivalently the ramification formula `K_Xbar = Fbar^* K_{P^1xP^1} + Ram`
with `Ram = sum_E (lambda_E - 1 + 2 m_E + 2 n_E) E >= 0` at infinity. No new
information beyond the fibre ledger: consistent for every `mu`.

(B.4) Mate-forced invariant of the resolution of `P`, and its computability.
`(lambda_E)` is determined by the weighted dual graph alone: the boundary
components form a basis of `H_2(Xbar,Z)`, the intersection matrix is
unimodular, and `K . E_i = -2 - E_i^2` solves for `lambda_E - 1`.
Consequently the following are necessary conditions on the resolution of `P`
ALONE for a polynomial mate to exist (with `nu := sum_{lambda_E<0} d_E (-lambda_E)`):

    (N1) lambda_E != 0 for every dicritical E;
    (N2) nu >= 1  (and nu = mu when a mate exists);
    (N3) lambda_E <= nu - 1 for every D-type dicritical (strict budget);
    (N4) sum_{lambda_E>0} d_E (lambda_E - 1) = nu + 2g + sum_{lambda_E<0} d_E - 2.

`-lambda_E` equals the R30 valuation `c_gamma` at a place `gamma` on `E`:
verified on two hand-derived resolutions (section 6) by solving the tree
system and comparing with the Gelfand--Leray form (`check_graph_ledger.py`).

## 3. Lemma C (corner lemma; author proof)

Let `E` be a D-type dicritical. Then `Qbar|_E` has its poles exactly at the
points of `E cap Lambda_oo` (where `phi = oo`): `{psi = oo} cap E = {phi = oo}
cap E` as sets, so `E` meets the `P`-polar tree only at corner components
(both `P` and `Q` polar). Proof: if `p in E` had `phi(p) = a in C` and
`psi(p) = oo`, then points of `E` near `p` would have finite values
`(a', v')` with `|v'|` arbitrarily large and `a'` near `a`; every finite
`Fbar`-value of a boundary point lies in `D` (it is a limit of `F` along a
sequence going to infinity), contradicting (D2). Symmetrically for `P`.

## 4. Theorem E (pole-type dicriticals are sections; author proof)

**Theorem E.** Let `(P,Q)` be a Keller pair (any `mu >= 1`). Every
`P`-dicritical `E` along which `Q` has a pole satisfies `d_E = 1`:
`phi|_E: E -> P^1` is an isomorphism. Consequently:

(E.1) `b_p = #{pole-type dicriticals}` and `mu = sum_{pole type} n_E`, with
`n_E = -lambda_E`. Every fibre `G_a`, `a in C`, has exactly `b_p` pole
places, with the SAME pole orders `(n_E)`; over every disc `Delta subset C`
the family of pole ends `G_a cap {|Q| > R}` is trivial.

(E.2) Each pole-type `E` meets `Lambda_oo` in exactly one point, on a
component `E'` with `m_{E'} = 1` (a REDUCED component of the fibre at
infinity `P_oo`). In the minimal compactification of `P` (Le--Weber's sense:
the only `(-1)`-curves are dicriticals and possibly `L`) `E` is a leaf with
`E^2 = -1`, `lambda_{E'} = -n_E - 1`, `Q` has pole order `n_{E'} = n_E`
along `E'`, and `E'` is nonresonant.

(E.3) With `CHAU99-THMA` (a counterexample has at least two poles of `Q` on
`{P = 0}`): a counterexample has `b_p >= 2` pole sections, and the fibre at
infinity of `P` has at least one reduced component adjacent to each.

(E.4) All atypical behaviour of `P` at infinity (Euler jumps, vanishing
cycles at infinity of CI-03) is carried by the `Q`-bounded region
`F^{-1}(Delta x {|V| <= R})`, i.e. by the D-type dicriticals, the finite
points of `D` on the line `{U = a}` and the components contracted to them.

Proof of Theorem E. Fix `a_0 in C`, an open disc `Delta` around `a_0`, and
by (D2) an `R` with `T := Delta x {|V| > R}` disjoint from `D`. Then
`F: F^{-1}(T) -> T` is a finite covering of degree `mu` (proper because
`T cap D = empty`, etale by Keller). Since `T` is homotopy equivalent to a
circle, `F^{-1}(T) = union of T_i`, `T_i` connected of degree `n_i`, and each
`T_i` is biholomorphic to `Delta x {0 < |w| < R^{-1/n_i}}` with
`(P, Q) = (a, w^{-n_i})`; write `w = Q^{-1/n_i}`, a holomorphic function on
`T_i`. In a joint resolution `Xbar` put
`U := phi^{-1}(Delta) cap psi^{-1}({|v| > R} cup {oo})`, open in `Xbar`,
`U cap A^2 = F^{-1}(T)`, and `U cap Delta_Xbar` an analytic curve. Every
boundary point of `U` has `psi = oo`: a finite value `(a,v)` of a boundary
point lies in `D cap T = empty`. Let `U_i` be the component of `U`
containing `T_i` (components of `U` correspond to those of `U cap A^2`
because `U cap Delta_Xbar` is nowhere dense). `w` is bounded on `T_i` and
extends holomorphically to `U_i` (Riemann extension across the analytic
curve `U_i \ T_i`), with `w = 0` on `U_i \ T_i`. The map
`rho := (phi, w): U_i -> Delta x {|w| < R^{-1/n_i}}` is holomorphic, proper
(the preimage of a compact `K` is closed in `Xbar`, since `U_i` is cut out by
`phi in Delta`, `|psi| > R` or `psi = oo`, and `K` stays away from the edge)
and biholomorphic over `Delta x {w != 0}`. By Stein factorization and
normality of the target, all fibres of `rho` are connected (Zariski's main
theorem). The curve `U_i \ T_i` maps to `Delta x {0}`; its dicritical pieces
(pieces of components with `phi` nonconstant) map onto `Delta x {0}`, its
other pieces (components with `phi` constant) map to points. Over a generic
`(a,0)` the fibre of `rho` is finite (the set of positive-dimensional fibres
is a proper analytic subset of the disc), hence a single point. Therefore
the union of the dicritical pieces in `U_i` maps injectively onto a dense
subset of `Delta`, so exactly ONE dicritical piece `E_i` lies in `U_i` and
`phi|_{E_i}: E_i -> Delta` is a bijection (proper of degree one).
Now let `E` be any `P`-dicritical along which `Q` has a pole. Then
`psi|_E = oo`, so `E cap phi^{-1}(Delta) subset U cap Delta_Xbar`, and each
connected component of `E cap phi^{-1}(Delta)` is some `E_i`, a section over
`Delta`. Hence `phi|_E` is unramified over `Delta`. As `a_0` was arbitrary,
`phi|_E` is unramified over all of `C`, so `E \ phi^{-1}(oo) -> C` is a
connected finite etale cover of `C`: degree `d_E = 1`. QED.

Proof of (E.1)-(E.4). (E.1): `G_a cap U_i = rho^{-1}({a} x {w != 0})` is one
punctured disc with `Q = w^{-n_i}` for every `a in Delta`, whichever
boundary component (the section `E_i` or an exceptional curve over a point
of it) carries the place. (E.2): `P_oo . E = d_E = 1` and `E` meets
`Lambda_oo` at the unique pole of `phi|_E`, on one component `E'` (SNC), so
`m_{E'} = 1`; in the minimal model no exceptional curve hangs on `E` and the
node `E cap E'` was not blown up (both would create `(-1)`-curves that are
neither dicritical nor `L`), so `E` is a leaf never blown up after its
creation and `E^2 = -1`; adjunction `K . E = -1` gives
`lambda_{E'} = lambda_E - 1 = -n_E - 1`; (A.2) at `E'` (`alpha = -1`,
`beta = -n_{E'}`) reads `-n_E - 1 = -1 - n_{E'} + rho_{E'}`, and the ratio
`(Q/P^{n_{E'}})|_{E'}` has a pole of order `n_E` at `E cap E'`, so it is
nonconstant, `rho_{E'} = 0`, `n_{E'} = n_E`. (E.3): immediate. (E.4):
the family over `Delta` of `G_a cap {|Q| > R}` is trivial by (E.1), and
`G_a cap {|Q| <= R}` is the `mu`-sheeted cover of `{a} x {|v| <= R}` minus
the finitely many points of `D` on the line, with the missing sheets of (B.1).

Hypotheses actually used: `F` etale (Keller); `F` proper over `A^2 \ D`;
(D2), i.e. `D` has no branch at infinity with bounded `U` (from `CHAU04-C2`
after the lawful frame change). Novelty UNRESOLVED: Le--Weber's Corollary
(p. 380 (1)) is a consequence (a pole-type dicritical is never strongly
non-equisingular); the degree-one statement is not in that note.

## 5. Proposition D (the P-only route is refuted; `check_controls.py`)

**Proposition D.** For integers `b, m >= 2` put `P_{b,m} := x + x^{1+bm} y^b`.
Then (i) `P_{b,m}` has no critical points; (ii) the generic fibre is
irreducible, rational, parametrized by `w = x^m y`:
`x = p/(w^b + 1)`, `y = w (w^b+1)^m / p^m`; (iii) its places at infinity are
one pole end of time order `nu = b(m-1) + 1 >= 3` (`w = oo`) and `b` finite
ends of local degree `m` (`w^b = -1`), so (N1)-(N4) all hold (genus 0,
`sum (e-1) = b(m-1) = nu + 0 + 1 - 2`), and the abstract covering data are
permutation-realizable; (iv) `P_{b,m}` is NOT a Jacobian polynomial.

Proof of (iv). The Gelfand--Leray form on the parametrized fibre is
`eta = J dw` with `J = -(w^b + 1)^{m-1}/p^m` (direct differentiation; the
script recomputes `J` and its orders for `(b,m) in {(2,2),(3,2),(2,3),(4,2)}`).
Integrating, `R := int eta = -S(w)/p^m`, `S(w) = int_0^w (t^b+1)^{m-1} dt`,
i.e. in the plane, with `w = x^m y` and `p = x (1 + x^{bm} y^b)`,
`R = - y (S(w)/w) / (1 + x^{bm} y^b)^m`.
`dP ^ dR = -dx ^ dy`, so any polynomial mate satisfies `d(Q + kappa R) ^ dP = 0`,
hence `Q + kappa R = h(P)` with `h in C(p)` (the generic fibre is irreducible,
so the algebraic closure of `C(P)` in `C(x,y)` is `C(P)`). `R` has a pole
along the curve `{1 + x^{bm} y^b = 0}` (a component of the atypical fibre
`P = 0`) as soon as `S(zeta) != 0` for one root `zeta` of `w^b = -1` (then
`ord_zeta S = 0`, pole order `m`; the script verifies that the denominator is
exactly `(1 + x^{bm} y^b)^m` in the four cases), and `R` is regular along
`{x = 0}`; `h(P)` has poles only along whole fibres `{P = p_i}`. A pole of
`h` at `0` leaves a pole along `{x = 0}`, no pole at `0` leaves the pole of
`R`; either way `Q` is not polynomial. QED (for the four verified cases;
for general `(b,m)` under the stated `S(zeta) != 0`).

Consequences. (a) The invariant that CI-04 proposed to compare ("the
invariant forced by a polynomial mate" on the resolution of `P`) is exactly
`(N1)-(N4)` plus Le--Weber's equisingularity of pole-type dicriticals; it is
satisfied by `P_{3,2} = x + x^7 y^3` (`nu = 4`, four-punctured rational
generic fibre, not excluded by `CHAU99-T46` or `AUDIT-OREV87-T11`), so no
P-only infinity invariant of this type can prove the target. (b) What does
exclude `P_{b,m}` is the descent of the fibrewise time to the plane (the AT/R30
polynomiality of the rational time), i.e. joint data. (c) For `P_{b,m}` the
atypical value `0` sits at the pole end (Milnor number of the compactified
fibre at `[0:1:0]` jumps `54 -> 57` for `(7,3)`, hand computation, not
scripted), so Le--Weber's Corollary (1) also excludes these; a P-only
survivor of Le--Weber's conditions would need its atypical behaviour at
D-type ends only. Finding one, or proving none exists, is the P-only test
left open (NON-CLAIMS).

## 6. Hand-derived resolutions used in `check_graph_ledger.py`

`P = x + y^2`: base point `[1:0:0]`, members tangent to `L`; four blow-ups;
tree `L - E2 - E1`, `E2 - E3 - E4`; self-intersections `(-1,-2,-2,-2,-1)`;
`P_oo = 2L + E1 + 2E2 + E3`; `E4` dicritical of degree 1, `lambda = -1`
(pole type, `n = 1`, `mu = 1`), attached to the reduced component `E3`
(Theorem E.2 confirmed). `P = x + x^2 y`: base points `[1:0:0]` (smooth,
contact 3) and `[0:1:0]` (cusp); tree `L - E1 - E2 - E3` and
`L - E1' - E3' - E2'`; self-intersections `(-1,-2,-2,-1;-3,-1,-2)`;
`P_oo = 3L + 2E1 + E2 + E1'`, `E2'` vertical over `P = 0` (bamboo);
dicriticals `E3` (`lambda = +1`, D type, `e = 1`) and `E3'` (`lambda = -1`,
pole type, `n = 1`, degree 1). Solving the tree system reproduces these
`lambda_E`, the intersection matrices have determinant `+-1`, and the
Gelfand--Leray valuations give `c = -lambda_E` at both places (PASS).

## SCOPE

Theorems A, B, Lemma C, Theorem E: every polynomial Keller pair on `A^2`
with `deg P, deg Q >= 2` (all `mu >= 1`, no genericity, complete `D`), after
the lawful linear source frame change needed for `CHAU04-C2`. They exclude
no member; they constrain the class: quantifier coverage is "a structural
condition on the entire universal producer" (pole sections, reduced
components of `P_oo`, `Q`-bounded localization of all infinity topology), not
a removed subclass. Proposition D: four explicit polynomials (and the
family `P_{b,m}` under `S(zeta) != 0`).

## CONSUMER

1. `R19_FIBRE_AT_INFINITY` (OPEN): the pole branches of `{P = a}` are, for
   every `a`, the `b_p` pole sections with orders `(n_E)`, `sum n_E = mu`;
   with `CHAU99-THMA`, a counterexample has `b_p >= 2` sections. This answers
   the node's "pole behaviour" question at author level.
2. CI-03 (retired) and the CT/EN lanes: (E.4) localizes every vanishing
   cycle at infinity of `P` to the `Q`-bounded region; the end topology of
   `G_a` at its pole ends is the trivial `b_p`-component family with cycle
   lengths `n_E` (CI-03 dictionary `a_xi = n_E`).
3. H_B (`hb-universal`): (B.1) `m_{(a,v)} = sum_{beta over v} e_beta` and
   `sum_v m_{(a,v)} = mu - chi(G_a)` for EVERY line, tying the residue gate's
   missing-sheet counts to the atypical-value structure; the P-only
   negative control `P_{3,2}` is a stress test for any proposed all-source
   exclusion that only uses generic-fibre or resolution data.
4. CI-07: the resonance ledger `(rho_E)` of (A.2) is the exact joint
   polar/Puiseux object; its first entry is the leading-form relation.

## MUTATION CONTROLS (executed, `receipt.txt`)

* Keller hypothesis dropped (`F_2`, Jacobian nonconstant): `div(dP ^ dQ)`
  acquires interior components, `P` has critical points; the dictionary
  (A.1)/(A.4) fails (local mutation with an interior zero curve gives fibre
  order `j+1 != lambda_E`).
* Plane hypothesis dropped (localized Keller on `G_m x A^1`): `D` contains
  the vertical line `U = 0`, (D2) fails, and the conclusion of Theorem E
  fails (`phi|_{y=oo}` has degree `a >= 2`); the fibre ledger stays
  consistent with `c = a` components.
* Sharp boundary of the budget: `x + x^k y` has `e = nu` exactly.
* `lambda_E = 0` realized: `y + x^2 y^2` (simple pole of the time form).
* All ledgers satisfied but no mate: `P_{b,m}` (the decisive control).

## RESIDUAL

Strongest surviving class after this note: Keller pairs `(P,Q)`, `mu >= 4`,
such that on a joint SNC resolution

    (R1) the P-dicriticals split into b_p >= 2 pole SECTIONS E_i
         (lambda = -n_i, sum n_i = mu, each attached to a reduced component
         of P_oo with the same Q-pole order) and D-type dicriticals E_j
         (lambda = e_j in [1, mu-1], degree d_j = f_j deg_V(h_j), meeting
         Lambda_oo only at corner components), with
         sum_j d_j (e_j - 1) = mu + 2g + b_p - 2  (g >= 2 after Kaliman's
         reduction, FRIEDLAND99-C52);
    (R2) every component E satisfies lambda_E = alpha_E + beta_E + rho_E with
         the resonance criterion of (A.2), lambda_E fixed by the tree;
    (R3) all atypical values of P arise in the Q-bounded region, from the
         degeneration of the covering data of G_a -> {U = a} at the points
         of D on the line (missing sheets m_{(a,v)} = sum e_beta);
    (R4) the fibrewise time R (unique up to C(P)) is regular on A^2.

The first unsupported implication is: (R1)-(R4) are jointly impossible.
(R1)-(R3) alone are satisfiable by actual critical-point-free polynomials
(Proposition D), so the missing bridge must use (R4) or the joint resonance
ledger (R2) along the corner subtree, i.e. the Abhyankar--Moh/approximate-root
information, not a topological invariant of `P` alone.

## NON-CLAIMS

* No exclusion of any Keller pair with `mu > 1` is claimed; JC2 remains OPEN.
* Theorem E is not independently reviewed; novelty UNRESOLVED (its
  corollary is Le--Weber's Cor. p. 380 (1); the degree-one statement was
  not found in the local literature, but Chau 1999 Thm A and Orevkov 1987
  were not re-read for it).
* No claim that pole sections force `b_p <= 1` or any bound on `mu`.
* No claim about D-type dicriticals beyond (A.3)/(A.4)/Lemma C; in
  particular no degree or index bound for them (Le--Weber's degree-one
  criterion is an unverified import, not used).
* Neumann--Norbury/Fourrier link-at-infinity classifications were NOT
  imported (no local text); nothing here uses them.
* The `(E.2)` self-intersection statement holds only in the minimal
  compactification; `(E.1)`, `(E.3)`, `(E.4)` do not depend on minimality.
* Proposition D is proved for four `(b,m)` and conditionally in general;
  no claim that a critical-point-free `P` survives Le--Weber's full Corollary.
* The registry caveat on `LEWEBER94-HYP` ("no critical point is strictly
  stronger than Keller") is inaccurate: Keller forces `dP != 0` everywhere,
  and Le--Weber say so on p. 375. Reported, not edited.
