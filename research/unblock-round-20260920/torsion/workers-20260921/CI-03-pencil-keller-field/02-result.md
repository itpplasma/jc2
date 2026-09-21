# Result: the Keller field on pencil fibres carries exactly the source-Euler information; the flow is never complete for mu>1

Fable/Claude worker (Opus 5), 21 September 2026. **AUTHOR-PROOF / EVIDENCE;
not independently reviewed; no promotion.** Base `5e1c0e50`. Scripts
`fibre_identity_check.sage`, `pencil_bookkeeping.py`; runs in `receipt.txt`.

Status in one line: the target's positive version is REFUTED as a mechanism
(bridge (B0) of 01 fails exactly: Theorem 1(d)); the total information of the
Keller field on all pencil fibres is one scalar identity, and that identity
is the reviewed source-Euler formula C/31 (2) (Theorem 2, Proposition 3).
No new exclusion; one exact dictionary and two sign corollaries are recorded
as consequences of C/31, not as new theorems.

Notation as in 01. For a point `p=(v,c) in D` put `delta(p)=mu-#F^{-1}(p)>0`
(escape number). For a component `C_i` of `D`, `C_i~` is its normalization
(a smooth affine curve) and `l_i` the escape number at a generic point of
`C_i`; `r_i=mu-l_i` (retained sheets; `d_i` in C/31). At `p in Sing(D)`,
`Br(p)` is the set of analytic branches of `D` at `p`, `b(p)=|Br(p)|`, and
`l_beta=l_i` for the component containing `beta`.

## Theorem 1 (fibrewise Keller-field identity; author proof)

Let `c in C` with `L_c` not contained in `D` (for `mu>1` this holds for all
`c`: CHAU04-T1 via the interface Lemma 3 gives every component positive
`v`-degree; elementary alternative in (d)). Let `Gamma` be a connected
component of `G_c`, `Gamma-bar` its smooth completion, and let
`P-bar:Gamma-bar -> P^1` extend `P`. Call a place `xi` at infinity of
`Gamma` *proper* if `P-bar(xi)=infinity`, with `a_xi=-ord_xi P >= 1`, and
*nonproper* if `P-bar(xi)=v` is finite, with `b_xi=ord_xi(P-v) >= 1`. Then:

(a) `V|_Gamma` extends to a meromorphic vector field on `Gamma-bar` with
    divisor `sum_proper (a_xi+1) xi - sum_nonproper (b_xi-1) xi`; it has
    no zero or pole on `Gamma`. In particular `V` is holomorphic across a
    puncture iff that puncture is nonproper with `b_xi=1`, and `V` vanishes
    exactly at the proper punctures (order `a_xi+1 >= 2`).

(b) `chi(Gamma) = sum_proper a_xi - sum_nonproper b_xi`, equivalently
    `2g(Gamma)-2 = sum_nonproper (b_xi-1) - sum_proper (a_xi+1)`.

(c) For the whole fibre: `sum_{Gamma} sum_proper a_xi = mu`; for every
    `v` with `(v,c) in D`, `sum_{xi nonproper over v} b_xi = delta(v,c)`;
    hence
        chi(G_c) = mu - E(c),   E(c) := sum_{v : (v,c) in D} delta(v,c).
    Moreover the nonproper places of `G_c` over `(v,c)` are in bijection
    with the cycles of the permutation `rho(gamma_{v,c})` on the `delta(v,c)`
    escaping sheets, where `gamma_{v,c}` is a small loop of `L_c` around
    `v` and `rho:pi_1(A2\D) -> S_mu` is the covering representation; `b_xi`
    is the cycle length.

(d) The flow of `V` on `G_c` (complex time) is complete iff `L_c cap D` is
    empty. If `mu>1` this never holds: the flow of the Keller field is
    incomplete on every fibre of every member `Q_lambda` of the pencil.

