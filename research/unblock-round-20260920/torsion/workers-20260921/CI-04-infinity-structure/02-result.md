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

(A.4) Fibre dictionary at generic points. Let `p in E` be a smooth point of
`Delta` at which `phi|_E` is unramified and `phi(p) = a`. Then `(P - a, t)`
are local coordinates, `Gbar_a` is smooth and transverse to `E` at `p`, and
the generic local orders are as follows. On a pole-type component, the pole
order of `Q|_{G_a}` is `n_E = -lambda_E`; on a D-type component, put
`e_p := ord_t(Q|_{P=a} - Q(p))`. The coefficient of `dP ^ dQ` has the
generic form `t^{lambda_E - 1}` times a unit, so `e_p = e_E = lambda_E`
outside a finite exceptional subset of `E`. At a special smooth point the
normal coefficient can vanish and `e_p > e_E` even without a boundary
crossing; the local order `e_p` is the one used there. At points where
`phi|_E` ramifies or several boundary components meet, the orders are the
local intersection numbers of `Gbar_a` with the polar divisor of `Q`,
respectively with `Qbar^{-1}(v)`, summed over the branches of `Gbar_a` at `p`.
The generic version is the one used in (B.3) and Riemann--Hurwitz. Mutation: a
local model whose `dP ^ dQ` coefficient vanishes on an interior curve
(non-Keller) has fibre order `j+1 != lambda_E = 1` (script, PASS).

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
points of `E cap Lambda_oo` where `phi = oo`. As sets,
`{psi = oo} cap E = {phi = oo} cap E`, so `E` meets the `P`-polar tree only at corner components
(both `P` and `Q` polar). Proof: if `p in E` had `phi(p) = a in C` and
`psi(p) = oo`, then points of `E` near `p` would have finite values
`(a', v')` with `|v'|` arbitrarily large and `a'` near `a`; every finite
`Fbar`-value of a boundary point lies in `D` (it is a limit of `F` along a
sequence going to infinity), contradicting (D2). For the converse inclusion we
must use the full transported `CHAU04-C2` branch statement, not D2 alone:
every branch of `D` at infinity has `U ~ c V^{d/e}` with `c != 0` and both
coordinates unbounded. Thus a boundary point with `phi = oo` and finite
`psi` would give an escaping branch with `|U| -> oo` but bounded `V`, which
is impossible. Since the source shear transports both coordinates and the
Jacobian relation, this invocation is in the same Chau frame. Hence the set
equality holds. At a point of `E cap Lambda_oo`, SNC puts the adjacent
component of `Lambda_oo` through the point; because `E` is not itself polar,
that point is a corner for the two polar divisors.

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
the only `(-1)`-curves are dicriticals and possibly `L`) `E` is a leaf. If
`j >= 0` is the number of node blow-ups after `E`'s creation, then
`lambda_{E'} = -(j+1) n_E - 1`, and `Q` has a pole along `E'` of order
`n_{E'} = (j+1) n_E + rho_{E'} >= n_E`. No equality of the two pole orders
or nonresonance of `E'` is claimed in general. In the reduced-node case
`j = 0`, `rho_{E'} = 0` precisely when no level curve of `Q` closes through
`E cap E'`.

(E.3) With `CHAU99-THMA` (a counterexample has at least two poles of `Q` on
`{P = 0}`): a counterexample has `b_p >= 2` pole sections, and the fibre at
infinity of `P` has at least one reduced component adjacent to each.

(E.4) For every relatively compact disc `Delta` in the finite `P`-line, choose
`R` from (D2) so that `D cap (Delta x {|V| > R})` is empty. Over this disc,
all atypical behaviour of `P` at infinity (Euler jumps, vanishing cycles at
infinity of CI-03) is carried by the `Q`-bounded region
`F^{-1}(Delta x {|V| <= R})`, i.e. by the D-type dicriticals, the finite
points of `D` on the lines `{U = a}` for `a in Delta`, and the components
contracted to them. This is a local-in-`a` statement; it is not a global
fibration over all of `C` or a vanishing-cycle classification by itself.

Proof of Theorem E. Fix `a_0 in C` and a relatively compact open disc `Delta`
around `a_0`. By (D2), after shrinking `Delta` if needed, choose `R` with
`T := Delta x {|V| > R}` disjoint from `D`. Then
`F: F^{-1}(T) -> T` is a finite covering of degree `mu` (proper because
`T cap D = empty`, etale by Keller). Since `T` is homotopy equivalent to a
circle, `F^{-1}(T) = union of T_i`, `T_i` connected of degree `n_i`, and each
`T_i` is biholomorphic to `Delta x {0 < |w| < R^{-1/n_i}}` with
`(P, Q) = (a, w^{-n_i})`; write `w = Q^{-1/n_i}`, a holomorphic function on
`T_i`. In a joint resolution `Xbar` put
`W_R := {|v| > R} cup {oo} subset P^1` and
`U := phi^{-1}(Delta) cap psi^{-1}(W_R)`, open in `Xbar`,
`U cap A^2 = F^{-1}(T)`, and `A := U cap Delta_Xbar` an analytic curve.
Every point of `A` has `psi = oo`: a finite value `(a,v)` of a boundary point
would lie in `D cap T = empty`.

