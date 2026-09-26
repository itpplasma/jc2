# Fifth reassessment: the connection lane is the genus-drop problem

22 September 2026. Opus big-picture strategy, successor of
`research/autonomous-20260922/big-picture-strategy/round-4.md` and its
torsion addendum. Evidence status: **OPEN** for the target; everything
below is strategy or AUTHOR-level remarks. Nothing here is a proof or a
review. Base revision `300393d44bb9b256b919e84f2ef10f372adfeaf0`.
Priorities describe how much a result would tell us, not the chance of
proving JC2.

## 1. Verdict on the coordinator's Deligne insight

It is correct, and the repo has already met it twice. Setting: let
Xbar -> P^1 be a smooth projective model of the u-pencil. Xbar is rational,
so H^1(Xbar)=0. The global invariant cycle theorem (Deligne, Hodge II
4.1.1) says the compact H^1 local system Lbar has no global invariants.
pi_1(C minus Sigma) is free on the loops around the finite points, and the
loop at infinity is their product. So if T_c=I on a sublocal system V at
every finite c, then V is invariant and V=0. The Kaliman restart's own
equivalence (finite N_+ <=> bounded poles <=> T_c|V=I) therefore reads

    N_+ finite over C[u]  <=>  V = 0,

and the reviewed restart shows that V is nonzero whenever F is not invertible.
So the finiteness producer is the terminal contradiction restated, with
nothing in between. The "weaker" route in
`compact-intermediate-extension/proof.md` §7 (a nonzero compact sublocal
system whose finite local monodromies are all trivial) cannot happen at all.
The coordinator worker's
[no-slack note](../no-slack-genus-drop/proof.md) (AUTHOR-PROOF) proves the
same statements without Deligne, and adds dim Lbar^{T_c}=2G_c+b_1. From
that, T_c=I holds exactly when the smooth affine fibre F_c has genus g.

Prior art in `docs/state-of-art-and-novelty.md`: Friedland 1999 Cor. 5.2
(noninvertible, irreducible fibres: no H^1 invariants, g>=2) and Nguyen Van
Chau 2012 (irreducible fibres of constant genus: coordinate).

So in a Kaliman direction, **JC2 <=> no finite value c has a genus drop**.
Both theorems predate this lane. So do Friedland 2001 (whole-cokernel
module finiteness) and Neumann–Norbury (vanishing cycles at every atypical
fibre). The connection lane rebuilt this classical framework on the
repository's actual carriers. That construction is valid, but it is not
progress toward the target.

**Control correction.** The [literature audit](../literature-genus-drop/audit.md)
§3 says no submersion with all fibres irreducible and genus at least 1 is
known. That is wrong for this repository. The reviewed
[Briançon calibration](../../autonomous-20260922/briancon-volume-low/checkpoint.md)
has such an example: a degree-10 polynomial, genus 1, three punctures,
with all fibres smooth and irreducible. That claim is QUOTED-CHECKED from
Dimca–Sticlaru, who attribute it to ACL 1994. So Briançon has a genus drop
at some finite c. So every mate-free "no genus drop" argument is refuted,
and Briançon's drop fibre is the closest control for any exclusion of drops.

## 2. Retirements and parks (the coordinator should record these)

* **RETIRE** the finiteness producer T_c|V=I and the connection-orbit
  denominator campaign. Neither has any slack. Do not spend Luna or Opus
  review on `retained-cycle-bound/`, `local-certificates.md` or
  `compact-intermediate-extension/`. Archive them as AUTHOR-PROOF
  dictionaries. The reviewed Kaliman restart (torsion-free H) and the
  finite-connection consumer remain valid. The consumer is now a special
  case of the invariant-cycle theorem.
* **PAUSE** Lean work on connection-lane consumers after `jc2-formal@b62fe8e`.
  Their only use would be as consumers for a producer that has no slack.
* **A1 source-area moments.** Theorem AM follows in one line. From
  d(kappa^-1 P^n Q dP) = -kappa^-1 P^n dP^dQ = d(alpha_n), the form
  alpha_n - kappa^-1 P^n Q dP is closed and polynomial, so it equals dG.
  On P=T this gives alpha_n = dG. AM is therefore not a new obstruction.
  Theorem SC stays useful as a **mate-free falsifier**: its nonzero
  alpha_{k-1} residue quickly rejects a candidate P without searching for a
  mate. A1 stays parked.
* **PARK** all fixed-direction partial exclusions. This covers the two-map
  and triad classes (0,3), the F surface pairs, C reflection and the A1
  oversized root. Each excludes a class in one direction. No
  direction-selection mechanism carries that class into a Kaliman direction
  with g>=2. Reopen one only if Task 1 below reduces a genus-drop site to
  exactly that class.
* The degree hedge stays parked. [ERRATUM, coordinator 22 Sep: the
  reviewed decoder's 3*delta is the field/geometric degree [L:C(F,G)],
  while Moh's bound concerns polynomial coordinate degree. The inference
  "3*delta<=100 is empty" does not follow; keep a small F construction
  effort.] By Moh, any counterexample has max-degree >100. The (72,108) residue of GGHV is
  crowded with outside work.

## 3. Big picture: where the unrestricted problem now sits

Equivalent forms of JC2: S_F is empty; mu=1; some Keller component has
genus 0 (Razar, Lê–Weber, Neumann–Norbury); no genus drop in a Kaliman
direction.

The last one is the only form where the repository holds tools beyond the
classical ones: the constant marked space U0, constant residues and the
torsion-free H. It is also the form the Deligne insight isolates.

The genus drop has to be killed by the mate. Briançon has no mate and does
drop. Classical local analysis at infinity alone also cannot do it:
Orevkov's example at infinity (`literature/orevkov-1990-example-ramanujam.pdf`)
satisfies the local conditions. A successful argument must therefore use
at least one global plane input:

H^1(Xbar)=0 (Deligne); chi(C^2)=1 (Suzuki: total vanishing count at
infinity equals dim H^1(F)); H_1(C^2)=H_2(C^2)=0 (with irreducible fibres
the vanishing cycles at infinity form a basis of H_1(F)); and freedom to
change the target coordinate.

New translation (AUTHOR-level, unreviewed). F is etale, and over the
complement of S_F it is a finite degree-mu covering. Take any target
coordinate u and its fibre L_t={u=t}, which is a line in (u,v)
coordinates. Then F_t = F^{-1}(L_t) is an etale cover of L_t. Its
completion is the branched mu-sheeted cover of P^1 with branch points in
(L_t intersect S_F) together with infinity.

Each component Gamma of S_F is the image of a polynomial map
phi: C -> C^2 (Jelonek). If u is not constant on Gamma, u∘phi is a
nonconstant polynomial, so branch points never escape to infinity at a
finite c. Chau 2003, Cor. 3 (read from primary HTML) says S_F has no line
component. This holds in every target coordinate system, and AMS then
excludes an embedded smooth C.

**Special-line lemma.** Every component of S_F is a SINGULAR polynomial
curve. In any target coordinate, T_c≠I (on compact H^1) is possible only
when L_c is tangent to S_F or passes through Sing(S_F). This follows from
Hurwitz local triviality plus Abhyankar's lemma. Cardinality-jump points of
F^{-1}(q) change only affine data.

At a simple tangency at a smooth point q of Gamma, the local cover is a
union of pieces zeta^l = t - y^2. There is one piece for each point of a
dicritical divisor E over q, with l = l_E the ramification index of the
resolved map along E. The volume form has order ord_E(dx^dy) = l_E - 1 >= 0.
The fibre acquires A_{l-1} points outside the source. The genus drop is at
most sum_E deg(E/Gamma)*floor(l_E/2), with equality when the fibre
normalization is connected (delta invariant). The affine vanishing count
is lambda = sum_E deg(E/Gamma)*l_E + (escaping unramified sheets).

My own count check (author-level, and negative): take shears w=u+v^k,
which make deg(w|Gamma) arbitrarily large. The supply of drops at
tangencies then grows at least as fast as the Riemann–Hurwitz genus. **Pure
counting gives no contradiction.** I also computed the local
variation at l=2: it has rank lambda=2, so the tightness condition alone
does not kill even-l sites. Nobody should repeat these two counts.

## 4. Ranked decisive tasks (at most five)

**1. Genus-drop sites in S_F language (Opus, frontier).**
* Implication: Kaliman-direction Keller pair with g>=1. Prove that every
  drop site is a tangency or singular-point event of S_F, with the local
  drop formula above. Then exclude each site type using the mate.
* Carrier: original plane, target S_F, resolved map at infinity. Beyond
  the Briançon control (drops, no mate, no S_F): each site carries fixed
  covering data, ord_E(dx^dy)=l_E-1 and Chau's singular components.
* First checkpoint: an exact proof of the special-line lemma and the
  tangency formula (drop, lambda). Oracle: Singular genus/delta and Euler
  counts on the local models, compared with chi(F_t)=mu(1-n_t)+sum mu_q.
* Could finish JC2: no drop in a Kaliman direction gives a coordinate
  (Chau 2012). Stop if the site types fit every global input in §3.

**2. Fresh review of `../no-slack-genus-drop/proof.md` (Sonnet).**
Theorems A, B and Corollaries C, D on the actual reselected orbit. It
replaces three unreviewed packets and licenses the §2 retirement. First
checkpoint: dim Lbar^{T_c}=2G_c+b_1 on the y^2-x^3-x node. It does not
finish JC2; it stops spending on a route with no slack.

**3. Briançon drop-site control (Sonnet CAS).**
For the degree-10 u in `briancon-volume-low/`, compute the finite drop
value(s) and the boundary structure there (dicritical and non-dicritical
divisors, multiplicities, ord_E(dx^dy)). First checkpoint: atypical values
and fibre genus at each, by two independent methods. Any Task-1 exclusion
must fail on Briançon, which shows exactly where the mate must enter.

**4. Orevkov 1990 and Chau 2003 extraction (Sonnet).** From the PDFs and
HTML already in the repository, quote-check the example at infinity and
Chau's Cor. 3.
Tabulate l_E, discrepancies and would-be drop sites; confirm that every
S_F component is a singular polynomial curve. If Orevkov's data realize
every Task-1 site type, no local exclusion can finish and Task 1 must use
a global input.

**5. Global squeeze across coordinates (Opus, conditional on 1).**
* Implication: in every target coordinate, vanishing cycles at infinity
  form a basis of H_1(F), and they come only from special-line events.
  The singular-point data of S_F are fixed under coordinate changes; the
  tangency data are not. Derive incompatibility from this.
* Beyond the control: it uses H_2(C^2)=0 and the change of coordinates,
  which pure counting (my negative remark in §3) and Orevkov's local data
  both lack.
* First checkpoint: the exact per-coordinate tightness identity, with
  rank(T_c-I) equal to lambda_c and independent images.

Not queued: the (72,108) search, further fixed-direction exclusions,
connection denominators, and any mate-free no-drop argument (Briançon
refutes it).

## 5. Non-claims

The Deligne equivalence as written, T_c=I <=> no drop (proved in the
coordinator note, only sketched here), the special-line lemma, the tangency
formula and my count remarks are all unreviewed strategy statements.

No PLAN, graph, ledger or frozen-check file was edited. Forecasts are not
evidence. JC2 stays OPEN.