Proof. `dQ != 0` on `A2`, so `G_c` is smooth and `V` is tangent to it and
nowhere zero. `dP(V)=kappa`, so on `Gamma` the holomorphic 1-form `dP` has
no zero and `V = kappa (dP)^{-1}` as a section of the tangent bundle. On
`Gamma-bar` the meromorphic vector field dual to the meromorphic 1-form
`dP` has divisor `-div(dP)`. At a proper place `ord_xi dP = -a_xi-1`; at a
nonproper place `ord_xi dP = ord_xi d(P-v) = b_xi-1`. This is (a).
`deg div(dP) = 2g-2` and `dP` has no affine zero, so
`sum_nonproper (b_xi-1) - sum_proper (a_xi+1) = 2g-2`; adding
`p = p_proper + p_nonproper` gives (b). (Equivalently: Riemann--Hurwitz for
`P-bar` of degree `sum_proper a_xi`, unramified on `Gamma`.)
For (c): for generic `v` the point `(v,c)` is off `D` (finite intersection),
so `#F^{-1}(v,c)=mu`; the fibre of `P-bar` over such `v` is `G_c cap {P=v}`
with all multiplicities one, so `sum_Gamma deg P-bar|_Gamma = mu`. For any
finite `v`, the fibre of `P-bar` over `v` has degree `mu` and consists of
`#F^{-1}(v,c)` simple affine points plus the nonproper places over `v`
with multiplicities `b_xi`; so `sum b_xi = mu-#F^{-1}(v,c) = delta(v,c)`,
which is `0` iff `(v,c)` is off `D`. Summing (b) over components gives
`chi(G_c)=mu-E(c)`. The covering `P: G_c \ P^{-1}(D_c) -> C \ D_c` is the
restriction of `F` over `L_c`, of degree `mu`; over a punctured disk about
`v` it splits into the `#F^{-1}(v,c)` sheets that extend across `(v,c)`
(fixed by `gamma_{v,c}`) and the escaping sheets, on which the cycles of
`rho(gamma_{v,c})` are the punctures, a cycle of length `b` being the
puncture `z -> z^b` with `ord(P-v)=b`. This is the bijection in (c).
For (d): integral curves of `V` are the lifts under `P|_Gamma` of the
lines `P(z)+kappa t`; they exist for all `t` iff every such lift exists,
iff `P|_Gamma` is a covering of `C`, iff `Gamma` has no nonproper place,
iff (by (c)) `L_c cap D` is empty. If some `L_c` missed `D`, `P:G_c -> C`
would be a finite etale covering, so `G_c` would be `mu` disjoint copies of
`C`; `Q` is primitive (`dQ != 0` forbids `Q=h(Q_0)`, `deg h>=2`), so its
generic fibre is connected (Bertini--Stein), and `mu=1`. QED.

Executed checks (`fibre_identity_check.sage`, exact function-field
computation over `Q` or `Q(w)`): (a)--(c) hold on the automorphism control
and on every component of every tested fibre of the non-Keller controls
`W_2, W_3, F_2, L_2, L_3`, a genus-one fibre, and fibres with two nonproper
places and with `b=2`, provided the ramification term `R_fin` of `P|Gamma`
is added: `chi(Gamma) = sum a - sum b - R_fin`. `R_fin=0` exactly when the
Jacobian does not vanish on `Gamma` (Keller fibres; the `c=0` components of
`W_a`; the `L_a` fibres); `R_fin=1` on every generic fibre of `W_a` and
`F_2` (the fold curve meets each fibre once). The non-reduced fibre `Q=0`
of `F_2` has `sum deg P = 3 != mu = 9`: where `V` vanishes on a fibre, (c)
fails. Output: `ALL_FIBRE_IDENTITIES_PASS`.

## Theorem 2 (pencil integration = C/31 (2); author proof)

