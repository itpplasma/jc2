# Result: the joint pole-section skeleton of a Keller pair, its exact identities, and the abstract residual

21 September 2026. Fable/Claude worker (Opus 5). **AUTHOR/EVIDENCE level;
not independently reviewed; no promotion.** Scripts: `blowup_engine.py`,
`joint_ledger.py`, `check_controls_models.py`, `check_nonkeller_F2.py`,
`abstract_search.py`; runs in `receipt.txt`. Live SHA `bcf5756e`.

Status in one line: the target (joint incompatibility for every `mu > 1`)
is NOT proved. Proved at author level: the complete combinatorial skeleton
of the boundary of a joint resolution (Theorem S), the exact identity
system it satisfies (section 2, including the per-corner log-adjunction
identity (★) in resonance-defect form), and the WLOG contraction of all
`(a,oo)`/`(oo,v)`-contracted clusters. Verified on explicit joint
resolutions of two automorphisms (mu = 1). Computed: the exact enumeration
of section 4 finds NO abstract configuration with `mu = 2..6` inside its
caps; every candidate that survives the local identities fails
unimodularity (its boundary lattice has `|det| > 1`, i.e. it would be the
boundary of a Q-homology plane, not of `A^2`). The residual is the class of
larger configurations (section RESIDUAL); no theorem for all trees is
claimed.

## 0. Setting, conventions, imports

`(P,Q)` Keller, `F = (P,Q): A^2 -> A^2`, `mu = [C(x,y):C(P,Q)] >= 1`, `D` the
complete nonproper divisor. `X~` a smooth projective surface, `A^2 subset X~`
open, `B = X~ \ A^2` an SNC tree of rational curves, `F~ = (phi,psi): X~ ->
P^1_U x P^1_V` a morphism (any joint resolution). `H_U = {U = oo}`,
`H_V = {V = oo}`, `A := phi^*(oo) = F~^* H_U = sum m_E E`, `B_Q := psi^*(oo)
= F~^* H_V = sum n_E E` (`m_E, n_E` the pole orders of `P`, `Q` along `E`,
zero when there is no pole), `Lambda_oo = supp A`, `Lambda'_oo = supp B_Q`,
`K = K_X~ = sum (lambda_E - 1) E` with `lambda_E = ord_E(dx ^ dy) + 1`
(CI-04 (A.1), reviewed), `w_E := E^2`, `val(E)` = number of boundary
neighbours, `r := #components of B`. Generic fibre genera `g` (of `P`) and
`g'` (of `Q`).

Imports and their status: Theorem E and its proved (E.2)-part (`m_{E'} = 1`
at the pole point of a pole section; pole sections meet `Lambda_oo` once)
-- CI-04 review PASS; (A.1)-(A.4), Lemma C, (B.1)-(B.4) -- PASS-WITH-SCOPE;
(D1),(D2) -- `CHAU04-T1/C2` QUOTED-CHECKED; the corrected Chau 1999
divisibility consequence from `CW-two-writings/02-result.md` section 4
(after lawful tame normalization, `max(b_p,b_q)>=2`, not both); the strict
missing-sheet budget `e <= mu - 1` -- `R30_TIME_DEGREE_MISSING_SHEET_BUDGET`
(INDEPENDENT-PASS-WITH-SCOPE, via (N3)); BGV Cor. 11.4 (missing primes
`= A^1`, at most one singular point of `Y` on each) -- QUOTED in the dossier;
Zariski connectedness of fibres; Noether's formula; Hodge index; Mumford's
negativity; the analytic Zariski factorization of proper bimeromorphic
morphisms of smooth surfaces into point blow-ups (standard).

## 1. Theorem S (skeleton of the joint boundary; author proof)

**S.1 (roles).** Every boundary component `E` is of exactly one type:

    Ps  P-pole section:      phi|_E nonconstant, psi|_E = oo   (Theorem E: deg phi|_E = 1)
    Qs  Q-pole section:      psi|_E nonconstant, phi|_E = oo   (deg psi|_E = 1)
    Dd  D-type dicritical:   phi, psi both nonconstant; F~(E) = closure of a component C_j of D
    C   corner:              phi = psi = oo
    VP  contracted to (a,oo), a in C;   VQ  contracted to (oo,v);   VF  contracted to (a,v) in D.