We use the standard path-avoidance lemma: if `M` is a connected complex
manifold and `A` is a proper closed analytic subset, then any two points of
`M \ A` can be joined by a path avoiding `A`; perturb a piecewise smooth
path to be transverse to `A`, whose real codimension is at least two. Apply
this to each connected component `U_i` of `U`. Its complement
`U_i \ A = U_i cap A^2` is connected, so it is exactly one `T_i`; hence
the components of `U` and `F^{-1}(T)` correspond.

The bounded function `w` on `T_i` extends holomorphically to `U_i` by the
Riemann extension theorem across the analytic curve `U_i cap A`. In a target
coordinate `z = 1/psi` near infinity, `z = w^{n_i}` on `T_i`; the identity
extends, so `w = 0` on `U_i cap A`. The map
`rho := (phi, w): U_i -> Delta x {|w| < R^{-1/n_i}}` is therefore holomorphic
and biholomorphic over `Delta x {w != 0}`.

It is proper by a sequential argument. Let `K` be compact in the target and
let `p_l` be a sequence in `rho^{-1}(K)`. A subsequence converges in the
compact surface `Xbar` to `p`. Its `phi`-coordinate remains in `Delta`. If
the limiting `w` is nonzero, `psi = w^{-n_i}` gives a finite value with
`|psi| > R`; if the limiting `w` is zero, the identity `1/psi = w^{n_i}`
and continuity to `P^1` give `psi = oo`. Thus `p in U`; because `U_i` is a
connected component and hence closed in `U`, `p in U_i`. The extended
`(phi,w)` map then gives `rho(p) in K`, so `rho^{-1}(K)` is closed in the
compact `Xbar` and is compact.

Stein factorization gives `U_i -> Z -> Delta x {|w| < R^{-1/n_i}}`, with the
first map having connected fibres and the second finite. The second map is
finite birational because `rho` is biholomorphic over `w != 0`; the target is
normal, so analytic Zariski's main theorem makes it an isomorphism. Hence all
fibres of `rho` are connected. The central fibre is finite for generic `a`:
only finitely many constant-`phi` boundary components can contribute a
positive-dimensional fibre, and each dicritical meets a generic `phi`-fibre
in finitely many points. A generic central fibre is therefore one point.
Consequently exactly one dicritical piece `E_i` lies in `U_i`, and
`phi|_{E_i}: E_i -> Delta` is a degree-one proper map.
Now let `E` be any `P`-dicritical along which `Q` has a pole. Then
`psi|_E = oo`, so `E cap phi^{-1}(Delta) subset U cap Delta_Xbar`, and each
connected component of `E cap phi^{-1}(Delta)` is some `E_i`, a section over
`Delta`. Hence `phi|_E` is unramified over `Delta`. As `a_0` was arbitrary,
`phi|_E` is unramified over all of `C`, so `E \ phi^{-1}(oo) -> C` is a
connected finite etale cover of `C`: degree `d_E = 1`. QED.

Proof of (E.1)-(E.4). (E.1): `G_a cap U_i = rho^{-1}({a} x {w != 0})` is one
punctured disc with `Q = w^{-n_i}` for every `a in Delta`, whichever
boundary component (the section `E_i` or an exceptional curve over a point
of it) carries the place. (E.2): `P_oo . E = d_E = 1`, so the unique pole of
`phi|_E` lies on exactly one component `E'` of `Lambda_oo` (SNC), and its
local contribution gives `m_{E'} = 1`. To pass from a joint resolution to the
minimal `P`-model, contract the `P`-constant vertical `(-1)`-curves created
by resolving the other coordinate; this does not create a new `P`-dicritical.
A branch hanging from `E` at a finite `phi`-value contains neither a polar
component nor a dicritical, so its last curve would be a contractible
vertical `(-1)`-curve. Minimality therefore makes `E` a leaf. Let `j >= 0`
count the node blow-ups after `E`'s creation, so `E^2 = -(j+1)` in the
resulting minimal model. Adjunction gives
`lambda_{E'} = -(j+1) n_E - 1`. At `E'`, `alpha = -1`; `beta_{E'}` cannot be
nonnegative because (A.2) would then give `lambda_{E'} >= -1`, whereas
`lambda_{E'} <= -2`. Thus `Q` has a pole of order `n_{E'} >= 1`, and (A.2)
gives
`n_{E'} = (j+1) n_E + rho_{E'} >= n_E`.
When `j = 0`, the ratio `(Q/P^{n_{E'}})|_{E'}` has a pole at the node exactly
when no level curve of `Q` closes through `E cap E'`; this is the
`rho_{E'} = 0` case. In general no equality of pole orders or nonresonance is
claimed. (E.3): immediate. (E.4): for each chosen `Delta` and `R`, the
family over `Delta` of `G_a cap {|Q| > R}` is trivial by (E.1), and
`G_a cap {|Q| <= R}` is the `mu`-sheeted cover of `{a} x {|v| <= R}` minus
the finitely many points of `D` on the line, with the missing sheets of (B.1).