Let `X` be a connected complex surface, `F: X -> A2` a local biholomorphism
which is a finite covering of degree `mu` over `A2 \ D` (with
`D={y:#F^{-1}(y)<mu}` a closed curve, no isolated points; for a Keller map
`X=A2`), and assume the *no-isolated-escape* property: a section of `F`
over a punctured ball `B \ {p}` extends over `p` (true for `X=A2` by
Hartogs; C/31 proves it for affine `X` inside the finite normalization).
Then

  (i)  `delta` is constant (`= l_i`) on `C_i \ Sing(D)` for each component;
  (ii) the pencil identity: for every `c`, `chi(G_c) = mu - E(c)` with
       `E(c) = sum_{p in D cap L_c} delta(p)`, and, writing `i(beta,L_c)`
       for the intersection multiplicity of a branch with the line,
       `E(c)-E_gen = sum_{p in D cap L_c} [ delta(p) - sum_{beta in Br(p)} l_beta i(beta,L_c) ] - sum_i l_i sum_{xi} e_xi`,
       the last sum over places `xi` at infinity of `C_i~` at which `v`
       tends to the finite value `c` (`e_xi = ord_xi(v-c)`; empty for a
       Keller divisor, whose components have `v -> infinity` at their
       unique place at infinity by CHAU04-T1); the bracket vanishes at
       smooth points met transversally;
  (iii) integrating over the pencil (Euler additivity of `Q: X -> C`,
       assumed a locally trivial fibration off a finite set -- classical
       for `X=A2`, an added hypothesis for general `X`, and unnecessary on
       the stratified route -- plus Riemann--Hurwitz for `v|_{C_i~}`)
       gives the general-source identity

       chi(X) = mu - sum_i l_i chi(C_i~) - sum_{p in Sing D} ( delta(p) - sum_{beta in Br(p)} l_beta ).   (*)

  For `X=A2` (Keller), `chi(X)=1` and (*) is literally C/31's identity (2)
  with `d_i=mu-l_i`, `n_q=mu-delta(q)`, `chi(D_i^o)=chi(C_i~)-#Br_i(S)`.

