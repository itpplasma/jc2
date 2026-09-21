# Independent review: CI-04 `02-result.md` (Theorem E, Lemma C, Theorems A-B, Proposition D)

21 September 2026. Fresh hostile reviewer (Fable/Claude, Opus 5), no prior
context, no author contact. REVIEW ONLY: nothing here is promoted, and the
candidate files were not edited. Checks: `review_fable_theorem_E_check_20260921.py`
(reviewer script) and `review_fable_theorem_E_receipt_20260921.txt` (replay of
the candidate's three scripts plus the reviewer script, hashes, commands).
Scratch: `/mnt/storage/claude-scratch/jc2/review-CI04/`.

## Frozen inputs

`git rev-parse HEAD` = `82cb2b02c7673cfebb3b73542485c4655b4087bf` at review
start; the shared checkout advanced to `8b4e104bf3ed96a57f30479b6194e21bf9383a4f`
while hashes were taken (no file below changed between the two reads).
`git hash-object` of every relied-on file:

    4c17641063e62d4bf30692afa8d531e92c08f060  CI-04-infinity-structure/02-result.md  (CANDIDATE)
    a6a03f739b49ad3e1b3ef22242e5b91e3d340fcc  CI-04-infinity-structure/01-target-and-bridge.md
    ff9397b07a693c1dc9a7a84d42f65d7d53d9b229  CI-04-infinity-structure/README.md
    a2c01bd578b8f0caaaf7ffcf579897a814e400c9  CI-04-infinity-structure/receipt.txt
    4f7fae1d1023e53deb8173db702d7b44d5223e85  check_local_orders.py   (sha256 d71867fa...)
    95facbd5082b0890b668ae8e4050f86b315cbe65  check_graph_ledger.py   (sha256 b598a725...)
    2add4e18392b6f79ebadb47b303b2d7529ddb6ff  check_controls.py       (sha256 da1fb0cd...)
    de4fa08a07b74bb7659891830e1619e69a063f3c  docs/target.md
    91c6eb73bd0b6baa7182092f251e34ad38df1a50  docs/literature-statements.yaml
    5e7942f226e33fb836a4fa0f13bdd7cf27db2c46  docs/proof-graph.yaml
    4eccff2c9d96cf05e5c5b5a2509297e9a64cf60c  r30-general-polar-rules/time-pole-degree-and-missing-sheet-budget-20260919.md
    619bfa15f2c866e5c884ebdf6e8e8e2e059117f3  research/literature/dicritical-divisors-keller-dossier.md
    sha256 68b968f0...  literature/chau-2004.pdf (pp. 1-3 read: Theorem 1, Cor. 1-2)
    sha256 a12ff5c9...  literature/le-weber-1994.pdf (pp. 380-381 read: Proposition, Corollary)

Registry entries read: `JEL93-T15`, `CHAU04-T1`, `CHAU04-C1/C2`, `CHAU04-LEAD`,
`CHAU99-THMA/THMC/T46`, `LEWEBER94-HYP`, `BCW82-T21`; graph nodes
`R19_FIBRE_AT_INFINITY` (OPEN), `R19_EULER_ARITHMETIC` (AUTHOR-PROOF),
`R30_TIME_DEGREE_MISSING_SHEET_BUDGET` (INDEPENDENT-PASS-WITH-SCOPE, sections
2-3 of its file read). Python 3.14.7, SymPy 1.14.0.

## VERDICT per claim

1. **Theorem E (pole-type P-dicriticals are sections, d_E = 1): PASS.**
   The proof was reconstructed independently (Section 1); every step is
   standard (finite etale covering over `Delta x {|V|>R}`, Riemann extension,
   properness, analytic Stein factorization/ZMT, degree-one over the disc,
   simply connected `C`). Hypotheses actually consumed: Keller (etale),
   properness over `A^2 \ D` (definition of D), and the local form of (D2) at
   every finite `a_0`, which is exactly CHAU04-T1/C2 (both coordinates of every
   component of `A_f` are nonconstant polynomials in the parameter).

2. **(E.1), (E.3), (E.4): PASS-WITH-SCOPE. (E.2): FAIL-WITH-SCOPE.**
   (E.1)/(E.3)/(E.4) follow from Theorem E as written. In (E.2) the claims
   "`Q` has pole order `n_{E'} = n_E` along `E'`" and "`E'` is nonresonant"
   are FALSE: the automorphism `(P,Q') = (x+y^2, y+(x+y^2)^2)` (deg 2, 4,
   Jacobian 1) has, in the candidate's own minimal model of `x+y^2`,
   `n_{E4} = 1`, `n_{E3} = 2`, `rho_{E3} = 1` (reviewer script M1; also
   `(x, y+x^2)` on `F_1`, M2). The claim "`E` is a leaf with `E^2 = -1`" has an
   unfilled step (Section 2); `m_{E'} = 1` and "`E` meets `Lambda_oo` once" are
   proved.

3. **Lemma C and the `lambda_E` dictionary (Theorems A.1-A.4, resonance
   ledger): PASS-WITH-SCOPE.** (A.1), (A.2), (A.4), the pole/D dichotomy and
   `lambda_E != 0` were re-derived by hand (Section 3); Lemma C's set equality
   is correct and the "corner component" phrase needs one omitted SNC line
   (supplied). The identification of `e_E` with the R1-embedding "index of a
   missing prime" is an import not re-audited here; what is proved is
   `e_E = lambda_E = ` local degree of `Q|_{G_a} - v` at the D-place.

4. **Theorem B and its identification with R30 (5)/CHAU99-THMC:
   PASS-WITH-SCOPE.** (B.1)-(B.4) are elementary and correct; (B.2) for the
   generic connected fibre is literally R30 (5) with `nu = mu`, and (N3) uses
   R30 section 2 (finite complement of the image) exactly as the reviewed
   node does. "The Euler ledger behind CHAU99-THMC" is an analogy, not an
   identification: Chau's Theorem C is not derived from (B.1).

5. **Proposition D (`P_{b,m}` has no polynomial mate; N1-N4 hold; no
   critical points): PASS, and the conditional hypothesis is removable.**
   `S(zeta) = zeta * int_0^1 (1-u^b)^(m-1) du != 0` for ALL `b,m >= 1`
   (reviewer script M4, exact rationals for `b<=6, m<=5`, closed form
   `B(1/b,m)/b`), so D(iv) is unconditional for every `b,m >= 2`. The
   descent `Q + kappa R = h(P)` and the pole bookkeeping are correct. The
   Milnor-number remark (c) (54 -> 57) was not checked.

6. **Scripts: PASS (replayed).** All three scripts replay with identical
   PASS/FAIL lines (100 PASS, 0 FAIL) and identical sha256; the graph-ledger
   script consumes hand-derived trees, and the `x+y^2` tree was re-derived
   from explicit blow-up charts by the reviewer (Section 6). Reviewer
   mutations M1-M4 added (57 PASS, 0 FAIL).

7. **Novelty of Theorem E: NOVELTY-UNRESOLVED.** Le-Weber 1994 p. 380
   Corollary (1) is a consequence (Section 7) but the degree-one statement is
   not in LW94 pp. 379-381, in Chau 2004 pp. 1-3, or in the dicritical
   dossier; Zoladek 2008 and Cassou-Nogues' compactification papers were not
   available locally and are the likely places for a folklore version.

## 1. Theorem E: independent reconstruction

Setting as in the candidate: `(P,Q)` Keller, `F=(P,Q)`, `D` the nonproper set
(Jelonek: `y in D` iff there is `x_k -> infinity` in `A^2` with `F(x_k) -> y`),
`Xbar` an SNC compactification on which `Fbar = (phi,psi)` is a morphism.

(1) *Covering.* Fix `a_0 in C`. By CHAU04-T1 (after the lawful frame change
`(x,y) -> (x+ty,y)`, generic `t`, which leaves `D` and every divisorial
valuation at infinity unchanged) every component of `D` is the image of
`xi -> (p(xi), q(xi))` with `deg p = md >= 1`, `deg q = me >= 1`; hence on a
bounded `U`-set the `V`-coordinate of `D` is bounded, and there are a disc
`Delta` around `a_0` and `R` with `T := Delta x {|V|>R}` disjoint from `D`.
`F^{-1}(T) -> T` is proper (restriction of the proper map over `A^2 \ D`) and
a local biholomorphism (Keller), hence a finite covering of degree `mu`
(fibre cardinality is locally constant on the connected `T` and equals `mu`
off `D`). `pi_1(T) = Z`, so `F^{-1}(T) = ⊔ T_i` with `T_i` the connected
cyclic cover of degree `n_i`, `sum n_i = mu`, and the covering isomorphism
`T_i ≅ Delta x {0<|w|<R^{-1/n_i}}`, `(P,Q) = (a, w^{-n_i})`, is holomorphic
(a lift through a local biholomorphism). `w = Q^{-1/n_i}` is a bounded
holomorphic function on `T_i`. VERIFIED.

(2) *Boundary of `U`.* `U := phi^{-1}(Delta) ∩ psi^{-1}({|v|>R} ∪ {oo})` is
open with `U ∩ A^2 = F^{-1}(T)`. A boundary point `p in U ∩ Delta_Xbar` with
finite `psi(p)` would be a limit of `x_k in A^2` leaving every compact with
`F(x_k) -> (phi(p),psi(p)) in T`, so `(phi(p),psi(p)) in D ∩ T = ∅`. Hence
`psi = oo` on `U ∩ Delta_Xbar`. Since `U ∩ Delta_Xbar` is a proper analytic
subset (pure dimension 1) of each component `U_i` of `U`, `U_i \ Delta_Xbar`
is connected and nonempty: components of `U` biject with the `T_i`. VERIFIED.

(3) *Extension and properness.* `w` extends holomorphically to `U_i` (Riemann)
and vanishes on `U_i \ T_i` (`|w| = |psi|^{-1/n_i} -> 0`). For
`rho = (phi,w): U_i -> Delta x {|w|<R^{-1/n_i}}` and `K` compact in the target,
a limit `p in Xbar` of points `p_k in rho^{-1}(K)` has `phi(p) in Delta` and
`psi(p) in {|v| >= r^{-n_i}} ∪ {oo}` (closed, `r := max_K |w| < R^{-1/n_i}`),
so `p in U`, and `p in U_i` because `U_i` is closed in `U`. Hence
`rho^{-1}(K)` is closed in the compact `Xbar`: `rho` is proper. `rho` is
biholomorphic over `{w != 0}` (its preimage is exactly `T_i`). VERIFIED.

(4) *Connected fibres.* Analytic Stein factorization `rho = g ∘ rho'` with
`rho'` having connected fibres and `g` finite; `g` is finite and bimeromorphic
onto a smooth (hence normal) target, so `g` is an isomorphism (analytic ZMT);
all fibres of `rho` are connected. VERIFIED (standard; an elementary
alternative via the open-mapping theorem for finite maps also works).

(5) *Degree one.* `rho^{-1}(a,0) = {p in U_i ∩ Delta_Xbar : phi(p) = a}`. It
is positive-dimensional only for the finitely many `a` carrying a vertical
boundary component inside `U_i`; for all other `a` it is finite and
connected, hence one point. Each "dicritical piece" (connected component of
`E ∩ U_i`, `E` a boundary component with `phi|_E` nonconstant; note
`psi|_E ≡ oo` since `E ∩ U_i` is open in `E`) maps properly, hence onto
`Delta`. Two pieces, or one piece of degree `>= 2`, would give `>= 2` points
over generic `a`. So `U_i` contains exactly one piece `E_i`, and
`phi|_{E_i}: E_i -> Delta` is proper of generic degree 1, i.e. a
biholomorphism. Conversely, for any `P`-dicritical `E` with `psi|_E ≡ oo`,
`E ∩ phi^{-1}(Delta)` lies in `U ∩ Delta_Xbar` and each of its components is
a component of some `E ∩ U_i`, hence some `E_i`. So `phi|_E` is unramified
over every finite `a_0`; `E \ phi^{-1}(oo) -> C` is a connected finite etale
cover of the simply connected `C`: `d_E = 1`. VERIFIED.

(6) *Hypothesis audit.* `mu = 1`: `D = ∅`, `F^{-1}(T) = T_1` of degree 1, one
pole section with `n = 1`; no D-type dicritical can exist (its image would be
a component of `D`), so the resolution of a coordinate has exactly one
dicritical, of degree 1 with `Q`-pole order 1: consistent with the
automorphism control and with Abhyankar-Moh. Atypical `a`: the proof is
uniform over `Delta`, so every fibre `G_a` (smooth since `dP != 0`) has the
same `b_p` pole ends with orders `n_i`; the boundary point carrying a pole
end of an atypical fibre may lie on a vertical component over `E_i`, as the
candidate states. (D1) is not used by Theorem E itself (only by (A.3)/(B.1)).
Load-bearing hypotheses, each shown necessary by a control (Section 6):
etaleness (`(x^2, y)`: proper, `phi|_{y=oo}` of degree 2) and (D2)
(`(-x^{-a}/a, x^{a+1}y)` on `G_m x A^1`: etale, `{U=0} ⊂ D`, degree `a`).

## 2. Corollaries (E.1)-(E.4); the first bad bridge is inside (E.2)

(E.1) `G_a ∩ U_i = rho^{-1}({a} x {w != 0})` is one punctured disc with
`Q = w^{-n_i}` for EVERY `a in Delta`, so every fibre has exactly `b_p` pole
ends with orders `(n_i)`. The identification `n_i = n_E` (pole order of `Q`
along the section `E_i`) holds because for generic `a` the fibre closure meets
`E_i` transversally at one point where `w` is a fibre coordinate; then (A.4)
gives `n_E = n_i`, and `lambda_E = -n_E` by (A.3). Triviality over every disc
and trivial monodromy over `C` follow. PASS.

(E.2), proved parts: `P_oo . E = d_E = 1`, and at the unique pole `p` of
`phi|_E` the only `P_oo`-component through `p` (SNC) has local contribution
`m_{E'} >= 1`, so `m_{E'} = 1` and `E ∩ Lambda_oo = {p}`. PASS.

(E.2), "E is a leaf": correct, with an argument the candidate does not give.
A subtree of the boundary hanging at a point `q in E` with `phi(q)` finite
contains no `Lambda_oo`-component (`Lambda_oo` is connected, contains `E'`,
and every boundary path from that subtree to `E'` crosses `E ⊄ Lambda_oo`);
hence it contains no dicritical either (a dicritical needs a pole point on a
`Lambda_oo`-neighbour), so its last-created curve is a vertical `(-1)`-curve
which is not `L` (`L ⊂ Lambda_oo`), contradicting minimality. PASS-WITH-SCOPE.

(E.2), "E^2 = -1" and hence "lambda_{E'} = lambda_E - 1 = -n_E - 1": NOT
ESTABLISHED. The candidate's reason ("blowing up the node `E ∩ E'` creates
`(-1)`-curves that are neither dicritical nor `L`") is valid only if the node
is not a base point of the pencil at that stage, i.e. only if the polar
component adjacent to `E` at its pole point is already reduced. If at some
intermediate stage that component has multiplicity `m >= 2`, then `P = f/t^m`
with `ord_p(f|_E) = m-1 >= 1`, the node IS a base point, and the blow-ups it
forces end (by the same minimality argument) in a further dicritical hanging
on the chain between `E` and its final neighbour, which minimality does not
forbid. No counterexample was found (for coordinates the unique dicritical
forces `E^2 = -1`), but no proof exists in the packet. With `j >= 0` node
blow-ups after `E`'s creation, adjunction gives the corrected identity
`lambda_{E'} = -(j+1) n_E - 1`.

(E.2), "Q has pole order n_{E'} = n_E along E', and E' is nonresonant":
FALSE. The step "the ratio `(Q/P^{n_{E'}})|_{E'}` has a pole of order `n_E`
at `E ∩ E'`" assumes the unit `v` in `Q = s^{-n_E} t^{-n_{E'}} v` is nonzero
at the node, i.e. that `psi` has no base point there in the minimal
`P`-model. Direct computation at the node (`P = t^{-1}u`, `u` a unit since
`Gbar_0` misses `p`): the `ds ^ dt` coefficient of `dP ^ dQ` equals
`s^{-n_E-1} t^{-n_{E'}-2} [ -n_E u v + (terms vanishing at p) ]`, so with
`lambda_{E'} = -n_E - 1` one gets `n_{E'} = n_E` iff `v(p) != 0`. In general
(A.2) only gives `rho_{E'} = n_{E'} - (j+1) n_E >= 0`, i.e. `n_{E'} >= n_E`.
Exact refutation: `(P,Q') = (x+y^2, y+(x+y^2)^2)`, Jacobian 1, `deg P = 2`,
`deg Q' = 4`. In the chart `(s,t)` of the candidate's four-blow-up model
(`x = 1/(s^2 t^2 (s^2 t - 1))`, `y = 1/(st)`, `E4 = {s=0}`, `E3 = {t=0}`,
`P = 1/(t(s^2 t - 1))`, `P|_{E4} = -1/t`): `n_{E4}(Q') = 1`, `n_{E3}(Q') = 2`,
`lambda_{E3} = -2` (tree, confirmed from `dx ^ dy`), `rho_{E3} = 1`, the
ratio `Q'/P^2|_{E3} ≡ 1`, and the numerator of `Q'` vanishes at the node.
For `Q = y` the same chart gives `n_{E3} = n_{E4} = 1`, `rho_{E3} = 0`,
as the candidate asserts. (Reviewer script M1; `(x, y+x^2)` on `F_1` gives
`n_L = 2`, `rho_L = 1`, M2.) The candidate's own (A.2) special case at `L`
(`rho_L = deg P + deg Q - 2 > 0`) already shows that a pole section attached
to `L` is resonant whenever `deg P + deg Q > 2`.

Consequences for the packet: RESIDUAL (R1) "each attached to a reduced
component of `P_oo` with the same `Q`-pole order" must read "with
`n_{E'} >= n_E`"; the CONSUMER list and README "NEW RESULT (ii)" are
unaffected except for that phrase. (E.3) and (E.4) do not use (E.2). PASS.

## 3. Theorem A (dictionary), resonance ledger, Lemma C

(A.1) `dx ^ dy` is nowhere zero on `A^2`, so `div(dP ^ dQ) = div(kappa dx ^ dy)`
is supported on the boundary; `lambda_E - 1 := ord_E(dx ^ dy)`. PASS.

(A.2) Re-derived: with `P~ = t^alpha u_1`, `Q~ = t^beta u_2`, the `ds ^ dt`
coefficient is `t^{alpha+beta-1} u_1 u_2 d_s log(u_1^beta/u_2^alpha) +
t^{alpha+beta}(...)`, so `rho_E >= 0` with equality iff
`(u_1^beta/u_2^alpha)|_E` is nonconstant. Special case at `L`: `rho_L = deg P
+ deg Q - 2 > 0` forces `Q_top^{deg P}/P_top^{deg Q}` constant, which is
CHAU04-LEAD. PASS.

(A.3) Pole type: `Q = t^{-n}u` gives coefficient `t^{-n-1}(-n P_s u + O(t))`,
`lambda_E = -n`. D type: in coordinates `(sigma,t) = (P-a,t)` at a point where
`phi|_E` is unramified, `Q_t = t^{lambda_E-1} * unit`; regularity of `Q` on `E`
forces `lambda_E >= 1`, and `lambda_E = 0` is impossible for any dicritical
(`Q_t ~ t^{-1}` is not meromorphic). `Q` constant on a `P`-dicritical would put
a horizontal line in `D`, excluded by CHAU04-T1 (both coordinates of a
component are nonconstant). PASS. The identification of `lambda_E` with the
R1-embedding index `e_E` of a missing prime is an import (reviewed there),
not re-audited; the fibre statement (A.4) `ord_p(Q|_{G_a} - v) = lambda_E`
follows by integrating `Q_t` and is what Theorems B and E consume. PASS.

Lemma C: the set equality `{psi = oo} ∩ E = {phi = oo} ∩ E` follows from (D2)
and its `U <-> V` mirror (both from CHAU04-T1). The phrase "corner components"
needs one more line, which is trivial: a point `p in E` with `phi(p) = oo`
lies on a component `E' ⊂ Lambda_oo` (`P_oo` is supported on the boundary and
`E ⊄ P_oo`), and since `psi^{-1}(oo) ∋ p` is likewise supported on boundary
components, SNC (`E` and `E'` are the only components through `p`) and
`E ⊄ psi^{-1}(oo)` give `E' ⊂ psi^{-1}(oo)`. PASS-WITH-SCOPE.

## 4. Theorem B and the R30 / CHAU99 identification

(B.1) For every `a`, the generic point of `{U = a}` is off `D` (no vertical
component, CHAU04-T1), so `deg(Q|_{G_a}) = mu`; `Q|_{G_a}` is etale, so
`mu = #F^{-1}(a,v) + sum_{beta over v} e_beta`, and Riemann-Hurwitz on the
normalized compactification with `sum k_beta = mu` gives
`chi(G_a) = mu - sum_{D-places} e_beta`. All PASS. The strict budget
`sum_{beta over v} e_beta <= mu - 1` is stated "whenever `(a,v)` is in the
image", correctly; for the generic fibre R30 section 2 (finite complement of
the image of a plane Keller map) removes the qualifier, which is what (N3)
needs. (B.2) with `c = 1` is R30 (5) with `nu = mu`: exact identification.
"`mu - chi(G_a) = sum e_beta` is the Euler ledger behind CHAU99-THMC" is an
analogy only; Chau's Theorem C (`deg P (chi_Q - N) = deg Q (chi_P - N)`) is
not derived here and (B.1) does not replace it. (B.3) `K . Gbar_a = 2g - 2`
with `Gbar_a^2 = 0` is adjunction; PASS. (B.4) the boundary lattice is
`H_2(Xbar,Z)` with unimodular form, `K . E_i = -2 - E_i^2` determines
`lambda_E`; (N1)-(N4) are necessary conditions given (A.3), R30 (4) and
(B.2)-(B.3); PASS. Connectedness of the generic fibre via `P = h(P')` and
`h'(P') = 0`: PASS. Verdict: PASS-WITH-SCOPE (scope = the CHAU99-THMC phrase).

## 5. Proposition D

(i) `P_y = b x^{1+bm} y^{b-1} = 0` forces `x = 0` or `y = 0`, where `P_x = 1`:
no critical points. (ii) With `w = x^m y`, `P = x(1 + w^b)`; the fibre
`P = p != 0` is the image of the `w`-line, geometrically irreducible.
(iii) Places at infinity: `w = oo` (`x -> 0`, `y -> oo`) and the `b` roots of
`w^b = -1` (`x -> oo`, `y -> 0`); `eta = dx/P_y = -(1+w^b)^{m-1} dw / p^m`
(re-derived), orders `-b(m-1)-2 = -nu-1` at `w = oo` and `m-1` at the roots:
`nu = b(m-1)+1`, `e = m <= nu - 1` iff `b <= m(b-1)`, true for `b,m >= 2`;
(N4): `b(m-1) = nu + 0 + 1 - 2`. PASS. (iv) `R = -S(w)/p^m` with
`S(w) = int_0^w (t^b+1)^{m-1} dt`; on the plane `R = -y (S(w)/w)/(1+x^{bm}y^b)^m`,
regular along `x = 0`; `dP ^ dR = -dx ^ dy` (reviewer M4, four `(b,m)`);
a mate gives `Q + kappa' R = h(P)`, `h in C(p)` (generic fibre geometrically
irreducible); a pole of `h` at `0` puts a pole of `Q` along `{x = 0}`, no pole
leaves the pole of `R` along `{x^m y = zeta}`. The only condition,
`S(zeta) != 0`, holds for every `b,m >= 1`: `S(zeta)/zeta = sum_k C(m-1,k)
(-1)^k/(kb+1) = int_0^1 (1-u^b)^{m-1} du = B(1/b,m)/b > 0` (M4). So D(iv) is
proved for ALL `b,m >= 2`, not only four cases. PASS. Consequence (a)
(`P_{3,2}` passes N1-N4 with `nu = 4`, four punctures, not caught by
CHAU99-T46 or `mu != 2,3`) is correct. Consequence (c) (Milnor jump
`54 -> 57`, Le-Weber Cor. (1) also excludes `P_{b,m}`) is unverified here.

## 6. Replay and reviewer controls

Replay (receipt file): `check_local_orders.py` 53 PASS, `check_graph_ledger.py`
12 PASS, `check_controls.py` 35 PASS, `FAILS = 0` each, exit 0; PASS/FAIL
lines byte-identical to `receipt.txt`; script sha256 identical. Limits: the
graph-ledger script takes the trees as INPUT (self-intersections, edges,
multiplicities) and checks unimodularity, the `lambda` system, `P_oo . E` and
the fibre valuations; the trees are hand-derived. The reviewer re-derived
the `x + y^2` tree from explicit charts (`[1:0:0]`: `x = 1/z`, `y = u/z`;
blow-ups at `(u,z) = 0`, `(u,z_1) = 0`, `(u_2,z_1) = (-1,0)`, `(u_3',z_1) = 0`):
`P_oo = 2L + E1 + 2E2 + E3`, `E4` dicritical of degree 1 attached to `E3`,
self-intersections `(-1,-2,-2,-2,-1)`, tree `L-E2-E1`, `E2-E3-E4`: identical.

Reviewer mutations (`review_fable_theorem_E_check_20260921.py`, 57 PASS):
M1 `(x+y^2, y+(x+y^2)^2)`: refutes (E.2) `n_{E'} = n_E` / nonresonance (Sec. 2).
M2 `(x, y+x^2)` on `F_1`: same phenomenon, `n_L = 2`, `rho_L = 1`.
M3 `(x^2, y)`: proper, non-etale, pole-type dicritical of `phi`-degree 2;
   `(-x^{-a}/a, x^{a+1}y)`, `a = 2,3`: etale, `{U = 0} ⊂ D`, degree `a`.
   Together: etaleness and (D2) are each load-bearing in Theorem E.
M4 `S(zeta) != 0` for `2 <= b <= 6`, `2 <= m <= 5`, plus plane identities.

## 7. Novelty

LW94 p. 380 Proposition (canonical divisor confined at infinity) = (A.1).
LW94 p. 380 Corollary (1): a critical-point-free `f` with a strongly
non-equisingular dicritical of strictly negative canonical multiplicity is
not Jacobian. Theorem E's (E.1) (trivial pole-end family) implies that a
pole-type dicritical is never strongly non-equisingular, so Cor. (1) is a
consequence, as the candidate says. Neither the LW94 pages read nor Chau 2004
pp. 1-3 nor the dossier state `deg(phi|_E) = 1` for pole-type dicriticals;
LW94 p. 379 uses degree one as a HYPOTHESIS for common dicriticals. The
covering argument is elementary and may be folklore (candidates: Zoladek,
Topology 47 (2008); Cassou-Nogues' Jacobian-pair compactification papers),
none available locally. NOVELTY-UNRESOLVED.

## First bad bridge with exact repair

Location: `02-result.md`, Section 4, "Proof of (E.1)-(E.4)", the (E.2)
sentence "(A.2) at `E'` (`alpha = -1`, `beta = -n_{E'}`) reads
`-n_E - 1 = -1 - n_{E'} + rho_{E'}`, and the ratio `(Q/P^{n_{E'}})|_{E'}` has a
pole of order `n_E` at `E ∩ E'`, so it is nonconstant, `rho_{E'} = 0`,
`n_{E'} = n_E`."

Two defects. (i) The ratio computation assumes `psi` is regular at the node
`E ∩ E'` in the minimal `P`-model; when the closure of a level curve of `Q`
passes through the node the unit `v` vanishes there and the ratio is
constant. Refuted by `(x+y^2, y+(x+y^2)^2)` (Section 2, M1). (ii) The input
`lambda_{E'} = -n_E - 1` rests on `E^2 = -1`, whose justification ignores
possible base points at the node while the adjacent polar component is
non-reduced (Section 2); it is unproved, not refuted.

Exact repair (proved in Section 2 from adjunction and (A.2) alone; `j` = the
number of node blow-ups after `E`'s creation, `j = 0` when `E^2 = -1`):

    E is a leaf of the minimal model, m_{E'} = 1, E ∩ Lambda_oo = {p};
    lambda_{E'} = -(j+1) n_E - 1;
    Q has a pole along E' of order n_{E'} = (j+1) n_E + rho_{E'} >= n_E,
    with rho_{E'} = 0 iff (j = 0 and) psi is regular at the node, i.e.
    iff no level curve of Q closes up through E ∩ E'.

Everything that consumes only "reduced adjacent component" ((E.3), (E.4),
CONSUMER 1-3) survives; RESIDUAL (R1) must replace "with the same `Q`-pole
order" by "with `n_{E'} >= n_E`".

## Exact scope boundary and non-claims

* Theorem E is verified for every polynomial Keller pair over `C`, all
  `mu >= 1`, complete `D`, in any SNC compactification on which `(P,Q)`
  extends (the degree of `phi|_E` and "Q has a pole along E" are valuation
  invariants). It uses CHAU04-T1/C2 as a QUOTED-CHECKED registry import at
  the statement level (the reviewer confirmed the printed statement on
  pp. 203-205 but did not audit Chau's proof) and the analytic Stein
  factorization/ZMT as standard theory.
* Theorem E excludes no Keller pair and gives no bound on `mu`, `b_p`, or on
  D-type dicriticals; JC2 remains OPEN. The (E.2) resonance/pole-order
  statement is retracted at review level; `E^2 = -1` is unproved.
* The identification `e_E` = R1-embedding missing-prime index, the Milnor
  numbers in D(c), Le-Weber's Main Theorem, and the claim that `P_{b,m}` is
  excluded by LW94 Cor. (1) were not audited.
* Theorem B is an exact restatement of R30 (4)-(5) plus fibrewise
  Riemann-Hurwitz; it is not a derivation of CHAU99-THMC.
* The registry caveat on `LEWEBER94-HYP` is indeed inaccurate (Keller forces
  `dP != 0`, `dQ != 0` everywhere); the candidate's report is endorsed, and
  the correction is the coordinator's.
* Novelty of Theorem E: NOVELTY-UNRESOLVED (no local source states it;
  Zoladek 2008 / Cassou-Nogues not read).
* This review was written by a Fable/Claude model reviewing a Fable/Claude
  worker packet; it is an independent-context review, not a cross-model
  review, and does not satisfy the owner's `cross_model_review:` gate.

## Reopening condition

Reopen (E.2) in full if either (a) a proof that the polar component adjacent
to a pole section is reduced at EVERY intermediate stage of the minimal
resolution is supplied (then `j = 0`, `E^2 = -1`, `lambda_{E'} = -n_E - 1`),
or (b) an explicit Keller pair with a pole section of self-intersection
`<= -2` in the minimal `P`-model is exhibited. Reopen Theorem E only if the
registry statement CHAU04-T1/C2 (nonconstant polynomial parametrization of
every component of `A_f`) is retracted, or if a Keller pair with a
`P`-dicritical `E`, `Q` polar along `E`, and `deg(phi|_E) >= 2` is produced
(this reviewer expects none). Reopen the novelty verdict when Zoladek 2008 or
a Cassou-Nogues compactification paper is read at theorem level.