Hypotheses actually used: `F` etale (Keller); `F` proper over `A^2 \ D`;
(D2), i.e. `D` has no branch at infinity with bounded `U` (from `CHAU04-C2`
after the lawful frame change). Novelty UNRESOLVED: Le--Weber's Corollary
(p. 380 (1)) is a consequence (a pole-type dicritical is never strongly
non-equisingular); the degree-one statement is not in that note.

## 5. Proposition D (the generic P-only ledger route is refuted; `check_controls.py`)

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
`P = 0`). For every root `zeta^b = -1`, polynomial integration along the
segment `t = zeta u` gives
`S(zeta) = zeta int_0^1 (1 - u^b)^{m-1} du != 0` for `b,m >= 2`: the
integrand is positive on `0 <= u < 1` and is not identically zero. Thus
`ord_zeta S = 0`, the pole order of `R` along each such component is `m`, and
the displayed denominator is exactly `(1 + x^{bm} y^b)^m` (the script checks
four sample pairs). The numerator is regular along `{x = 0}` because
`S(w)/w` is a polynomial. Finally, `h(P)` has poles only along whole fibres
`{P = p_i}`. A pole of `h` at `0` leaves a pole along `{x = 0}`, while no pole
at `0` leaves the pole of `R` along `1 + x^{bm} y^b = 0`; a pole at any other
value creates a pole along a fibre where `R` is regular. In every case `Q`
is not polynomial. This proves (iv) for all `b,m >= 2`.

Consequences. (a) The generic resolution ledger `(N1)-(N4)` is satisfied by
`P_{3,2} = x + x^7 y^3` (`nu = 4`, four-punctured rational generic fibre,
not excluded by `CHAU99-T46` or `AUDIT-OREV87-T11`). Therefore the
`(N1)-(N4)`/generic-ledger-only route cannot prove the target. This does not
refute stronger P-only conditions: the atypical value `0` for `P_{b,m}` sits
at the pole end (the Milnor number of the compactified fibre at `[0:1:0]`
jumps `54 -> 57` for `(7,3)`, hand computation, not scripted), and
Le--Weber's Corollary (1) also excludes these examples. (b) What does exclude
`P_{b,m}` is the descent of the fibrewise time to the plane (the AT/R30
polynomiality of the rational time), i.e. joint data. (c) A P-only survivor
of Le--Weber's full conditions would need its atypical behaviour at D-type
ends only. Finding one, or proving none exists, remains open (NON-CLAIMS).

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
a removed subclass. Proposition D: the family `P_{b,m}` for all `b,m >= 2`;
the scripts cover four sample pairs.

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

Strongest surviving conditional class after this note: Keller pairs `(P,Q)`,
`mu >= 4`, such that on a joint SNC resolution

    (R1) the P-dicriticals split into b_p >= 2 pole SECTIONS E_i
         (lambda = -n_i, sum n_i = mu, each attached to a reduced component
         of P_oo whose adjacent Q-pole order satisfies n_{E_i'} >= n_i) and
         D-type dicriticals E_j
         (lambda = e_j in [1, mu-1], degree d_j = f_j deg_V(h_j), meeting
         Lambda_oo only at corner components), with
         sum_j d_j (e_j - 1) = mu + 2g + b_p - 2. The clause `g >= 2` is
         available only after a separate Kaliman target reduction and
         FRIEDLAND99-C52 in that changed degree frame, not as a literal-source
         hypothesis here;
    (R2) every component E satisfies lambda_E = alpha_E + beta_E + rho_E with
         the resonance criterion of (A.2), lambda_E fixed by the tree;
    (R3) for every relatively compact disc Delta in the finite P-line, all
         atypical values visible over Delta outside the high-Q product lie in
         the Q-bounded region, from degeneration of the covering data of
         G_a -> {U = a} at points of D on those lines (missing sheets
         m_{(a,v)} = sum e_beta);
    (R4) the fibrewise time R (unique up to C(P)) admits a representative
         regular on A^2 after adding h(P). This is the source-faithful mate
         condition, not an independent consequence of the infinity ledger.

The first unsupported implication is the joint incompatibility of (R1)-(R4).
The actual polynomials in Proposition D satisfy the generic P-only ledger
`(N1)-(N4)` but have no mate, so they refute the generic-ledger-only route;
they do not realize the full source-and-mate residual. The missing bridge must
use the source-faithful condition (R4) together with the joint resonance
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
* In `(E.2)` only the reduced adjacent component, leaf statement, and order
  inequality `n_{E'} >= n_E` are claimed; `E^2 = -1`, equality of orders, and
  nonresonance are not claimed without the extra reduced-node hypothesis.
  `(E.1)`, `(E.3)`, `(E.4)` do not depend on the minimal model.
* Proposition D is proved for all `b,m >= 2`; the scripts cover four sample
  pairs, and no claim is made that a critical-point-free `P` survives
  Le--Weber's full Corollary.
* The registry caveat on `LEWEBER94-HYP` ("no critical point is strictly
  stronger than Keller") is inaccurate: Keller forces `dP != 0` everywhere,
  and Le--Weber say so on p. 375. Reported, not edited.