Proof. (i): Let `p` be a smooth point of `D` on `C_i` and `B` a small ball.
Sheets of `F^{-1}(B\D)` with nontrivial meridian monodromy escape along
all of `B cap D`. A sheet with trivial monodromy is a section `s` over
`B\D`; it is bounded near `p` (then extends, Riemann) or unbounded. If it
extends near all points of `(B cap D)\{p}` it is a section over `B\{p}`
and extends over `p` by hypothesis; if it extends near `p` it extends
nearby. So the set of points of `C_i\Sing(D)` where a given transported
section extends is open and closed in the connected curve `C_i\Sing(D)`,
and `delta` is constant there. (ii): the first identity is Theorem 1(c)
verbatim (its proof used only the covering over `A2\D`). For the second,
`sum_{p in D cap L_c} sum_{beta at p, beta subset C_i} i(beta,L_c) = n_i - sum_{xi over c} e_xi`
with `n_i := deg(v-bar|_{C_i~})` (affine intersections of `L_c` with `C_i`
lose the places at infinity of `C_i~` over `c`), and `E_gen = sum_i n_i l_i`
by (i). (iii): Euler additivity
for the polynomial map `Q: X -> C` with finite atypical set `Bif`:
`chi(X) = chi(G_gen) + sum_{c in Bif} (chi(G_c)-chi(G_gen)) = mu - E_gen - sum_c (E(c)-E_gen)`,
the sum extending over all `c` since the summand is `0` off `Bif`.
Substituting (ii) and regrouping by points of `D`:
`sum_c (E(c)-E_gen) = - sum_i l_i sum_{affine branches beta of C_i} (i(beta,L)-1) + sum_{p in Sing D} (delta(p) - sum_beta l_beta) - sum_i l_i sum_{xi finite-valued at infinity} e_xi`
(smooth points contribute `l_i(1-i(beta,L))`). Riemann--Hurwitz for
`v-bar: C_i~-bar -> P^1` of degree `n_i`: the poles contribute
`n_i - p_pole`, the finite-valued places at infinity contribute
`sum_xi (e_xi-1)`, so with `chi(C_i~) = 2-2g_i-p_pole-p_finite`,
`sum_{affine beta} (i(beta,L)-1) = n_i - chi(C_i~) - sum_xi e_xi`. The
asymptotic-value terms cancel and
`chi(X) = mu - sum_i n_i l_i + sum_i l_i (n_i - chi(C_i~)) - sum_p(...)`,
which is (*). The direct stratification `X = F^{-1}(A2\D) u F^{-1}(D_reg) u F^{-1}(Sing D)`
(C/31's route) gives the same identity without the fibration theorem. QED.

Executed checks (`pencil_bookkeeping.py`, exact Groebner fibre counts):
(*) holds with `chi(X)=0` for `L_2, L_3` on `X=C* x C` (`D={u=0} ~ A1`,
`l=a`, `r=0`) and with `chi(X)=1` for `W_2, W_3` on `X = A2 \ (fold curve C*)`
(`D=\{u=0\} u \{u((a+1)v/a)^a=-1/(a+1)\}`, `l_1=a`, `r_1=1`, `l_2=2`,
`chi(C_2~)=0`, no singular points). The Keller specialization
`mu-1 = l chi(D)` FAILS on `L_a` (`a-1 != a`): the plane enters (*) only
through `chi(X)=1`. Output: `ALL_STRATIFIED_CHECKS_PASS`.

## Proposition 3 (exact obstruction to the pencil/vanishing-cycle mechanism)

Let `rho: pi_1(A2\D) -> S_mu` be the covering representation of a Keller
map, `E_beta` the escaping-sheet sets along the branches of `D` (transported
to a base fibre), and `beta_lambda` the braid monodromy of `D` with respect
to the pencil of lines `v+lambda u = c`. Then every invariant of the pair
`(G_c^lambda, V_lambda)` -- genus, proper and nonproper places with their
`a_xi, b_xi`, the divisor of `V_lambda`, the translation structure
`(G_c, dP)`, the monodromy of `Q_lambda` on `H_1(G_c)` and its action on
finite and infinity vanishing cycles at an atypical value -- is a function
of `(rho, {E_beta}, beta_lambda)` alone. Conversely every triple realized
by SOME connected surface `X` with a local biholomorphism `F: X -> A2` as in
Theorem 2 produces the same fibrewise data. The only constraint the whole
pencil mechanism imposes on the plane source is therefore Theorem 2's
scalar `chi(X)=1`, i.e. C/31 (2).

Proof. `G_c` is the covering of `L_c \ D_c` given by `rho` restricted to
`pi_1(L_c \ D_c)`, with the retained sheets filled at the points of `D_c`
(Theorem 1(c)); `V=kappa (dP)^{-1}` is the pullback of `kappa d/dv`; `dP`
is the pullback of the exact form `dv`, so all absolute periods of `dP` on
`G_c` vanish and the relative periods between nonproper punctures are the
differences `v_i - v_j` of points of `D_c`. There are no finite critical
points, so a value `c_0` is atypical only when `D_c` degenerates
(tangency of `L_{c_0}` with a smooth branch, or a singular point on
`L_{c_0}`), and the monodromy of `Q` around `c_0` is the Hurwitz action of
`beta_lambda` on the covering data of the line. The flow of `V` is not a
self-map of `G_c` for `mu>1` (Theorem 1(d)), so it induces nothing on
`H_1(G_c)` or on vanishing cycles: the "flow-invariance" premise of the
intuitive argument is empty. The converse is the definition of the data.
QED.

Dictionary (exact, from Theorem 1): proper puncture of `G_c` = cycle of
`rho(loop around all of D_c)`, `a_xi` = cycle length, `V` vanishes there
to order `a_xi+1`; nonproper puncture over `(v,c)` = cycle of
`rho(gamma_{v,c})` on the escaping sheets, `b_xi` = cycle length, `V` has a
pole of order `b_xi-1`; `V` holomorphic and nonzero at a puncture iff that
puncture is a missing unramified singleton (repository term).

## Corollary 4 (consequences of C/31 (2) re-derived; NOT claimed new)

Assume `D` irreducible with normalization `A1` (interface Lemma 3,
CHAU04-T1), `l` and `r=mu-l` its generic escape/retained numbers.

(a) `mu-1 = l + sum_{p in Sing D} (delta(p) - b(p) l)`, and `r >= 1`:
    if `r=0` then `delta = mu` on `D` and (a) reads `mu sum_p (b(p)-1) = 1`,
    impossible for `mu>1`. So `F(A2)` contains the generic point of `D`.
(b) At an ordinary node, C/31 (1) gives `delta(p)-2l = -|E_1 cap E_2| in [-l,0]`;
    at a unibranch singular point `delta(p)-l = r - #F^{-1}(p) in [0,r]`.
    Hence: if every singular point of `D` is an ordinary node, then `r=1`
    and the escaping sets of the two branches are disjoint at every node;
    if every singular point is unibranch, `sum_p #F^{-1}(p) = (|Sing D|-1) r + 1`,
    so a single unibranch singularity carries exactly one source point.
(c) `D` is singular: for smooth `D`, (a) gives `mu-1 = l chi(D)`, so
    `chi(D)>=1`, `D ~ A1`; by Abhyankar--Moh--Suzuki (classical, not
    re-read here) `D` is a coordinate line, `pi_1(A2\D)=Z`, the connected
    `mu`-sheeted cover is cyclic with no fixed sheet, `r=0`, contradicting
    (a). This recovers the irreducible case of CHAU07-LINECOMP.

These follow from the reviewed C/31 (1)--(2); the coordinator should check
(b) against the closed nodal/cuspidal sector C/127--128 before recording
anything. Remark for the H_B review: equating (a) with the AUTHOR identity
(G) of `hb-universal-87a96fd9-astra` gives the exact relation
`B = I J - (c - k) - sum_{p in Sing D} (delta(p) - b(p) l)`; a reviewer of
(G) can test the packet's explicit `B` against this expression.

## SCOPE

Theorem 1: every polynomial Keller pair, every fibre of every member of the
pencil, every `c` (all `c` with `L_c` not in `D`; for `mu>1` all `c`).
Theorem 2: every local biholomorphism `X -> A2` with the covering and
no-isolated-escape properties; the Keller case is `X=A2`. Proposition 3:
the mechanism, not a class of examples. No member of any residual is
excluded here; quantifier coverage removed: none. The special-infinity
profile `(m'r,m's)`, `m'>=2` is a sub-case and adds nothing to the
statements.

## CONSUMER

Immediate consumer: the CI-03 contract itself and Q5 of PLAN section 4:
the answer is "no plane-specific constraint beyond C/31 (2); do not spend
further capacity on vanishing-cycle invariance". Reusable pieces: the
dictionary of Proposition 3 for CI-04 (full polynomial-at-infinity
structure: the pole orders of `V` at the punctures of `G_c` are the local
cycle lengths, an exact input for splice/link comparisons), the atypical-
value criterion in Theorem 2(ii) (with HALE84, secondary, for the "iff"),
and the `B`-relation in Corollary 4 for the H_B reviewer. No downstream
theorem is promoted.

## MUTATION CONTROLS (all executed, receipt.txt)

1. Drop `V(P)=kappa` (Jacobian vanishes on the fibre): `W_a`, `F_2` --
   `chi(Gamma) = sum a - sum b - R_fin` with `R_fin=1 != 0` on generic
   fibres; the Keller form of Theorem 1(b) fails by exactly the ramification.
2. Let `V` vanish on a fibre (non-reduced fibre `Q=0` of `F_2`):
   `sum deg P|comp = 3 != mu = 9`; Theorem 1(c) fails.
3. Drop `X=A2` (localized etale `L_a` on `C* x C`, `chi(X)=0`): every
   fibrewise identity holds; (*) holds with `chi(X)=0`; the Keller
   specialization `mu-1 = l chi(D)` fails (`a-1 != a`).
4. Keep `chi(X)=1` but drop Keller (`W_a` on `A2` minus its fold curve):
   (*) holds with `chi(X)=1` because the fold-image component has
   `chi(C_2~)=0`; the mechanism cannot see the interior fold.
5. Automorphism (`mu=1`): all fibres `~ C`, one proper place `a=1`,
   `E(c)=0`, flow complete -- the positive direction of Theorem 1(d).

## RESIDUAL

Unchanged: the universal source-realization residual of Lane C, i.e. all
triples `(rho, {E_beta}, D)` satisfying C/31 (2) with `chi=1`, the labelled
group frame (`pi_1(X)=1`) and affineness. In the special-infinity profile
this is exactly `C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER`'s
current residual; the pencil mechanism subtracts nothing from it.

## NON-CLAIMS

* No statement that a complete Hamiltonian/Keller field forces an
  automorphism is imported or proved beyond the elementary Theorem 1(d).
* Theorem 2's pencil derivation uses the classical finite-bifurcation
  fibration theorem (not in the registry); the reviewed C/31 stratified
  proof is the authoritative route to (*). No novelty is claimed for (*).
* Corollary 4 is a consequence of reviewed C/31 and is not a new exclusion;
  (c) uses Abhyankar--Moh--Suzuki as a classical import.
* Nothing here bounds `mu`, `m'`, the singular points of `D`, or the
  escaping sets; no vanishing-cycle class is shown trivial or nontrivial.
* Absolute irreducibility of the tested fibre factors was assumed for the
  Sage computation (all tested factors are rationally parametrized or
  split over `Q(w)`); the scripts are evidence for the identities, not the
  proof.