Proof. If `phi|_E` is nonconstant and `psi|_E = v` constant finite, `F~(E)`
is the horizontal line `{V = v}`, whose finite points are limits of `F`
along sequences leaving every compact of `A^2`, hence lie in `D`
(Jelonek's characterisation); a line in `D` contradicts (D1). Symmetric
for `psi`. If both are nonconstant, `F~(E) \ (H_U cup H_V)` is a curve in
`A^2` contained in `D`, so it is a component `C_j` of `D` (Lemma C gives
the rest). Both constant: the four cases listed; `(a,v)` finite lies in `D`
by the same limit argument. Theorem E gives the degrees. QED.

**S.2 (pairwise intersections).** In every joint resolution:
(i) two P-pole sections are disjoint; two Q-pole sections are disjoint;
(ii) `Ps cap Dd = Qs cap Dd = Dd cap Dd = emptyset`;
(iii) a P-pole section `E_i` and a Q-pole section `E'_k` meet only if
`n_i = n'_k = 1`, and then transversally at one point with `phi = psi = oo`;
(iv) every D-type dicritical `E_j` meets `Lambda_oo cup Lambda'_oo` in
exactly one point, on a corner component `E_c`, and
`d_j := deg phi|_{E_j} = m_{E_c}`, `d'_j := deg psi|_{E_j} = n_{E_c}`;
(v) every P-pole section `E_i` meets `Lambda_oo` in exactly one point, on a
component `E'` with `m_{E'} = 1` which is a corner or (case (iii)) a Q-pole
section; its other neighbours are VP components; symmetrically for `E'_k`
with VQ components;
(vi) VP components have neighbours only in `Ps cup VP`; VQ only in
`Qs cup VQ`; VF only in `Dd cup VF`.

Proof. (i) Let `p in E_i cap E_l`, `i != l`. If `phi(p) = oo`, `p` lies on a
component of `Lambda_oo` different from `E_i, E_l`: three components
through `p` contradict SNC. If `phi(p) = a in C`, take the disc `Delta` and
the open set `U = phi^{-1}(Delta) cap psi^{-1}({|v| > R} cup {oo})` of the
proof of Theorem E (review, step (5)): `E_i cap phi^{-1}(Delta)` and
`E_l cap phi^{-1}(Delta)` are two dicritical pieces in the same connected
component of `U` (they share `p`), but each component of `U` contains
exactly one piece. (ii) `p in E_i cap E_j`: `psi(p) = oo`, so `phi(p) = oo`
by Lemma C, so `p` is the pole point of the section `E_i`, which lies on a
`Lambda_oo`-component; `E_j` is not in `Lambda_oo`: three components. Two
D-types meeting anywhere, together with their (unique, by (iv)) attachment
points on the connected `Lambda_oo`, would close a cycle in the tree `B`.
(iii) `p in E_i cap E'_k` has `phi(p) = psi(p) = oo`; by SNC the unique
`Lambda_oo`-component through the pole point `p` of `E_i` is `E'_k` itself,
so `m_{E'_k} = n'_k = 1` (proved part of (E.2)); symmetrically `n_i = 1`.
(iv) `E_j` meets `Lambda_oo` (`phi|_{E_j}` is surjective); at such a point
`psi = oo` (Lemma C), the `Lambda_oo`- and `Lambda'_oo`-components through
it coincide (SNC), i.e. it is a corner component `E_c`; two meeting points
would give a cycle with a path inside the connected `Lambda_oo`; so
`d_j = E_j . A = m_{E_c} (E_j . E_c)_p = m_{E_c}` (transversal), and
`d'_j = n_{E_c}`. A meeting point with a VP or VQ component would have
`psi = oo` resp. `phi = oo`, hence be this same point, giving three
components. (v) Theorem E and (E.2): one pole point on a reduced
`Lambda_oo`-component `E'`; `E'` is not VQ (`psi(p) = oo`); a neighbour at
a finite `phi`-value `a` has `psi = oo` there, and by S.1 it is `Ps`
(excluded by (i)), `Dd` (excluded by (ii)) or VP. (vi) Evaluate `phi, psi`
at a common point. QED.

**S.3 (attachment for mu > 1).** If `mu > 1`: the corner set `C` is
nonempty; no P-pole section meets a Q-pole section; every P-pole section
is attached to a corner component with `m = 1`, every Q-pole section to a
corner component with `n = 1`, every D-type dicritical to a corner
component; every VP (VQ, VF) component lies in a maximal connected VP
(VQ, VF) cluster meeting exactly one `Ps` (`Qs`, `Dd`) component, at one
point. After lawful tame target normalization one may assume
`max(b_p,b_q) >= 2`; neither inequality is separately forced in the original
coordinate ordering.

Proof. A VP cluster is connected with neighbours only in `Ps`; it meets
some `Ps` (`B` is connected and `B != cluster`), and meeting two `Ps`, or
one twice, closes a cycle with the path through the connected `Lambda_oo`
(every `Ps` meets `Lambda_oo`). Suppose `E_i` meets `E'_k`. Then
`W := E_i cup E'_k cup (VP clusters on E_i) cup (VQ clusters on E'_k)`
has all neighbours of all its components inside `W` (S.2 (v),(vi) and the
cluster statement), so `W = B`, `C = Dd = emptyset`, `b_p = b_q = 1`,
`mu = n_1 = 1`. Hence for `mu > 1` no crossing occurs, the `Lambda_oo`
neighbour of `E_i` is a corner with `m = 1`, and `C != emptyset`. Finally
The final pole-count statement is the corrected per-pair consequence of Chau
1999: if both counts are one, the divisibility theorem permits a legal tame
target degree reduction; at a minimal endpoint with `mu>1` at least one count
is at least two. This does not imply both inequalities. QED.

**S.4 (WLOG contraction; VF clusters).** (a) Every VP cluster on `E_i` over
`a` is the exceptional set of the proper bimeromorphic morphism
`rho_i = (phi, w): U_i -> Delta x disc` of the Theorem E proof over
`(a,0)`, hence a composition of point blow-ups; contracting it yields a
smooth SNC compactification of `A^2` on which `(phi,psi) = (s, w^{-n_i})`
near the contracted point is still a morphism. So a joint resolution
WITHOUT VP and VQ components exists (assumed below). Then the only
neighbour of `E_i` is its corner `E_c`, and `B_Q . E_i = 0` gives
`w_i = -n_c/n_i in Z`, i.e. `n_i | n_c`; symmetrically `w'_k = -m_{c'}/n'_k`.
(b) `X~^0 := F~^{-1}(A^2)` is proper over `A^2_{U,V}`; its Stein
factorization is the finite normalization `Y` (source `A^2 -> Y` an open
immersion by Zariski's main theorem), so the VF clusters are exactly the
positive-dimensional fibres of the resolution `X~^0 -> Y`: negative
definite, one cluster per point of `Y` on `M_j = E_j cap X~^0` (birational
image, `M_j = A^1`), and by BGV Cor. 11.4(2) at most one non-contractible
cluster (a resolution of the unique singular point of `Y` on `M_j`) per
D-type dicritical after contracting the contractible ones.  Explicitly, over
each smooth point of `Y` the proper birational map from the smooth joint
resolution factors into point blow-ups of a smooth surface.  Contract the
entire exceptional cluster there.  Its image is a smooth boundary point of
the missing `A^1` prime; the contraction preserves the open `A^2`, the two
morphisms to `P^1 x P^1`, and the SNC boundary pair.  Perform these local
contractions at every smooth point before applying BGV.  What remains is
zero or one VF cluster on each D-type, namely the resolution fibre over the
unique possible singular point.  This is the WLOG reduction used by the
enumeration in section 4; without it, the raw joint resolution can contain
several contractible clusters over distinct smooth points of the same prime.

## 2. The exact identity system (author proof; each line is one reviewed fact rewritten)

With roles as above and `VP = VQ = emptyset`, for every component:

    (F_A)  E in Lambda_oo:   m_E w_E + sum_{nbrs in Lambda_oo} m = 0       (A . E = 0)
    (F_B)  E in Lambda'_oo:  n_E w_E + sum_{nbrs in Lambda'_oo} n = 0     (B_Q . E = 0)
    (Sec)  A . E_i = 1 = B_Q . E'_k ;  A . E_j = m_c , B_Q . E_j = n_c    (S.2)
    (Adj)  K . E = -2 - w_E ;  K = -2A - 2B_Q + R ,  R = sum r_E E >= 0 ,
           r_E = lambda_E - 1 + 2 m_E + 2 n_E ;  r = n_i - 1 (Ps), n'_k - 1 (Qs),
           e_j - 1 (Dd, e_j := lambda_{E_j} >= 1) ;  r_E >= m_E + n_E - 1 on C
           (resonance (A.2): lambda_E >= -m_E - n_E) ;  r_V >= 1 on VF (lambda >= 2,
           alpha, beta >= 1) ;
    (Bud)  e_j <= mu - 1 ;  sum_i n_i = sum_k n'_k = mu ;  m_c = 1 at Ps-, n_c = 1 at
           Qs-attachments ;  (m_c : n_c) = (d : e) at every Dd-attachment corner (CHAU04-T1) ;
    (Glob) det(B) = +-1, signature (1, r-1), K^2 = 10 - r, K.A = 2g - 2, K.B_Q = 2g' - 2.

Consequences (all elementary; verified by the scripts on the controls):

(2.1) `R . E_i = -w_i` forces `r_c = n_c` at every Ps-attachment corner and
`r_{c'} = m_{c'}` at every Qs-attachment corner: with `m_c = 1` this is
`lambda_c = -1 - n_c`, i.e. the corner neighbour of a P-pole section is
NONRESONANT in the joint model (`rho_c = 0`). This is consistent with the
review's `n_{E'} >= n_E` for the minimal `P`-model: in `M2` below the
minimal-model neighbour `E3` (`rho = 1`) is blown up once more, and the new
neighbour `E5` has `rho = 0`, `n_{E5} = 2 = n_{E'} > n_E = 1`.

(2.2) Every corner has `w_E <= -1`: `(r_E + 1) w_E = -2 - sum_{nbrs} r <= -2`.

(2.3) Per-corner log-adjunction in resonance-defect form. Put
`rho_E := r_E - (m_E + n_E - 1) >= 0` (so `lambda_E = rho_E - m_E - n_E`).
Then for every corner `E`

    (★)   rho_E w_E + sum_{corner nbrs} rho + sum_{Dd on E} e_j = val(E) - 2,

and summing over the corner tree (`sum_{E in C} val(E) = 2(c-1) + b_p + b_q + #Dd`):

    (★★)  sum_j (e_j - 1) + sum_{E in C} rho_E (w_E + val_C(E)) = b_p + b_q - 2.

Proof: `(K + B_red) . E = val(E) - 2` with `K + B_red = sum lambda_E E`,
`lambda = rho - m - n` on corners, `-n_i`, `-n'_k`, `e_j` on the sections
and D-types, and (F_A), (F_B) to cancel the `m`, `n` terms.

(2.4) `mu = 2` is impossible: `e_j <= 1` forces `sum_j d_j (e_j - 1) = 0`,
but (B.3) needs `mu + 2g + b_p - 2 >= 2`. (Classical; recovered.)

(2.5) The corner data of a P-pole section: `E_i` is a leaf, `w_i = -n_c/n_i`,
its corner has `(m_c, n_c, lambda_c) = (1, n_c, -1 - n_c)` with `n_i | n_c`.

## 3. Falsification phase (1)-(2): explicit joint resolutions (`check_controls_models.py`, `check_nonkeller_F2.py`)

The chart engine (`blowup_engine.py`) starts from `P^2` (charts
`x = 1/z, y = u/z` and `x = u/z, y = 1/z`, `L = {z = 0}`), blows up every
indeterminacy point of `phi = P` or `psi = Q` on the boundary (points
identified across charts through the explicit transition maps), tracks
component equations, self-intersections and adjacency combinatorially, and
finally computes along each component (in a chart where it is a coordinate
axis) `ord_E P`, `ord_E Q`, the degrees of the restrictions,
`lambda_E = ord_E(dx ^ dy) + 1` from the chart Jacobian, and the shifted
orders `alpha_E, beta_E`. `joint_ledger.py` then checks every line of
section 2 and the statements (a)-(d) of the target.

**M1 `(x + y^2, y)`, mu = 1.** Four blow-ups; tree `L - E2 - E1`,
`E2 - E3 - E4`, self-intersections `(-1,-2,-2,-2,-1)`, identical to the
review's re-derivation. Roles: `L, E2, E3` corners with `(m,n) = (2,1),
(2,1), (1,1)`, `E1` = Q-pole section (`n' = 1`) on `E2` (`n_{E2} = 1`),
`E4` = P-pole section (`n = 1`) on `E3` (`m_{E3} = 1`). All 23 checks
PASS: unimodular (`det = 1`), signature `(1,4)`, `lambda` from the tree =
`lambda` from the charts, `A . E = deg phi|_E`, `B_Q . E = deg psi|_E`,
`A^2 = B_Q^2 = 0`, `A . B_Q = 1`, `K^2 = 5 = 10 - 5`, `K . A = K . B_Q = -2`,
`R = K + 2A + 2B_Q` effective with `R = 0` on both sections (`n - 1 = 0`),
sections of degree one, disjointness, attachment at reduced corners,
resonance `lambda_E >= alpha_E + beta_E` everywhere.

**M2 `(x + y^2, y + (x + y^2)^2)`, mu = 1** (the review's refutation of
(E.2)). Seven blow-ups (the fifth at the node `E3 cap E4` of the minimal
`P`-model, where `psi` had a base point); eight components, `det = -1`,
signature `(1,7)`, `K^2 = 2 = 10 - 8`; P-pole section `E4` (`n = 1`,
`E4^2 = -2`) attached to the corner `E5` with `(m,n,lambda) = (1,2,-3)`:
`n_{E5} = 2 > n_{E4} = 1` (review's repair) and `rho_{E5} = 0` (2.1);
Q-pole section `E7` on `E6` with `(m,n) = (1,1)`. All 24 checks PASS.

**M3 `(x, y + x^2)`, mu = 1.** Four blow-ups, five components, all PASS
(P-pole section `E1` attached to `E2`, corner with `(m,n) = (1,2)`).

**L2 localized Keller `(-x^{-2}/2, x^3 y)` on `G_m x A^1`, mu = 2** (NOT a
plane). Six blow-ups from `P^1 x P^1` with boundary `{x=0} cup {y=oo} cup
{x=oo}` (a chain, tree property holds). Named hypotheses violated, each
detected: the boundary is not a `Z`-basis of `H_2` (`det = 0`, signature
`(1,7)` on 9 components), `K^2 = 2 != 10 - 9`, `K . A = -4` (the
`P`-fibration has disconnected fibres), a component (`E6`) maps ONTO a
vertical line of the target (`(D1)` fails: `{U = 0} subset D`), and the
P-pole component `Yinf` has `deg phi = 2` (Theorem E fails; the reviewer's
M3). The purely local identities (`A . E = deg`, `A^2 = B_Q^2 = 0`,
`A . B_Q = 2`, `R >= 0` with `R_E = mult - 1`, resonance) still hold: they
do not distinguish the plane from `G_m x A^1`; the global lattice and
`(D1)/(D2)` do.

**F_2 non-Keller `(g^2 + y, g^3)`, `g = x^3 y + x`.** `J(P,Q) = -3 x^2
(x^2 y + 1)^2 (3 x^2 y + 1)`: the ramification divisor of `F~` has the
INTERIOR components `{x = 0}`, `{x^2 y + 1 = 0}`, `{3 x^2 y + 1 = 0}`, so
`R = K + 2A + 2B_Q` restricted to the boundary is not the ramification
divisor and `(Adj)` with `R >= 0` supported on `B` fails as a hypothesis;
Theorem E's covering argument needs etaleness. The full joint resolution
(degrees 8 and 12) was not completed within the run cap (the engine
performed 16 blow-ups in 470 s before the cap; the script now stops at 8
and records "resolution not completed"): the interior ramification alone
is the named violation.

## 4. Falsification phase (3): exact enumeration of abstract configurations (`abstract_search.py`)

Search space (after S.4(a): no VP/VQ components): corner tree `C` on `c`
vertices (all shapes up to isomorphism), corner weights `w_E in [-W,-1]`
with negative definite corner form (a proper subtree of a fibre), P-pole
sections as leaves `(corner, n_i)`, Q-pole sections `(corner, n'_k)`,
`sum n_i = sum n'_k = mu`, D-type leaves `(corner, e_j)`, VF clusters =
negative definite weighted trees (weights in `[-W,-1]`, size `<= MAXVF`,
any attachment vertex) hanging on D-types; total components `<= NMAX`.
Pipeline: (F_A) and (F_B) solved for `m_C`, `n_C` (positive integers,
`m = 1` at Ps-, `n = 1` at Qs-attachments); (Adj) solved for the corner
`r_E` (integers, resonance bound, forced values (2.1)); VF cluster `r`'s
from their (Adj) rows (Schur data `(s, det W_S, det W_S\att, r_att, q)`);
D-type weights `w_j = (2(m_c+n_c) - 2 - r_c - r_att)/e_j in Z`; section
weights `-n_c/n_i, -m_c/n'_k in Z`; then `K.A`, `K.B_Q` parity/`>= -2`,
`det = +-1` (Schur complement over the clusters), `K^2 = 10 - r`, signature
`(1, r-1)` (Descartes on the characteristic polynomial). Budget
`e_j <= mu - 1`, the both-large search filter `b_p, b_q >= 2`,
`#Dd >= 1` (`D != emptyset` for
`mu > 1`, interface Lemma 1), Chau slope at D-type corners.

Positive control: with `mu = 1`, `b_p = b_q = 1`, `#Dd = 0` allowed
(`python3 abstract_search.py 3 8 1 0 1 0`), the search returns 1248
configurations including the exact skeleton of M1 (corner chain
`(-2,-1,-2)` with `(m,n) = (2,1),(2,1),(1,1)`, sections on the two reduced
corners) -- the pipeline accepts real joint resolutions.

Results for `mu >= 2` (`receipt.txt`):

    caps                           mu   weight vecs  mult_ok   r_ok   dd_ok  lattice stage  found
    W=6, NMAX=10, MAXVF=3           3     22242       9005     3080   1510    300 (det!=+-1)   0
    W=6, NMAX=10, MAXVF=3           4     22242      18801    19858   8827     48             0
    W=6, NMAX=10, MAXVF=3           5     22242      28126    16486   3911      2             0
    W=5, NMAX=10, MAXVF=2           6      8435      10802     9740   2144      2 (det=-3)     0
    W=5, NMAX=9,  MAXVF=2           2      1200        561        0      0      0             0

`mu = 2` dies at the corner stage ((2.4): no D-type ramification is
available). For `mu = 3,4,5` every candidate that satisfies ALL local
identities (fibre equations, adjunction, resonance, forced corner values,
integral section and D-type weights, genus parity) fails exactly at
`det = +-1`. Recorded determinants of lattice-stage candidates
(`receipt.txt`; the `W=6` runs predate the determinant logging and record
only the count): `+-3, -30` (mu=3, `W=5,NMAX=9`, 34 candidates), `-4`
(mu=4, 2), `-3` (mu=6, `W=5,NMAX=10`, 2). So `|det| > 1` in every recorded
case, but NO uniform divisibility holds (`mu = 6` gives `det = -3`; an
earlier guess `mu | det` is refuted by that run). Lemma 4.1 below locates
the obstruction exactly.

**Lemma 4.1 (exact determinant formula).** Let `L = Z^r` with the boundary
form, `S = Z A + Z B_Q`, `L_0 = S^perp = {x : x.A = x.B_Q = 0}`. Since the
sections give `E_i . A = 1`, `E'_k . B_Q = 1`, the map `L -> Z^2`,
`x -> (x.A, x.B_Q)` is surjective with kernel `L_0`, and `S` maps onto
`mu Z^2`; hence `[L : S + L_0] = mu^2` and

    det(L) = disc(S) disc(L_0) / mu^4 = - disc(L_0) / mu^2 .

`L_0` has the explicit integral basis {corners} ∪ {VF} ∪ {E_i - E_1} ∪
{E'_k - E'_1} ∪ {E_j - m_{c(j)} E_1 - n_{c(j)} E'_1} (verified with
`check_det_formula.py` on M1, M2 and the `mu = 3` candidate: `disc(L_0) =
-1, 1, 27`). So the boundary of a joint resolution is unimodular iff
`|disc(L_0)| = mu^2`; the observed candidates have `|disc(L_0)| = mu^3,
10 mu^3` (mu = 3), `mu^3` (mu = 4), `3 mu^2` (mu = 6). The exact question
this packet leaves is whether `|disc(L_0)| = mu^2` is possible for some
skeleton with `mu > 1`; the local identities do not decide it (they are
all satisfied by the candidates), and the random experiment in
`receipt.txt` shows that without (Adj) even `gcd(det, mu) = 1` occurs.

Caveats of the enumeration (each a cap, not a theorem): `r <= 10`; corner
and VF weights `>= -W`; VF clusters of size `<= MAXVF`; D-type dicriticals
assumed to attach to distinct-or-equal corners with `e_j <= mu - 1` (strict
budget from R30, reviewed); the additional subcase restriction
`b_p, b_q >= 2`; `mu <= 6`. Chau does not make that subcase universal.
The joint resolution of an actual counterexample has `r` at least of the
order of `deg P + deg Q` and is outside every cap used here.

## 5. Answers to the target's itemized questions

(a) In every joint resolution the P-pole sections are exactly the
components of `F~^{-1}(H_V)` mapping onto `H_V`, each isomorphically
(Theorem E), and `F~^* H_V = B_Q = sum n_i E_i + sum_{C} n_E E + sum_{VP} n_V V`
(the last group contracted to points `(a,oo)`; absent after S.4(a)).
Symmetric for `H_U`. (b) D-type dicriticals map onto the closures of the
components of `D` with degree `f_j` (residue degree; `E_j cap X~^0 = M_j`
birationally), and `d_j = f_j m'_j d = m_{c(j)}`, `d'_j = f_j m'_j e = n_{c(j)}`.
(c) `K = F~^*(-2H_U - 2H_V) + R`, `R` effective supported on `B` because
`F` is etale on `A^2`, with `R_E = n_i - 1`, `n'_k - 1`, `e_j - 1` on the
three horizontal types (generic-point Jacobian computation; verified on M1,
M2, M3, L2). (d) By (D1),(D2) and Lemma C, every boundary component maps
onto `H_U`, onto `H_V`, onto a `C_j`-bar, or to a point of
`{(oo,oo)} cup {(a,oo)} cup {(oo,v)} cup D` (S.1). After lawful tame
normalization `max(b_p,b_q)>=2` for `mu>1`; the stronger
pair of inequalities formerly stated here was an invalid reading of Chau
1999. Two P-sections are disjoint (S.2(i)); two Q-sections are disjoint;
`E_i . E'_k = 0` for `mu > 1` (S.3); `E_i . G~_a = 1` for every `a` (section);
`E_i^2 = -n_c/n_i` after contracting the VP clusters, so `n_i | n_c`; the
coexistence of `>= 2` P-sections and `>= 2` Q-sections is NOT excluded by
the local identities (the `mu = 3` candidate of section 4 has all of them)
-- it is excluded, inside the caps, only by unimodularity. The cases with
exactly one P- or Q-section were not covered by the reported search.

## SCOPE

Theorem S and section 2: every polynomial Keller pair over `C` with
`mu >= 1` (`deg P, deg Q >= 2`), every joint SNC resolution; the complete
divisor `D` and the complete boundary. They exclude no member; quantifier
coverage: a structural condition on the entire universal producer
(the skeleton and its identity system). Section 4: an exact negative
enumeration inside explicit caps (`r <= 10`, weights `>= -6` (`-5` for
`mu = 6`), VF size `<= 3`, `mu <= 6`); no infinite class is removed.

## CONSUMER

1. `R19_FIBRE_AT_INFINITY` (OPEN): the joint pole behaviour of every fibre
   of both fibrations is now the finite skeleton of Theorem S; the node's
   remaining question is the global (lattice) one of Lemma 4.1.
2. H_B / H_A frontier (`hb-universal`, special-infinity residual): the
   abstract residual class below is the exact object an actual source
   adapter must realize; any source-to-stratum adapter that produces a
   skeleton with `|disc(L_0)| != mu^2` is refuted at once. The local
   ledgers alone (fibre, adjunction, resonance, budgets) do NOT refute
   `mu = 3`: the `mu = 3` candidate is a complete numerical model of a
   degree-3 "Keller-like" map from a surface whose boundary lattice has
   `det = -3`, i.e. a Q-homology plane with `H_1 = Z/3`, not `A^2`.
3. CI-07 resonance ledger: (2.1) and (★) give the exact resonance defects
   at the corners adjacent to pole sections (`rho = 0` in the joint model)
   and the per-corner identity (★) linking `rho`, `e_j` and valencies.
4. CI-04 (E.2): the joint model resolves the review's `n_{E'} >= n_E`
   into `n_{E'} = r_{E'}` at a nonresonant corner (2.1).

## MUTATION CONTROLS (executed)

* Plane hypothesis dropped (L2, localized Keller on `G_m x A^1`, `mu = 2`):
  `det = 0`, `K^2 != 10 - r`, disconnected `P`-fibres (`K.A = -4`), a
  boundary component onto a vertical line, `deg phi = 2` on the pole
  component -- each named hypothesis of S.1/S.3 and (Glob) fails while the
  local identities (F), (Sec), `R_E = mult - 1`, resonance still hold.
* Keller hypothesis dropped (F_2): interior ramification, so `R` is not
  supported on `B` and the covering argument of Theorem E has no etale map.
* Adjunction dropped in the lattice experiment (`receipt.txt`, random
  fibre-consistent trees with free D-type weights): `mu | det` FAILS
  (example `mu = 2`, star with corner `(-2)`, two P-, two Q-sections of
  weight `-1`, D-type of weight `+3`: `det = 5`); so the divisibility seen
  in the search is not a fibre/section lattice identity alone.
* Budget dropped (`e_j <= mu + 1`, `b_p >= 1`; relaxed run in `receipt.txt`,
  `W=4, NMAX=9`): still no unimodular skeleton; the lattice-stage
  determinants are unchanged (`+-3, -30` for `mu = 3`).
* Sharp positive control (`mu = 1`): the search reproduces the M1 skeleton.

## RESIDUAL

Strongest surviving class inside the enumerated both-large subcase after this
note: Keller pairs `(P,Q)` with `mu >= 3` whose joint resolution (VP/VQ
contracted) has skeleton

    corner tree C (all w_E <= -1), b_p >= 2 P-sections at corners with m = 1 and
    n_i | n_c, b_q >= 2 Q-sections at corners with n = 1 and n'_k | m_c, D-type
    leaves with 1 <= e_j <= mu - 1 and w_j = (2(m_c+n_c) - 2 - r_c - r_att)/e_j,
    at most one non-contractible VF cluster per D-type, (F_A),(F_B),(Adj),(★),
    (Glob) all satisfied, and, by section 4, r > 10 or some weight < -6 or a
    VF cluster of size > 3 or mu > 6.

Outside that subcase, the additional residual has `min(b_p,b_q)=1` and was
not enumerated. Equivalently (Lemma 4.1), any universal survivor requires a
skeleton with `|disc(<A,B_Q>^perp)| = mu^2`.
First open implication: (skeleton with (F_A),(F_B),(Adj),(★),(Bud)) =>
`|disc(L_0)| != mu^2` for `mu > 1`. It is unproved; every one of the 352
lattice-stage candidates of the `W=6,NMAX=10` (mu=3,4,5) and `W=5,NMAX=10`
(mu=6) runs satisfies it (the 38 with recorded determinants have
`|disc(L_0)| in {mu^3, 10 mu^3, 3 mu^2}`). A follow-up worker should attack
exactly this: express `disc(L_0)` through the corner data using
(F_A),(F_B),(Adj) symbolically (the corner block is negative definite, the
horizontal block is explicit), or produce a skeleton with `det = +-1`
beyond the caps (`r > 10`, weights `< -6`, larger VF clusters).

## NON-CLAIMS

* No exclusion of any Keller pair with `mu > 1` is claimed; JC2 is OPEN.
* Theorem S and section 2 are author-level; the analytic Zariski
  factorization (S.4(a)) and the Stein-factorization identification of
  `Y` (S.4(b)) are quoted as standard, not reproved.
* `|det(L)| > 1` on all 352 lattice-stage candidates is an observation
  inside caps, NOT a theorem; no divisibility pattern is claimed
  (`mu = 6` gives `det = -3`); the printed samples all have `g = g' = 0`
  and a `P <-> Q` symmetric corner tree, which is an observation only.
* The enumeration proves nothing outside its caps; in particular it says
  nothing about `mu >= 7`, trees with `> 10` components, weights `< -6`,
  or VF clusters of size `> 3`. It does not use `g >= 2` (FRIEDLAND99-C52
  needs Kaliman's reduction, which changes the pair).
* Chau's common-slope condition is used only as `(m_c : n_c)` constant over
  D-type corners; the finer relation `(deg P, deg Q) = K(d,e)` with the
  line at infinity is not modelled.
* The F_2 joint resolution was not completed (cap); only the interior
  ramification is recorded.
* Novelty: Theorem S is an assembly of reviewed facts plus tree
  combinatorics; Lemma 4.1 is elementary lattice theory. Neither was
  searched in the literature (Neumann--Norbury, Fourrier, Cassou-Nogues
  not read). NOVELTY-UNRESOLVED.
